#!/usr/bin/env bash
# Run with bash. The subshell also isolates accidental sourcing.
(
set -eu
: "${CLIPRELAY_API_KEY:?Set CLIPRELAY_API_KEY first}"
here=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)
unset ANTHROPIC_API_KEY CLAUDE_CODE_OAUTH_TOKEN CLAUDE_CODE_USE_BEDROCK CLAUDE_CODE_USE_VERTEX CLAUDE_CODE_USE_FOUNDRY
export ANTHROPIC_AUTH_TOKEN="$CLIPRELAY_API_KEY"
export ANTHROPIC_BASE_URL=https://cliprelayai.com
exec claude --settings "$here/../configs/claude.json" "$@"
)
