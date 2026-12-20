# Claude Code

Point Claude Code at GoiAPI with two environment variables, then run `claude`.

macOS / Linux:

```bash
export ANTHROPIC_BASE_URL="https://api.goiapi.com"
export ANTHROPIC_AUTH_TOKEN="$GOIAPI_API_KEY"
claude
```

Windows PowerShell:

```powershell
$env:ANTHROPIC_BASE_URL = "https://api.goiapi.com"
$env:ANTHROPIC_AUTH_TOKEN = $env:GOIAPI_API_KEY
claude
```

Pick a Claude model with `/model` (names at https://goiapi.com/models). Every request shows up in the dashboard's call history with tokens and cost.

Docs: https://goiapi.com/docs/tich-hop/claude-code
