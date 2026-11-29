import re, shutil, sys, json
from pathlib import Path

SRC = Path(sys.argv[1]) / "skills"
OUT = Path(sys.argv[2])
COMMIT = sys.argv[3]

# skill -> (owners in Become OS, one-line scope note for Jani's business)
ACTIVE = {
    "ab-testing": ("Tessa (Test Planner)", "One simple test at a time on pages, emails and offers."),
    "ad-creative": ("Valentina, Pierce", "Paid ad creative only. Organic Reels belong to /ig-viral."),
    "ads": ("Pierce, Maxine", "Plans and drafts only. No campaign launches and no money is spent without Jani's yes."),
    "ai-seo": ("Saint, Lyric", "Blog and website visibility in AI answers."),
    "analytics": ("Iris, Dex", "Tracking setup and whether a number is calculated right."),
    "attribution": ("Faye, Iris", "Which channel really drives sales."),
    "co-marketing": ("Reginald, Brooke", "Collabs and joint campaigns with other creators and brands."),
    "cold-email": ("Odette, Orion", "Podcast, press, brand and side-hustle client outreach. Drafts only."),
    "community-marketing": ("Camille", "Comment and DM community care, the Facebook group, the Girls Room."),
    "competitor-profiling": ("Mercer", "Dated, sourced profiles of the women winning in her field. Structure only, never their words."),
    "content-strategy": ("Celeste (Blog), Jett (YouTube)", "Blog and YouTube planning only. Instagram planning belongs to /ig-plan and the playbook."),
    "conversion-tracking": ("Pierce, Dex", "Conversion tracking for Shopify, Stan and ads."),
    "copy-editing": ("Cassius, Fallon, Uma", "Editing email, page and product copy. Then /ig-human, then Vera."),
    "copywriting": ("Atlas (Website Architect), Uma, Sasha", "Landing, product and sales page copy only. Reels, captions and carousels belong to /ig-viral."),
    "cro": ("Faye, Atlas (Website Architect), Sasha", "Why a page, Stan store or checkout is not converting."),
    "customer-research": ("Mercer, Penelope", "What her comments, DMs, reviews and replies really say."),
    "emails": ("Lena, Elodie, Cassius, Fallon", "Klaviyo and Kit flows and campaigns. Drafts only, nothing sent without Jani's yes."),
    "events": ("Evangeline, Imani", "Events, speaking, webinars and workshops."),
    "influencer-marketing": ("Brooke, Sienna, Maya", "Read from the creator's side of the table: how brands pick, brief and pay creators, to price and negotiate her deals."),
    "launch": ("Kwame, Delphine, Ava", "Product and offer launches, waitlist to launch window."),
    "lead-magnets": ("Finnegan, Lena", "Freebies and ManyChat keyword opt-ins."),
    "link-building": ("Saint", "Backlinks and mentions for the blog and becomeco.shop."),
    "marketing-council": ("Iris, Ava", "Several expert takes on one marketing decision, then one committed call."),
    "marketing-ideas": ("Maxine, Opal", "Growth ideas. Written for software products, so translate to her creator and side-hustle offers."),
    "marketing-loops": ("Nova, Ava", "Recurring marketing jobs run on a schedule."),
    "marketing-plan": ("Ava, Maxine", "Full marketing plan, broken into small dated steps."),
    "marketing-psychology": ("Valentina, Maya", "Why buyers behave as they do. Honest use only, no fake urgency."),
    "offers": ("Maya, Finnegan", "Runs alongside /offer-builder VALUE-EQ in chief-revenue-officer, which stays the required gate."),
    "popups": ("Sasha, Finnegan", "Popups and bars on becomeco.shop. Drafts only."),
    "pricing": ("Maya, Finnegan", "Pricing and packaging. Price changes need Jani's yes."),
    "prospecting": ("Orion, Leighton, Rhea", "Finding and qualifying podcasts, brands, press and side-hustle clients."),
    "public-relations": ("Scarlette, Rowan", "Press, podcasts and media coverage. Nothing sent without Jani's yes."),
    "referrals": ("Finnegan, Camille", "Referral and word-of-mouth programs. No affiliate-only brand deals (her rule)."),
    "reverse-engineer-marketing": ("Mercer", "How another creator or company grew, dated and sourced."),
    "sales-enablement": ("Margot, Opal", "Media kit, one-pagers and side-hustle sales collateral."),
    "schema": ("Saint", "Schema markup for the blog and shop."),
    "seo-audit": ("Saint", "SEO audit for any of her domains."),
    "site-architecture": ("Atlas (Website Architect), Saint", "Which pages a site needs and where things live."),
}

