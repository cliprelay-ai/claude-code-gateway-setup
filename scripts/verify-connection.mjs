import { pathToFileURL } from 'node:url'

export async function verify(key, request = fetch) {
  if (!key?.trim()) throw new Error('Set CLIPRELAY_API_KEY first.')
  async function check(path, init, valid) {
    let response
    try {
      response = await request('https://cliprelayai.com/v1/' + path, {
        ...init, redirect: 'error', signal: AbortSignal.timeout(15000),
        headers: { Authorization: 'Bearer ' + key, ...init.headers }
      })
    } catch {
      throw new Error(path + ' failed. Check network, TLS and redirects.')
    }
    if (!response.ok) throw new Error(path + ' returned HTTP ' + response.status)
    const data = await response.json().catch(() => null)
    if (!valid(data)) throw new Error(path + ' returned an unexpected response.')
  }
  await check('models', { method: 'GET' },
    x => Array.isArray(x?.data) && x.data.some(m => typeof m?.id === 'string'))
  await check('messages/count_tokens', {
    method: 'POST',
    headers: { 'anthropic-version': '2023-06-01', 'content-type': 'application/json' },
    body: JSON.stringify({ model: 'claude-sonnet-5-5', messages: [{ role: 'user', content: 'Hi' }] })
  }, x => Number.isSafeInteger(x?.input_tokens) && x.input_tokens > 0)
}

if (process.argv[1] && import.meta.url === pathToFileURL(process.argv[1]).href) {
  try {
    await verify(process.env.CLIPRELAY_API_KEY)
    console.log('Model list and token count OK. No generation requested.')
  } catch (error) {
    console.error(error.message)
    process.exitCode = 1
  }
}
