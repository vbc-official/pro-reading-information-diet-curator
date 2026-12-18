#!/usr/bin/env node
"use strict";

const fs = require("fs");
const path = require("path");

const SKILL_SPEC = {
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
};

function buildTemplate() {
  const tpl = {};
  for (const item of SKILL_SPEC.inputsRequired) {
    tpl[item.field] = "";
  }
  return tpl;
}

function validateInput(payload) {
  const present = [];
  const missing = [];
  for (const item of SKILL_SPEC.inputsRequired) {
    const val = payload[item.field];
    if (val === undefined || val === null || String(val).trim() === "") missing.push(item.field);
    else present.push(item.field);
  }
  const total = SKILL_SPEC.inputsRequired.length;
  const score = total > 0 ? Math.round((present.length / total) * 1000) / 10 : 100;
  return { slug: SKILL_SPEC.slug, ready: missing.length === 0, readinessPercent: score, presentFields: present, missingFields: missing };
}

function main() {
  const args = process.argv.slice(2);
  const tplIdx = args.indexOf("--template");
  if (tplIdx !== -1 && args[tplIdx + 1]) {
    const target = path.resolve(args[tplIdx + 1]);
    fs.writeFileSync(target, JSON.stringify(buildTemplate(), null, 2) + "\n", "utf8");
    console.log("Created template:", target);
    return;
  }
  const valIdx = args.indexOf("--validate");
  if (valIdx !== -1 && args[valIdx + 1]) {
    const result = validateInput(JSON.parse(fs.readFileSync(path.resolve(args[valIdx + 1]), "utf8")));
    console.log(JSON.stringify(result, null, 2));
    if (!result.ready) process.exitCode = 2;
    return;
  }
  if (args.includes("--checklist")) {
    SKILL_SPEC.checklist.forEach((item, i) => console.log(`${i + 1}. [ ] ${item}`));
    return;
  }
  console.log(JSON.stringify({
    id: SKILL_SPEC.id,
    slug: SKILL_SPEC.slug,
    title: SKILL_SPEC.title,
    category: SKILL_SPEC.category,
    requiredFields: SKILL_SPEC.inputsRequired.map((x) => x.field),
  }, null, 2));
}

if (require.main === module) {
  main();
}

module.exports = { SKILL_SPEC, buildTemplate, validateInput };
