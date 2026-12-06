$ErrorActionPreference = 'Stop'
if (!$env:CLIPRELAY_API_KEY) { throw 'Set CLIPRELAY_API_KEY first' }
$saved = @{}
try {
    foreach ($name in @('ANTHROPIC_API_KEY','CLAUDE_CODE_OAUTH_TOKEN','CLAUDE_CODE_USE_BEDROCK','CLAUDE_CODE_USE_VERTEX','CLAUDE_CODE_USE_FOUNDRY','ANTHROPIC_AUTH_TOKEN','ANTHROPIC_BASE_URL')) {
        $saved[$name] = [Environment]::GetEnvironmentVariable($name)
        Remove-Item "Env:$name" -ErrorAction SilentlyContinue
    }
    $env:ANTHROPIC_AUTH_TOKEN = $env:CLIPRELAY_API_KEY
    $env:ANTHROPIC_BASE_URL = 'https://cliprelayai.com'
    & claude --settings (Join-Path $PSScriptRoot '../configs/claude.json') @args
    $result = $LASTEXITCODE
} finally {
    foreach ($name in $saved.Keys) {
        [Environment]::SetEnvironmentVariable($name, $saved[$name], 'Process')
    }
}
exit $result
