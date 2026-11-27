import test from 'node:test'
import assert from 'node:assert/strict'
import { readFileSync } from 'node:fs'
import vm from 'node:vm'
import ts from 'typescript'

const source = readFileSync(new URL('../shared/utils/siteLocale.ts', import.meta.url), 'utf8')
const sandbox = { exports: {} }
vm.runInNewContext(ts.transpileModule(source, { compilerOptions: { module: ts.ModuleKind.CommonJS, target: ts.ScriptTarget.ES2022 } }).outputText, sandbox)
const { countryLocale, resolveSiteLocale, localizedPagePath } = sandbox.exports

test('Netherlands and Belgium default to Dutch, including lowercase country codes', () => {
  for (const country of ['NL', 'BE', 'nl', ' be ']) assert.equal(countryLocale(country), 'nl')
})
test('other countries and missing location default to English regardless of browser language', () => {
  for (const country of ['DE', 'US', 'FR', '', null, undefined, 'XX']) assert.equal(countryLocale(country), 'en')
})
test('a saved manual choice wins over location', () => {
  assert.equal(resolveSiteLocale(undefined, 'en', 'NL'), 'en')
  assert.equal(resolveSiteLocale(undefined, 'nl', 'US'), 'nl')
})
test('explicit language URLs are stable for visitors and crawlers', () => {
  assert.equal(resolveSiteLocale('nl', 'en', 'US'), 'nl')
  assert.equal(resolveSiteLocale('en', 'nl', 'BE'), 'en')
})
test('unsupported and non-string query/cookie values cannot select a language', () => {
  assert.equal(resolveSiteLocale(['nl'], 'fr', 'BE'), 'nl')
  assert.equal(resolveSiteLocale('__proto__', {}, 'DE'), 'en')
})
test('canonical language URLs omit transient campaign, estimator and fragment parameters', () => {
  assert.equal(localizedPagePath('/contact?package=business#form', 'nl'), '/contact?lang=nl')
  assert.equal(localizedPagePath('/website-laten-maken-berghem', 'en'), '/website-laten-maken-berghem?lang=en')
})
