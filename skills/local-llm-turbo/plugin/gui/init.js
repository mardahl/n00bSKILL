const plugin = require("@opencode/plugin");

const KNOWN_CLOUD_PROVIDERS = {
  anthropic: true,
  openai: true,
  google: true,
  "google-vertex": true,
  "github-copilot": true,
  "claude-agent": true,
  "amazon-bedrock": true,
  bedrock: true,
  vertex: true,
  azure: true,
  openrouter: true,
  mistral: true,
  gitlab: true,
  opencode: true,
  xai: true,
  deepseek: true,
  groq: true,
  together: true,
  fireworks: true,
  cerebras: true,
  cohere: true,
  perplexity: true,
};

const KNOWN_LOCAL_EXACT = {
  local: true,
  ollama: true,
  lmstudio: true,
  "lm-studio": true,
  llamacpp: true,
  "llama-cpp": true,
  "llama.cpp": true,
  vllm: true,
  sglang: true,
  mlx: true,
  omlx: true,
  splash: true,
  mtplx: true,
  localai: true,
  koboldcpp: true,
  tabbyapi: true,
  exo: true,
  jan: true,
  panda: true,
};

const KNOWN_LOCAL_PREFIXES = [
  "local-",
  "ollama-",
  "panda-",
  "mlx-",
  "omlx-",
  "splash-",
];

function isLikelyLocalFallback(model) {
  if (!model || !model.providerId) return false;
  const pid = String(model.providerId).toLowerCase();
  if (KNOWN_CLOUD_PROVIDERS[pid]) return false;
  if (KNOWN_LOCAL_EXACT[pid]) return true;
  for (let i = 0; i < KNOWN_LOCAL_PREFIXES.length; i++) {
    if (pid.startsWith(KNOWN_LOCAL_PREFIXES[i])) return true;
  }
  const text = `${model.modelId || ""} ${model.name || ""}`.toLowerCase();
  return /(?:^|[^a-z0-9])(qwen[-_.\s]?4|muse[-_.\s]?glimmer)(?:[^0-9]|$)/.test(text);
}

