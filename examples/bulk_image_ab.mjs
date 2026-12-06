/**
 * Multi-Model Image A/B Comparison (GPT Image 2 vs Nano Banana Pro vs Seedream 5.5)
 * Runs the same prompt across all three models using a single Brioi API key.
 *
 * Comparison guide: https://brioi.com/en/vs/nano-banana-vs-midjourney-vs-seedream/
 */

const BASE_URL = (process.env.BRIOI_BASE_URL || 'https://vip.brioi.com/v1').replace(/\/$/, '')
const API_KEY = process.env.BRIOI_API_KEY
if (!API_KEY) throw new Error('Set BRIOI_API_KEY in your environment first.')

const MODELS = ['gpt-image-2', 'nano-banana-pro', 'seedream-5.5']
const PROMPT =
  'Minimalist studio photograph of a matte ceramic pour-over coffee dripper on warm linen, crisp label reading "BRIOI ROAST", soft morning side lighting'

async function runModel(model) {
  const t0 = Date.now()
  const res = await fetch(`${BASE_URL}/images/generations`, {
    method: 'POST',
    headers: {
      Authorization: `Bearer ${API_KEY}`,
      'Content-Type': 'application/json'
    },
    body: JSON.stringify({ model, prompt: PROMPT, size: '1024x1024' })
  })
  const data = await res.json()
  return {
    model,
    status: res.status,
    elapsedMs: Date.now() - t0,
    url: data?.data?.[0]?.url || (data?.data?.[0]?.b64_json ? '[base64 image]' : null),
    error: res.ok ? null : data
  }
}

const results = await Promise.all(MODELS.map(runModel))
console.table(results.map(({ model, status, elapsedMs, url }) => ({ model, status, elapsedMs, url })))
