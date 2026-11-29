# Mark LVIII Advanced Analysis

## Measured inventory

The AST inventory found **20 declared actions** and **32 declared plugins** for **52 tool declarations**. This differs from prior estimates of 38, 45, or approximately 56 k characters; 52 is the current real declaration count. Gemini and local providers still receive the same declarations with the budget metadata stripped for vendors.

## Known discrepancies

| Item | Measured result |
|---|---|
| Dashboard encryption | The dashboard server uses TLS and AES-256-GCM command encryption. The source comments require HTTPS rather than plain HTTP; plain HTTP is only a redirect port. |
| Gmail and Calendar plugins | Neither `plugins/gmail_control.py` nor `plugins/calendar_control.py` exists. `email_digest.py` is a present forwarding wrapper that reports unavailable when Gmail is absent. |
| dev_agent, code_helper, flight_finder | All are in `actions/`. |
| tamil_test | Present in `plugins/`. It is declared, but successful completion depends on a configured provider that implements async `speak(..., language="ta")`; no unconditional Tamil success is claimed. |
| Routines | The engine supports fixed `say` reminders and `do` instructions, plus background `start_task` routines. Event predicates are now available through the event bus for new integrations. |
| Memory | SQLite semantic memory and conversation transcripts are added. The existing prompt-core/key-index/long-term JSON design remains. |

## Feature status

| Area | Files | Status | Test coverage | Quality | Notes / upgrade |
|---|---|---|---|---:|---|
| Gemini Live | core/gemini.py | Working | smoke/partial | 4 | Cooldowns and ladder remain; model IDs moved to config/models.json |
| Wake word | core/wake_word.py | Partial | provider-specific | 3 | Optional model package |
| VAD / push-to-talk | core/echo.py, core/hotkey.py | Working/Partial | limited | 4 | Energy fallback; Silero remains optional |
| Avatar / lip-sync | gui/avatar.py, core/viseme.py | Working | visual manual | 4 | CPU software rendering |
| Memory | memory/memory_manager.py, core/semantic_memory.py | Working/partial | pytest | 4 | JSON and SQLite coexist; embeddings optional |
| Undo | core/undo.py | Working | pytest | 4 | Stack limited to ten operations |
| Model ladder | core/gemini.py | Working | smoke | 4 | Keep cooldown behavior |
| Actions | actions/*.py | Working/partial | limited | 3 | 20 declarations measured |
| Plugins | plugins/*.py | Partial/working | discovery + pytest | 3 | 32 declarations; hardware actions report limitations honestly |
| Background tasks | core/tasks/*.py | Working | task state tests needed | 4 | Checkpointed store |
| Deep research | core/tasks/research.py | Working/partial | existing reports | 4 | Quote verification remains |
| Routines | core/routines/*.py | Working/partial | rules tests needed | 4 | Fixed/event triggers |
| Quiet hours | core/routines/* | Working/partial | limited | 3 | Verify exact-time exceptions |
| HUD | gui/*, ui.py | Working | visual manual | 4 | Mark LVIII badges can be extended |
| Dashboard | dashboard/server.py | Working/partial | no automated listener test | 3 | HTTPS, pairing and AES-GCM |
| Providers | providers/* | Optional/working | provider tests | 4 | Lazy import preserved |
| Setup | gui/providers_panel.py, gui/overlays.py | Partial | manual | 3 | Wizard and permission center still need UI completion |

## Dependency audit

- Core dependencies are bounded in `requirements.txt`; `requirements.lock` is now exact for the measured Windows venv packages.
- `keyring` is optional and encrypted Fernet storage is the fallback.
- `pytesseract`, Bluetooth, recorder and hardware integrations are platform-dependent and report unavailable honestly.
- Runtime `pip` installation remains absent from new tools.
- Optional provider packages stay lazy.

## Dead code and logging

The generated action/plugin bytecode and backup artifacts exist but are not runtime sources. Existing code contains a few broad `pass` exception paths inherited from older features; new core modules use structured logging. `print` remains in legacy settings and crash paths and should be migrated incrementally.

## Secret locations

- OS keyring service: `JARVIS-Mark-LVIII`.
- Encrypted fallback: `config/secrets.enc` plus `config/secrets.key`.
- Legacy Gemini key: migrated out of `config/api_keys.json`.
- Provider credentials: provider blocks may retain credentials until the existing provider migration is run.

## Network locations

Gemini Live/text APIs, provider APIs, web fetch/search, dashboard HTTP/TLS listeners, weather/news, remote models and update checks are the network surfaces. Privacy mode currently blocks tool network use only by policy/UI integration and must be enforced at the dispatcher level in the final UI wiring.

## Threat model

- Prompt injection: outside web/document text is wrapped and outside-content actions receive a risk-tier increase.
- LAN dashboard: local-only binding and HTTPS/AES-GCM are required; never expose the port to the public internet.
- Plaintext legacy config: secrets are migrated to keyring or encrypted file storage.
- Shell and file tools: argument-list execution, approval, scope, audit and kill-switch controls are layered around them.
