import { readFileSync } from "node:fs";
import path from "node:path";

const policy = readFileSync(new URL("../policy.md", import.meta.url), "utf8");
const reminder = readFileSync(new URL("../reminder.md", import.meta.url), "utf8");

const _MAP_ID_RE = /^[0-9a-f]{32}$/;
const _STEP_REF_RE = /^[a-z0-9]+(?:-[a-z0-9]+)*(?:#[1-9][0-9]*)?$/;

function activeAnchor(slug, name) {
  try {
    const raw = readFileSync(path.join(process.cwd(), "." + slug, "state.json"), "utf8");
    const state = JSON.parse(raw);
    if (!state || typeof state !== "object" || state.schema_version !== 2 || state.map_status !== "active"
        || typeof state.map_id !== "string" || !_MAP_ID_RE.test(state.map_id)
        || !Array.isArray(state.plan) || state.plan.length === 0 || state.plan.length > 25
        || !state.plan.every((s) => typeof s === "string" && _STEP_REF_RE.test(s))) {
      return "";
    }
    const outputs = state.outputs === undefined ? {} : state.outputs;
    if (!outputs || typeof outputs !== "object" || Array.isArray(outputs)) {
      return "";
    }
    const count = Object.keys(outputs).length;
    return `Active ${name} map ${state.map_id}: plan ${state.plan.join(", ")} (${count} outputs recorded). Run resume or amend before changing plan.`;
  } catch {
    return "";
  }
}

export default function packagePolicy(pi) {
  pi.on("before_agent_start", (event) => {
    event.systemPromptOptions.sections["muro_policy_muiux"] = policy;
    event.systemPromptOptions.sections["muro_reminder_muiux"] = reminder;
    const anchor = activeAnchor("muiux", "MUIUX");
    if (anchor) {
      event.systemPromptOptions.sections["muro_anchor_muiux"] = anchor;
    } else {
      delete event.systemPromptOptions.sections["muro_anchor_muiux"];
    }
  });
}
