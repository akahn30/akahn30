<div align="center">
  <img src="assets/identity/hero-dark.svg#gh-dark-mode-only" width="100%" alt="Aidan, independent developer building research, writing, and AI software"><img src="assets/identity/hero-light.svg#gh-light-mode-only" width="100%" alt="Aidan, independent developer building research, writing, and AI software">
  <p><strong>Independent developer · AI tooling · Research workflows · Developer tools</strong></p>
  <p>Building practical software with clear behavior, useful details, and fewer black boxes.</p>
  <p><a href="https://github.com/prismai-labs">PRISM AI LABS</a> · <a href="#featured-work">Featured work</a> · <a href="#toolbox">Toolbox</a> · <a href="#activity">Activity</a> · <a href="#connect">Connect</a></p>
</div>

---

## Hello, I'm Aidan.

I build software around research, writing, local AI, and developer workflows. I care about tools that are understandable as well as useful: clear interfaces, honest limitations, and important actions that people can inspect before they happen.

**My recurring question:** can you see how the software got there?

For research, that means tracing a claim to its source. For AI, it means checking the output instead of trusting a confident answer. For Git, it means inspecting a recovery target before changing anything.

## Featured work

<a href="https://github.com/prismai-labs/Prism-Ai"><img src="assets/identity/prism-card-dark.svg#gh-dark-mode-only" width="100%" alt="Prism AI for Windows: Prism Chat for research and Prism Studio for LaTeX writing"><img src="assets/identity/prism-card-light.svg#gh-light-mode-only" width="100%" alt="Prism AI for Windows: Prism Chat for research and Prism Studio for LaTeX writing"></a>

