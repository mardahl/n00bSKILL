"use strict"

/**
 * ocdhandoff plugin for OpenCode Desktop (desktop part).
 *
 * Opens a session as a background tab when it is created with
 * `metadata.handoff === true`, which is how the `ocdhandoff` skill's launch
 * script marks the sessions it starts. The tab appears in the tab strip
 * without taking focus from the session the user is working in.
 *
 * Hand-written CommonJS, no build step: the desktop app provides
 * `@opencode/plugin/gui` and `solid-js` at runtime.
 */

const { Plugin, createKeyed } = require("@opencode/plugin/gui")
const { onCleanup } = require("solid-js")

const SERVER = "sidecar" // The desktop app's own OpenCode server.

const definition = Plugin.define({
  setup(ctx) {
    createKeyed(
      () => {
        const server = ctx.servers.get(SERVER)
        return server ? server.data : undefined
      },
      (data) =>
        onCleanup(
          data.on("session.created", (event) => {
            const created = event && event.data
            if (!created || !created.sessionID || created.parentID) return
            if (!created.metadata || created.metadata.handoff !== true) return
            ctx.tabs.open({ server: SERVER, id: created.sessionID }, { focus: false })
          }),
        ),
    )
  },
})

module.exports = definition
try {
  module.exports.default = definition
} catch (error) {
  // The definition is not extensible; the plain export above is enough.
}
