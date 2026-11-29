# Security

- Secrets prefer the OS keyring and fall back to encrypted `secrets.enc`.
- Legacy keys are removed from JSON during migration.
- All Gemini startup, model-ladder and action lookups use the secret-store-aware config API rather than reading the JSON key directly.
- Config is versioned and corrupted JSON is backed up and repaired.
- Logs rotate and diagnostics redact secret-like fields.
- Audit entries are append-only JSON Lines.
- Tools use argument lists and `shell=False`.
- R2+ actions require approval in the approval module.
- Read-only kill-switch engagement prevents new side-effecting actions.
- Network-facing dashboard defaults remain local and TLS protected.
