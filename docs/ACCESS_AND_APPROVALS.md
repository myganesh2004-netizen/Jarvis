# Access and approvals

Risk tiers:

- R0 read-only
- R1 reversible write
- R2 destructive or hard to reverse
- R3 external send or credentials
- R4 system administration

Policies:

- PARANOID: R1 and above
- BALANCED: R2 and above
- TRUSTED: R3 and R4

Never lists and always lists are per-tool decisions. Outside-content actions are raised one tier. A tool queue is available through `core.approvals.pending_approvals()` and can be resolved by HUD or phone.

R2+ actions support preview where the plugin provides a dry run. System and app directories are denied by `core.file_scope` until explicitly granted with R4 approval.
