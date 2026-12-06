<p align="center">
  <img src="./assets/hero.svg" alt="Berkay Hasret — AI Systems, LLM Post-Training, Security Engineering" width="100%" />
</p>

<p align="center">
  <a href="https://berkay123001.github.io/"><strong>Portfolio</strong></a>
  &nbsp;&middot;&nbsp;
  <a href="https://berkay123001.github.io/turnike/"><strong>Turnike Live Console</strong></a>
  &nbsp;&middot;&nbsp;
  <a href="https://huggingface.co/berkay123001"><strong>Hugging Face</strong></a>
  &nbsp;&middot;&nbsp;
  <a href="https://doi.org/10.1109/ISADES69945.2026.11608218"><strong>IEEE ISADES 2026</strong></a>
  &nbsp;&middot;&nbsp;
  <a href="https://github.com/berkay123001"><strong>GitHub</strong></a>
  &nbsp;&middot;&nbsp;
  <a href="mailto:berkayyihasret@gmail.com"><strong>berkayyihasret@gmail.com</strong></a>
</p>

---

Software Engineering undergraduate (3rd year, expected 2028) and Undergraduate Researcher at **Fırat University** (Elazığ, Türkiye). I work on **LLM post-training and quantization**, **calibrated fail-closed runtime gates for autonomous agents**, **graph-backed verification**, and **software and container security analysis**. First author at **IEEE ISADES 2026** and maintainer of the open-weight **Turnike** model family.

## Featured Work

