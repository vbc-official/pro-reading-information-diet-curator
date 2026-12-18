# Curating a High-Signal Information Diet and Anti-Doomscroll Routine (Xây dựng chế độ nạp thông tin chất lượng cao và cai thói quen Doomscroll)

> **Category / Danh mục:** Career, Productivity & Creator | **Repository:** `vbc-official/pro-reading-information-diet-curator` | **License:** MIT

- **EN:** Designs an intentional, high-signal reading and information diet that replaces reactive algorithmic feeds and doomscrolling with curated sources, retention notes, and focused reading blocks.
- **VI:** **Xây dựng chế độ nạp thông tin chất lượng cao và cai thói quen Doomscroll** - Thiết lập thói quen đọc và tiếp nhận thông tin có chủ đích nhằm thay thế luồng tin thuật toán thụ động bằng nguồn chọn lọc, ghi chú lưu giữ và khung giờ đọc tập trung.

---

## 1. Overview & Core Capabilities / Tổng quan & Chức năng

This bilingual SEO skill equips AI agents and practitioners with a complete, repeatable execution workflow for **Curating a High-Signal Information Diet and Anti-Doomscroll Routine** (**Xây dựng chế độ nạp thông tin chất lượng cao và cai thói quen Doomscroll**):
1. **Input Schema Enforcement / Kiểm tra đầu vào:** Validates 4 required input fields before execution begins.
2. **Structured 5-Step Workflow / Quy trình 5 bước chuẩn:** Guides execution from discovery and standards checks through final deliverable generation.
3. **Guardrails & Quality Gate / Kiểm soát chất lượng:** Enforces domain rules, highlights common failure modes, and provides a 4-item verification checklist.

## 2. When to Use & Sample Prompts / Khi nào sử dụng & Câu lệnh mẫu

- Feeling mentally scattered or anxious from constant breaking news, X/Twitter, Reddit, or short-form video loops.
- Wanting to read more deep books, long-form essays, or technical papers consistently.
- Setting up a clean RSS/read-it-later pipeline so high-value articles are read intentionally, not lost in 80 open browser tabs.
- Converting passive reading into retained, usable knowledge.

**Sample Prompts (EN / VI):**
- *"Use `pro-reading-information-diet-curator` to execute Curating a High-Signal Information Diet and Anti-Doomscroll Routine for my current project."*
- *"Áp dụng skill `pro-reading-information-diet-curator` (Xây dựng chế độ nạp thông tin chất lượng cao và cai thói quen Doomscroll) cho dự án hiện tại và xuất checklist nghiệm thu."*
- *"Generate the required input template and verification checklist for Curating a High-Signal Information Diet and Anti-Doomscroll Routine."*

## 3. Core Principles & Standards / Nguyên tắc & Tiêu chuẩn

- Lindy Over Breaking: Prioritize timeless books, foundational papers, and weekly syntheses over minute-by-minute outrage.
- Pull Over Push: Replace algorithmic feeds that hijack attention with intentional pull channels (RSS, curated newsletters, library).
- Read-It-Later Funnel: Decouple discovery from reading so interesting links never derail current work.
- Synthesis Creates Retention: Highlighting without brief personal notes creates an illusion of learning.

## 4. Required Inputs / Dữ liệu đầu vào

| Input Field | Requirement & Format |
| :--- | :--- |
| **Learning Goals & Topics** | 2-4 core domains to stay sharp in (e.g., AI engineering, leadership, history, personal finance). |
| **Current Time Leaks** | Apps/sites where doomscrolling happens and typical trigger times (morning in bed, lunch, late night). |
| **Available Reading Time** | Realistic daily/weekly minutes for books, articles, and podcasts. |
| **Preferred Tools** | E-reader, physical books, Readwise Reader/Pocket/Instapaper, RSS reader, or note app. |

**Sample JSON Payload (`input.json`):**
```json
{
  "Learning Goals & Topics": "<2-4 core domains to stay sharp in (e.g., AI engi>",
  "Current Time Leaks": "<Apps/sites where doomscrolling happens and typic>",
  "Available Reading Time": "<Realistic daily/weekly minutes for books, articl>",
  "Preferred Tools": "<E-reader, physical books, Readwise Reader/Pocket>"
}
```