module.exports = plugin.defineWindow((ctx) => {
  const sessions = ctx.GetService("Sessions");
  const composer = ctx.GetService("Composer");
  const server = ctx.GetService("Server");
  const toast = ctx.GetService("Toast");
  const store = ctx.GetService("Store");
  const models = (() => {
    try {
      return ctx.GetService("Models");
    } catch {
      return null;
    }
  })();

  const mode = store.Value("delivery", "now");
  let fallbackTargets = null;
  const targetsStore =
    typeof store.Memory === "function"
      ? store.Memory("targets", null)
      : {
          Get: () => fallbackTargets,
          Set: (v) => {
            fallbackTargets = v;
          },
        };

  const labels = { now: "Auto steer", next: "Steer next", queue: "Queue" };
  let sending = false;
  let fetchingTargets = false;
  let nextRetryAt = 0;

  function invalidateTargets() {
    nextRetryAt = 0;
    targetsStore.Set(null);
  }

  if (models && models.Changed && typeof models.Changed.Connect === "function") {
    models.Changed.Connect(invalidateTargets);
  }
  if (server && server.Connected && typeof server.Connected.Connect === "function") {
    server.Connected.Connect((ok) => {
      if (ok) invalidateTargets();
    });
  }

  function ensureTargets(directory) {
    if (targetsStore.Get() !== null || fetchingTargets) return;
    if (Date.now() < nextRetryAt) return;
    fetchingTargets = true;
    task.spawn(async () => {
      try {
        const res = await server.RpcAsync(
          "local-llm-turbo",
          "targets",
          {},
          { directory, server: "local" },
        );
        const body = res && res.json && (res.json.output || res.json.data || res.json);
        if (res && res.ok && body && Array.isArray(body.targets)) {
          targetsStore.Set(body.targets);
        } else {
          nextRetryAt = Date.now() + 5000;
        }
      } catch {
        nextRetryAt = Date.now() + 5000;
      } finally {
        fetchingTargets = false;
      }
    });
  }

  function isLocalTarget(model, directory) {
    if (!model || !model.providerId) return false;
    ensureTargets(directory);
    const list = targetsStore.Get();
    if (Array.isArray(list)) {
      return list.some(
        (t) => t.providerID === model.providerId && t.modelID === model.modelId,
      );
    }
    return isLikelyLocalFallback(model);
  }

  function current(p) {
    const s = sessions.Routed();
    const model = composer.Model();
    if (
      !s ||
      s.serverId !== "local" ||
      s.id !== p.sessionId ||
      s.directory !== p.directory ||
      !isLocalTarget(model, s.directory)
    )
      return null;
    return { session: s, model };
  }

  function run(p, action) {
    const selected = current(p);
    if (!selected || sending) return;
    const s = selected.session;
    const draft = action !== "finish" && action !== "stats";
    const text = draft ? composer.Text() : "";
    if (
      draft &&
      (!text.trim() || composer.Composing() || text.trim().startsWith("/"))
    ) {
      toast.Info(
        "Type a plain-text correction first",
        "Use the normal send button for commands and attachments.",
      );
      return;
    }
    if (action === "finish" && (!s.busy || s.status !== "busy")) return;
    sending = true;
    task.spawn(async () => {
      try {
        if (!current(p)) return;
        const res = await server.RpcAsync(
          "local-llm-turbo",
          "control",
          { sessionID: s.id, action, text },
          { directory: s.directory, server: "local" },
        );
        const body = res.json && (res.json.output || res.json.data || res.json);
        if (!res.ok || !body || !body.message) {
          toast.Error(
            "Local LLM Turbo: unconfirmed response",
            "Check the session before retrying.",
          );
          return;
        }
        if (
          body.sent &&
          draft &&
          current(p) &&
          composer.Text() === text &&
          !composer.Composing()
        )
          composer.SetText("");
        toast.Info(
          action === "stats" ? "Session tool statistics" : "Local LLM Turbo",
          body.message,
        );
      } catch (e) {
        toast.Error(
          "Local LLM Turbo unavailable",
          "Check the session before retrying.",
        );
      } finally {
        sending = false;
      }
    });
  }

  ctx.AddComposerPill({
    id: "send",
    order: 10,
    show: (p) => {
      if (!current(p)) return null;
      return {
        label: labels[mode.Get()] + " ↑",
        title: "Send composer text only. Attachments are not sent.",
      };
    },
    run: (p) => run(p, mode.Get()),
  });

  ctx.AddComposerPill({
    id: "delivery",
    order: 11,
    show: (p) => {
      if (!current(p)) return null;
      return {
        label: "Mode ▾",
        rows: [
          {
            id: "now",
            label: "Auto steer",
            detail: "Interrupt local model when available",
            run: () => {
              if (current(p)) mode.Set("now");
            },
          },
          {
            id: "next",
            label: "Steer next",
            detail: "Next model step",
            run: () => {
              if (current(p)) mode.Set("next");
            },
          },
          {
            id: "queue",
            label: "Queue",
            detail: "After current turn",
            run: () => {
              if (current(p)) mode.Set("queue");
            },
          },
        ],
      };
    },
  });

  ctx.AddComposerPill({
    id: "finish",
    order: 12,
    show: (p) => {
      const selected = current(p);
      if (
        !selected ||
        !selected.session.busy ||
        selected.session.status !== "busy"
      )
        return null;
      return {
        label: "Stop overthinking",
        title:
          "Interrupt this response and continue with thinking reduced/off for one step. Partial reasoning may be lost.",
      };
    },
    run: (p) => run(p, "finish"),
  });

  ctx.AddComposerPill({
    id: "usage",
    order: 13,
    show: (p) => {
      const selected = current(p);
      if (!selected) return null;
      const { session: s, model } = selected;
      const u =
        s.usageProviderId === model.providerId &&
        s.usageModelId === model.modelId
          ? s.usage
          : null;
      const rows = [];
      if (u) {
        rows.push({ id: "input", label: "Input", detail: String(u.input) });
        rows.push({
          id: "cache",
          label: "Cache read",
          detail: String(u.cacheRead),
        });
        rows.push({ id: "output", label: "Output", detail: String(u.output) });
        rows.push({
          id: "thinking",
          label: "Reasoning",
          detail: String(u.reasoning),
        });
      }
      rows.push({
        id: "stats",
        label: "Session savings & effective effort",
        run: () => run(p, "stats"),
      });
      return {
        label:
          (model.variant || "Local usage") +
          (u ? " · " + u.reasoning + " reasoning" : ""),
        title: "Last reported step",
        rows,
      };
    },
  });
});
