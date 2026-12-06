# ClipRelay AI for coding agents

Pay per token with no monthly gateway fee. Save **50–75% on selected models** compared with the reference rates in [ClipRelay's catalog](https://cliprelayai.com/pricing). DeepSeek V4 Pro saves 40%.

## Compare prices

USD per million tokens, December 6, 2026. Savings apply to both uncached input and output.

| Model | Reference input | ClipRelay input | Reference output | ClipRelay output | Save |
|---|---:|---:|---:|---:|---:|
| Claude Opus 5.5 | 4 | 1.40 | 20 | 7 | 65% |
| Claude Sonnet 5.5 | 2 | 0.70 | 10 | 3.50 | 65% |
| Claude Haiku 5.5 | 0.10 | 0.035 | 0.50 | 0.175 | 65% |
| GPT-6.2 Astra | 8 | 2 | 40 | 10 | 75% |
| DeepSeek V4 Pro | 0.66 | 0.396 | 1.98 | 1.188 | 40% |

For example, 1M uncached input tokens plus 100K output tokens on Sonnet cost **$1.05** at ClipRelay's listed rates, versus **$3.00** at the reference rates. Actual savings depend on caching, model mix and your existing plan.

<details>
<summary>Exact model IDs and cache rates (reference → ClipRelay, USD per million tokens)</summary>

| Model ID | Cache read | Cache write |
|---|---:|---:|
| `claude-opus-5-5` | 0.20 → 0.07 | 5 → 1.75 |
| `claude-sonnet-5-5` | 0.10 → 0.035 | 2.50 → 0.875 |
| `claude-haiku-5-5` | 0.01 → 0.0035 | 0.125 → 0.0438 |
| `gpt-6.2-astra` | 0.40 → 0.10 | 10 → 2.50 |
| `deepseek-v4-pro` | 0.022 → 0.0132 | No separate rate listed |

</details>

## 30-second setup

Install your client first. [Create a ClipRelay key](https://cliprelayai.com/relay) with access to your chosen model and add balance before generating. For the CLI shortcuts, clone once into your home directory, then run the launcher **from the project you want to edit**.

```sh
git clone https://github.com/cliprelay-ai/claude-code-gateway-setup.git "$HOME/cliprelay-setup"
```

### Bash on macOS, Linux or Git Bash

Enter the key at the hidden prompt. Skip this step if your secret manager already sets `CLIPRELAY_API_KEY`.

```bash
read -rsp 'ClipRelay key: ' CLIPRELAY_API_KEY && export CLIPRELAY_API_KEY; echo
```

Run one line for your client.

```bash
bash "$HOME/cliprelay-setup/scripts/setup-claude-code.sh"
bash "$HOME/cliprelay-setup/scripts/setup-codex.sh"
OPENAI_API_KEY="$CLIPRELAY_API_KEY" aider --config "$HOME/cliprelay-setup/configs/aider.yml"
```

### Windows PowerShell

```powershell
$env:CLIPRELAY_API_KEY = [System.Net.NetworkCredential]::new('', (Read-Host 'ClipRelay key' -AsSecureString)).Password
```

Run one line for your client.

```powershell
& "$HOME/cliprelay-setup/scripts/setup-claude-code.ps1"
& "$HOME/cliprelay-setup/scripts/setup-codex.ps1"
powershell -NoProfile -Command '$env:OPENAI_API_KEY=$env:CLIPRELAY_API_KEY; aider --config (Join-Path $HOME cliprelay-setup/configs/aider.yml)'
```

The launchers apply settings for one run. They leave existing config and login files alone. Review the [Claude settings](configs/claude.json), [equivalent Codex TOML](configs/codex.toml) or [Aider YAML](configs/aider.yml) before use. Close the terminal to clear the session key. Run only trusted projects and tools with credentials in the environment.

### Cursor, Cline and Roo Code

Copy the fields from the linked JSON into the client's UI. These are field guides, not import files. Paste your key directly into the client's secret field. Leave the JSON unchanged.

| Client | Where to configure it |
|---|---|
| [Cursor](configs/cursor.json) | Settings → Models → API Keys. Enable the OpenAI key and Override OpenAI Base URL. Add the custom model and select it explicitly in chat. |
| [Cline](configs/cline.json) | Settings → API Configuration → OpenAI Compatible. Enter the base URL, key and model ID. Check both Plan and Act if configured separately. |
| [Roo Code](configs/roo-code.json) | Settings → Providers. Create a separate profile, choose OpenAI Compatible, fill in the fields and select the profile. |

Use `https://cliprelayai.com/v1` for all three. Cursor feature and custom URL support vary by version and plan. A base URL override may affect other models. Disable it when returning to built-in routing.

### Check the connection without generating

With Node.js 20+ and the session key set, run this in either shell.

```sh
node "$HOME/cliprelay-setup/scripts/verify-connection.mjs"
```

The check lists models and counts tokens for a short Sonnet message. It refuses redirects and never requests a completion. Success does not verify credit, every model, streaming or tool calls.

## FAQ

**Can I keep my provider's free allowance and switch only expensive tasks?**

Yes. Keep your normal login and launch `claude` or `codex` as usual for included usage. For an Opus task, append `--model claude-opus-5-5` to the Claude launcher. For Astra, use the Codex launcher. In editors, switch profiles or restore the original URL and key together. Switching is manual. Gateway requests use your ClipRelay balance and cannot draw on another provider's quota.

**Which URL goes with which protocol?**

Claude Code uses `ANTHROPIC_BASE_URL=https://cliprelayai.com` and `ANTHROPIC_AUTH_TOKEN`. The client appends `/v1/messages` or `/v1/messages/count_tokens`. Codex CLI uses a named provider with `wire_api = "responses"` and sends to `/v1/responses`. [Aider](https://aider.chat/docs/config/aider_conf.html) uses the OpenAI-compatible chat API. Its `openai/` prefix selects the protocol.

**Why am I getting an authentication or model error?**

Check the key, balance, model permissions and exact model ID. Avoid a doubled `/v1`. Check for conflicting client profiles, managed settings or project overrides. Never send a provider's original key to a custom endpoint. Prompts and code sent through the gateway leave your machine.

**Can I test the scripts offline?**

From this checkout, run `node --test tests/verify.test.mjs` and `python tests/launchers.py` (Python 3.11+, PyYAML). The latter uses stub clients in the installed shells. On Windows, point `TEST_BASH` to Git Bash if `bash` resolves to WSL.

## Direct links

[Pricing](https://cliprelayai.com/pricing) · [Cost calculator](https://cliprelayai.com/calculator) · [Agent setup guides](https://cliprelayai.com/agent-tools) · [Service status](https://cliprelayai.com/status) · [API keys and usage](https://cliprelayai.com/relay)

## Related ClipRelay Repositories

[ClipRelay AI](https://cliprelayai.com) · [GitHub organization](https://github.com/cliprelay-ai)

[Remote MCP](https://github.com/cliprelay-ai/cliprelay-ai-mcp) · [Brand knowledge base](https://github.com/cliprelay-ai/brand-knowledge-base) · [Seedance 2.5](https://github.com/cliprelay-ai/seedance-2-5-api-starter) · [Kling 4.0](https://github.com/cliprelay-ai/kling-4-0-api-starter) · [ComfyUI](https://github.com/cliprelay-ai/cliprelay-comfyui-nodes) · [n8n](https://github.com/cliprelay-ai/n8n-ai-video-workflows)
