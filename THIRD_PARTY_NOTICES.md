# Third-party notices

This repository is MIT-licensed ([`LICENSE`](LICENSE)) for everything the benchmark wrote: the harness, briefs, rubrics, prompts, answers and results.

The run traces under `runs/` also hold, verbatim, files from the 10 repos tested in edition 2026-12: the skill files Claude Code loaded during each run (`SKILL.md` and the files they point to), as recorded in its stream output. Those excerpts are **not** covered by this repository's MIT licence. Each stays under its own repo's licence and copyright, listed below. They are reproduced only to make the grading auditable, unchanged and with attribution.

The CC BY-NC-SA 4.0 repos allow non-commercial sharing with attribution under the same licence; this benchmark is non-commercial, and their excerpts in `runs/` are shared under that licence ([text](https://creativecommons.org/licenses/by-nc-sa/4.0/)). Apache-2.0 excerpts keep their licence; none of the three Apache-2.0 repos has a NOTICE file at the tested commit.

| Repo | Commit tested | Licence | Copyright holder |
|---|---|---|---|
| [`anthropics/knowledge-work-plugins`](https://github.com/anthropics/knowledge-work-plugins) | [`5e504ae`](https://github.com/anthropics/knowledge-work-plugins/tree/5e504ae11498f2b8daa30d86b7dab97b2ecd8092) | Apache-2.0 | Anthropic (repo owner; the LICENSE names no holder) |
| [`alirezarezvani/claude-skills`](https://github.com/alirezarezvani/claude-skills) | [`ea7b5ab`](https://github.com/alirezarezvani/claude-skills/tree/ea7b5ab8da93bbba8880152d9ccb8c9979f12252) | MIT | © 2025 Alireza Rezvani |
| [`phuryn/pm-skills`](https://github.com/phuryn/pm-skills) | [`9af7bfd`](https://github.com/phuryn/pm-skills/tree/9af7bfd0bc47fdad43c2eaa7a43cd13918e7aaef) | MIT | © 2026 Pawel Huryn |
| [`deanpeters/Product-Manager-Skills`](https://github.com/deanpeters/Product-Manager-Skills) | [`476ae12`](https://github.com/deanpeters/Product-Manager-Skills/tree/476ae12917b8e77609eb956bcc2203a4e4ec857d) | CC BY-NC-SA 4.0 | Dean Peters (repo owner; the LICENSE names no holder) |
| [`refoundai/lenny-skills`](https://github.com/refoundai/lenny-skills) | [`13598cc`](https://github.com/refoundai/lenny-skills/tree/13598cc54e09399bc1bc1398b0fca284110efb2f) | MIT | © 2025 Refound AI |
| [`mohitagw15856/pm-claude-skills`](https://github.com/mohitagw15856/pm-claude-skills) | [`04a88f1`](https://github.com/mohitagw15856/pm-claude-skills/tree/04a88f1dd531f5afb152eddc67e0370eede6f288) | MIT | © 2026 Mohit Aggarwal |
| [`product-on-purpose/pm-skills`](https://github.com/product-on-purpose/pm-skills) | [`3456e5e`](https://github.com/product-on-purpose/pm-skills/tree/3456e5e309f38ac2a66943f20d4aaf8031268dfb) | Apache-2.0 | © 2026 Jonathan Prisant |
| [`Digidai/product-manager-skills`](https://github.com/Digidai/product-manager-skills) | [`ab7a406`](https://github.com/Digidai/product-manager-skills/tree/ab7a40662c8455ece631834dee9670b3322f465b) | CC BY-NC-SA 4.0 | Digidai (repo owner; the LICENSE names no holder) |
| [`aakashg/pm-claude-skills`](https://github.com/aakashg/pm-claude-skills) | [`64deebf`](https://github.com/aakashg/pm-claude-skills/tree/64deebf681e1438c489609f1fa7000dfb331eabe) | MIT | © 2026 Aakash Gupta |
| [`Productfculty-aipm/PM-Copilot-by-Product-Faculty`](https://github.com/Productfculty-aipm/PM-Copilot-by-Product-Faculty) | [`8a4cb73`](https://github.com/Productfculty-aipm/PM-Copilot-by-Product-Faculty/tree/8a4cb73aa6ceab1128c59b6267e68bb7104c4426) | Apache-2.0 | © 2026 Product Faculty |

Repo names and trademarks belong to their owners; their use here only identifies what was tested and implies no endorsement.

**Removal on request.** A maintainer who wants their files removed from `runs/` can open an issue; they will be removed from the next commit (the scores stay, as they rest on the answers, not on the skill files).
