# RunTwice Design Language v1.0.0 — Verification Instrument

RunTwice unifies **how verification evidence is read** across independent tools. Every page pairs calm **Editorial Paper** prose with a high-contrast **Dark Evidence Console** (`<figure>`) showing concrete, paired proof (*Once to reproduce. Twice to verify.*).

This repository holds the canonical specification and `tokens.json` snapshot. Individual tool repositories copy only the CSS variables and assets they need—zero shared runtime, zero npm build step, zero cross-repo coupling.

## 1. Principles

- **Evidence over decoration**: Lead with a real command, paired before/after or weak/strong output, and an honest statement of what passing *does not* prove.
- **Zero-framework durability**: Pure semantic HTML, vanilla CSS, and minimal progressive JS. Every page must work completely with JavaScript disabled, load fast with zero third-party CDNs, and meet WCAG AA contrast (`>= 4.5:1`).
- **Accessibility & precision**: Limit prose measure to `65ch`, render counts/metrics with `font-variant-numeric: tabular-nums`, keep console text selectable, and wrap wide tables in `.table-scroll` (`overflow-x: auto`) for narrow screens.

## 2. Theme Modes

- **Light default (`Editorial Paper`)**: `#fcfdfc` canvas with `#0f172a` Dark Evidence Console. READMEs, social preview cards, and brand banners always use this signature light-paper + dark-console pairing.
- **Automatic dark mode (`prefers-color-scheme: dark`)**: `#080e1a` deeper page canvas with an elevated `#0f172a` console framed by `#263449` border so instrument hierarchy stays crisp without a manual theme switcher.
- Header logos switch automatically via `<picture><source media="(prefers-color-scheme: dark)" srcset="logo-dark.svg"><img src="logo-light.svg"></picture>`.

## 3. Color System & Separation of Concerns

