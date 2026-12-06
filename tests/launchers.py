"""Offline launcher checks. Requires Python 3.11+, PyYAML and Bash or PowerShell."""
import json
import os
from pathlib import Path
import shutil
import subprocess
import tempfile
import tomllib
import yaml

root = Path(__file__).resolve().parents[1]
cfg = root / 'configs'
base = 'https://cliprelayai.com'
templates = {p.stem: json.loads(p.read_text()) for p in cfg.glob('*.json')}
assert templates['claude']['env']['ANTHROPIC_BASE_URL'] == base
for name in ('cursor', 'cline', 'roo-code'):
    assert base + '/v1' in templates[name].values()
assert yaml.safe_load((cfg/'aider.yml').read_text())['openai-api-base'] == base + '/v1'
codex = tomllib.loads((cfg/'codex.toml').read_text())
provider = codex['model_providers']['cliprelay']
assert provider['wire_api'] == 'responses' and provider['base_url'] == base + '/v1'

bash = os.getenv('TEST_BASH') or shutil.which('bash')
shells = [(bash, 'sh'), (shutil.which('pwsh'), 'ps1'), (shutil.which('powershell'), 'ps1')]
assert any(s for s, _ in shells)
with tempfile.TemporaryDirectory(prefix='launcher test ') as tmp:
    home = Path(tmp)
    for client in ('claude', 'codex'):
        stub = home/client
        stub.write_bytes(b'#!/usr/bin/env bash\nprintf "%s\\n" "$@"\nif [[ "$0" == */claude ]]; then test -f "$2" && [[ "$ANTHROPIC_AUTH_TOKEN" == dummy && -z "$ANTHROPIC_API_KEY" && "$ANTHROPIC_BASE_URL" == https://cliprelayai.com ]] || exit 1; fi\nexit 27\n')
        stub.chmod(0o755)
        (home/(client+'.ps1')).write_text("""
$args
if ($MyInvocation.MyCommand.Name -eq 'claude.ps1') {
    if (!(Test-Path $args[1]) -or $env:ANTHROPIC_AUTH_TOKEN -ne 'dummy' -or
        $env:ANTHROPIC_API_KEY -or $env:ANTHROPIC_BASE_URL -ne 'https://cliprelayai.com') { exit 1 }
}
exit 27
""")
    env = dict(os.environ, HOME=tmp, CODEX_HOME=tmp, ANTHROPIC_API_KEY='original',
               PATH=tmp + os.pathsep + os.environ['PATH'])
    for shell, ext in shells:
        if not shell:
            continue
        for name in ('claude-code', 'codex'):
            script = root/'scripts'/f'setup-{name}.{ext}'
            cmd = [shell] + ([] if ext == 'sh' else ['-NoProfile','-ExecutionPolicy','Bypass','-File'])
            cmd += [script.as_posix(), 'two words']
            for key in ('', 'dummy'):
                r = subprocess.run(cmd, env=dict(env, CLIPRELAY_API_KEY=key), cwd=tmp,
                                   capture_output=True, text=True, errors='replace', timeout=20)
                if not key:
                    assert r.returncode != 0 and 'CLIPRELAY_API_KEY' in r.stderr
                    continue
                assert r.returncode == 27, (r.returncode, r.stderr)
                args = r.stdout.splitlines()
                assert args.pop() == 'two words' and 'dummy' not in r.stdout
                if name == 'claude-code':
                    assert args[0] == '--settings' and args[1].endswith('claude.json')
                else:
                    expected = ['-m', codex['model'], '-c', 'model_provider=cliprelay']
                    for k, v in provider.items():
                        expected += ['-c', f'model_providers.cliprelay.{k}={str(v).lower() if isinstance(v,bool) else v}']
                    assert args == expected
            print(Path(shell).name, name, 'OK')
