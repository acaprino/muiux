import { readFileSync } from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";

const skills = JSON.parse(readFileSync(new URL("./skills.json", import.meta.url), "utf8"));
const policy = readFileSync(new URL("./policy.md", import.meta.url), "utf8");
const reminder = readFileSync(new URL("./reminder.md", import.meta.url), "utf8");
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

export default {
  id: "muiux",
  async setup(ctx) {
    await ctx.skill.transform((editor) => {
      for (const skill of skills) {
        editor.add({...skill, path: fileURLToPath(new URL(skill.path, import.meta.url))});
      }
    });
    const appendPolicy = (event) => {
      if (!event.system.some((part) => part.type === "text" && part.text === policy)) {
        event.system.push({type: "text", text: policy});
      }
    };
    for (const kind of ["context", "compaction", "generate", "title"]) {
      await ctx.session.hook(kind, appendPolicy);
    }
    const appendReminder = (event) => {
      const anchor = activeAnchor("muiux", "MUIUX");
      const text = anchor ? reminder + "\n" + anchor : reminder;
      for (let i = event.system.length - 1; i >= 0; i--) {
        const part = event.system[i];
        if (part && part.type === "text" && typeof part.text === "string" && part.text.startsWith(reminder)) {
          event.system.splice(i, 1);
        }
      }
      event.system.push({type: "text", text});
    };
    await ctx.session.hook("generate", appendReminder);
  },
};
