export function luminance(hex: string): number {
  const h = hex.replace('#', '')
  const [r, g, b] = [0, 2, 4].map((i) => parseInt(h.slice(i, i + 2), 16) / 255).map((c) => (c <= 0.03928 ? c / 12.92 : ((c + 0.055) / 1.055) ** 2.4))
  return 0.2126 * r + 0.7152 * g + 0.0722 * b
}
export function ratio(a: string, b: string): number {
  const [hi, lo] = [luminance(a), luminance(b)].sort((x, y) => y - x)
  return (hi + 0.05) / (lo + 0.05)
}
export type Pair = { label: string; fg: string; bg: string; min: number }
export const PAIRS: Pair[] = [
  { label: 'Text on background', fg: 'text', bg: 'bg', min: 4.5 },
  { label: 'Text on surface', fg: 'text', bg: 'surface', min: 4.5 },
  { label: 'Muted text on background', fg: 'muted', bg: 'bg', min: 4.5 },
  { label: 'Muted text on surface', fg: 'muted', bg: 'surface', min: 4.5 },
  { label: 'Primary (links) on background', fg: 'primary', bg: 'bg', min: 4.5 },
  { label: 'Primary (links) on surface', fg: 'primary', bg: 'surface', min: 4.5 },
  { label: 'Button text on button', fg: 'buttonText', bg: 'button', min: 4.5 },
  { label: 'Button against background (UI)', fg: 'button', bg: 'bg', min: 3 },
  { label: 'Accent text on accent', fg: 'accentText', bg: 'accent', min: 4.5 },
  { label: 'Border against background (UI)', fg: 'border', bg: 'bg', min: 3 },
  { label: 'Focus ring against background (UI)', fg: 'focus', bg: 'bg', min: 3 },
  { label: 'Focus ring against surface (UI)', fg: 'focus', bg: 'surface', min: 3 },
  { label: 'Error text on surface', fg: 'danger', bg: 'surface', min: 4.5 },
  { label: 'Success text on surface', fg: 'success', bg: 'surface', min: 4.5 },
]
