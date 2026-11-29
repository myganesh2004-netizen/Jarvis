# Mark LVIII Changelog

## Measured

- 20 action declarations and 32 plugin declarations were found in source AST inventory.
- A focused pytest suite passed: 9 tests.
- Playwright loaded the dashboard login UI and confirmed its accessible controls.
- Generated Python and pytest cache artifacts were cleaned.
- Python byte-compilation passed for core, plugins, actions, memory, GUI and dashboard.
- Keyring migration, config repair, approval queues, modes, memory, transcripts and knowledge indexing passed code-level tests.

## Added

- Mark LVIII version identity and model configuration.
- Secret vault fallback, config migration, logger, audit, doctor, kill switch, event bus, router and planner.
- 14 Markdown modes and six Markdown agents.
- Local system and intelligence plugin files.
- Cross-platform CI and pytest coverage.

## AI startup credential fix

- Centralized Gemini key reads through the keyring/encrypted-vault-aware config manager for Live startup, the model ladder, and actions.
- Setup now saves new keys to the secret store instead of the JSON file.
- Setup displays “Connecting to the AI engine” until a real Live session reports online.
- Existing legacy Gemini keys were migrated and the active startup key lookup was verified without logging its value.
- Regression coverage verifies migration, JSON scrubbing, and continued key availability to `core.gemini`.

## Honest limits

- Full UI wizard, live approval controls and dashboard device approval were not visually run in this session.
- OS hardware operations depend on permissions and installed tools.
- Tamil test success depends on the configured TTS implementation.
- No feature is reported working solely from source inspection.
