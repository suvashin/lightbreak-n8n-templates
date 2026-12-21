# `@lightbreak` Composable `n8n` Cloud & Self-Hosted Workflow Templates

Zero-custom-package, 1-click importable `n8n` workflow templates powered exclusively by **built-in official `n8n` nodes** (`HTTP Request`, `Code`, `IF`, `AI Agent`, and **`MCP Client Tool` `v1.2` `httpStreamable`**) connected to the `@lightbreak` Pay-Per-Event Standby REST & MCP API suite on Apify (`$0.00` start fee):

| Template | File | `@lightbreak` APIs Chained | Ideal Use Case |
| :--- | :--- | :--- | :--- |
| **1. ATS Hiring Signal → Verified Work Email** | [`templates/01-ats-hiring-signal-to-verified-work-email.json`](templates/01-ats-hiring-signal-to-verified-work-email.json) | Actor #2 (`career-site-ats-jobs-api`) + Actor #1 (`email-verifier-work-finder-api`) | Outbound B2B SDR/RevOps: detect live hiring spikes across Greenhouse/Lever/Ashby/SmartRecruiters/Workday and discover strictly verified decision-maker work emails |
| **2. 5-Engine Buyer Questions → AI SEO Brief** | [`templates/02-multi-engine-buyer-questions-to-ai-seo-brief.json`](templates/02-multi-engine-buyer-questions-to-ai-seo-brief.json) | Actor #3 (`keyword-autocomplete-intent-api`) + n8n AI Agent | SEO/GEO & Content Teams: mine BOFU/MOFU/FAQ keywords across Google, YouTube, Google Shopping, Amazon & DuckDuckGo and auto-generate structured content briefs |
| **3. All-in-One B2B Growth & SEO MCP AI Agent** | [`templates/03-b2b-growth-research-ai-agent-mcp-suite.json`](templates/03-b2b-growth-research-ai-agent-mcp-suite.json) | All 3 MCP Servers (`email-verifier`, `ats-jobs`, `keyword-autocomplete`) | Interactive n8n Chat AI Agent with native Streamable HTTP MCP tools for live company hiring, verified email lookup, and 5-engine keyword research |

## Quick Import (n8n Cloud or Self-Hosted)

1. Open your n8n workspace → **Workflows** → **Import from File** (or copy-paste the JSON).
2. Create one reusable **Header Auth** credential:
   - **Name:** `Authorization`
   - **Value:** `Bearer <YOUR_APIFY_TOKEN>` (free `$5/mo` trial credits at https://console.apify.com)
3. Attach that credential to the `HTTP Request` or `MCP Client Tool` nodes, add your OpenAI/Anthropic credential where applicable, and click **Test Workflow**.

## Structural Validation

```bash
python scripts/validate_templates.py
```

See [`CREATORS_N8N_SUBMISSION_GUIDE.md`](CREATORS_N8N_SUBMISSION_GUIDE.md) for copy-paste metadata to publish all 3 workflows to the official `n8n.io/workflows` Templates gallery via `creators.n8n.io`.
