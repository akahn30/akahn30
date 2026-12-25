<a name="aidan"></a>

<p align="center">
  <img src="assets/identity/hero-dark.svg#gh-dark-mode-only" alt="Aidan — independent developer building research software and developer tools" width="100%">
  <img src="assets/identity/hero-light.svg#gh-light-mode-only" alt="Aidan — independent developer building research software and developer tools" width="100%">
</p>

<p align="center"><a href="#prism-ai">Prism AI</a> · <a href="#developer-tools">Developer tools</a> · <a href="#stack">Stack</a> · <a href="#activity">Activity</a> · <a href="#contact">Contact</a></p>

I’m Aidan. I build research software and developer tools with [Prism AI Labs](https://github.com/prismai-labs). I care about making sources, checks and changes easy to inspect.

## Prism AI

<a href="https://github.com/prismai-labs/Prism-Ai"><img src="assets/identity/prism-card-dark.svg#gh-dark-mode-only" width="100%" alt="Prism AI — research and writing"><img src="assets/identity/prism-card-light.svg#gh-light-mode-only" width="100%" alt="Prism AI — research and writing"></a>

I’m building Prism AI for the awkward stretch between *“I remember reading that”* and *“I can cite it.”*

In **Prism Chat**, keep the quote, your Markdown notes and the question in the same project. In **Prism Studio**, check the reference, review suggested edits and build the paper with LaTeX. Choose a local Ollama model or use your own cloud key in each app.

**[Explore the sample project](https://prismai-labs.github.io/Prism-Ai/docs/#demo)** · [Website](https://prismai-labs.github.io/Prism-Ai/) · [Repository](https://github.com/prismai-labs/Prism-Ai) · [Windows releases](https://github.com/prismai-labs/Prism-Ai/releases)

<details>
<summary><strong>Follow one source through the Windows apps</strong></summary>

1. Save an exact quote and a note about what it supports. Build an outline from your notes, even without AI.
2. Inspect the marker in Chat. In a Studio handoff, a source such as `[S1]` becomes `\cite{prismS1}` with an entry in `refs.bib`.
3. Use `prism-evidence.md` to trace the claim back to the evidence. A citation key can be valid even when the claim is wrong.

[How the handoff works](https://github.com/prismai-labs/Prism-Ai/blob/Main/docs/releases/v3.2.0.md) · [Try the Studio interface](https://prismai-labs.github.io/Prism-Ai/workspace.html?mode=studio) (browser preview, not the desktop compiler)

</details>

## Developer tools

<p align="center">
  <a href="https://github.com/prismai-labs/prism-zero"><img src="assets/identity/zero-card-dark.svg#gh-dark-mode-only" width="48%" alt="Prism Zero — local model workflows"><img src="assets/identity/zero-card-light.svg#gh-light-mode-only" width="48%" alt="Prism Zero — local model workflows"></a>
  <a href="https://github.com/prismai-labs/prism-git-panic"><img src="assets/identity/git-panic-card-dark.svg#gh-dark-mode-only" width="48%" alt="Prism Git Panic — local Git recovery"><img src="assets/identity/git-panic-card-light.svg#gh-light-mode-only" width="48%" alt="Prism Git Panic — local Git recovery"></a>
</p>

**[Prism Zero](https://github.com/prismai-labs/prism-zero)** · What if a model returns plausible JSON with the wrong fields? Check candidates against explicit rules, feed failures back into a bounded retry and save the ones that pass. [Run the scripted example](https://github.com/prismai-labs/prism-zero#quick-start) without downloading model weights.

**[Prism Git Panic](https://github.com/prismai-labs/prism-git-panic)** · Lost sight of a commit after a rebase? Search your local reflog, inspect the target and preview a recovery branch. Only `--create` writes the branch. Your working files stay put. [Read the safety contract](https://github.com/prismai-labs/prism-git-panic#safety-contract).

<details>
<summary>Two small experiments to try locally</summary>

**Check a candidate.** After the [Prism Zero setup](https://github.com/prismai-labs/prism-zero#quick-start), run this from its repository root:

```sh
python examples/quickstart.py
```

Look at what the rule accepts. A passing rule only establishes what it checks. [Validation notes](https://github.com/prismai-labs/prism-zero/blob/main/VALIDATION.md)

**Find an earlier commit.** With [Git Panic installed](https://github.com/prismai-labs/prism-git-panic#installation), search from inside a local Git repository:

```sh
git-panic "rebase"
```

A search is read-only. It cannot recover uncommitted edits or objects Git has already pruned. [Command guide](https://github.com/prismai-labs/prism-git-panic/blob/main/docs/guide.md)

</details>

## Stack

| Where I use it | What I reach for |
| :--- | :--- |
| Local inference and evaluation | Python, Ollama, PyTorch, PEFT / LoRA |
| Interfaces and tools | JavaScript, HTML, CSS, Rust, Git |
| Data and validation | SQLite, JSONL, JSON Schema, Pydantic |
| Writing and typesetting | Markdown, LaTeX, BibTeX, Tectonic |

## Activity

<a href="https://github.com/prismai-labs/Prism-Ai"><img src="https://img.shields.io/github/stars/prismai-labs/Prism-Ai?style=flat-square&amp;label=Prism%20AI%20stars&amp;labelColor=142335&amp;color=55e6c1" alt="Current Prism AI stars on GitHub"></a>

<a href="https://github.com/akahn30?tab=overview#js-contribution-activity-description"><img src="assets/activity.svg" width="100%" alt="GitHub calendar snapshot, 20 September to 19 December 2026: 1,187 contributions across 49 active days in 13 weeks"></a>

<sub>13 complete weeks from my GitHub calendar, 20 Sep to 19 Dec 2026. Contributions include more than commits. [Current calendar](https://github.com/akahn30?tab=overview#js-contribution-activity-description) · [Prism AI activity](https://github.com/prismai-labs/Prism-Ai/pulse)</sub>

## Contact

**Which part of your workflow still needs a workaround?** Tell me what you were trying to do and where you got stuck.

[Start a discussion](https://github.com/prismai-labs/Prism-Ai/discussions) · [Discord](https://discord.com/invite/JhuUjdX73k) · [Writing on DEV](https://dev.to/prismaidev) · [Report a bug](https://github.com/prismai-labs/Prism-Ai/issues)

---

<p align="center"><strong>Keep the source. Check the claim. Save the commit.</strong><br><a href="#aidan">Back to the top</a></p>