Color roles are strictly separated so product accents never collide with verdict semantics (for example, `racepin`'s orange identity never masquerades as a failure state).

### Base Surfaces & Ink

| Token | Light | Dark | Role |
| --- | --- | --- | --- |
| `--rt-bg` | `#fcfdfc` | `#080e1a` | Page canvas |
| `--rt-surface` | `#edf3f3` | `#0f1a2d` | Code blocks & subtle panels |
| `--rt-surface-border` | `#d9e2e7` | `#243247` | Code block / card borders |
| `--rt-ink` | `#0f172a` | `#f1f5f9` | Headings, strong text, wordmarks |
| `--rt-body` | `#405066` | `#cbd5e1` | Body prose |
| `--rt-line` | `#d9e2e7` | `#1e293b` | Hairline dividers |
| `--rt-console` | `#0f172a` | `#0f172a` | Dark Evidence Console surface |
| `--rt-console-line` | `#263449` | `#263449` | Console border & table rules |
| `--rt-console-ink` | `#f4f8ff` | `#f4f8ff` | Primary console text |
| `--rt-console-muted` | `#bdcfe4` | `#bdcfe4` | Console labels & captions |

### Interactive Primary (Universal across ALL tools)

| Token | Light | Dark | Role |
| --- | --- | --- | --- |
| `--rt-accent` | `#006b5b` | `#34d399` | Links, inline code, CTA hover, `.lang-menu`, external arrows |
| `--rt-accent-hover` | `#004d42` | `#6ee7b7` | Link hover state |
| `--rt-accent-tint` | `#e6f2ef` | `#113034` | Active dropdown item & subtle highlight |
| `--rt-focus` | `#168bd0` | `#38bdf8` | Keyboard `:focus-visible` outline |

### Product Identity (Logo mark, eyebrow accent bar, OG card strip ONLY)

Never use `--rt-product` for links, buttons, focus rings, or verdict badges.

| Tool | Light (`--rt-product`) | Dark (`--rt-product`) | Mark |
| --- | --- | --- | --- |
| `runtwice` | `#006b5b` | `#34d399` | `>>` double chevron |
| `racepin` | `#ea580c` | `#fb923c` | Pin on rendezvous barrier |
| `subsim` | `#0369a1` | `#38bdf8` | 2×2 deterministic grid |

### Universal Verdict Semantics (Always paired with text or symbol)

| Meaning | On Console (dark) | On Paper (light) | Notes |
| --- | --- | --- | --- |
| Pass / Killed / Verified | `#34d399` | `#006b5b` | State scope clearly (e.g. `killed` = mutation caught; `verified` = replay matched) |
| Fail / Bug / Survived | `#fb923c` | `#c2410c` | `survived` means the test missed a mutation—do not claim a product bug |
| Signal / Replay / Info | `#38bdf8` | `#0369a1` | Deterministic replay metadata, trace hashes, or triggered windows |

## 4. Iconography & Wordmarks

- **Organization emblem (`RunTwice/.github`)**: **Solid Twin Blades** — two architectural flat-cut forward chevrons inside a rounded `#0f172a` badge (left `#38bdf8` blade = reproduce once, right `#34d399` blade = verify twice). Clean 2-primitive geometry that stays razor-sharp down to `16px`.
- **Tool icons**: `48×48` rounded square (`rx="12"`, fill `#0f172a`) with bold geometric strokes. Each repo also ships a simplified `64×64` `docs/favicon.svg` legible at `16px`.
- **Wordmarks**: Product names preserve exact casing (`RunTwice`, `racepin`, `subsim`); use sans-serif for organization/brand display (`RunTwice`) and reserve monospace strictly for commands, flags, file paths, and evidence output.

## 5. Typography & Multilingual Rules

- **Sans stack**: `system-ui, -apple-system, "PingFang SC", "PingFang TC", "Hiragino Sans", "Yu Gothic", "Apple SD Gothic Neo", "Malgun Gothic", "Microsoft YaHei", sans-serif`
- **Mono stack**: `ui-monospace, "SFMono-Regular", Consolas, "Liberation Mono", monospace`
- **Display tracking**: Latin headings `letter-spacing: -.045em`; CJK (`zh-CN`, `zh-TW`, `ja`, `ko`) headings `letter-spacing: -.015em` with `line-height: 1.18`.

## 6. Social Preview Cards (`docs/og-image.png`)

- Use a dedicated **1200 × 630 PNG**. Pair the page's headline with legible evidence from its example.
- The main RunTwice site captures each localized headline and result table using [scripts/render_previews.py](https://github.com/RunTwice/runtwice/blob/v0.4.0/scripts/render_previews.py). Refresh previews when headlines, examples or versions change.
- The other project cards use `scripts/render_og_cards.py`. Keep the product name and example result readable at thumbnail size.

## 7. 9-Language i18n, SEO & Drift Guardrails

Every tool repository ships:
- Root `README.md` (`en`) + `docs/{zh-CN,zh-TW,ja,ko,es,fr,de,pt-BR}/README.md` with cross-locale switcher bar.
- `docs/index.html` (`en`) + `docs/{zh-CN,zh-TW,ja,ko,es,fr,de,pt-BR}/index.html` with:
  - `lang`, dual `theme-color` (`#fcfdfc` / `#080e1a`), `canonical`, all **10 `hreflang` alternates** (9 locales + `x-default`)
  - `og:image` (`1200×630`), `og:image:width`, `og:image:height`, `og:image:alt`, `twitter:card=summary_large_image`
  - Zero-JS `<details class="lang-menu">` language dropdown + hash-preserving link script
- `docs/favicon.svg`, `docs/logo-light.svg`, `docs/logo-dark.svg`, `docs/og-image.png`, `docs/sitemap.xml`, `docs/robots.txt`, `docs/.nojekyll`.
- Repository-local CI tests verifying relative links, 9-language parity, `hreflang` completeness, design token presence (`RunTwice Design Language v1.0.0`), and PNG dimensions `(1200, 630)`.
- Token upgrades happen via explicit PRs—never via runtime coupling across repositories.
