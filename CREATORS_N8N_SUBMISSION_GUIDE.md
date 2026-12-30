# `creators.n8n.io` Templates Submission Guide (`@lightbreak`)

All 4 templates in `templates/` use **100% built-in official `n8n` nodes** (`n8n-nodes-base.*` and `@n8n/n8n-nodes-langchain.*`), contain zero hardcoded credentials, and include structured Canvas Sticky Notes explaining 2-minute setup — passing every `n8n` Workflow Template review guideline without custom community-node review friction.

---

## Submission #1 — Outbound B2B Hiring-Intent Pipeline
- **File:** `templates/01-ats-hiring-signal-to-verified-work-email.json`
- **Title:** `Monitor Greenhouse, Ashby & Workday Hiring Signals and Find Verified Work Emails`
- **Categories:** `Sales`, `Lead Generation`, `Marketing`
- **Summary:** Automatically monitors target B2B accounts across Greenhouse, Lever, Ashby, SmartRecruiters, and Workday for active role openings, then discovers and verifies deliverable corporate decision-maker emails (`$0` start fee, outcome-only billing).
- **How It Works:**
  1. Reads your target accounts and role keywords (`engineer`, `security`, `ai`, etc.) manually or on a daily schedule.
  2. Queries real-time direct-ATS career boards via `@lightbreak/career-site-ats-jobs-api` in Standby Mode (`<400ms`, zero proxies).
  3. Filters strictly to companies with active matching openings and maps decision makers.
  4. Calls `@lightbreak/email-verifier-work-finder-api` (`v1.2.0`) to find and verify non-catch-all corporate email addresses (`$0` billed when unverified).
  5. Outputs CRM-ready JSON payloads to pipe into HubSpot, Pipedrive, Google Sheets, or Slack.

---

## Submission #2 — 5-Engine SEO & GEO Content Brief Pipeline
- **File:** `templates/02-multi-engine-buyer-questions-to-ai-seo-brief.json`
- **Title:** `Mine 5-Engine Buyer Keywords & Questions (Google, YouTube, Amazon) to AI SEO Brief`
- **Categories:** `Marketing`, `AI`, `Content Creation`
- **Summary:** Expands seed topics across Google Search, YouTube, Google Shopping, Amazon, and DuckDuckGo with Google relevance scores and buyer-intent classification, then generates a structured SEO & GEO content brief using an n8n AI Agent.
- **How It Works:**
  1. Queries `@lightbreak/keyword-autocomplete-intent-api` (`POST /keywords` with `onlyHighIntent: true` and `POST /compare`) across 5 zero-proxy autocomplete protocols.
  2. Clusters returned keywords into **BOFU Transactional**, **MOFU Commercial Comparisons**, and **Buyer FAQ Questions**, sorted by cross-engine `demandScore` and Google's native relevance score.
  3. Passes the verified data clusters to an n8n AI Agent to draft Title Tags, H2/H3 outlines, comparison tables, and FAQPage Schema headings.

---

## Submission #3 — Multi-MCP AI Growth Research Agent
- **File:** `templates/03-b2b-growth-research-ai-agent-mcp-suite.json`
- **Title:** `B2B Growth, Hiring, SEO & Mobile App Research AI Agent with 4 Streamable HTTP MCP Servers`
- **Categories:** `AI`, `Sales`, `Marketing`
- **Summary:** Interactive n8n Chat AI Agent wired via native Streamable HTTP **MCP Client Tool (`v1.2`)** to four real-time B2B intelligence MCP servers: email verification & work-email finding, direct-ATS job monitoring, 5-engine keyword autocomplete & buyer-intent research, and Apple App Store + Google Play review & publisher intelligence.
- **How It Works:**
  1. Accepts natural-language research prompts in n8n Chat (with Window Buffer Memory).
  2. Dynamically invokes live MCP tools (`verify_emails`, `find_work_email`, `fetch_ats_jobs`, `detect_company_ats`, `expand_keywords`, `discover_buyer_questions`, `compare_keyword_engines`, `get_mobile_app_intel`, `fetch_app_reviews`, `search_mobile_apps`) over warm Apify Standby endpoints (`$0` start fee).
  3. Synthesizes verified outputs into clean Markdown tables with zero hallucinated URLs or emails.

---

## Submission #4 — Mobile App Pain-Point & Publisher Contact Pipeline
- **File:** `templates/04-competitor-app-bug-churn-reviews-to-verified-pm-email.json`
- **Title:** `Monitor App Store & Google Play Bug/Churn Reviews and Verify Publisher Contact Emails`
- **Categories:** `Sales`, `Lead Generation`, `Product`
- **Summary:** Tracks target iOS and Android apps for 1-star & 2-star bug, crash, paywall, and churn reviews while extracting exact unrounded Google Play install counts and verifying publisher contact email deliverability (`$0` start fee).
- **How It Works:**
  1. Fetches unified iOS & Android app intelligence (`exactInstalls`, 1-5 star histograms, EU/DSA `developerEmail`, `developerPhone`, `developerWebsite`) via `@lightbreak/app-store-google-play-reviews-api`.
  2. Queries pre-filtered negative reviews matching `bug_or_crash`, `churn_or_competitor`, and `pricing_or_paywall` signals (`$0` charged for filtered-out positive reviews).
  3. Verifies extracted publisher contact emails via `@lightbreak/email-verifier-work-finder-api` and outputs enriched publisher lead dossiers.
