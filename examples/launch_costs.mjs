// Run with Node.js 20+. No credentials or dependencies. Makes one public GET
// with --live, or reads a saved catalog with --file. Never submits a generation.
import { readFile } from 'node:fs/promises'
import { pathToFileURL } from 'node:url'

export const source = 'https://brioi.com/pricing/data.json'
const money = value => {
  if (!Number.isFinite(value) || value <= 0) throw new Error('Missing or invalid public price')
  return Number(value.toFixed(12))
}
const requireRule = (valid, rule) => {
  if (!valid) throw new Error('Check catalog before quoting ' + rule)
}

// Each row describes one workload. Only public model IDs and counts are shared.
export function examples(catalog, currency = 'USD') {
  requireRule(catalog?.schemaVersion === '1.1' && Array.isArray(catalog.models) &&
    /^\d{4}-\d{2}-\d{2}T[\d:.]+Z$/.test(catalog.syncedAt ?? '') &&
    Number.isFinite(Date.parse(catalog.syncedAt)), 'schema or timestamp')
  requireRule(['USD', 'CNY'].includes(currency), 'currency')
  const [suffix, language] = currency === 'USD' ? ['Usd', 'En'] : ['Cny', 'Zh']
  const prefix = currency === 'USD' ? '/en/models/' : '/models/'
  const rows = []
  const get = (id, billing) => {
    const found = catalog.models.filter(row => row.id === id)
    requireRule(found.length === 1 && found[0].billing === billing, id)
    return found[0]
  }
  const price = (row, key) => money(row?.[key + suffix])
  function quote(model, slug, workload, amounts, fragment, variant = false) {
    const link = new URL(prefix + slug + '/', source)
    const canonical = link.href
    // The family default has a bare catalog URL. Pin all image variants so a
    // future change of the default cannot silently change a saved comparison.
    if (variant) link.searchParams.set('model', model.id)
    requireRule([canonical, link.href].includes(model['modelPage' + language]), model.id + ' calculator')
    link.searchParams.set('from', 'starter')
    link.hash = fragment
    const totals = Object.fromEntries(Object.entries(amounts).map(([k, v]) => [k, money(v)]))
    rows.push({ model: model.id, workload, totals, calculator: link.href })
  }

  // The long tier applies to the whole request. Cached tokens are part of input.
  const text = get('gpt-6.3-astra', 'per_million_tokens')
  const long = text.longContext
  requireRule(long?.aboveInputTokens === 272000 && long.appliesTo === 'entire_request', text.id)
  for (const [input, cached] of [[272000, 0], [272001, 0], [300000, 250000]]) {
    const output = 4000
    const tier = input > long.aboveInputTokens ? long : text
    const total = ((input - cached) * price(tier, 'inputPer1MTokens') +
      cached * price(tier, 'cacheReadPer1MTokens') + output * price(tier, 'outputPer1MTokens')) / 1e6
    quote(text, 'gpt-6-3-astra', { input, cached, output }, { total },
      `token-cost-${input}-${cached}-${output}`)
  }

  // A selected retake is a second full generation. Only those clips end at 768p.
  const h3 = get('minimax-h3-max-turbo', 'per_second')
  const rates = h3['perSecond' + suffix]
  for (const [seconds, clips, retakes] of [[6, 10, 2], [6, 10, 4], [5, 24, 12]]) {
    const drafts = seconds * clips * money(rates?.['480p'])
    const direct = seconds * clips * money(rates?.['768p'])
    const mixed = drafts + seconds * retakes * rates['768p']
    quote(h3, h3.id, { seconds, clips, retakes }, { drafts, mixed, direct },
      `batch-cost-${seconds}-${clips}-${retakes}`)
  }

  // One still per request. The output floor and image cap apply before batching.
  for (const version of ['2.5', '2.6']) {
    for (const style of ['flare', 'sunburst']) {
      const image = get(`gpt-image-${version}-${style}`, 'capped_image_tokens')
      const rate = image['ratesPer1MTokens' + suffix]
      const floor = image.minimumOutputTokensPerRequest
      const cap = price(image, 'capPerImage')
      const base = price(image, 'outputFloorPerRequest')
      requireRule(Number.isSafeInteger(floor) && floor > 0 &&
        money(floor * money(rate?.output) / 1e6) === base && cap >= base, image.id)
      for (const output of [3000, 6000]) {
        const input = 100, requests = 1000
        const uncapped = (input * money(rate.textInput) + Math.max(output, floor) * rate.output) / 1e6
        quote(image, 'gpt-image-' + version.replace('.', '-'),
          { input, imageInput: 0, cached: 0, output, requests },
          { total: Math.min(uncapped, cap) * requests, maximum: cap * requests },
          `image-cost-${input}-0-0-${output}-${requests}`, true)
      }
    }
  }

  // A video reference selects a rate. Its length is not added to the output.
  const magi = get('magi-2', 'per_second')
  requireRule(magi.referenceRateBasedOn === 'requested_output_seconds' &&
    magi.textOnlySupported === true && Array.isArray(magi.publicRates), magi.id)
  for (const video of [false, true]) {
    const seconds = 10
    const totals = {}
    for (const name of ['MAGI', 'MAGI | Official']) {
      const plans = magi.publicRates.filter(plan => plan.group === name)
      requireRule(plans.length === 1, name)
      const base = price(plans[0], 'perSecond')
      const withVideo = price(plans[0], 'withVideoPerSecond')
      requireRule(money(base * money(magi.referenceVideoMultiplier)) === withVideo, name)
      totals[name] = seconds * (video ? withVideo : base)
    }
    quote(magi, magi.id, { seconds, video }, totals,
      `magi-cost-${video ? 'video' : 'standard'}-${seconds}-1`)
  }
  return { source, syncedAt: catalog.syncedAt, currency, rows }
}

async function run(args) {
  const currency = args.includes('--cny') ? 'CNY' : 'USD'
  const positional = args.filter(x => x !== '--json' && x !== '--cny')
  let data
  if (positional.length === 1 && positional[0] === '--live') {
    const result = await fetch(source, { redirect: 'error', signal: AbortSignal.timeout(15000) })
    if (!result.ok) throw new Error('Pricing endpoint returned HTTP ' + result.status)
    data = await result.json()
  } else if (positional.length === 2 && positional[0] === '--file' && !positional[1].startsWith('-')) {
    data = JSON.parse(await readFile(positional[1], 'utf8'))
  } else throw new Error('Usage: node launch_costs.mjs (--live | --file data.json) [--cny] [--json]')
  const result = examples(data, currency)
  if (args.includes('--json')) return console.log(JSON.stringify(result, null, 2))
  console.log('Brioi starting rates and named groups ·', result.currency, '·', result.syncedAt)
  console.log('Source', result.source)
  for (const row of result.rows) {
    console.log('\n', row.model, row.workload)
    console.log(row.totals)
    console.log(row.calculator)
  }
}

if (process.argv[1] && import.meta.url === pathToFileURL(process.argv[1]).href) {
  run(process.argv.slice(2)).catch(err => {
    console.error(err instanceof SyntaxError ? 'Invalid catalog JSON' : err.message)
    process.exitCode = 1
  })
}
