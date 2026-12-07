/** Fills {name}-style placeholders. A missing value is left visible as {name} so it shows up in testing, never as "undefined". */
export function fmt(template: string, values: Record<string, string | number> = {}): string {
  return template.replace(/\{(\w+)\}/g, (whole, key: string) => (key in values ? String(values[key]) : whole))
}