## 5. Step-by-Step Workflow / Quy trình thực hiện từng bước

### Step 1: Audit and Prune Low-Signal Sources
  - Eliminate breaking-news push alerts, unfollow high-outrage accounts, and remove social apps from phone home screen.
  - Limit daily 'news check' to a single 10-minute afternoon window or one trusted weekly briefing.

### Step 2: Design a 3-Tier High-Signal Source Stack
  - Tier 1 (Foundational): 1-2 deep books per month. Tier 2 (Synthesis): 3-5 trusted weekly newsletters/journals. Tier 3 (Tactical): RSS/blogs for active projects.
  - Close all >7-day-old browser tabs by saving keepers to a Read-It-Later queue and closing the rest.

### Step 3: Establish Protected Reading Rituals
  - Create a 20-minute friction-free reading habit (e.g., physical book or Kindle with morning coffee or 30 min before sleep).
  - Keep phone charging outside the bedroom to break morning/night doomscroll loops.

### Step 4: Install Lightweight Retention & Pruning
  - Use a 3-bullet summary rule after finishing any great article or chapter: Key Idea, Why It Matters, One Action/Connection.
  - Expire unread Read-It-Later items automatically after 30 days to prevent backlog guilt.

### Step 5: Run Monthly Information Diet Review
  - Audit active newsletters and podcasts once a month, cutting any source that consistently fails to spark insight.
  - Rotate reading topics intentionally each quarter so breadth and depth stay balanced.

## 6. Rules, Formulas & Guardrails / Quy tắc & Định mức kiểm soát

- 50-Page / 15-Minute Quit Rule: Drop any book that fails to deliver value after 50 pages (life is too short for bad books).
- 30-Day Queue Expiry: If an article sits in Read-It-Later for 30 days unread, auto-archive it.
- 3-Bullet Synthesis: Capture 3 sentences in your own words to lock in 5x more retention than passive highlighting.

## 7. Common Pitfalls & Verification Checklist / Lỗi thường gặp & Checklist nghiệm thu

### Common Pitfalls to Avoid
- [!] Hoarding 600 unread articles in Pocket/tabs and feeling guilty every time you open the app.
- [!] Subscribing to 40 daily newsletters that recreate the exact overwhelm of social media inside your inbox.
- [!] Trying to force yourself through boring books out of sunk-cost guilt.
- [!] Reading complex non-fiction while checking notifications every 4 minutes.

### Verification Checklist
- [ ] 3-Tier Information Diet blueprint tailored to learning goals.
- [ ] Anti-Doomscroll phone & browser friction checklist.
- [ ] Daily 20-minute reading ritual & Read-It-Later triage workflow.
- [ ] 3-Bullet Book/Article synthesis note template.

## 8. Installation & Repository Layout / Hướng dẫn Cài đặt & Cấu trúc Kho

### Quick Install / Cài đặt nhanh
```bash
git clone https://github.com/vbc-official/pro-reading-information-diet-curator.git
```

- **Antigravity Plugin:** Copy this repository into `%USERPROFILE%\.gemini\config\plugins\pro-reading-information-diet-curator` (Windows) or `~/.gemini/config/plugins/pro-reading-information-diet-curator` (macOS/Linux).
- **Standalone Skill (Antigravity / Claude Code / Codex / Cursor / Gemini CLI):** Copy `skills/pro-reading-information-diet-curator/` into `.agents/skills/pro-reading-information-diet-curator` or `.claude/skills/pro-reading-information-diet-curator`.

### Repository Layout / Cấu trúc tệp
```text
pro-reading-information-diet-curator/
├── SKILL.md                              # Bilingual EN/VI agent instruction specification
├── skills/pro-reading-information-diet-curator/SKILL.md         # Plugin-compatible skill path
├── plugin.json                           # Antigravity plugin manifest
├── README.md                             # Bilingual EN/VI user & SEO guide
└── assets/icon.svg
```

## License / Giấy phép

MIT License - Copyright (c) 2026 Vietnam Enterprise Community Development Co., Ltd. (VBC).
