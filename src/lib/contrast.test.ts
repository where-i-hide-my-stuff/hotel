import { describe, expect, it } from 'vitest'
import tokens from '../styles/tokens.json'
import { PAIRS, ratio } from './contrast'

type Theme = Record<string, string>
describe('theme contrast (WCAG 2.2 AA)', () => {
  for (const [name, theme] of Object.entries(tokens.themes) as [string, Theme][]) {
    for (const p of PAIRS) {
      it(`${name}: ${p.label} >= ${p.min}`, () => {
        expect(ratio(theme[p.fg], theme[p.bg])).toBeGreaterThanOrEqual(p.min)
      })
    }
  }
  it('has at most 6 themes', () => {
    expect(Object.keys(tokens.themes).length).toBeLessThanOrEqual(6)
  })
})
