<p align="center">
  <img src="assets/rain-delay.webp" alt="Berkay Hasret. AI security, open-weight models, hacking. Late at night someone writes code at a desk while rain falls over a neon city, all of it drawn in characters." width="100%">
</p>

<p align="center">
  <a href="https://berkay123001.github.io/turnike/">Turnike console</a> &nbsp;·&nbsp;
  <a href="https://huggingface.co/berkay123001">Hugging Face</a> &nbsp;·&nbsp;
  <a href="https://doi.org/10.1109/ISADES69945.2026.11608218">IEEE paper</a> &nbsp;·&nbsp;
  <a href="mailto:berkayyihasret@gmail.com">Email</a>
</p>

I'm a third-year software engineering student at Fırat University. I train small open-weight models that decide whether an AI agent may go ahead, and I attack software and models to see where they give in.

<br>

<img src="assets/head-ai-security.svg" alt="AI security" width="100%">

### [Turnike](https://github.com/berkay123001/turnike)

A gate in front of autonomous coding agents. Fixed rules and a 9B model I fine-tuned check every action and the reason the agent gives for it. If the answer is not clearly safe, a person decides.

It stopped all 37 attacks in a withheld test set, and 1,895 tests pass. [Demo video](https://youtu.be/FOIdpM5cm1o) · [Weights](https://huggingface.co/berkay123001/turnike-gate-9b-fp8)

<details>
<summary>The Turnike models: eight open checkpoints, Turkish and English, Apache-2.0</summary>
<br>

All of them are fine-tuned from Qwen3.5. They answer up to 16 questions in one pass and give a calibrated probability for each option.

| Model | JevBench, 22,773 rows | Turkish decisions labelled by people, 1,379 items | Download |
|:--|:--|:--|:--|
| Turnike-JEV 9B | 0.783 | 0.763 | [FP8](https://huggingface.co/berkay123001/turnike-jev-9b-fp8) · [merged](https://huggingface.co/berkay123001/turnike-jev-9b-merged) · [LoRA](https://huggingface.co/berkay123001/turnike-jev-9b) |
| Turnike-JEV 4B | 0.774 | 0.748 | [FP8](https://huggingface.co/berkay123001/turnike-jev-4b-fp8) · [merged](https://huggingface.co/berkay123001/turnike-jev-4b-merged) · [LoRA](https://huggingface.co/berkay123001/turnike-jev-4b) |
| Turnike-JEV 0.8B | | | [LoRA](https://huggingface.co/berkay123001/turnike-jev-0.8b) |
| Turnike-Gate 9B | | | [FP8](https://huggingface.co/berkay123001/turnike-gate-9b-fp8) |

Scores are macro accuracy. Calibration error (ECE) on JevBench is 0.076 for the 9B and 0.084 for the 4B.

</details>

### Backdoors in federated learning

IEEE Global Student Challenge 2026, Challenge 1: plant a backdoor in a model that many clients train together, then defend against one. Our attack worked on 88% of the triggered images while the model still got 78% of the clean ones right. **Top 10.**

### Script injection in GitHub Actions

IEEE Global Student Challenge 2026, Challenge 2: find the workflows an attacker can inject code into, and patch them. Our tool follows untrusted input through workflows and actions, writes the patch, and rejects any patch that leaves a hole. **5th, with a score of 100.** I did both challenges in a team with [Salih Eren Çavuşoğlu](https://github.com/lsaliherenl).

<br>

<img src="assets/head-research.svg" alt="Research" width="100%">

### Kubernetes and container security

A security engine for Dockerfiles and Kubernetes files. It works out from the files alone what a container can reach: the host, Linux capabilities, access rights. A language model is asked only about what the files leave open.

With it I measure how well models judge security findings: the same model and the same evidence, with and without a written decision rule, on 240 cases labelled by hand. Ongoing.

### Web quality and data protection, a BAP project

KVKK is Turkey's data protection law. Our tool opens a website in a real browser, watches what its cookies do before consent and after a refusal, reads the privacy policy, and gives a score with the evidence behind every finding. The language model may only quote sentences that are really in the policy.

I am the main researcher on this six-month project, funded by the university's research fund (FÜBAP). Advisor: Assoc. Prof. Muhammed Baykara.

### [Multi-Agent OSINT System](https://doi.org/10.1109/ISADES69945.2026.11608218)

*Strategic Planning and Graph-Based Verification.* First author, IEEE ISADES 2026. A team of agents researches open sources with 48 tools and checks what it finds against a graph. [Code](https://github.com/berkay123001/osint-agent)

<br>

<img src="assets/head-hacking.svg" alt="Hacking" width="100%">

- **Bug bounty.** I hunt on YesWeHack and HackerOne, with a report accepted and paid in 2026.
- **CTF.** 10th of 1,253 at z0d1ak 2026 ([17 writeups](https://github.com/berkay123001/z0d1ak-ctf-2026-writeups)) and 63rd of 1,643 at ASIS Quals 2026 ([10 writeups, in Turkish](https://github.com/berkay123001/asis-ctf-writeups)). Web, pwn, crypto, reversing, forensics and OSINT.

<br>

<img src="assets/head-agents.svg" alt="Agents and models" width="100%">

### [Reflex](https://github.com/berkay123001/Reflex)

A browser agent that does real tasks on live websites and does not invent results. It finished 162 of the 300 Online-Mind2Web tasks, which is 70% of the ones whose site could be reached. On the 67 tasks whose site blocked it, it made up nothing. A task costs less than a cent. [Demo video](https://youtu.be/lV04TGYplD0) · [All 300 runs](https://github.com/berkay123001/Reflex/tree/main/reports/online_mind2web_full300)

### [OVA](https://github.com/berkay123001/OVA)

A three-day air pollution forecast for Erzincan that moves dusty outdoor work to the cleanest day. I was captain of team APEX, built and trained the forecasting model and gave the presentation. **3rd place and a 10,000 TL prize** at Hackathon'26 Smart City.

Over 653 days the model had never seen, the next-day error is 8.8 µg/m³; assuming tomorrow will be like today gives 14.2.

<br>

<p align="center">
  <sub>Python · TypeScript · PyTorch · Transformers · LoRA · Neo4j · Docker · Kubernetes · Linux</sub>
</p>
