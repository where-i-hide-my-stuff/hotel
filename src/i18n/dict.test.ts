import { describe, expect, it } from 'vitest'
import { ar, en } from './dict'
import { fmt } from './format'

type Tree = { [k: string]: string | Tree }
function leaves(obj: Tree, prefix = ''): Record<string, string> {
  const out: Record<string, string> = {}
  for (const [k, v] of Object.entries(obj)) {
    if (typeof v === 'string') out[prefix + k] = v
    else Object.assign(out, leaves(v, `${prefix}${k}.`))
  }
  return out
}
const E = leaves(en as unknown as Tree)
const A = leaves(ar as unknown as Tree)
const placeholders = (s: string) => (s.match(/\{\w+\}/g) ?? []).sort().join(',')

describe('copy deck', () => {
  it('has the same keys in English and Arabic', () => {
    expect(Object.keys(A).sort()).toEqual(Object.keys(E).sort())
  })
  it('keeps the same placeholders in both languages', () => {
    for (const key of Object.keys(E)) expect(placeholders(A[key]), key).toBe(placeholders(E[key]))
  })
  it('has no empty strings', () => {
    for (const [k, v] of Object.entries({ ...E })) expect(v.trim().length, k).toBeGreaterThan(0)
    for (const [k, v] of Object.entries({ ...A })) expect(v.trim().length, k).toBeGreaterThan(0)
  })
  it('never claims a booking is confirmed, sent or paid', () => {
    const banned = /\b(booking (is )?confirmed|you are booked|payment received|request (was |has been )sent|we have received)\b/i
    for (const [k, v] of Object.entries(E)) expect(v, k).not.toMatch(banned)
  })
  it('keeps the honest "not a booking" line on the confirmation', () => {
    expect(en.book.confirmation.body).toMatch(/not a booking/i)
  })
})

describe('fmt', () => {
  it('fills placeholders', () => expect(fmt('Sleeps {n}', { n: 3 })).toBe('Sleeps 3'))
  it('leaves a missing value visible', () => expect(fmt('Hi {name}')).toBe('Hi {name}'))
})
