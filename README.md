# GoiAPI examples

Ready-to-copy examples for calling AI models through [GoiAPI](https://goiapi.com) with one API key.
Ví dụ chép-là-chạy để gọi model AI qua GoiAPI bằng một API key.

## Before you start

1. Sign up at https://goiapi.com/dang-ky, top up, and create an API key in the dashboard (the key is shown once).
2. Put the key in an environment variable — never commit it:

   ```bash
   export GOIAPI_API_KEY="sk-..."          # macOS / Linux
   ```

   ```powershell
   $env:GOIAPI_API_KEY = "sk-..."          # Windows PowerShell
   ```

3. Pick a model name (`goiapi/...`) from https://goiapi.com/models. The examples use `goiapi/claude-sonnet-5-5`.

## Examples

| Folder | What it shows |
|---|---|
| [curl](curl) | Raw HTTP calls, OpenAI and Anthropic formats |
| [python](python) | OpenAI SDK and Anthropic SDK |
| [node](node) | OpenAI SDK for Node.js |
| [claude-code](claude-code) | Environment variables for Claude Code |
| [codex-cli](codex-cli) | `~/.codex/config.toml` provider entry |
| [cursor-cline](cursor-cline) | Settings for Cursor, Cline and Roo Code |

## Base URLs

- OpenAI-compatible: `https://api.goiapi.com/v1`
- Anthropic-compatible: `https://api.goiapi.com`

Auth: `Authorization: Bearer <key>` or `x-api-key: <key>`. Error codes: https://goiapi.com/docs/ma-loi

## Links

- Docs: https://goiapi.com/docs/bat-dau-nhanh
- Security & trust: https://goiapi.com/an-toan
- Privacy: https://goiapi.com/bao-mat
- Support (Telegram): https://goiapi.com/lien-he

## License

MIT — see [LICENSE](LICENSE).