### [Turnike](https://github.com/berkay123001/turnike) — Calibrated Fail-Closed Gate for Autonomous Coding Agents
`Python` · `PyTorch` · `FP8 (torchao)` · `MIT` · [Live Console](https://berkay123001.github.io/turnike/) · [Demo](https://youtu.be/FOIdpM5cm1o) · [Gate-9B FP8 Weights](https://huggingface.co/berkay123001/turnike-gate-9b-fp8)

Fail-closed decision and security gate for GitLab Duo and autonomous coding agents combining **Turnike-Gate-9B FP8** with deterministic AST YAML policy enforcement.
- **Measured security & runtime telemetry:** **37/37** withheld attacks stopped, **2.84 J** median NVML energy per decision, and **1,895** passing tests.
- **Turnike-JEV open-weight evaluators (Apache-2.0, Qwen3.5-based, bilingual TR/EN):** **0.783** (9B) / **0.774** (4B) macro accuracy on JevBench (22,773 rows; ECE 0.076 / 0.084), **0.763** / **0.748** on human-labeled Turkish `tr_insan` (1,379 items), **-0.014** prompt-injection hijack rate, and single-pass readout up to 16 questions per forward pass.

### Selected Public Repositories

| Repository | Stack | Scope & Verified Evidence |
| :--- | :--- | :--- |
| **[Reflex](https://github.com/berkay123001/Reflex)** | `Python 3.12+` · `Chromium CDP` · `MIT` | Autonomous browser agent built for the Meta Global AI Developer Hackathon 2026 (Muse Spark 1.3 supervisor + Muse Spark Open answer verification + code-enforced guards). Achieved **70% on reachable Online-Mind2Web tasks** (162/233 reachable; 162/300 = 54% overall), **0/67 fabricated results** on blocked sites, and **<$0.01/task** ([demo](https://youtu.be/lV04TGYplD0)). |
| **[osint-agent](https://github.com/berkay123001/osint-agent)** | `TypeScript` · `Neo4j` · `MIT` | Hierarchical multi-agent OSINT and graph-backed verification system with 48 tools, Neo4j knowledge graph, and REST/SSE interface. Reference implementation behind the published **IEEE ISADES 2026** paper. |
| **[z0d1ak-ctf-2026-writeups](https://github.com/berkay123001/z0d1ak-ctf-2026-writeups)** | `Markdown` · `Security` | 17 curated, evidence-backed English writeups across Crypto, Pwn, Web, Rev, Forensics, OSINT, and Misc from z0d1ak CTF Qualifiers 2026 (**#10 / 1,253**, team BYPass). |
| **[asis-ctf-writeups](https://github.com/berkay123001/asis-ctf-writeups)** | `Python` · `Markdown` | 10 verified Turkish writeups with reproducible artifacts across Web, Pwn, Crypto, Rev, and Misc from ASIS CTF Quals 2026 (**#63 / 1,643**, team BYPass). |

<p align="center">
  <img src="./assets/focus.svg" alt="Engineering Focus and Verified Evidence" width="100%" />
</p>

## Open-Weight Models (Hugging Face)

Published 8 Apache-2.0 checkpoints under [huggingface.co/berkay123001](https://huggingface.co/berkay123001) (Qwen3.5-based, bilingual TR/EN):

| Model | Role / Precision | Variants |
| :--- | :--- | :--- |
| **[turnike-gate-9b-fp8](https://huggingface.co/berkay123001/turnike-gate-9b-fp8)** | 9B FP8 runtime security & decision gate | FP8 |
| **[turnike-jev-9b-fp8](https://huggingface.co/berkay123001/turnike-jev-9b-fp8)** | 9B calibrated multi-question evaluator | [FP8](https://huggingface.co/berkay123001/turnike-jev-9b-fp8) · [Merged](https://huggingface.co/berkay123001/turnike-jev-9b-merged) · [LoRA Adapter](https://huggingface.co/berkay123001/turnike-jev-9b) |
| **[turnike-jev-4b-fp8](https://huggingface.co/berkay123001/turnike-jev-4b-fp8)** | 4B calibrated multi-question evaluator | [FP8](https://huggingface.co/berkay123001/turnike-jev-4b-fp8) · [Merged](https://huggingface.co/berkay123001/turnike-jev-4b-merged) · [LoRA Adapter](https://huggingface.co/berkay123001/turnike-jev-4b) |
| **[turnike-jev-0.8b](https://huggingface.co/berkay123001/turnike-jev-0.8b)** | 0.8B lightweight evaluator | LoRA Adapter |

## Security Research (Responsible Disclosure)

Active early-stage bug bounty researcher on **YesWeHack** (joined 2026, Türkiye; DOJO Level 1; 9 submitted reports; 122 pts; Rank #3899). Verified accepted/resolved vulnerability classes:
- **OS Command Injection (CWE-78)** — CVSS **9.8 Critical** *(Accepted)*
- **Business Logic Errors (CWE-840)** — CVSS **5.3 Medium** *(Accepted & Resolved)*

Target/program names and unvalidated submissions are withheld in accordance with responsible disclosure rules.

## Research, Experience & Competitions

- **Peer-Reviewed Publication (IEEE ISADES 2026 — First Author):** *"Multi-Agent OSINT System: Strategic Planning and Graph-Based Verification"*, 2nd International Symposium on AI-Driven Engineering Systems ([DOI: 10.1109/ISADES69945.2026.11608218](https://doi.org/10.1109/ISADES69945.2026.11608218)).
- **Undergraduate Researcher — Fırat University (Jun 2026–Present; Advisor: Assoc. Prof. Muhammed Baykara):** Controlled LLM evaluation pipelines (frozen prompts, schemas, rubrics, provenance tracking, blind scoring); primary researcher (50% contribution) on a 6-month FÜBAP-funded web quality and KVKK risk-assessment project (Puppeteer, Lighthouse, axe-core, deterministic validation); ongoing evidence-driven Kubernetes/container security analysis and CBSAR benchmark evaluation.
- **Competitions & Applied Systems:**
  - **IEEE Global Student Challenge 2026:** **#5** (100.000 score) on Challenge 2 final private leaderboard; **Top 10** on Challenge 1 (Attack & Defense).
  - **CTFs (team BYPass):** z0d1ak CTF Qualifiers 2026 (**#10 / 1,253**); ASIS CTF Quals 2026 (**#63 / 1,643**).
  - **Aerial Target Detection & Tracking (TEKNOFEST):** Preliminary Design Qualified (**94.33 / 100**); migrated aerial target detection inference from Python/PyTorch (67–74 ms, 13–16 FPS) to native C++/OpenVINO (12 ms, ~83 FPS, 86% mAP).

## Core Stack

| Domain | Technologies |
| :--- | :--- |
| **Languages** | Python, TypeScript, C++ *(C#, SQL in earlier projects)* |
| **AI / ML & Post-Training** | PyTorch, Hugging Face Transformers, PEFT / LoRA, FP8 Quantization (`torchao`), Multi-Agent Systems, OpenVINO, YOLO |
| **Security** | Prompt-Injection Defense, Kubernetes & Container Security, Static Analysis, Responsible Disclosure, CTF (Web / Pwn / Crypto / Rev / Forensics) |
| **Infrastructure & Data** | Linux, Docker, Git, GitHub Actions, GitLab CI, FastAPI, Neo4j, Chromium CDP |
