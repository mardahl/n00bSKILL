/**
 * ocdhandoff plugin for OpenCode Desktop (server part).
 *
 * Watches the context size of top-level sessions. When a session grows past a
 * threshold, the plugin attaches an instruction entry that tells the model to
 * offer the user a handoff to a fresh session (see the `ocdhandoff` skill). The
 * entry is refreshed each time the context grows by another step, and removed
 * when the context shrinks below the threshold again, for example after a
 * compaction.
 *
 * Options (all optional), set in opencode.json(c):
 *   { "package": "./plugins/ocdhandoff", "options": { "threshold": 400000, "step": 100000 } }
 *
 *   threshold  Context size in tokens at which the first offer is requested.
 *   step       Further growth in tokens after which the offer is requested again.
 *
 * No dependencies: plain JavaScript using the OpenCode V2 plugin context.
 */

const DEFAULT_THRESHOLD = 400_000
const DEFAULT_STEP = 100_000
const ENTRY_KEY = "handoff"

// Windows paths are case-insensitive and accept both slash styles, so "c:/work"
// and "C:\Work" name the same folder. Elsewhere the comparison stays exact.
const samePath = (a, b) => {
  if (a === b) return true
  if (typeof process === "undefined" || process.platform !== "win32") return false
  const norm = (p) => p.replace(/\//g, "\\").replace(/\\+$/, "").toLowerCase()
  return norm(a) === norm(b)
}

const positive = (value, fallback) => (typeof value === "number" && Number.isFinite(value) && value > 0 ? value : fallback)

const contextSize = (tokens) =>
  (tokens?.input ?? 0) + (tokens?.output ?? 0) + (tokens?.cache?.read ?? 0) + (tokens?.cache?.write ?? 0)

const note = (size) =>
  [
    `This session's context has reached about ${Math.round(size / 1000)}k tokens.`,
    "A handoff to a fresh session now keeps more of the work than an automatic compaction later.",
    "In your next reply to the user, add one line that states this size and offers a handoff to a new session.",
    "If you have already made that offer at this size, do not repeat it.",
    "If the user accepts, load the `ocdhandoff` skill and follow it. Do not start a handoff without the user's yes.",
  ].join(" ")

export default {
  id: "ocdhandoff",
  async setup(ctx) {
    const threshold = positive(ctx.options?.threshold, DEFAULT_THRESHOLD)
    const step = positive(ctx.options?.step, DEFAULT_STEP)
    const here = ctx.location?.directory

    // sessionID -> level already announced (0 when none). Mirrored in plugin
    // storage so a server restart does not announce the same level twice.
    const announced = new Map()
    // sessionID -> whether the session is top-level (subagents are skipped).
    const topLevel = new Map()

    const levelFor = (size) => (size < threshold ? 0 : threshold + Math.floor((size - threshold) / step) * step)

    const previousLevel = async (sessionID) => {
      if (announced.has(sessionID)) return announced.get(sessionID)
      const stored = await ctx.storage.get(`level/${sessionID}`)
      const level = typeof stored === "number" ? stored : 0
      announced.set(sessionID, level)
      return level
    }

    const remember = async (sessionID, level) => {
      announced.set(sessionID, level)
      if (level === 0) await ctx.storage.remove(`level/${sessionID}`)
      else await ctx.storage.set(`level/${sessionID}`, level)
    }

    const isTopLevel = async (sessionID) => {
      if (topLevel.has(sessionID)) return topLevel.get(sessionID)
      const session = await ctx.session.get({ sessionID })
      const result = !(session?.data ?? session)?.parentID
      topLevel.set(sessionID, result)
      return result
    }

    const handle = async (event) => {
      // Each location runs its own plugin instance; act only on this one's sessions.
      if (here && event.location?.directory && !samePath(event.location.directory, here)) return

      const sessionID = event.data?.sessionID
      if (!sessionID) return

      const size = contextSize(event.data.tokens)
      const level = levelFor(size)
      const previous = await previousLevel(sessionID)
      if (level === previous) return

      if (level === 0) {
        await ctx.session.instructions.entry.remove({ sessionID, key: ENTRY_KEY })
        await remember(sessionID, 0)
        return
      }

      if (level < previous) {
        // Context shrank but is still above the threshold: keep the entry, and
        // announce again once it grows back past the next step.
        await remember(sessionID, level)
        return
      }

      if (!(await isTopLevel(sessionID))) return
      await ctx.session.instructions.entry.put({ sessionID, key: ENTRY_KEY, value: note(size) })
      await remember(sessionID, level)
    }

    const controller = new AbortController()
    void (async () => {
      try {
        const events = ctx.event.subscribe({ types: ["session.step.ended"], signal: controller.signal })
        for await (const event of events) {
          await handle(event).catch((error) => console.error("[ocdhandoff] could not process step:", error))
        }
      } catch (error) {
        if (!controller.signal.aborted) console.error("[ocdhandoff] event stream stopped:", error)
      }
    })()

    return () => controller.abort()
  },
}