**[Prism AI for Windows](https://github.com/prismai-labs/Prism-Ai)**

A research-to-writing workspace with two companion apps. Prism Chat organizes projects, source material, conversations, and Markdown notes. Prism Studio supports LaTeX papers and presentations, BibTeX references, reviewable AI-proposed edits, and PDF compilation. Choose local Ollama inference or configure a supported cloud provider with your own key.

[Get the Windows release](https://github.com/prismai-labs/Prism-Ai/releases/latest) · [Try the browser demo](https://prismai-labs.github.io/Prism-Ai/browser-demo.html) · [Read the handbook](https://github.com/prismai-labs/Prism-Ai/tree/Main/docs)

[Repository](https://github.com/prismai-labs/Prism-Ai) · [All releases](https://github.com/prismai-labs/Prism-Ai/releases) · [Issues](https://github.com/prismai-labs/Prism-Ai/issues)

<table>
  <tr>
    <td width="50%" valign="top">
      <a href="https://github.com/prismai-labs/prism-zero"><img src="assets/identity/zero-card-dark.svg#gh-dark-mode-only" width="100%" alt="Prism Zero, a Python toolkit for generating and checking candidate outputs"><img src="assets/identity/zero-card-light.svg#gh-light-mode-only" width="100%" alt="Prism Zero, a Python toolkit for generating and checking candidate outputs"></a>
      <strong><a href="https://github.com/prismai-labs/prism-zero">Prism Zero</a></strong><br>
      An experimental, offline-first Python toolkit for generating candidate outputs, checking explicit rules, and curating accepted examples. A passing check only proves the rules that were actually run.
      <br><a href="https://github.com/prismai-labs/prism-zero#quick-start">Run the quickstart</a> · <a href="https://github.com/prismai-labs/prism-zero/blob/main/VALIDATION.md">Validation notes</a>
    </td>
    <td width="50%" valign="top">
      <a href="https://github.com/prismai-labs/prism-git-panic"><img src="assets/identity/git-panic-card-dark.svg#gh-dark-mode-only" width="100%" alt="Prism Git Panic, a Rust command line tool for inspecting and preserving available Git commits"><img src="assets/identity/git-panic-card-light.svg#gh-light-mode-only" width="100%" alt="Prism Git Panic, a Rust command line tool for inspecting and preserving available Git commits"></a>
      <strong><a href="https://github.com/prismai-labs/prism-git-panic">Prism Git Panic</a></strong><br>
      A read-only-first Rust CLI for searching the local reflog and previewing a recovery branch. It creates a branch only when you explicitly use <code>--create</code>. It does not switch branches or alter working files.
      <br><a href="https://github.com/prismai-labs/prism-git-panic#quick-start">Quick start</a> · <a href="https://github.com/prismai-labs/prism-git-panic#safety-contract">Safety contract</a>
    </td>
  </tr>
</table>

### More work

- **[FolderPilot](https://github.com/akahn30/FolderPilot)** - a local-first desktop file organizer built around previewing and approving moves before they happen.
- **[STRESSMARK](https://github.com/akahn30/thinking-hard-evaluation-lab)** - an evidence-first AI evaluation harness. Its documentation separates genuine model evidence from synthetic software tests.
- **[Prism AI Labs documentation](https://github.com/prismai-labs/prism-docs)** - a navigation index for the public Prism projects.

## Take a closer look

<details>
  <summary><strong>Follow one source through Prism Chat and Prism Studio</strong></summary>

  1. Save a passage, its source, and a note in a Prism Chat project.
  2. Organize the research into a Markdown outline.
  3. Send the draft to Prism Studio and review the proposed LaTeX and BibTeX handoff.
  4. Check the original material before relying on the resulting citation.

  A valid citation key does not prove that a claim is true. The source still needs to be checked.

  [Read how the handoff works](https://github.com/prismai-labs/Prism-Ai/blob/Main/docs/releases/v3.2.0.md)
</details>

<details>
  <summary><strong>Try a small developer-tool workflow</strong></summary>

  **Check an output with Prism Zero**

  Run the scripted example from the Prism Zero repository. It demonstrates rule-based validation without downloading model weights.

  **Inspect a Git recovery target**

  Search the reflog in a local Git repository, inspect the candidate commit, and preview the proposed branch name. The search and preview are read-only.

  [Prism Zero quick start](https://github.com/prismai-labs/prism-zero#quick-start) · [Git Panic guide](https://github.com/prismai-labs/prism-git-panic/blob/main/docs/guide.md)
</details>

## Toolbox

| Area | Tools and technologies |
| :--- | :--- |
| Languages | Python, Rust, TypeScript, JavaScript, HTML, CSS |
| Local AI and evaluation | Ollama, PyTorch, Hugging Face, PEFT, LoRA |
| Data and validation | SQLite, JSONL, JSON Schema, Pydantic |
| Research and writing | Markdown, LaTeX, BibTeX, Tectonic |
| Developer workflow | Git, command-line tools, GitHub Actions |

## How I like to build

- **Useful over flashy.** A polished interface should make the work clearer, not hide how it works.
- **Control by default.** Make local processing, external services, and data-sharing boundaries obvious.
- **Preview important actions.** Show the proposed change before moving files or preserving a commit.
- **Be specific about evidence.** A passing test should say exactly what it checked.
- **Keep the documentation honest.** Label previews, experiments, and production features accurately.

## Activity

<a href="https://github.com/akahn30?tab=overview#js-contribution-activity-description"><img src="assets/activity.svg" width="100%" alt="GitHub calendar snapshot, 20 September to 19 December 2026: 1,187 contributions across 49 active days in 13 weeks"></a>

<sub>13 complete weeks from my GitHub calendar, 20 Sep to 19 Dec 2026. Contributions include more than commits. [Current calendar](https://github.com/akahn30?tab=overview#js-contribution-activity-description) · [Prism AI activity](https://github.com/prismai-labs/Prism-Ai/pulse)</sub>

## Connect

- [Prism AI Labs on GitHub](https://github.com/prismai-labs)
- [Prism AI community on Reddit](https://www.reddit.com/r/PrismAIApp/)
- [Instagram: @prismhq.ai](https://www.instagram.com/prismhq.ai/)
- [DEV Community](https://dev.to/prismaidev)

Have a workflow that is harder than it should be? Open a [Prism AI discussion](https://github.com/prismai-labs/Prism-Ai/discussions) or report a reproducible issue in the relevant repository.

<p align="center">
  <strong>Keep the source. Check the claim. Save the commit.</strong><br>
  <a href="#top">Back to top</a>
</p>