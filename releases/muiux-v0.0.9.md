# MUIUX 0.0.9

MUIUX extends the symptom routing that 0.0.7 gave to interaction feedback to the rest of the catalog. Text that is hard to read, a page that looks AI-generated, nothing standing out on a screen, a layout that breaks or scrolls sideways on a phone, colours that feel wrong, a scroll page stuck on a pinned section, screens that no longer look like their DESIGN.md, off-brand materials, a flow that loses people midway: each starts the capability that audits or repairs it. The design-review entry was reworded to fit its length limit without dropping an area.

This is the first release on `main` since 0.0.5: it also carries 0.0.6 to 0.0.8 (symptom routing for interaction feedback, the DesignTaste reference-design capability).

What a source prescribes is unchanged: no rule, number, condition or pinned commit moved. The words that select a capability changed, in the package description, the entries and the intents, and the trigger and routing cases gained first-person complaints and near misses. Built with Muro 0.0.5 at commit 93749f0 from the inputs this file already carried.

Verified: the package validates and builds, and the file passes `muro project verify`. A fresh model session that saw only the skill descriptions answered the whole trigger suite: 47 of 47 cases as expected (38 to invoke, 9 to leave alone). Another answered the 6 new routing cases from the catalog: 6 of 6 as expected. One run per case; the routing cases from earlier versions were checked for validity, not answered again.

Not executed: no session on a real host (Claude Code, Codex and the others), and no capability was run.

- The catalog is 37 capabilities from 14 inputs.

Released from `muiux.mp` (SHA-256 `94e624d66bdf0b1e5eec879db448828ba0f48c210b60911dba5614e5ab39162c`) as pushed to acaprino/muiux at commit `933c46d936a1e7a9809496c92e51addb4f7536ad`; the store was written by Muro at commit `93749f03924b33f0bbd8bbeafdc24909cbae4066`.
