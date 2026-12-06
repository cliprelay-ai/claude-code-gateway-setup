#!/usr/bin/env bash
# Run with bash. The subshell also isolates accidental sourcing.
(
set -eu
: "${CLIPRELAY_API_KEY:?Set CLIPRELAY_API_KEY first}"
exec codex -m gpt-6.2-astra \
  -c model_provider=cliprelay \
  -c model_providers.cliprelay.name=ClipRelay \
  -c model_providers.cliprelay.base_url=https://cliprelayai.com/v1 \
  -c model_providers.cliprelay.env_key=CLIPRELAY_API_KEY \
  -c model_providers.cliprelay.wire_api=responses \
  -c model_providers.cliprelay.requires_openai_auth=false "$@"
)
