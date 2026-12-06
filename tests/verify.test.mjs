import test from 'node:test'
import assert from 'node:assert/strict'
import { verify } from '../scripts/verify-connection.mjs'

const models = () => Response.json({ data: [{ id: 'claude-sonnet-5-5' }] })

test('only lists models and counts a short message', async () => {
  const calls = []
  await verify('dummy', async (url, init) => {
    calls.push([url, init])
    return calls.length === 1 ? models() : Response.json({ input_tokens: 2 })
  })
  assert.deepEqual(calls.map(([url, i]) => [i.method, url]), [
    ['GET', 'https://cliprelayai.com/v1/models'],
    ['POST', 'https://cliprelayai.com/v1/messages/count_tokens']
  ])
  for (const [, i] of calls) {
    assert.equal(i.headers.Authorization, 'Bearer dummy')
    assert.equal(i.redirect, 'error')
  }
  assert.equal(JSON.parse(calls[1][1].body).model, 'claude-sonnet-5-5')
})

test('missing key prevents requests', async () => {
  await assert.rejects(verify('', () => assert.fail()), /Set CLIPRELAY/)
})
test('HTTP errors suppress response bodies', async () => {
  await assert.rejects(verify('dummy', () => new Response('dummy', {status:401})),
    { message: 'models returned HTTP 401' })
})
test('HTML and missing token counts fail', async () => {
  await assert.rejects(verify('dummy', () => new Response('<html>')), /unexpected/)
  await assert.rejects(verify('dummy', models), /count_tokens returned an unexpected/)
})
test('network errors suppress details', async () => {
  await assert.rejects(verify('dummy', () => { throw Error('dummy') }),
    { message: 'models failed. Check network, TLS and redirects.' })
})
