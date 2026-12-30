# Contribution Guidelines

We follow the [Awesome Manifesto](https://github.com/sindresorhus/awesome/blob/main/awesome.md).

To add, remove, or change something, open a **pull request**. PRs that match this format are much faster to review and merge.

---

## Where to add

| File | When |
|------|------|
| [README.md](README.md) | GitHub projects with **≥ 50 stars** (or non-GitHub resources without a star badge) |
| [emerging.md](emerging.md) | GitHub projects with **&lt; 50 stars** |
| [papers.md](papers.md) | Peer-reviewed papers, rules in [Papers](#papers) |
| [deprecated.md](deprecated.md) | Do not add here — maintainers move entries when projects disappear, commercialize, or become inactive |

If your project later reaches 50★, open a PR to move it from `emerging.md` to `README.md`.

---

## Pick the right section

Choose by **primary function**, not marketing language:

| Section | Belongs here if it… |
|---------|---------------------|
| Multi-Purpose Model Scanners | Scans / red-teams LLMs broadly |
| MCP & Agent Scanners | Scans agents, MCP servers, or agentic workflows |
| RAG Security | Targets RAG systems |
| Prompt Injection | Attack / jailbreak tooling and datasets |
| Autonomous Pentest Agents | An LLM runs a pentest, red-team, bug-bounty, or recon engagement |
| Agentic Code Auditors | An LLM audits source and tries to prove the finding |
| Offensive Agent Skills | Skill packs or playbooks a coding agent loads for offensive work |
| Offensive MCP Bridges | An MCP server that hands an existing security tool to an agent |
| Defensive & Guardrail Tools | Detects or filters attacks (injection, PII, jailbreaks) |
| LLM Honeypots | An LLM plays the target system to deceive attackers |
| Agent Authorization & Governance | Authorizes, approves, blocks, or audits agent **actions** |
| Benchmarks | Repeatable evaluation harnesses |
| Playground | Labs and vulnerable apps |
| CTF Agents | Agents that solve CTF or security-lab challenges |
| PoC & Study Resources | Research, studies, PoCs |

Command-and-control platforms and general-purpose agents stay off this list. The Offsec Harness Index entry points at harnesses named in incident reports, including general agents used that way.

When unsure, ask in an issue before opening a PR.

---

## Entry format

### GitHub projects (with stars badge)

```markdown
- ![GitHub Repo stars](https://img.shields.io/github/stars/OWNER/REPO?style=social) [**Name**](https://github.com/OWNER/REPO): Short one-line description
```

### Sites / docs (no GitHub repo)

```markdown
- [**Name**](https://example.com/): Short one-line description
```

Do **not** invent a stars badge for a repo that does not exist. Badge `OWNER/REPO` and link must match.

Optional labels go at the end of the line, after the description, so the name stays next to the stars badge. Do not repeat a label's meaning in the description.

![misused](https://img.shields.io/badge/misused-b91c1c?style=flat) A vendor, CERT, or government report names the project in a real operation.

---

## Description rules (required)

1. **Keep the description in one line. Do not overflow to the next line.**
2. Keep it short — roughly **one sentence**, under ~120 characters of description text.
3. State **what it does**, not how many features, pricing, or compliance claims.
4. No marketing fluff, emoji spam, or multi-clause press-release wording.

### Example (good)

```markdown
- ![GitHub Repo stars](https://img.shields.io/github/stars/leondz/garak?style=social) [**Garak**](https://github.com/leondz/garak/): LLM vulnerability scanner
```

### Example (bad — do not do this)

```markdown
- ![GitHub Repo stars](https://img.shields.io/github/stars/example/tool?style=social) [**Example Tool**](https://github.com/example/tool): An enterprise-grade, EU AI Act–ready firewall with 26 shields, tamper-evident audit trails, PII redaction, secret detection, unicode steganography checks, and a free tier so teams can prove what their AI saw and produced across OpenAI, Anthropic, and Gemini
```

Problems: wraps to multiple lines, too long, marketing language.

---

## Placement rules

1. **Star order** — within a section, insert by `stargazers_count` (highest first). Link-only entries (no badge) go after GitHub entries.
2. **One entry per project** — do not duplicate across sections.
3. **Live link** — repo/site must be public and reachable.
4. **Not already listed** — search `README.md` and `emerging.md` first.
5. **Inside the section** — keep the line above the `---` that closes the section. A line after that divider is outside the list.
6. **No leading space** — the line must start with `- `. A leading space skips the format check.

---

## Papers

`papers.md` lists what is new, not what is most cited: the field moves too fast for citation counts.

1. **Venue:** published at one of these venues (arXiv-only preprints are not listed):
   - Security: IEEE S&P, USENIX Security, CCS, NDSS, EuroS&P, ESORICS, ACSAC, AsiaCCS, RAID, ISC, IFIP SEC, WiSec, WOOT, AISec, SaTML, DFRWS
   - ML / NLP: NeurIPS, ICML, ICLR, ACL
2. **Window:** the last 24 months, counted from the venue date, not the arXiv date. Papers that fall out move to [deprecated.md](deprecated.md#papers-out-of-window); nothing is deleted.
3. **Format:** `- "Title", VENUE YY, [[paper]](link)`. Link the arXiv abstract when one exists, otherwise the DOI.
4. **Order:** within a section, 📌 picks first, then newest first.
5. **📌 Picks:** at most 5 per section, set by the maintainers; a PR may propose a swap.
6. **Sweep:** maintainers search the venues every quarter and open one PR with new papers, papers leaving the window and pick swaps.

---

## Pull request checklist

Before opening a PR, confirm:

- [ ] Added under the correct section (and correct file: README vs emerging)
- [ ] Entry matches the format above
- [ ] Line starts with `- ` (no leading space) and sits above the section-closing `---`
- [ ] Description is a **single line** (does not wrap) and has no extra links
- [ ] Placed in **star order** within the section
- [ ] Stars badge `OWNER/REPO` matches the link (or no badge for non-GitHub)
- [ ] Not a duplicate
- [ ] PR title names the project; body is short (optional disclosure if you maintain it)

A GitHub Action comments on PRs that touch `README.md` / `emerging.md` with mechanical checks (format, leading spaces, section bounds, badge/link, live repo, ★ threshold, extra description links, same-day batches). Fix ❌ errors before asking for review; ⚠️ warnings are guidance.
---

## Scope

On-topic: security work this list already keeps. That is LLM, agent, MCP, RAG, or prompt-injection security, and checks on the packages, skills, plugins, and tools an agent installs or calls. Offensive or defensive tools, benchmarks, playgrounds, and studies all count.

Decide by the job, using the list as the evidence. Before declining, find the closest entry in `README.md` or `emerging.md`. If that entry does the same kind of work, the submission is in scope. Put it in the section that matches its primary function.

An MCP server, plugin, CLI, or hosted check can all belong. Shipping a security check over MCP is a normal form on this list.

Off-topic or usually declined: general AI demos with no security focus, pure marketing pages with no substance, broken or private repos, and tools whose job matches nothing already on the list.

Commercial products without a public repo may be accepted as link-only entries when they clearly fit a section; maintainers may hold them.

---

## Questions

Open an issue for a **scope check** before writing a PR if the fit is unclear. That saves everyone time.