# On the bench: kept in full, never auto-triggered. reason shown in the router.
BENCH = {
    "social": "Clashes with /ig-viral and the /ig skills, which own all social content and her voice.",
    "video": "Clashes with the Video Studio, Creator OS editing and Edit Pack v2.",
    "image": "Clashes with Brand & Visual Design, carousel-designer and her design system.",
    "product-marketing": "Asks her to rebuild context she already gave. Her context lives in creator-os-playbook and Become OS.",
    "competitors": "Builds 'X vs Y' comparison pages for software. No such pages in her business today.",
    "aso": "App Store listings. She has no app.",
    "paywalls": "In-app upgrade screens. She has no app.",
    "signup": "Software signup and trial flows. She has no app.",
    "onboarding": "In-app activation. She has no app.",
    "programmatic-seo": "Template SEO pages at scale. Not her model.",
    "revops": "Sales-team lead routing. She has no sales team.",
    "directory-submissions": "Startup and SaaS directories. Not her channels.",
    "free-tools": "Building software tools as marketing. Not on her plan.",
    "churn-prevention": "Subscription cancel flows. Wake it up when the weekly Zoom membership is live.",
    "sms": "SMS is not one of her channels today. Wake it up if she adds it.",
}

NOTE = (
    "> **Become HQ (read first):** Load the `marketingskills` skill and follow it before anything below. "
    "Jani's business context lives in `creator-os-playbook` and Become OS (`config/business`), not in "
    "`.agents/product-marketing.md`: read those and never ask her for it again. Other marketing skills "
    "named below are installed as `mkt-<name>`; any that are missing are on the bench inside "
    "`marketingskills`. Reels, captions, carousels and stories belong to /ig-viral and the /ig skills. "
    "Everything here is a draft until Jani says yes.\n\n"
)

FM = re.compile(r"\A---\n(.*?)\n---\n", re.S)


def split(text):
    m = FM.match(text)
    assert m, "no frontmatter"
    return m.group(1), text[m.end():]


def get_desc(fm):
    m = re.search(r'^description:\s*"(.*)"\s*$', fm, re.M)
    assert m, fm[:200]
    return m.group(1).replace('\\"', '"')


def short(desc):
    # keep the trigger sentence, drop the cross-reference tail
    first = re.split(r"(?<=[a-z\)])\. ", desc, maxsplit=1)[0]
    first = first.rstrip(".")
    if len(first) > 300:
        first = first[:297].rsplit(" ", 1)[0] + "..."
    return first


def copy_skill(src, dst, main_name):
    for p in src.rglob("*"):
        rel = p.relative_to(src)
        if rel.parts[0] == "evals" or p.is_dir() or p.name == ".DS_Store":
            continue
        target = dst / (Path(main_name) if rel == Path("SKILL.md") else rel)
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(p, target)


all_src = sorted(p.name for p in SRC.iterdir() if (p / "SKILL.md").exists())
assert set(ACTIVE) | set(BENCH) == set(all_src), set(all_src) ^ (set(ACTIVE) | set(BENCH))
assert not set(ACTIVE) & set(BENCH)
assert len(all_src) == 53, len(all_src)

if (OUT / "skills").exists():
    shutil.rmtree(OUT / "skills")

rows = []
for name, (owners, scope) in sorted(ACTIVE.items()):
    dst = OUT / "skills" / f"mkt-{name}"
    copy_skill(SRC / name, dst, "SKILL.md")
    fm, body = split((dst / "SKILL.md").read_text())
    orig = get_desc(fm)
    desc = f"Jani's marketing team: {owners}. {scope} Use {short(orig)[0].lower() + short(orig)[1:]}."
    desc = desc.replace('"', "'")
    ver = re.search(r"version:\s*(\S+)", fm).group(1)
    new_fm = (
        f'---\nname: mkt-{name}\ndescription: "{desc}"\nmetadata:\n'
        f"  version: {ver}\n  upstream: coreyhaines31/marketingskills/skills/{name}\n---\n"
    )
    # put the note right after the first H1
    m = re.search(r"^# .*\n", body, re.M)
    cut = m.end() if m else 0
    body = body[:cut] + "\n" + NOTE + body[cut:].lstrip("\n")
    (dst / "SKILL.md").write_text(new_fm + body)
    rows.append((name, owners, scope, len(desc)))

bench_root = OUT / "skills" / "marketingskills" / "bench"
for name in sorted(BENCH):
    copy_skill(SRC / name, bench_root / name, "GUIDE.md")

json.dump(
    {"active": {k: {"owners": v[0], "scope": v[1]} for k, v in sorted(ACTIVE.items())},
     "bench": dict(sorted(BENCH.items())), "upstream_commit": COMMIT},
    open(OUT / "assignments.json", "w"), indent=2)

# tables for the router skill
t1 = "\n".join(f"| `mkt-{n}` | {o} | {s} |" for n, o, s, _ in rows)
t2 = "\n".join(f"| `{n}` | {r} |" for n, r in sorted(BENCH.items()))
(OUT / "_tables.md").write_text(t1 + "\n\n@@@\n\n" + t2 + "\n")
print(len(rows), "active;", len(BENCH), "bench; longest description", max(r[3] for r in rows),
      "total description chars", sum(r[3] for r in rows))
