# Design notes

Status: not implemented, not tested. This file describes the intended behavior of the two tools so that the command-line contract can be reviewed before any code is written. Nothing here has been run against the xAI API.

## Shared facts from the xAI documentation (read 2026-12-05)

- The text-generation endpoint is `POST https://api.x.ai/v1/responses` (the Responses API). Source: https://docs.x.ai/docs/guides/chat and https://docs.x.ai/docs/api-reference
- Authentication is an `Authorization: Bearer <key>` header, with the key created in the xAI console. The docs examples read it from an environment variable named `XAI_API_KEY`. Source: https://docs.x.ai/docs/guides/chat
- The docs list a Web Search tool and an X Search tool under Tools. Source: https://docs.x.ai/docs/guides/tools/search-tools (this page is titled "Web search"; the exact request format for each search tool must be read from the docs again before implementing).
- The docs examples on the date above use the model name `grok-4.7`. Model names change; read the current models page before use.

## xpost2zh

Input: a single X post URL or a pasted text.
Output: a Traditional Chinese summary that names the original author and keeps the source link.
Planned flow: call the Responses API once, optionally with the X Search tool when only a URL is given, then print the summary to standard output.
Planned flags: `--model`, `--max-chars`, `--json`.
Cost: every run is a billed API call. The tool must print nothing that contains the API key.

## skill-lint

Input: one or more folders that contain `SKILL.md` files.
Checks: front matter present, `name` equals the folder name, `description` present. A format-only version needs no API call, and the repository `grok-agent-skills` already ships such a checker in `scripts/check_skills.py`.
Optional: `--suggest` asks the API for a better description for skills whose description is empty or very short.
Exit code: 0 when all skills pass, 1 otherwise.
