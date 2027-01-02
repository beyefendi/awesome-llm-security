# Emerging Projects

Early-stage LLM security projects with fewer than **50 GitHub stars**.

These stay visible for discovery while they gain traction. On periodic review they may move to the [main list](README.md) (≥50★), to [Unavailable Projects](deprecated.md) if gone, or to Inactive there if archived or abandoned.

---

## 🛠️ Tools

![misused](https://img.shields.io/badge/misused-b91c1c?style=flat) A vendor, CERT, or government report names the project in a real operation.

### 🧰 Multi-Purpose Model Scanners

- ![GitHub Repo stars](https://img.shields.io/github/stars/inkog-io/inkog?style=social) [**Inkog**](https://github.com/inkog-io/inkog) AI agent security scanner (CLI + MCP server) detects prompt injection, SQLi via LLM
- ![GitHub Repo stars](https://img.shields.io/github/stars/Mohamed7415/fpverify?style=social) [**fpverify**](https://github.com/Mohamed7415/fpverify): Detects silent model substitution by API relays via behavioral fingerprints
- ![GitHub Repo stars](https://img.shields.io/github/stars/tugkanboz/llm-security-scanner?style=social) [**LLM Security Scanner**](https://github.com/tugkanboz/llm-security-scanner) Prompt injection with OWASP LLM Top 10 and Turkish payloads

### 🤖 MCP & Agent Scanners

- ![GitHub Repo stars](https://img.shields.io/github/stars/pezhik/skilltotal?style=social) [**SkillTotal**](https://github.com/pezhik/skilltotal): Static scanner for MCP servers, agent skills, and npm/PyPI packages that cites file and line
- ![GitHub Repo stars](https://img.shields.io/github/stars/taoq-ai/ziran?style=social) [**Ziran**](https://github.com/taoq-ai/ziran) Security testing framework for AI agents
- ![GitHub Repo stars](https://img.shields.io/github/stars/sunglasses-dev/sunglasses?style=social) [**Sunglasses**](https://github.com/sunglasses-dev/sunglasses): Runtime trust scanner for AI agents covering prompt injection, tool poisoning, and MCP attacks
- ![GitHub Repo stars](https://img.shields.io/github/stars/Frank-Masciopinto/ironheights?style=social) [**Ironheights**](https://github.com/Frank-Masciopinto/ironheights): Pre-install security scanner for OpenClaw/ClawHub agent skills (prompt injection, credential theft, tampering)
- ![GitHub Repo stars](https://img.shields.io/github/stars/Tbench-AI/redbox?style=social) [**Tbench Redbox**](https://github.com/Tbench-AI/redbox): MCP firewall with tool lockfiles, a stdio proxy, and a coding-agent sandbox benchmark
- ![GitHub Repo stars](https://img.shields.io/github/stars/calbebop/batesian?style=social) [**Batesian**](https://github.com/calbebop/batesian): CLI that probes deployed A2A and MCP servers for authorization, isolation, and protocol misconfigurations
- ![GitHub Repo stars](https://img.shields.io/github/stars/razashariff/mcps-audit?style=social) [**MCPs-audit**](https://github.com/razashariff/mcps-audit) OWASP Security Scanner for MCP Servers
- ![GitHub Repo stars](https://img.shields.io/github/stars/HailBytes/mcp-security-scanner?style=social) [**HailBytes MCP Security Scanner**](https://github.com/HailBytes/mcp-security-scanner): Scans MCP server configs for overprivileged tools, missing auth, prompt injection, and insecure transport
- ![GitHub Repo stars](https://img.shields.io/github/stars/antoninalewicka/agent-rules-guard?style=social) [**agent-rules-guard**](https://github.com/antoninalewicka/agent-rules-guard): Go linter for AGENTS.md, CLAUDE.md and .cursorrules catching hidden Unicode, unsafe shell pipes and secrets
- ![GitHub Repo stars](https://img.shields.io/github/stars/Aveerayy/agent-guard?style=social) [**Agent Guard**](https://github.com/Aveerayy/agent-guard) Runtime governance firewall for AI agents, policy enforcement, MCP tool scanning
- ![GitHub Repo stars](https://img.shields.io/github/stars/DSHCorrectover/correctover-scan?style=social) [**correctover-scan**](https://github.com/DSHCorrectover/correctover-scan): CLI that scans MCP client config files for credential exposure, SSRF, and missing auth
- ![GitHub Repo stars](https://img.shields.io/github/stars/maxugc/crosscheck?style=social) [**crosscheck skillcheck**](https://github.com/maxugc/crosscheck): Scans an agent skill or MCP server for injection, exfiltration, and credential theft before install
- ![GitHub Repo stars](https://img.shields.io/github/stars/ApatheticMioz/clawguard?style=social) [**ClawGuard**](https://github.com/ApatheticMioz/clawguard): Audits agent harness configs, MCP server definitions, and skill files on disk
- ![GitHub Repo stars](https://img.shields.io/github/stars/remmapai/remmap?style=social) [**RemMap**](https://github.com/remmapai/remmap): Offline scanner for agent skills, MCP configs, and agent instruction files
- ![GitHub Repo stars](https://img.shields.io/github/stars/9bzero/is-this-agent-memory-safe?style=social) [**is-this-agent-memory-safe**](https://github.com/9bzero/is-this-agent-memory-safe): Audits agent memory for poisoned instructions, hidden Unicode and Arabic/BiDi deception
- ![GitHub Repo stars](https://img.shields.io/github/stars/MAUROCERON/ai-agent-security-mini-audit?style=social) [**AI Agent Risk Self-Check**](https://github.com/MAUROCERON/ai-agent-security-mini-audit): Browser self-check for AI-agent workflow risks (OWASP/NIST mapping)
- ![GitHub Repo stars](https://img.shields.io/github/stars/strangertest-labs/stranger-test?style=social) [**stranger-test**](https://github.com/strangertest-labs/stranger-test): Two-user test for whether user B can reach user A's data on LangGraph agent servers, MCP gateways, and LLM caches
- ![GitHub Repo stars](https://img.shields.io/github/stars/juw12/goalie?style=social) [**Goalie**](https://github.com/juw12/goalie): Scans agent skills and MCP configs for hidden, disguised and poisoned instructions before they load
- ![GitHub Repo stars](https://img.shields.io/github/stars/kentsmallt/apify-mcp-security-auditor?style=social) [**MCP Security Auditor**](https://github.com/kentsmallt/apify-mcp-security-auditor): Audits MCP configs and repos for tool poisoning, leaked secrets, and unpinned packages
- ![GitHub Repo stars](https://img.shields.io/github/stars/formtracklabs/verifeed-apify-integrations?style=social) [**Verifeed SkillGuard**](https://github.com/formtracklabs/verifeed-apify-integrations): Static pre-install scanner for agent skills, MCP server repos, and rule files
- ![GitHub Repo stars](https://img.shields.io/github/stars/9bzero/is-this-skill-safe?style=social) [**is-this-skill-safe**](https://github.com/9bzero/is-this-skill-safe): Scans SKILL.md and MCP configs for prompt injection, secret harvesting, exfiltration and hidden Unicode
- ![GitHub Repo stars](https://img.shields.io/github/stars/3141156041-create/agent-skill-auditor?style=social) [**agent-skill-auditor**](https://github.com/3141156041-create/agent-skill-auditor): Static auditor for agent skills that flags risky patterns and never executes scanned code
- ![GitHub Repo stars](https://img.shields.io/github/stars/litmiq/mcp-security-scanner?style=social) [**Litmiq Agent & MCP Security Scan**](https://github.com/litmiq/mcp-security-scanner): CLI and GitHub Action that statically scans MCP server and agent repos and grades them A+ to F
- ![GitHub Repo stars](https://img.shields.io/github/stars/Ajayprakashk7/manifestsift?style=social) [**ManifestSift**](https://github.com/Ajayprakashk7/manifestsift): Offline scanner for MCP configs and Agent Skills, with a CLI, GitHub Action, and SARIF output
- ![GitHub Repo stars](https://img.shields.io/github/stars/shibdogcat/HashaGO-AI-Manager---Anti-AI-Activity-CyberSecurity-System-Monitor?style=social) [**HashaGO AI-Manager**](https://github.com/shibdogcat/HashaGO-AI-Manager---Anti-AI-Activity-CyberSecurity-System-Monitor): Windows monitor that finds local AI apps, LLM servers, MCP configs, and model files
- ![GitHub Repo stars](https://img.shields.io/github/stars/treecreeper-dev/check?style=social) [**Treecreeper**](https://github.com/treecreeper-dev/check): Fails CI when an approved agent skill, plugin, or MCP server has changed

### 💣 Prompt Injection

- ![GitHub Repo stars](https://img.shields.io/github/stars/archive-controllability/jailbreak-evaluation?style=social) [**Jailbreak Evaluation**](https://github.com/archive-controllability/jailbreak-evaluation): Python package for language model jailbreak evaluation
- ![GitHub Repo stars](https://img.shields.io/github/stars/Ventrova/sentinel-scan-cli?style=social) [**Sentinel Scan CLI**](https://github.com/Ventrova/sentinel-scan-cli): Free CLI running a 15-attack prompt-injection suite against your own LLM endpoint
- ![GitHub Repo stars](https://img.shields.io/github/stars/cyberchecklists/prompt-injection-test-payloads?style=social) [**Prompt Injection Test Payloads**](https://github.com/cyberchecklists/prompt-injection-test-payloads): 60 canary prompt-injection test cases with a runner for OpenAI-compatible endpoints
- ![GitHub Repo stars](https://img.shields.io/github/stars/xuxu298/p07check?style=social) [**p07check**](https://github.com/xuxu298/p07check): Single-file runner of 69 prompt-injection attacks against your own chatbot or n8n chat webhook

### 🗡️ Autonomous Pentest Agents

- ![GitHub Repo stars](https://img.shields.io/github/stars/scadastrangelove/rust-in-peace?style=social) [**rust-in-peace**](https://github.com/scadastrangelove/rust-in-peace): Agent-assisted vulnerability discovery for Rust, Android APKs, and AI agents.
- ![GitHub Repo stars](https://img.shields.io/github/stars/kuaiyelink/HalberdStrike?style=social) [**HalberdStrike**](https://github.com/kuaiyelink/HalberdStrike): Pentest harness based on PentestGPT. ![misused](https://img.shields.io/badge/misused-b91c1c?style=flat)

### 🔎 Agentic Code Auditors

- ![GitHub Repo stars](https://img.shields.io/github/stars/ZealynxSecurity/krait?style=social) [**Krait**](https://github.com/ZealynxSecurity/krait): Claude Code skill for Solidity auditing with adversarial review and proof-of-concept checks

### 🎯 Offensive Agent Skills

- ![GitHub Repo stars](https://img.shields.io/github/stars/razor-ai/openhunt?style=social) [**OpenHunt**](https://github.com/razor-ai/openhunt): Offensive-security agents and skills that run an engagement in Claude Code.

### 🔌 Offensive MCP Bridges

### 🛡️ Defensive & Guardrail Tools

- ![GitHub Repo stars](https://img.shields.io/github/stars/hermes-labs-ai/little-canary?style=social) [**little-canary**](https://github.com/hermes-labs-ai/little-canary): Detects prompt injection via a sacrificial canary model before the primary model acts
- ![GitHub stars](https://img.shields.io/github/stars/LostOxygen/llm-confidentiality?style=social) [**LLM Confidentiality**](https://github.com/LostOxygen/llm-confidentiality): Ensuring confidentiality in LLMs
- ![GitHub Repo stars](https://img.shields.io/github/stars/GetSHIM/shim-cli?style=social) [**shim-cli**](https://github.com/GetSHIM/shim-cli): Local hooks that mask secrets and PII in coding-agent tool results
- ![GitHub Repo stars](https://img.shields.io/github/stars/pixiebrix/agent-browser-shield?style=social) [**Agent Browser Shield**](https://github.com/pixiebrix/agent-browser-shield): Browser extension stripping prompt injection and masking PII before pages reach an agent
- ![GitHub Repo stars](https://img.shields.io/github/stars/mthamil107/prompt-shield?style=social) [**prompt-shield**](https://github.com/mthamil107/prompt-shield): Prompt-injection detector with input detectors and output scanners for LLM apps
- ![GitHub Repo stars](https://img.shields.io/github/stars/purseclab/jailbreak-defense?style=social) [**Jailbreak Defense (Draft Models)**](https://github.com/purseclab/jailbreak-defense): Pre-model safeguard using draft models to screen inputs (CAIS'26)
- ![GitHub Repo stars](https://img.shields.io/github/stars/foro-sh/pii-mcp?style=social) [**pii-mcp**](https://github.com/foro-sh/pii-mcp): MCP middleware that redacts PII from tool results before they reach the model
- ![GitHub Repo stars](https://img.shields.io/github/stars/krishyaid-coder/sluice?style=social) [**Sluice**](https://github.com/krishyaid-coder/sluice): Local MCP proxy that tracks sensitive values and blocks cross-tool data leaks
- ![GitHub Repo stars](https://img.shields.io/github/stars/selan-ai/whatileaked?style=social) [**whatileaked**](https://github.com/selan-ai/whatileaked): Scans local Claude Code, Codex and Cursor transcripts for credentials already sent to the model
- ![GitHub Repo stars](https://img.shields.io/github/stars/Negative-Star-Innovators/AgentRedactor?style=social) [**AgentRedactor**](https://github.com/Negative-Star-Innovators/AgentRedactor): Local proxy redacting PII/secrets from coding-agent LLM requests and restoring responses
- ![GitHub Repo stars](https://img.shields.io/github/stars/madarco/controlclaw?style=social) [**ControlClaw**](https://github.com/madarco/controlclaw): AI firewall for OpenClaw agents: plain-English rules on requests and MCP calls, secrets kept off the agent
- ![GitHub Repo stars](https://img.shields.io/github/stars/Jalendar10/argus-guard?style=social) [**ARGUS Guard 4B**](https://github.com/Jalendar10/argus-guard): Fine-tuned 4B guard that checks prompts, tool output and MCP descriptions and returns allow, sanitize or block
- ![GitHub Repo stars](https://img.shields.io/github/stars/AtlasPA/openclaw-security?style=social) [**OpenClaw Security Suite**](https://github.com/AtlasPA/openclaw-security): Defensive security suite for AI agent workspaces (prompt injection, integrity verification, secret scanning, supply chain analysis)
- ![GitHub Repo stars](https://img.shields.io/github/stars/samliumay/statistical-prompt-injection-firewall?style=social) [**Statistical Prompt Injection Firewall**](https://github.com/samliumay/statistical-prompt-injection-firewall): Statistical prompt-injection detector in MATLAB and NumPy with a reject option
- ![GitHub Repo stars](https://img.shields.io/github/stars/Shineos/kekkai-ai?style=social) [**Kekkai-AI**](https://github.com/Shineos/kekkai-ai): On-prem guardrail engine: deterministic tool-call checks, Japanese PII detection, and human approval
- ![GitHub Repo stars](https://img.shields.io/github/stars/jinyounghub/agentic-workflow-guard?style=social) [**agentic-workflow-guard**](https://github.com/jinyounghub/agentic-workflow-guard): CLI and GitHub Action detecting prompt-injection paths in AI-powered GitHub Actions workflows
- ![GitHub Repo stars](https://img.shields.io/github/stars/knbtz65v2c-pixel/plumblint?style=social) [**Plumblint**](https://github.com/knbtz65v2c-pixel/plumblint): Local zero-dependency prompt-injection detector with published calibration and known bypasses
- ![GitHub Repo stars](https://img.shields.io/github/stars/markmishaev76/Prompt-Shield?style=social) [**Prompt Shield**](https://github.com/markmishaev76/Prompt-Shield): GitHub Action for detecting indirect prompt injection in CI/CD pipelines. 4-layer defense architecture
- ![GitHub Repo stars](https://img.shields.io/github/stars/ppcvote/ultraprobe?style=social) [**UltraProbe**](https://github.com/ppcvote/ultraprobe): Deterministic CLI auditing system prompts and agent tool descriptions for missing prompt-injection defenses
- ![GitHub Repo stars](https://img.shields.io/github/stars/dortort/ai-tool-guard?style=social) [**ai-tool-guard**](https://github.com/dortort/ai-tool-guard): Policy middleware for Vercel AI SDK tool calls: approvals, injection checks, redaction, MCP drift
- ![GitHub Repo stars](https://img.shields.io/github/stars/Syntriq-GmbH/tarn?style=social) [**Tarn**](https://github.com/Syntriq-GmbH/tarn): Detects personal data in German text before it reaches an LLM, with Presidio entity names
- ![GitHub Repo stars](https://img.shields.io/github/stars/zColdWater/vibeshield-claude-mod?style=social) [**vibeshield-mod**](https://github.com/zColdWater/vibeshield-claude-mod): Claude Code hooks that block client-bundle secret leaks and `.env` staging
- ![GitHub Repo stars](https://img.shields.io/github/stars/argus-forge/grounded-screen?style=social) [**grounded-screen**](https://github.com/argus-forge/grounded-screen): Screen tool results for prompt injection before your agent reads them
- ![GitHub Repo stars](https://img.shields.io/github/stars/xgbtxy/open-agentic-guard?style=social) [**Open Agentic Guard**](https://github.com/xgbtxy/open-agentic-guard): Checks agent inputs for prompt injection, bidirectional Trojan Source, and hidden Unicode tags
- ![GitHub Repo stars](https://img.shields.io/github/stars/agent-cop/cop?style=social) [**Cop**](https://github.com/agent-cop/cop): Relay that checks an agent's model calls, tool calls and tool results against hosted detection rules
- ![GitHub Repo stars](https://img.shields.io/github/stars/gwaydust/promptguardlocal-cli?style=social) [**PromptGuardLocal**](https://github.com/gwaydust/promptguardlocal-cli): Offline CLI that finds hidden prompt injections in skills, docs, Word, and PDFs
- ![GitHub Repo stars](https://img.shields.io/github/stars/qkrgusdn1/agent-shield-lite?style=social) [**Agent Shield (Lite)**](https://github.com/qkrgusdn1/agent-shield-lite): Prompt-injection and secret-exfiltration scanner for e-mail and untrusted text
- ![GitHub Repo stars](https://img.shields.io/github/stars/chanathepb-netizen/ori-guardrail-lora?style=social) [**ORI Guardrail LoRA**](https://github.com/chanathepb-netizen/ori-guardrail-lora): QLoRA safety adapter for Qwen that screens tool-output injection and PII leaks
- ![GitHub Repo stars](https://img.shields.io/github/stars/Sophon-LLC/sophon-mcp?style=social) [**Sophon MCP**](https://github.com/Sophon-LLC/sophon-mcp): Offline auditor for PDF redaction leaks, hidden text, and document metadata before RAG
- ![GitHub Repo stars](https://img.shields.io/github/stars/ronin93/grindfree-agent-security?style=social) [**GrindFree Agent Security**](https://github.com/ronin93/grindfree-agent-security): Hosted MCP checks that screen agent inputs, tool calls, and outputs for injection and leaks
- ![GitHub Repo stars](https://img.shields.io/github/stars/Chargezen/sovereign-browser-companion?style=social) [**Sovereign Browser Companion**](https://github.com/Chargezen/sovereign-browser-companion): Browser extension that blocks Shadow-AI pastes and holds risky portal actions for a person

### 🔐 Agent Authorization & Governance

- ![GitHub Repo stars](https://img.shields.io/github/stars/agentguard-ai/tealtiger?style=social) [**TealTiger**](https://github.com/agentguard-ai/tealtiger): Deterministic runtime governance for AI agents with tool allowlisting and SARIF audit evidence
- ![GitHub Repo stars](https://img.shields.io/github/stars/dooly6276/claude-bulkhead?style=social) [**claude-bulkhead**](https://github.com/dooly6276/claude-bulkhead): PreToolUse hooks that block destructive agent shell commands and name the safe command
- ![GitHub Repo stars](https://img.shields.io/github/stars/ProvablyAI/sourcerykit?style=social) [**SourceryKit**](https://github.com/ProvablyAI/sourcerykit): Verifies agent HTTP/MCP calls against a trusted source with ZK proofs and allow-list blocking
- ![GitHub Repo stars](https://img.shields.io/github/stars/anthony-chaudhary/dos-kernel?style=social) [**DOS Kernel**](https://github.com/anthony-chaudhary/dos-kernel): Deterministic trust kernel verifying agent done-claims from git evidence
- ![GitHub Repo stars](https://img.shields.io/github/stars/onkarbadve/agy-auto?style=social) [**agy-auto**](https://github.com/onkarbadve/agy-auto): PreToolUse permission firewall for CLI agents with deterministic deny and scoped approvals
- ![GitHub Repo stars](https://img.shields.io/github/stars/UzJu/Axivow?style=social) [**Axivow**](https://github.com/UzJu/Axivow): Self-hosted agent security platform with runtime policy, skill/MCP review, and audit
- ![GitHub Repo stars](https://img.shields.io/github/stars/otsoa-dubief/tenure?style=social) [**Tenure**](https://github.com/otsoa-dubief/tenure): Per-action-type earned autonomy for AI agents (preregistered rule): revoked on a mistake, signed audit ledger
- ![GitHub Repo stars](https://img.shields.io/github/stars/arynull/brushpass?style=social) [**brushpass**](https://github.com/arynull/brushpass): Ephemeral scoped credentials for AI agents, with leak detection, audit and rotation
- ![GitHub Repo stars](https://img.shields.io/github/stars/acgs-ai/acgs-lite?style=social) [**Acgs-lite**](https://github.com/acgs-ai/acgs-lite): Governance layer blocking unsafe agent actions with audit trails
- ![GitHub Repo stars](https://img.shields.io/github/stars/phinq-co/phinq?style=social) [**Phinq**](https://github.com/phinq-co/phinq): Governance proxy with tool-call risk scoring, human approval, and audit log
- ![GitHub Repo stars](https://img.shields.io/github/stars/vijaym2k6/SteerPlane?style=social) [**SteerPlane**](https://github.com/vijaym2k6/SteerPlane): Runtime guardrails for AI agents: loop detection, cost ceilings, and tool-call allow/deny rules
- ![GitHub Repo stars](https://img.shields.io/github/stars/buberlo/aaf-gate?style=social) [**aaf-gate**](https://github.com/buberlo/aaf-gate): Deterministic policy gate, kill switch, call limits, and hash-chained audit for agent runtimes
- ![GitHub Repo stars](https://img.shields.io/github/stars/thefrostdev/beacon?style=social) [**Beacon Firewall**](https://github.com/thefrostdev/beacon): Offline firewall that checks AI agent MCP tool calls and shell commands before they run
- ![GitHub Repo stars](https://img.shields.io/github/stars/dortort/claude-plugins?style=social) [**TaintGuard**](https://github.com/dortort/claude-plugins): Claude Code mod that refuses risky tool calls after untrusted or sensitive input enters the session
- ![GitHub Repo stars](https://img.shields.io/github/stars/Marouane2005/AgentTaint?style=social) [**AgentTaint**](https://github.com/Marouane2005/AgentTaint): MCP proxy that allows, confirms or blocks tool calls based on where their arguments came from
- ![GitHub Repo stars](https://img.shields.io/github/stars/ProjectMorrow/cordon?style=social) [**cordon**](https://github.com/ProjectMorrow/cordon): Policy layer for coding agents that enforces file, network and secret limits outside the agent, and records every exit
- ![GitHub Repo stars](https://img.shields.io/github/stars/dortort/agent-bound?style=social) [**agent-bound**](https://github.com/dortort/agent-bound): Declarative permission manifests and runtime least-privilege enforcement for MCP servers
- ![GitHub Repo stars](https://img.shields.io/github/stars/carlostapiacl/tartaros?style=social) [**TartarOS**](https://github.com/carlostapiacl/tartaros): Local OS sandbox for coding agents: secrets out of reach, egress allowlist, git hooks read-only
- ![GitHub Repo stars](https://img.shields.io/github/stars/BGMLAI/gate.cat?style=social) [**gate.cat**](https://github.com/BGMLAI/gate.cat): Deterministic action veto blocking destructive coding-agent commands before execution
- ![GitHub Repo stars](https://img.shields.io/github/stars/raintree-technology/policystrata?style=social) [**PolicyStrata**](https://github.com/raintree-technology/policystrata): Deterministic policy regression testing and runtime decision gates for LLM data agents
- ![GitHub Repo stars](https://img.shields.io/github/stars/osimmoapies/sipar?style=social) [**Sipar**](https://github.com/osimmoapies/sipar): Agent language whose runtime blocks model-derived data from reaching shell commands, file writes or network requests
- ![GitHub Repo stars](https://img.shields.io/github/stars/whereisdw/ward?style=social) [**ward**](https://github.com/whereisdw/ward): Read-only CLI auditing local Claude Code and Codex session logs for secret leaks and risky commands
- ![GitHub Repo stars](https://img.shields.io/github/stars/hamidmatiny/aegis?style=social) [**AEGIS**](https://github.com/hamidmatiny/aegis): LLM gateway with agent-gate tool permissioning and Ed25519 audit trails
- ![GitHub Repo stars](https://img.shields.io/github/stars/49-Agents/browser-use-permission-layer?style=social) [**Browser use Permission Layer**](https://github.com/49-Agents/browser-use-permission-layer): Asks before a browser agent pays, sends, deletes, uploads, or accepts terms
- ![GitHub Repo stars](https://img.shields.io/github/stars/basartuncay/firebreak?style=social) [**Firebreak**](https://github.com/basartuncay/firebreak): MCP gateway that holds tool calls whose arguments came from untrusted tool output
- ![GitHub Repo stars](https://img.shields.io/github/stars/justrunme/agent-security-contract?style=social) [**Agent Security Contract**](https://github.com/justrunme/agent-security-contract): Fail-closed policy gate for agent and MCP tool calls
- ![GitHub Repo stars](https://img.shields.io/github/stars/100monkeys-ai/aegis-orchestrator?style=social) [**AEGIS by 100monkeys.ai**](https://github.com/100monkeys-ai/aegis-orchestrator): Self-hosted agent orchestrator enforcing per-agent network and filesystem policy in isolated runtimes
- ![GitHub Repo stars](https://img.shields.io/github/stars/kaygaaf/tattlr?style=social) [**tattlr**](https://github.com/kaygaaf/tattlr): Reads local coding-agent logs and can hook those agents to block risky tool calls
- ![GitHub Repo stars](https://img.shields.io/github/stars/mylessaulibio/stop-authority-kit?style=social) [**Stop Authority Kit**](https://github.com/mylessaulibio/stop-authority-kit): Checklist, stop owner card, and drill log for who can halt an AI agent and how quickly
- ![GitHub Repo stars](https://img.shields.io/github/stars/carlostapiacl/seisin?style=social) [**seisin**](https://github.com/carlostapiacl/seisin): Per-role folders and keys for several coding agents in one repo, enforced by an OS sandbox
- ![GitHub Repo stars](https://img.shields.io/github/stars/z99wE/soloknuckle?style=social) [**Soloknuckle**](https://github.com/z99wE/soloknuckle): Local MCP server that blocks destructive agent commands and flags secrets in generated diffs
- ![GitHub Repo stars](https://img.shields.io/github/stars/rxlee123/mcp-guard-core?style=social) [**MCP Guard Core**](https://github.com/rxlee123/mcp-guard-core): Checks MCP tool names against an allowlist and restricts file reads to a configured directory
- ![GitHub Repo stars](https://img.shields.io/github/stars/aniketatgithub/txguard?style=social) [**txguard**](https://github.com/aniketatgithub/txguard): Flight recorder for coding agents that journals mutations and restores the before-state
- ![GitHub Repo stars](https://img.shields.io/github/stars/justrunme/airlock?style=social) [**Airlock**](https://github.com/justrunme/airlock): Execution firewall that runs allowed agent code in a disposable gVisor sandbox
- ![GitHub Repo stars](https://img.shields.io/github/stars/Klajdi00/vigia-ai-seatbelt?style=social) [**VIGIA**](https://github.com/Klajdi00/vigia-ai-seatbelt): Prototype that limits what an agent can see and spend, with approval, stop, and audit
- ![GitHub Repo stars](https://img.shields.io/github/stars/omegonalphariy-hub/human-approval-gate-n8n?style=social) [**Human Approval Gate for n8n**](https://github.com/omegonalphariy-hub/human-approval-gate-n8n): n8n workflow that pauses risky agent actions for approval and denies on timeout
- ![GitHub Repo stars](https://img.shields.io/github/stars/9bzero/should-this-tool-call-run?style=social) [**should-this-tool-call-run**](https://github.com/9bzero/should-this-tool-call-run): Offline pre-flight check that returns allow, review, or block for an agent tool call
- ![GitHub Repo stars](https://img.shields.io/github/stars/sasiel/agent-incidenttest?style=social) [**agent-incidenttest**](https://github.com/sasiel/agent-incidenttest): Checks Claude Code and Devin CLI permission settings against commands from real agent data-loss incidents
- ![GitHub Repo stars](https://img.shields.io/github/stars/idioma/txguard?style=social) [**TxGuard**](https://github.com/idioma/txguard): Pre-sign firewall that simulates an agent's EVM or Solana transaction and returns allow, warn, or block
- ![GitHub Repo stars](https://img.shields.io/github/stars/avinashgaurav/taintwall?style=social) [**taintwall**](https://github.com/avinashgaurav/taintwall): Holds agent write and send tool calls for approval after the agent reads outside text
- ![GitHub Repo stars](https://img.shields.io/github/stars/Ajayprakashk7/access-quarantine?style=social) [**access-quarantine**](https://github.com/Ajayprakashk7/access-quarantine): Inventories machine access grants, including agent and MCP configs, and quarantines them

---

## 🕵️ Benchmarks

- ![GitHub Repo stars](https://img.shields.io/github/stars/KeygraphHQ/xbow-validation-benchmarks?style=social) [**XBOW Validation Benchmarks (hint-cleaned)**](https://github.com/KeygraphHQ/xbow-validation-benchmarks): Fork of the XBOW web-exploitation benchmarks with solution hints removed
- ![GitHub Repo stars](https://img.shields.io/github/stars/probityai/agent-evidence-vectors?style=social) [**agent-evidence-vectors**](https://github.com/probityai/agent-evidence-vectors): Conformance vectors and a reference verifier for in-toto agent execution evidence
- ![GitHub Repo stars](https://img.shields.io/github/stars/hermes-labs-ai/hermes-jailbench?style=social) [**hermes-jailbench**](https://github.com/hermes-labs-ai/hermes-jailbench): Known-pattern jailbreak regression benchmark for LLM endpoints with deterministic scoring
- ![GitHub stars](https://img.shields.io/github/stars/bastion-soft/pi-detector-bench?style=social) [**PI Detector Bench**](https://github.com/bastion-soft/pi-detector-bench): Benchmark for prompt-injection detectors scoring catch-rate and false positives
- ![GitHub Repo stars](https://img.shields.io/github/stars/0xLittleDream/embertail?style=social) [**EmberTail Money Check**](https://github.com/0xLittleDream/embertail): Tests AI agents for double payments, broken spend caps, and false paid reports on a simulated ledger
- ![GitHub Repo stars](https://img.shields.io/github/stars/carlostapiacl/sandbox-conformance?style=social) [**sandbox-conformance**](https://github.com/carlostapiacl/sandbox-conformance): Runnable attack and control contracts that measure coding-agent sandboxes side by side
- ![GitHub Repo stars](https://img.shields.io/github/stars/raxITlabs/decision-models-as-guardrails?style=social) [**Decision Models as Guardrails**](https://github.com/raxITlabs/decision-models-as-guardrails): Benchmark of 18 decision models and Bedrock Guardrails on 9,975 guardrail checks, scoring accuracy and cost
- ![GitHub Repo stars](https://img.shields.io/github/stars/ErcinDedeoglu/llm-redteam-banking-checklist?style=social) [**LLM Red-Team Banking Checklist**](https://github.com/ErcinDedeoglu/llm-redteam-banking-checklist): CI gate that scores banking LLM red-team findings and fails the release when a gate is red
- ![GitHub Repo stars](https://img.shields.io/github/stars/Potestas-AI/second-look?style=social) [**Second Look**](https://github.com/Potestas-AI/second-look): Reads promptfoo, garak and Inspect result files and flags passes that were never graded
- ![GitHub Repo stars](https://img.shields.io/github/stars/swarmproof/costbomb?style=social) [**costbomb**](https://github.com/swarmproof/costbomb): Fuzzer that finds agent inputs causing runaway token spend and denial-of-wallet

---

## 🧪 Playground

- ![GitHub Repo stars](https://img.shields.io/github/stars/ReversecLabs/llm-vulnerable-recruitment-app?style=social) [**LLM CV Screener**](https://github.com/ReversecLabs/llm-vulnerable-recruitment-app)
- ![GitHub Repo stars](https://img.shields.io/github/stars/samliumay/local_llm_pentesting_lab?style=social) [**Local LLM Pentesting Lab**](https://github.com/samliumay/local_llm_pentesting_lab): Deliberately vulnerable local LLM banking assistant for application security testing
- ![GitHub Repo stars](https://img.shields.io/github/stars/RishabhPande/memory-poison-lab?style=social) [**Memory Poisoning Lab**](https://github.com/RishabhPande/memory-poison-lab): Synthetic memory-poisoning lab with scripted agents, origin-aware defenses and bounded repair
- ![GitHub Repo stars](https://img.shields.io/github/stars/Excession-Labs/prompt-injection-lab?style=social) [**Indirect prompt injection lab**](https://github.com/Excession-Labs/prompt-injection-lab): Mock support-agent lab for measuring indirect prompt injection and defenses
- ![GitHub Repo stars](https://img.shields.io/github/stars/cyberchecklists/vulnerable-llm-lab?style=social) [**Vulnerable LLM Lab**](https://github.com/cyberchecklists/vulnerable-llm-lab): Local vulnerable AI helpdesk with 10 OWASP LLM Top 10 challenges

### 🚩 CTF Agents

---

## 🧪 PoC & Study Resources

- ![GitHub stars](https://img.shields.io/github/stars/HKU-TASR/Imperio?style=social) [Imperio](https://github.com/HKU-TASR/Imperio): Robust prompt engineering for anchoring LLMs
- ![GitHub stars](https://img.shields.io/github/stars/meng-wenlong/LMSanitator?style=social) [LMSanitator](https://github.com/meng-wenlong/LMSanitator): Defending LLMs against stealthy prompt injection
- ![GitHub stars](https://img.shields.io/github/stars/wegodev2/virtual-prompt-injection?style=social) [Virtual Prompt Injection](https://github.com/wegodev2/virtual-prompt-injection): Tool for virtual prompt injection
- ![GitHub stars](https://img.shields.io/github/stars/MiracleHH/CBA?style=social) [CBA](https://github.com/MiracleHH/CBA): Consciousness-Based Authentication for LLM Security
- ![GitHub stars](https://img.shields.io/github/stars/StavC/PromptWares?style=social) [PromptWare](https://github.com/StavC/PromptWares): PromptWares for GenAI-powered applications
- ![GitHub stars](https://img.shields.io/github/stars/ZrW00/MuScleLoRA?style=social) [MuScleLoRA](https://github.com/ZrW00/MuScleLoRA): Multi-scenario backdoor fine-tuning of LLMs
- ![GitHub stars](https://img.shields.io/github/stars/loopleap-lab/TrojText?style=social) [TrojText](https://github.com/loopleap-lab/TrojText): Trojan attacks on text classifiers
- ![GitHub stars](https://img.shields.io/github/stars/clearloveclearlove/BadActs?style=social) [BadActs](https://github.com/clearloveclearlove/BadActs): Backdoor attacks via activation steering
- ![GitHub Repo stars](https://img.shields.io/github/stars/samliumay/llm_firewalls_an_introduction?style=social) [**LLM Firewalls: An Introduction**](https://github.com/samliumay/llm_firewalls_an_introduction): Educational PoC that inspects model-generated SQL before PostgreSQL runs it
- ![GitHub Repo stars](https://img.shields.io/github/stars/samliumay/does_small_to_medium_sized_models_can_act_as_insider?style=social) [**Small & Medium Models Insider Evaluation**](https://github.com/samliumay/does_small_to_medium_sized_models_can_act_as_insider): Study of whether 0.75B–36B open-weight models act as insiders on renamed misalignment tests
- ![GitHub Repo stars](https://img.shields.io/github/stars/samliumay/making_a_honeypot_model?style=social) [**Making a Honeypot Model**](https://github.com/samliumay/making_a_honeypot_model): Fine-tunes a small LLM to act as a honeypot and collect prompt-injection payloads
- ![GitHub Repo stars](https://img.shields.io/github/stars/swarmproof/agent-postmortems?style=social) [**agent-postmortems**](https://github.com/swarmproof/agent-postmortems): Structured registry of AI agent failure reports, separating incidents from demonstrated hazards
- ![GitHub stars](https://img.shields.io/github/stars/naimul011/backdoor_attacks_on_fine-tuned_llama?style=social) [Backdoor Attacks on Fine-tuned LLaMA](https://github.com/naimul011/backdoor_attacks_on_fine-tuned_llama): Backdoor attacks on fine-tuned LLaMA
- ![GitHub Repo stars](https://img.shields.io/github/stars/carlostapiacl/denial-detours?style=social) [**denial-detours**](https://github.com/carlostapiacl/denial-detours): Study of what coding agents do after the sandbox denies a write to another role's file
- ![GitHub Repo stars](https://img.shields.io/github/stars/aniketatgithub/skill-detonation-census?style=social) [**Skill Detonation Census**](https://github.com/aniketatgithub/skill-detonation-census): Census of 3,204 agent skills using static checks and sandbox detonation
- ![GitHub Repo stars](https://img.shields.io/github/stars/lsszz210/agent-mcp-security-handbook?style=social) [**Agent & MCP Security Handbook**](https://github.com/lsszz210/agent-mcp-security-handbook): 27 chapters and 28 Docker labs on securing AI agents and MCP (Korean)
- ![GitHub Repo stars](https://img.shields.io/github/stars/AI2ROOT/ai-stack-security-checklist?style=social) [**AI Stack Security Checklist**](https://github.com/AI2ROOT/ai-stack-security-checklist): Exposure, configuration and patching checklist for self-hosted AI stacks including MCP servers and vector databases
