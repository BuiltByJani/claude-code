# become-marketing

Marketing skills for the Become HQ marketing department.

- **`/marketingskills`**: the department map. Who uses which skill, what stays with /ig-viral, and the rules every marketing job follows.
- **38 live skills**, named `mkt-<name>`, each owned by named agents in Become OS.
- **15 bench skills**, stored inside `skills/marketingskills/bench/`, loaded only on request.

## Source and licence

Adapted from [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills) at commit `2bf95edb4ebd37198ab7fd18b99ba95c2145ec64` (plugin version 2.14.29), MIT licence, copyright Corey Haines. The licence is in `LICENSE-marketingskills`.

Changes from the original: skills renamed with the `mkt-` prefix; descriptions shortened and given owners; a "Become HQ" note added at the top of each live skill; 15 skills moved to the bench as `GUIDE.md`; `evals/` and `tools/` left out. The skill bodies and reference files are otherwise unchanged.

## Install

- **Claude apps (chat and Cowork):** open `become-marketing.plugin` and accept it.
- **Claude Code:** `claude --plugin-dir plugins/become-marketing`, or add this folder to a marketplace.

## Change the line-up

Owners, scope notes and the bench list are recorded in `assignments.json`. To change them, edit the matching skill's description (or move its folder to or from `skills/marketingskills/bench/`), update the tables in `skills/marketingskills/SKILL.md`, and re-zip the folder as `become-marketing.plugin`.
