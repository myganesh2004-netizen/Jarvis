# Plugins

New plugin files are discovered at startup. Each one declares `PLUGIN`, typed parameters, `tier`, `brief`, and a `run()` handler. Plugins execute on worker threads and may use thread-safe `player` methods.

Mark LVIII adds the local system, file, device, meeting, backup and MCP-oriented plugin set. Hardware and OS-specific operations report unavailable states honestly instead of claiming success.
