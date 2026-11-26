# Sanjeevi Marisamy
**AI/GenAI Data Engineer**
[Phone — add] | [Personal email — add] | [LinkedIn — add] | [Location — add]

---

## Summary

Data engineer specializing in cloud data platform automation (Snowflake, Databricks) and applied GenAI/agentic tooling. Designed and built a metadata-driven, role-aware data masking framework that replaced manual view maintenance across 100+ Snowflake views, and an AI-powered multi-agent assistant (Claude/Anthropic tool-use) that automates operations across five internal engineering systems (Azure DevOps, Databricks, Snowflake, GitHub, SharePoint). Comfortable owning a problem from analysis through POC, production rollout, and business demo.

---

## Skills

- **AI / GenAI / Agentic Engineering:** Anthropic Claude API (tool-use / function calling), multi-agent orchestration, agent memory & session state, prompt-driven tool routing, LLM-based automation of engineering workflows
- **Data Platforms:** Snowflake (stored procedures, dynamic SQL, masking policies, secure views, roles/entitlements), Databricks (jobs, clusters, Delta tables, notebooks), Azure Data Lake Storage (ADLS)
- **Languages:** Python, SQL
- **Integration:** REST APIs (Azure DevOps, SharePoint/Microsoft Graph, GitHub), Power Automate, HashiCorp Vault
- **Practices:** Agile/SAFe delivery, cross-functional stakeholder management, POC-to-production ownership, production hardening (retry/backoff, timeouts, circuit breakers), data governance (DGO certification, access/intake requests)

---

## Professional Experience

### Data Engineer — ODMP (Operational Data Management Platform), Humana
*[Confirm official title and start date — earliest documented work begins Oct 2025]* — Present

**Snowflake Provisioning & Field-Masking Automation**
- Designed and built a metadata-driven dynamic masking framework replacing manual, per-column view DDL edits: a Python stored procedure (`SP_GENERATE_MASKED_VIEW`) reads a config table of masking/role/entitlement rules and auto-generates secure, role-aware Snowflake views with column masking and row-level filtering.
- Rolled the framework out from a single-view POC (`SR_SBMT_APPS`) to covering 124 views under the Sales Consumer schema, including complex views with 160+ columns (`MBR_POLICY`, `SR_SBMT_APPS`).
- Built the Account Provisioning and Field Masking data model (`ACCOUNT_PROVISIONING`, `FIELD_MASKING` tables) with a Databricks ingestion path from a business-maintained SharePoint Excel source (via SharePoint REST API/Microsoft Graph) into Snowflake staging and target tables, plus automated IT email alerting on load completion.
- Diagnosed and resolved production data-quality issues in the masking framework, including DDL and column mismatches between non-prod and prod, and role-based masking validation defects.
- Presented framework design and live demos to business stakeholders (product owners, analytics leads) at multiple project milestones.

**Data Acquisition & Cross-Platform Integration**
- Delivered an end-to-end pipeline to acquire Call Simulator training data via API into Snowflake (staging → target, compliance schema, 10-year history, incremental load, DGO-certified source), including authoring the Interface Control Document (ICD).
- Hydrated priority fact tables (e.g., SOA, SEMINARS_FACT, EVENT_FACT, MMV_FACT, MBR_POLICY_TENURES, CALL_JOURNEY_OVERVIEW, HPMS_CTM) from Snowflake into Databricks Delta tables using an existing hydration framework, including a dedicated round supporting a Microsoft Fabric AI Analytics POC.
- Led multi-round analysis and access provisioning for Member Admin Data Lake (MADL) policy data, coordinating intake requests, cross-team access approvals, and Databricks table availability for downstream reporting consumers.
- Performed POC-level analysis on Apache Iceberg integration for the Snowflake ODMP data domain and on sourcing Milestone Tracker data via Databricks from an external system (DEP).
- Supported UAT defect triage (e.g., Genesys-to-voice-call-enriched source/target mismatches) for downstream reporting pipelines.

---

## AI / Agentic Engineering Project

### ODMP Multi-Agent Framework — Personal/Team Initiative
*Built to reduce cross-system engineering overhead on the ODMP platform*

- Built an AI-powered engineering assistant using the **Anthropic Claude API (tool-use / function calling)**, letting engineers operate the ODMP platform in plain English instead of manually running SQL, Databricks notebooks, or navigating five separate tools.
- Designed a **Supervisor Agent architecture**: a central Claude-driven orchestrator maintains multi-turn conversation memory and routes requests to specialist agents — Azure DevOps, Git/Databricks Repos, Databricks Job, ADLS, and SharePoint — each wrapping real operations (e.g., `dbx_snowflake_compare_views`, `ado_update_story`, `git_sync_repo`) as callable tools.
- Implemented the Databricks Job Agent as the system's compute bridge, submitting notebook jobs to a Vault/Snowflake-connected cluster so a local development environment can safely reach production data systems.
- Added 7 production-hardening features: exponential-backoff API retry, context-window/history trimming, per-operation timeouts, safe parallel tool execution, session/schema validation, a masking circuit breaker (blocks unscoped `UPDATE`s to the masking config table and auto-rolls back unexpected row counts), and automatic fallback to personal compute.
- Wrote an automated test suite (pytest) covering direct tool calls and full multi-turn Claude tool-use scenarios (parallel calls, sequential drill-downs, create→update lifecycles).

---

## Education
*[Add]*

## Certifications
*[Add]*

---
*Draft generated from Azure DevOps work item history (`ado_stories_smarisamy1_2025_2026.md`, 25 stories, 2025-01-01 to 2026-09-19) and the `odmp-multi-agent` codebase. Review needed: official job title, employment dates, education, certifications, and contact details before use.*
