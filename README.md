<div align="center">
  <img src="assets/profile-header.svg" alt="Aidan — building practical software for research, writing, and AI" width="100%">

  <p><strong>AI tooling · Local-first software · Research & writing workflows</strong></p>
  <p>Building useful tools that make complex work clearer, more controlled, and easier to inspect.</p>

  <p>
    <a href="https://prismai-labs.github.io/Prism-Ai/">Prism AI</a> ·
    <a href="#projects">Projects</a> ·
    <a href="https://dev.to/prismaidev">Dev.to</a> ·
    <a href="https://www.reddit.com/r/PrismAIApp/">Reddit</a> ·
    <a href="https://www.instagram.com/prismhq.ai/">Instagram</a>
  </p>
</div>

---

## About

I'm Aidan, an independent developer building software around AI, research, writing, and developer workflows.

I care about making tools that are practical rather than flashy: clear interfaces, understandable behavior, useful documentation, and honest limitations. A recurring theme across my work is keeping people in control of their data and making important actions easy to inspect before they happen.

**Current areas of focus**
- Local-first AI applications and model integrations
- Research organization, technical writing, and document workflows
- Validation and evaluation tooling
- Small developer tools that solve specific problems well

## Projects

### [Prism AI](https://github.com/prismai-labs/Prism-Ai)
<a href="https://github.com/prismai-labs/Prism-Ai">
  <img src="assets/prism-card.svg" alt="Prism AI — research and writing workspace" width="100%">
</a>

A modular research and writing workspace that brings project notes, source material, AI conversations, and LaTeX authoring together.

- **Prism Chat:** Organize project conversations, references, and Markdown notes.
- **Prism Studio:** Create papers and presentations with LaTeX and BibTeX.
- **Model options:** Connect local Ollama models, with optional cloud providers configured separately.

[Repository](https://github.com/prismai-labs/Prism-Ai) · [Live workspace](https://prismai-labs.github.io/Prism-Ai/) · [Windows releases](https://github.com/prismai-labs/Prism-Ai/releases)

### [Prism Zero](https://github.com/prismai-labs/prism-zero)
<a href="https://github.com/prismai-labs/prism-zero">
  <img src="assets/prism-zero-card.svg" alt="Prism Zero — local generation and output verification" width="100%">
</a>

A Python toolkit for local AI workflows that separates generating candidate outputs from checking whether they meet explicit requirements.

- Generate candidates from local models or scripted baselines.
- Validate supported constraints, including schemas and symbolic rules.
- Curate accepted examples for optional local fine-tuning.

[Repository](https://github.com/prismai-labs/prism-zero) · [Quickstart](https://github.com/prismai-labs/prism-zero#quick-start) · [Validation notes](https://github.com/prismai-labs/prism-zero/blob/main/VALIDATION.md)

### [Prism Git Panic](https://github.com/prismai-labs/prism-git-panic)
<a href="https://github.com/prismai-labs/prism-git-panic">
  <img src="assets/git-panic-card.svg" alt="Prism Git Panic — inspect and recover earlier Git commits" width="100%">
</a>

A focused Rust CLI for finding earlier commits in the local Git reflog and preserving them on a recovery branch.

- Search reflog entries and inspect commit details.
- Preview the recovery target before making changes.
- Create a branch without switching branches or modifying working files.

[Repository](https://github.com/prismai-labs/prism-git-panic) · [Installation](https://github.com/prismai-labs/prism-git-panic#installation) · [Usage guide](https://github.com/prismai-labs/prism-git-panic/blob/main/docs/guide.md)

---

## Tools & Technologies

| Area | Tools |
| :--- | :--- |
| Languages | Python · Rust · JavaScript · HTML/CSS |
| AI & ML | Ollama · PyTorch · Hugging Face · PEFT / LoRA |
| APIs & validation | FastAPI · Pydantic · JSON Schema |
| Research & writing | Markdown · LaTeX · BibTeX · Tectonic |
| Data & tooling | SQLite · JSONL · Git · CLI development |

## Principles

- **Useful over flashy:** Solve a real problem and keep the workflow understandable.
- **Control by default:** Make local and external services clearly distinguishable.
- **Inspectable actions:** Show what a tool will do before important changes.
- **Honest verification:** Explain exactly what a test or validator proves, and what it doesn't.
- **Good documentation:** Make setup, limitations, and contribution paths easy to find.

## Connect

- [Dev.to](https://dev.to/prismaidev)
- [Prism AI community on Reddit](https://www.reddit.com/r/PrismAIApp/)
- [Instagram](https://www.instagram.com/prismhq.ai/)

Feedback, bug reports, and focused contributions are welcome in the [Prism AI issue tracker](https://github.com/prismai-labs/Prism-Ai/issues).
