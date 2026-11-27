import test from 'node:test'
import assert from 'node:assert/strict'
import { readFileSync } from 'node:fs'
import vm from 'node:vm'
import ts from 'typescript'

// Run the actual Nuxt handler with provider and runtime boundaries replaced.
// No email, CAPTCHA request or production statistics are sent by these tests.
function contactHarness(overrides = {}) {
  const sent = []
  const events = []
  const config = {
    resendApiKey: 'test-key', contactTurnstileSecretKey: 'test-secret',
    public: { siteUrl: 'https://www.cpwd.nl' },
  }
  const body = { name: 'Test person', email: 'person@example.test', message: 'Website enquiry', turnstileToken: 'test-token', package: 'business', source: 'linkedin', campaign: 'services' }
  const sandbox = {
    exports: {},
    require: name => {
      assert.equal(name, 'resend')
      return { Resend: class { emails = { send: async mail => { sent.push(mail); return overrides.providerResult || { error: null } } } } }
    },
    defineEventHandler: handler => handler,
    useRuntimeConfig: () => ({ ...config, ...overrides.config }),
    readBody: async () => overrides.body ?? body,
    createError: data => Object.assign(new Error(data.statusMessage), data),
    $fetch: async () => overrides.captchaResult || { success: true, action: 'contact', hostname: 'www.cpwd.nl' },
    normalizeStatsSource: value => typeof value === 'string' && /^[a-z0-9.-]+$/.test(value) ? value : null,
    normalizeStatsCampaign: value => typeof value === 'string' && /^[a-z0-9-]+$/.test(value) ? value : null,
    recordSiteEvent: async (...args) => { events.push(args) },
    console: { error() {}, warn() {}, info() {} }, URL,
  }
  const source = readFileSync(new URL(`../server/api/${overrides.route || 'contact'}.post.ts`, import.meta.url), 'utf8').replaceAll('import.meta.dev', 'false')
  const js = ts.transpileModule(source, { compilerOptions: { module: ts.ModuleKind.CommonJS, target: ts.ScriptTarget.ES2022 } }).outputText
  vm.runInNewContext(js, sandbox)
  return { run: () => sandbox.exports.default({}), body, sent, events }
}

test('valid enquiry sends selected package and source, counts only accepted mail', async () => {
  const h = contactHarness()
  assert.equal((await h.run()).success, true)
  assert.equal(h.sent.length, 1)
  assert.match(h.sent[0].html, /Bedrijfswebsite/)
  assert.match(h.sent[0].html, /linkedin/)
  assert.equal(h.events.length, 1)
  assert.equal(h.events[0][0], 'contact')
})

test('rejected spam check sends no email and records no lead', async () => {
  const h = contactHarness({ captchaResult: { success: false } })
  await assert.rejects(h.run, e => e.statusCode === 400 && e.data.code === 'captcha')
  assert.equal(h.sent.length, 0)
  assert.equal(h.events.length, 0)
})

test('hostname mismatch cannot bypass spam check', async () => {
  const h = contactHarness({ captchaResult: { success: true, action: 'contact', hostname: 'other.example' } })
  await assert.rejects(h.run, e => e.statusCode === 400)
  assert.equal(h.sent.length, 0)
})

test('provider failure is not counted as successful enquiry', async () => {
  const h = contactHarness({ providerResult: { error: { message: 'Mail unavailable' } } })
  await assert.rejects(h.run, e => e.statusCode === 502)
  assert.equal(h.events.length, 0)
})

test('missing production mail configuration is an error, not success', async () => {
  const h = contactHarness({ config: { resendApiKey: '' } })
  await assert.rejects(h.run, e => e.statusCode === 503)
  assert.equal(h.sent.length, 0)
  assert.equal(h.events.length, 0)
})

test('invalid field types and oversized messages never reach mail provider', async () => {
  for (const change of [{ name: {} }, { message: 'x'.repeat(5001) }, { email: 'invalid' }]) {
    const h = contactHarness()
    Object.assign(h.body, change)
    await assert.rejects(h.run, e => e.statusCode === 400)
    assert.equal(h.sent.length, 0)
  }
})

test('untrusted package and HTML input are not rendered as executable content', async () => {
  const h = contactHarness()
  h.body.name = '<script>alert(1)</script>'
  h.body.message = '<img src=x onerror=alert(1)>'
  h.body.package = '__proto__'
  await h.run()
  assert.doesNotMatch(h.sent[0].html, /<script>|<img/)
  assert.match(h.sent[0].html, /&lt;img/)
  assert.match(h.sent[0].html, /Interesse:<\/strong> -/)
})

function estimateHarness(overrides = {}) {
  return contactHarness({
    route: 'project-estimate',
    body: { name: 'Tester', email: 'test@example.test', message: 'Website configuration', estimate: { projectCode: 'CPWD-TEST' }, source: 'linkedin', campaign: 'services' },
    ...overrides,
  })
}

test('planner enquiry includes attribution and counts provider acceptance', async () => {
  const h = estimateHarness()
  await h.run()
  assert.equal(h.sent.length, 1)
  assert.match(h.sent[0].html, /linkedin/)
  assert.equal(h.events[0][0], 'estimate')
})

test('planner provider failure is never counted as a lead', async () => {
  const h = estimateHarness({ providerResult: { error: { message: 'Unavailable' } } })
  await assert.rejects(h.run, e => e.statusCode === 502)
  assert.equal(h.events.length, 0)
})

test('planner malformed input returns validation error rather than crashing', async () => {
  const h = estimateHarness({ body: { name: {}, email: 'test@example.test' } })
  await assert.rejects(h.run, e => e.statusCode === 400)
  assert.equal(h.sent.length, 0)
})
