import test from 'node:test'
import assert from 'node:assert/strict'
import { readFileSync } from 'node:fs'
import vm from 'node:vm'
import { parse, compileScript } from '@vue/compiler-sfc'
import * as vue from 'vue'
import ts from 'typescript'

function formHarness(fetchImpl, prepare = async () => {}) {
  const calls = []
  const actions = []
  const source = readFileSync(new URL('../app/components/sections/ContactJourneySection.vue', import.meta.url), 'utf8')
  const { descriptor } = parse(source)
  const script = compileScript(descriptor, { id: 'contact-form-test' }).content
  const js = ts.transpileModule(script, { compilerOptions: { module: ts.ModuleKind.CommonJS, target: ts.ScriptTarget.ES2022 } }).outputText
  const phase = vue.ref('idle')
  const transmit = Object.fromEntries(['encryptSubStep','sessionId','operatorCipher','addressCipher','cipherLines','aesBlocks','keyIv','keySession','keyProgress','payloadHash','hashProgress','transmitProgress','transmitHop','encryptProgress','telemetry'].map(key => [key, vue.ref('')]))
  Object.assign(transmit, {
    phase,
    runPreparePhase: async () => { phase.value = 'prepare'; await prepare() },
    runEncryptPhase: async () => { phase.value = 'encrypt' },
    runHashPhase: async () => { phase.value = 'hash' },
    runTransmitPhase: async () => { phase.value = 'transmit' },
    reset: () => { phase.value = 'idle' },
  })
  const sandbox = {
    ...vue, exports: {},
    onMounted() {}, onBeforeUnmount() {},
    setTimeout: callback => { callback(); return 1 }, clearTimeout() {},
    useContactTransmitAnimation: () => transmit,
    require: name => name === 'vue' ? vue : name.includes('projectPricing') ? { PROJECT_PRICING: { types: { business: {} } } } : name.includes('i18n') ? { localeList: value => value || [], resolveLocaleMessage: value => value || '' } : {},
    useSectionTranslations: () => ({ t: key => key, tm: () => [], rt: value => value }),
    useRoute: () => ({ query: { package: 'business' } }),
    useLocalePath: () => path => path,
    useSiteAttribution: () => ({ attribution: vue.ref({ source: 'test-source', campaign: 'test-campaign' }) }),
    trackSiteAction: action => actions.push(action),
    $fetch: (url, options) => { calls.push({ url, ...options, body: { ...options.body } }); return fetchImpl() },
  }
  vm.runInNewContext(js, sandbox)
  const form = sandbox.exports.default.setup({}, { expose() {} })
  form.formRef.value = { reportValidity: () => true }
  Object.assign(form.form, { name: 'Tester', email: 'test@example.test', message: 'A website please' })
  return { form, calls, actions }
}

test('restored send sequence runs before request, blocks duplicates and keeps success visible', async () => {
  let finish
  let prepareDone
  const h = formHarness(() => new Promise(resolve => { finish = resolve }), () => new Promise(resolve => { prepareDone = resolve }))
  h.form.token.value = 'test-token'
  const first = h.form.submitForm()
  assert.equal(h.calls.length, 0, 'request waits for the restored animation sequence')
  await h.form.submitForm()
  assert.equal(h.calls.length, 0)
  prepareDone()
  for (let i = 0; i < 12; i++) await Promise.resolve()
  assert.equal(h.calls.length, 1)
  assert.equal(h.calls[0].body.package, 'business')
  assert.equal(h.calls[0].body.source, 'test-source')
  await h.form.submitForm()
  assert.equal(h.calls.length, 1)
  finish({ success: true })
  await first
  assert.equal(h.form.status.value, 'success')
  await h.form.submitForm()
  assert.equal(h.calls.length, 1)
})

test('failed submission keeps entered values available for retry', async () => {
  const h = formHarness(async () => { throw new Error('Network unavailable') })
  h.form.token.value = 'test-token'
  await h.form.submitForm()
  assert.equal(h.form.status.value, 'error')
  assert.equal(h.form.form.name, 'Tester')
  assert.equal(h.form.form.message, 'A website please')
  assert.ok(h.actions.includes('contact_send_error'))
})

test('no token shows spam check and sends nothing until verification', async () => {
  const h = formHarness(async () => ({ success: true }))
  await h.form.submitForm()
  assert.equal(h.calls.length, 0)
  assert.equal(h.form.captchaOpen.value, true)
  assert.equal(h.form.pendingSubmit.value, true)
  h.form.token.value = 'test-token'
  await vue.nextTick()
  for (let i = 0; i < 12; i++) await Promise.resolve()
  assert.equal(h.calls.length, 1)
})

test('invalid browser form cannot auto-send after token arrives', async () => {
  const h = formHarness(async () => ({ success: true }))
  await h.form.submitForm()
  h.form.formRef.value.reportValidity = () => false
  h.form.token.value = 'test-token'
  await vue.nextTick()
  assert.equal(h.calls.length, 0)
})
