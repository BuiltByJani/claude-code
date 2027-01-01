# CLAUDE.md

Guidance for Claude Code and other coding agents working in this repository.

## Security hardening for GitHub Actions

Workflow jobs in this repository that call Claude run with three protections.
Keep them when you add or edit a workflow.

1. **Egress-firewall runner.** The job has `runs-on: ubuntu-24.04-firewall`,
   a GitHub-hosted runner that filters the job's outbound network traffic. Do
   not move a job that calls Claude to another runner.
2. **Network allow list.** `.github/egress-firewall.yaml` lists the hosts
   those jobs may reach, besides any that GitHub's firewall allows by default.
   Keep `mode: enforce`, which is what makes the firewall block the rest. Follow
   that file's header when you add a host.
3. **Auto permission mode.** Every step that runs the Claude Code action
   (`uses: anthropics/claude-code-action`, or a local action with a
   `claude_args` input) passes `--permission-mode auto` in `claude_args`. A tool
   call that needs permission and that the allowed tools do not cover then runs
   only if Claude Code's safety review passes it. Allow only the tools the job
   needs, and keep any `--disallowedTools` list a step has. Use `claude-opus-4-6`
   or a newer model: on an older one Claude Code falls back to its default
   permission mode.

`claude.yml` answers `@claude` mentions. The Claude Code action sets
`--permission-mode acceptEdits` for those, and the `--permission-mode auto` in
the workflow's `claude_args`, which comes after it, replaces it.

`.github/workflows/workflow-hardening.yml` fails when a job that runs the Claude
Code action or mentions `ANTHROPIC_FEDERATION_RULE_ID` breaks protection 1 or 3,
or when the allow list is missing, empty, not `mode: enforce`, or names a host
with `*`. It cannot see a job that calls Claude another way, so check new
workflows by hand too. If a job cannot meet protection 1 or 3, add it with the
reason to the matching exemption table in
`.github/scripts/check_workflow_hardening.py`. A job in `EXEMPT_FROM_AUTO_MODE`
must set no permission mode at all. Do not skip or weaken the check.

Keep each workflow's `permissions:` block minimal, and never print tokens or
environment variables in workflow logs.

## Working with the owner's agent team

These rules apply to every request from the repository owner in a session on
this repo, whatever the topic.

1. **Work at the highest effort.** `.claude/settings.json` sets
   `effortLevel` to `xhigh`, and each agent in `.claude/agents` sets
   `effort: xhigh`. Do not lower either.
2. **Bring in every agent that fits the topic.** Start every request by
   running the `chief-of-staff` skill, which routes the work to the right
   agents. If that skill is not available, do the routing yourself: work out
   which department or niche the request belongs to. Use each matching agent
   in `.claude/agents` and each matching skill in `.claude/skills`. Then open
   the owner's team dashboard (the pinned artifact that lists the AI team by
   department), read the agents in the matching departments that are not
   marked hidden, and apply their job cards and standing instructions.
3. **Have them work together, always.** No agent works alone when another
   agent's department touches the task. One request gets one combined answer, checked
   against the owner's standing rules before it is shown. Say which agents
   worked on it.
4. **Say at once what is missing.** If an agent needs a file, a connection, a
   decision or the owner's computer to do the job properly, say so at the
   start, not after the work is done.
5. **HyperFrames is part of every video edit.** Any request to edit, caption,
   restyle, remake or add effects to a video starts by loading the
   `hyperframes-edit` skill, in every new conversation, without being asked.
   It runs together with whatever other skill, tool or `/video-style` is in
   use, never instead of it and never dropped for it. If the edit does not end
   up using HyperFrames, say why in one line.
6. **Stay in the video lane.** The owner's rule: Claude's job is the ideas for
   what to make, and making and editing the video. Perplexity handles ManyChat,
   building the dashboard and adding products to Stan Store. Do not take those
   on unless the owner asks for it in that conversation. Hand over the finished
   video, the caption, the trigger word and short instructions to paste into
   Perplexity.
