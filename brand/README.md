# Little Petra Bedouin Camp: brand identity

![Brand sheet](brand-sheet.png)

**Concept: Mountain of Lights · جبل الأنوار.** The mountain around the camp, lit by hundreds of lights at night, framed in a Nabataean arch under a single star.

All logo SVGs have their text converted to outlines, so they need no fonts installed.

## Files

| Folder | What | Use it for |
|---|---|---|
| `logo/` | Stacked logo: mark, LITTLE PETRA, BEDOUIN CAMP, Arabic name | Main logo, hero, print, social profile covers |
| `logo-horizontal/` | Mark on the left, words on the right | Website header, email signature, letterhead |
| `icon/` | Mark only | Social avatars, stamps, small spaces |
| `favicon/` | Simplified mark on a night tile (`.svg`, `.ico`, PNGs, `apple-touch-icon.png`) | Browser tab, phone home screen |
| `*/png/` | PNG exports (2000 px wide, 1024 px for icons), transparent unless the version has a background | Anywhere SVG is not accepted |
| `brand-tokens.css` | CSS variables for colours and fonts | The website |

Each logo comes in five versions:

- `dark`: on Desert Night background (built in)
- `light`: on Desert Sand background (built in)
- `gold`: single colour gold, transparent; for dark photos and foil printing
- `white`: single colour white, transparent; for photos
- `black`: single colour night, transparent; for light photos and one-colour print

## Colour

| Name | Hex | Role |
|---|---|---|
| Desert Night | `#14171F` | Main dark background, text on light |
| Night Stone | `#262B38` | Cards and panels on dark |
| Lantern Gold | `#C9A25E` | Accent: lines, buttons, icons |
| Warm Glow | `#E3C17F` | Hover and highlights on dark |
| Desert Sand | `#EFE6D4` | Main light background, text on dark |
| Dune | `#D9C9AB` | Borders and dividers on sand |
| Petra Rose | `#B5654A` | Sparing secondary accent |

Gold is an accent: keep it to lines, small text and buttons. Use it for body text only on Desert Night.

## Typography (Google Fonts, free)

| Role | English | Arabic |
|---|---|---|
| Display / logo | Cinzel 500 | Reem Kufi 500 |
| Headings | Cormorant Garamond 500–600 | Reem Kufi 400–600 |
| Body, buttons, labels | Jost 300–500 | Tajawal 400–500 |

## Usage

- Leave clear space around the logo at least the height of the star on every side.
- Minimum width: stacked logo 160 px, horizontal logo 220 px, icon 32 px (use the favicon version below that).
- Do not stretch, recolour outside the palette, add shadows, or place the full-colour logos on busy photos (use `white` or `gold`).

## Favicon snippet

```html
<link rel="icon" href="/brand/favicon/favicon.svg" type="image/svg+xml">
<link rel="icon" href="/brand/favicon/favicon.ico" sizes="any">
<link rel="apple-touch-icon" href="/brand/favicon/apple-touch-icon.png">
```
