#!/usr/bin/env python3
"""Python runner and input validator for pro-reading-information-diet-curator."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "497",
  "slug": "pro-reading-information-diet-curator",
  "title": "Curating a High-Signal Information Diet and Anti-Doomscroll Routine",
  "description": "Designs an intentional, high-signal reading and information diet that replaces reactive algorithmic feeds and doomscrolling with curated sources, retention notes, and focused reading blocks.",
  "category": "Career, Productivity & Creator",
  "language": "en",
  "nd30Compliant": false,
  "inputsRequired": [
    {
      "field": "Learning Goals & Topics",
      "detail": "2-4 core domains to stay sharp in (e.g., AI engineering, leadership, history, personal finance)."
    },
    {
      "field": "Current Time Leaks",
      "detail": "Apps/sites where doomscrolling happens and typical trigger times (morning in bed, lunch, late night)."
    },
    {
      "field": "Available Reading Time",
      "detail": "Realistic daily/weekly minutes for books, articles, and podcasts."
    },
    {
      "field": "Preferred Tools",
      "detail": "E-reader, physical books, Readwise Reader/Pocket/Instapaper, RSS reader, or note app."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Audit and Prune Low-Signal Sources",
      "actions": [
        "Eliminate breaking-news push alerts, unfollow high-outrage accounts, and remove social apps from phone home screen.",
        "Limit daily 'news check' to a single 10-minute afternoon window or one trusted weekly briefing."
      ]
    },
    {
      "stepTitle": "Design a 3-Tier High-Signal Source Stack",
      "actions": [
        "Tier 1 (Foundational): 1-2 deep books per month. Tier 2 (Synthesis): 3-5 trusted weekly newsletters/journals. Tier 3 (Tactical): RSS/blogs for active projects.",
        "Close all >7-day-old browser tabs by saving keepers to a Read-It-Later queue and closing the rest."
      ]
    },
    {
      "stepTitle": "Establish Protected Reading Rituals",
      "actions": [
        "Create a 20-minute friction-free reading habit (e.g., physical book or Kindle with morning coffee or 30 min before sleep).",
        "Keep phone charging outside the bedroom to break morning/night doomscroll loops."
      ]
    },
    {
      "stepTitle": "Install Lightweight Retention & Pruning",
      "actions": [
        "Use a 3-bullet summary rule after finishing any great article or chapter: Key Idea, Why It Matters, One Action/Connection.",
        "Expire unread Read-It-Later items automatically after 30 days to prevent backlog guilt."
      ]
    },
    {
      "stepTitle": "Run Monthly Information Diet Review",
      "actions": [
        "Audit active newsletters and podcasts once a month, cutting any source that consistently fails to spark insight.",
        "Rotate reading topics intentionally each quarter so breadth and depth stay balanced."
      ]
    }
  ],
  "rules": [
    "50-Page / 15-Minute Quit Rule: Drop any book that fails to deliver value after 50 pages (life is too short for bad books).",
    "30-Day Queue Expiry: If an article sits in Read-It-Later for 30 days unread, auto-archive it.",
    "3-Bullet Synthesis: Capture 3 sentences in your own words to lock in 5x more retention than passive highlighting."
  ],
  "pitfalls": [
    "Hoarding 600 unread articles in Pocket/tabs and feeling guilty every time you open the app.",
    "Subscribing to 40 daily newsletters that recreate the exact overwhelm of social media inside your inbox.",
    "Trying to force yourself through boring books out of sunk-cost guilt.",
    "Reading complex non-fiction while checking notifications every 4 minutes."
  ],
  "checklist": [
    "3-Tier Information Diet blueprint tailored to learning goals.",
    "Anti-Doomscroll phone & browser friction checklist.",
    "Daily 20-minute reading ritual & Read-It-Later triage workflow.",
    "3-Bullet Book/Article synthesis note template."
  ]
}""")


def build_template() -> Dict[str, str]:
    """Create starter JSON keyed by every required field."""
    return {item["field"]: "" for item in SKILL_SPEC["inputsRequired"]}


def validate_payload(payload: Dict[str, Any]) -> Dict[str, Any]:
    """Validate input JSON against required fields."""
    missing: List[str] = []
    present: List[str] = []
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        val = payload.get(field)
        if val is None or (isinstance(val, str) and not val.strip()):
            missing.append(field)
        else:
            present.append(field)
    total = len(SKILL_SPEC["inputsRequired"])
    score = round((len(present) / total) * 100, 1) if total else 100.0
    return {
        "skill": SKILL_SPEC["slug"],
        "ready": len(missing) == 0,
        "readinessPercent": score,
        "presentFields": present,
        "missingFields": missing,
    }


def render_runbook(payload: Dict[str, Any]) -> str:
    """Render structured Markdown runbook from supplied inputs."""
    lines = [
        f"# Runbook: [{SKILL_SPEC['id']}] {SKILL_SPEC['title']}",
        f"- Category: {SKILL_SPEC['category']}",
        "",
        "## Provided Inputs",
    ]
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        lines.append(f"- **{field}**: {payload.get(field, '<missing>')}")
    lines.append("")
    lines.append("## Workflow Steps")
    for idx, step in enumerate(SKILL_SPEC["workflowSteps"], start=1):
        lines.append(f"{idx}. **{step['stepTitle']}**")
        for act in step["actions"]:
            lines.append(f"   - {act}")
    lines.append("")
    lines.append("## Checklist")
    for chk in SKILL_SPEC["checklist"]:
        lines.append(f"- [ ] {chk}")
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description=f"Runner for {SKILL_SPEC['slug']}")
    parser.add_argument("--info", action="store_true")
    parser.add_argument("--checklist", action="store_true")
    parser.add_argument("--template", metavar="FILE")
    parser.add_argument("--validate", metavar="FILE")
    parser.add_argument("--runbook", metavar="FILE")
    args = parser.parse_args()

    if args.template:
        out_path = Path(args.template)
        out_path.write_text(json.dumps(build_template(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"Wrote starter input template to {out_path}")
        return 0
    if args.validate:
        data = json.loads(Path(args.validate).read_text(encoding="utf-8"))
        report = validate_payload(data)
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 0 if report["ready"] else 2
    if args.runbook:
        data = json.loads(Path(args.runbook).read_text(encoding="utf-8"))
        print(render_runbook(data))
        return 0
    if args.checklist:
        for idx, chk in enumerate(SKILL_SPEC["checklist"], start=1):
            print(f"{idx}. [ ] {chk}")
        return 0

    print(json.dumps({
        "id": SKILL_SPEC["id"],
        "slug": SKILL_SPEC["slug"],
        "title": SKILL_SPEC["title"],
        "category": SKILL_SPEC["category"],
        "requiredInputCount": len(SKILL_SPEC["inputsRequired"]),
        "workflowStepCount": len(SKILL_SPEC["workflowSteps"]),
    }, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
