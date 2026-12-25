#!/usr/bin/env node
// Estimate monthly AI API spend and per-key caps from Brioi's public price feed.
// Usage: node examples/team_budget.mjs examples/plans/departments.json [--file data.json] [--headroom 1.2]
import { readFileSync } from 'node:fs'

const args = process.argv.slice(2)
if (!args[0] || args[0].startsWith('--')) {
  console.error('Usage: node examples/team_budget.mjs <plan.json> [--file data.json] [--headroom 1.2]')
  process.exit(1)
}
const opt = (flag, fallback) => { const i = args.indexOf(flag); return i > -1 ? args[i + 1] : fallback }
const plan = JSON.parse(readFileSync(args[0], 'utf8'))
const headroom = Number(opt('--headroom', 1.2))
const feed = opt('--file')
  ? JSON.parse(readFileSync(opt('--file'), 'utf8'))
  : await (await fetch('https://brioi.com/en/pricing/data.json')).json()
const byId = new Map(feed.models.map((m) => [m.id, m]))

const cost = (m, u) => {
  if (m.billing === 'per_million_tokens') {
    return (u.inputM ?? 0) * m.inputPer1MTokensUsd + (u.outputM ?? 0) * m.outputPer1MTokensUsd
  }
  if (m.billing === 'per_second') {
    const rate = m.perSecondUsd?.[u.resolution] ?? m.startingRateUsd
    if (rate == null) throw new Error(`missing per-second rate for ${m.id}`)
    return (u.seconds ?? 0) * rate
  }
  if (m.billing === 'per_call') {
    const rate = m.perCallUsd ?? m.startingRateUsd
    if (rate == null) throw new Error(`missing per-call rate for ${m.id}`)
    return (u.calls ?? 0) * rate
  }
  throw new Error(`unsupported billing ${m.billing} for ${m.id}`)
}

let total = 0
console.log(`Starting rates as of ${feed.asOfDate}, USD (headroom ${headroom}x)`)
for (const [team, lines] of Object.entries(plan)) {
  let sub = 0
  for (const u of lines) {
    const m = byId.get(u.model)
    if (!m) throw new Error(`model not in feed: ${u.model}`)
    sub += cost(m, u)
  }
  total += sub
  console.log(`${team.padEnd(14)} $${sub.toFixed(2).padStart(9)}   key cap $${(sub * headroom).toFixed(2)}`)
}
console.log(`${'total'.padEnd(14)} $${total.toFixed(2).padStart(9)}`)
