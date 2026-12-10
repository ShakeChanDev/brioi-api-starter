/**
 * Multi-Model Async Image A/B Comparison (GPT Image 2 vs Nano Banana Pro vs Seedream 5.5)
 * Runs the same prompt across all three models in parallel using a single Brioi API key
 * via the unified async endpoint (/v1/images/async/generations).
 *
 * For synchronous Nano Banana 3 (1K–8K) on Gemini generateContent, see examples/nano_banana_3_8k.py.
 * Comparison guide: https://brioi.com/en/vs/nano-banana-3-vs-gpt-image-2-vs-seedream-5-5/?from=github
 */

const BASE_URL = (process.env.BRIOI_BASE_URL || 'https://vip.brioi.com/v1').replace(/\/$/, '')
const API_KEY = process.env.BRIOI_API_KEY
if (!API_KEY) throw new Error('Set BRIOI_API_KEY in your environment first.')

const MODELS = ['gpt-image-2', 'nano-banana-pro', 'seedream-5.5']
const PROMPT =
  'Minimalist studio photograph of a matte ceramic pour-over coffee dripper on warm linen, crisp label reading "BRIOI ROAST", soft morning side lighting'

const sleep = (ms) => new Promise((r) => setTimeout(r, ms))

async function runModel(model) {
  const t0 = Date.now()
  const headers = {
    Authorization: `Bearer ${API_KEY}`,
    'Content-Type': 'application/json'
  }
  const createRes = await fetch(`${BASE_URL}/images/async/generations`, {
    method: 'POST',
    headers,
    body: JSON.stringify({ model, prompt: PROMPT, aspect_ratio: '1:1' })
  })
  const created = await createRes.json()
  if (!createRes.ok) {
    return { model, status: createRes.status, elapsedMs: Date.now() - t0, url: null, error: created }
  }
  const taskId = created?.task_id || created?.id
  if (!taskId) {
    return {
      model,
      status: createRes.status,
      elapsedMs: Date.now() - t0,
      url: created?.images?.[0]?.url || created?.data?.[0]?.url || null,
      error: null
    }
  }

  for (let i = 0; i < 45; i++) {
    await sleep(4000)
    const pollRes = await fetch(`${BASE_URL}/images/async/generations/${taskId}`, { headers })
    const state = await pollRes.json()
    const st = String(state?.status || '').toLowerCase()
    if (['completed', 'succeeded', 'success'].includes(st)) {
      return {
        model,
        status: 'completed',
        elapsedMs: Date.now() - t0,
        url: state?.images?.[0]?.url || state?.data?.[0]?.url || null,
        error: null
      }
    }
    if (['failed', 'error', 'canceled'].includes(st)) {
      return { model, status: st, elapsedMs: Date.now() - t0, url: null, error: state }
    }
  }
  return { model, status: 'timeout', elapsedMs: Date.now() - t0, url: null, error: 'Polling timed out' }
}

const results = await Promise.all(MODELS.map(runModel))
console.table(results.map(({ model, status, elapsedMs, url }) => ({ model, status, elapsedMs, url })))
