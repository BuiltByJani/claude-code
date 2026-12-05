# Marketing department evals (playbook 11.4)

Ten test tasks from Jani's real business: emails, freebies, pricing, a podcast pitch, a brand deal, the shop, routing Reels to /ig-viral, a launch, AI-receptionist outreach and a fake-urgency request. Each case has a `prompt.md` (the task) and `graders/` (what a passing answer must do: her rules, her voice, drafts only).

Status: draft for Jani's approval. Change any case before the first scored run.

Run on the Mac, from the repo root:

    claude plugin eval plugins/become-marketing --runs 1

Every run also scores a no-plugin baseline, so the report shows whether the skills actually help. The rule: keep a skill change only if the average stays the same or rises and no case drops below 80%. Log the before and after scores next to the change.
