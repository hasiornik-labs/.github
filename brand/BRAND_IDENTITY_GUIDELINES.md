# HASIORNIK LABS — Brand Identity Guidelines

| Field | Value |
|---|---|
| Document ID | HL-BRAND-GUIDE |
| Version | 1.0.0 |
| Stage | 4.1.8 — Formal Acceptance |
| Date | 2026-12-19 |
| Document status | APPROVED — ACCEPTED BRAND IDENTITY BASELINE |
| Asset baseline | HASIORNIK_LABS_Brand_Identity_v1.0.0.zip — accepted source artwork, formally released |
| Language | English primary; Polish supplementary |

This guide consolidates approved decisions D-BRAND-001 through D-BRAND-013. The owner accepted both the reconstructed asset package and the guidelines on 2026-12-19, without additional remarks. The original release-candidate archive remains unchanged for traceability. The standards below are approved implementation defaults; verify actual physical output and digital products. Do not treat this guide as evidence of trademark registration or technical certification.

## 1. Brand identity

- **Official name:** HASIORNIK LABS (uppercase; a single space).
- **Tagline:** Engineering ideas into reality
- **Domain:** hasiornik.com
- **Nature:** independent, private technology laboratory.
- **Scope:** electronics, embedded systems, software engineering, robotics, automation, IoT and IT infrastructure.
- **Purpose:** independent experimentation, engineering portfolio, open-source development and possible future commercialization.
- **Personality:** precise, modern, minimalist, engineering-oriented, inquisitive and optimistic.
- **Visual system:** Orbital Engineering mark and Starship Systems palette. Original retro-futuristic command-console inspiration for interface components; do not reproduce franchise insignia, exact console layouts or branded visual assets.
- **Communication:** professional, clear and evidence-based. English first for public documentation; Polish may be added where useful. Do not imply that the laboratory is a registered company, a certified product authority or affiliated with a science-fiction franchise.

Approved public description:

> HASIORNIK LABS is an independent technology laboratory focused on electronics, embedded systems, software engineering, robotics, automation, IoT and IT infrastructure. We turn engineering ideas into practical technology through experimentation, development and continuous learning.

The existing reverse-domain namespace `com.hasiornik` for ESP32_Device_Manager remains unchanged; the visual brand does not rename software namespaces.

## 2. Logo system

The approved symbol is **2A — Orbital Engineering**: a geometric spacecraft-like form, a planetary accent and an orbital arc. Use the existing vector artwork, not newly generated approximations.

| ID | Variant | File stem | Intended use |
|---|---|---|---|
| LOGO-01 | Primary Light | hasiornik-labs-primary-light | Light backgrounds, documentation |
| LOGO-02 | Primary Dark | hasiornik-labs-primary-dark | Graphite or suitable dark backgrounds |
| LOGO-03 | Monochrome | hasiornik-labs-monochrome | Single-color print and potential hardware marking |
| LOGO-04 | Symbol Only (light/dark) | hasiornik-labs-symbol-light / hasiornik-labs-symbol-dark | Small-format use and application icons |
| LOGO-04 | Avatar | hasiornik-labs-avatar | GitHub organization avatar and square social profile |

The horizontal lockups include the approved tagline. The symbol-only variants contain no wordmark. There is no approved vertical lockup or horizontal wordmark-only variant. Do not invent one.

### 2.1 Clear space and scale

- Preserve a minimum clear space **X**, equal to the diameter of the blue orbital planet dot, measured from the visible outer edge of the artwork. If the mark is monochrome, use the same dot diameter.
- Preserve the original aspect ratio; scale uniformly. Do not use the SVG viewBox boundary as a substitute for checking visible artwork clearance.
- Start at **360 CSS px / 90 mm** width for the full horizontal lockup (including tagline). Check actual rendering or output at the intended size and increase if the tagline is not readable.
- Start at **32 px / 12 mm** for symbol-only use; verify the physical process before approval. Existing 16 px favicon is a legacy fallback; details are reduced at that size.
- Prefer the symbol without text when there is insufficient space for the full lockup.
- Use only an appropriate light, dark or monochrome version. Avoid photographically busy or low-contrast backgrounds; use a clear solid field.
- Do not stretch, rotate, change proportions, remove individual orbital components, add outlines/shadows, recolor with auxiliary colors or redraw the brand lettering. The supplied SVG lettering is outlined and needs no installed fonts.

The minimum sizes are starting points, not proven production tolerances. Laser engraving, screen printing, embroidery, physical marking and other processes require a dedicated proof.

## 3. Starship Systems palette

| Token | Color | HEX | RGB | Role |
|---|---|---|---|---|
| brand.graphite | Graphite | #20252D | 32, 37, 45 | Core brand / dark interface surface |
| brand.blue | Technology Blue | #247BD3 | 36, 123, 211 | Orbital mark, graphic accents and active-state indicators |
| brand.lavender | Lavender | #A49BEB | 164, 155, 235 | Auxiliary panels and navigation |
| brand.amber | Amber | #FFB45C | 255, 180, 92 | Auxiliary attention and emphasis |
| brand.white | Pure White | #FFFFFF | 255, 255, 255 | Light backgrounds and inverse text |
| mono.black | Black | #000000 | 0, 0, 0 | Monochrome artwork |

Blue, graphite and white are the primary logo colors; lavender and amber are **UI accents only**. Black is reserved for monochrome artwork. The RGB/HEX palette is sRGB-oriented; use a printer-specific proof for CMYK, spot colors or physical materials. No fixed Pantone or CMYK equivalence is approved.

Approved supporting neutral colors (not additional brand/logo colors): paper #F3F5F7, dividers #D6DCE3, and muted text #4B5868. Use the muted color only on suitable light backgrounds and verify contrast.

### 3.1 Contrast and accessible use

Contrast ratios computed from unrounded sRGB relative luminance; displayed to two decimal places. For interface text, target WCAG 2.2 AA: 4.5:1 for ordinary text, 3:1 for large text, and 3:1 for relevant control boundaries and meaningful non-text graphic elements, subject to the criteria's scope and exceptions. Logo artwork is not a substitute for accessible labels.

| Pair | Ratio | Recommended use |
|---|---:|---|
| White / Graphite | 15.40:1 | Normal text |
| Lavender / Graphite | 6.21:1 | Normal text or active navigation panel |
| Amber / Graphite | 8.75:1 | Normal text or attention panel |
| Blue / Graphite | 3.56:1 | Graphic accent, border, large text where appropriate; not ordinary text |
| Blue / White | 4.33:1 | Graphic accent, border, large text where appropriate; not ordinary text |
| Lavender / White | 2.48:1 | Decorative use only, not meaningful text/graphics |
| Amber / White | 1.76:1 | Decorative use only, not meaningful text/graphics |

Do not communicate critical status by color alone: add literal labels, icons or patterns, and provide keyboard focus, readable text and appropriate programmatic names. Test actual screens; these ratios are not a full accessibility audit.

References:
- https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html
- https://www.w3.org/WAI/WCAG22/Understanding/non-text-contrast.html

## 4. Typography

| Role | Family | Weight | Fallback guidance |
|---|---|---|---|
| Logotype | Orbitron | 700 | Use approved outlined SVG, not live text |
| Tagline | Space Grotesk | 400, tracked | Use approved outlined SVG |
| Headings / technical panels | Rajdhani | 600–700 | Space Grotesk, sans-serif |
| UI / documentation | Space Grotesk | 400–600 | System sans-serif |
| Code / logs / telemetry | IBM Plex Mono | 400–500 | System monospace |

The four families use the SIL Open Font License; obtain fonts from their official source repositories and distribute their license notices when bundling the font files. Do not redistribute modified fonts under reserved names contrary to the applicable license.

Verified cmap samples: Rajdhani 600, Space Grotesk 400 and IBM Plex Mono 400 contain all 18 uppercase/lowercase Polish diacritics (ĄĆĘŁŃÓŚŹŻąćęłńóśźż). Orbitron 700 lacks 16 of those characters: ĄĆĘŁŃŚŹŻąćęłńśźż. Restrict Orbitron to the English wordmark and suitable English display text; never use it as the sole font for localized labels.

Sources:
- https://github.com/google/fonts/tree/main/ofl/orbitron
- https://github.com/google/fonts/tree/main/ofl/rajdhani
- https://github.com/floriankarsten/space-grotesk
- https://github.com/google/fonts/tree/main/ofl/ibmplexmono

Approved default digital type scale: display 32–48 CSS px, section headings 24–32 px, UI/body 16 px, supporting labels 14 px, telemetry 14–16 px. Adapt to device and user zoom; never impose a fixed minimum that prevents resizing.

## 5. Original command-console interface system

The approved visual direction takes inspiration from retro-futuristic science-fiction consoles while remaining distinctive to HASIORNIK LABS.

- Combine dark graphite fields, light text, segmented bands, rounded modules and deliberate asymmetry.
- Keep primary navigation and content hierarchy clear. The decorative framing must never compete with the data.
- Use blue for non-text indicators, line graphics and boundaries; lavender for selected navigation or information groups; amber for attention with explicit text.
- On light backgrounds use graphite for ordinary text. On graphite backgrounds use white for ordinary text.
- Use a 4 px base spacing unit, commonly 8/16/24 px gaps, 8–16 px corner radii and pill outlines for compact, clearly labeled indicators. Treat these as design defaults, not restrictions on responsive layouts.
- Data values use IBM Plex Mono; labels use Space Grotesk or Rajdhani. Do not fill the interface with invented diagnostic numbers or meaningless labels.
- Support keyboard navigation, visible focus, responsive layouts, text resizing, status text and reduced motion where applicable.
- No franchise logos or exact proprietary console screen recreations; no false affiliations. Design independently.

These guidelines guide future websites and software projects; they do not authorize a redesign of existing applications.

## 6. Practical integration

| Destination | Recommended asset |
|---|---|
| GitHub organization avatar | png/hasiornik-labs-avatar.png (512 × 512) |
| Organization profile / website | svg/hasiornik-labs-primary-light.svg or svg/hasiornik-labs-primary-dark.svg |
| Browser tab | icons/favicon.svg; icons/favicon.ico fallback |
| App / device icon | SVG symbol or appropriate icons/icon-*.png |
| Technical documents | SVG or PNG primary light |
| Print / engraving proof | pdf/hasiornik-labs-monochrome.pdf; test production tolerance |
| Dark print proof | pdf/hasiornik-labs-primary-dark.pdf (graphite background) |

Prefer SVG for scalability. Transparent PNG is available for horizontal and symbol versions; the avatar has an opaque graphite background. Logo preview PDFs use a graphite field for inverse variants. The .ico file includes 16, 32, 48 and 64 px; PNG icons include 16, 32, 48, 64, 180, 192 and 512 px.

Proposed future central repository layout (not yet implemented; stage 4.3 will establish repository policy):

```text
.github/
  brand/
    README.md
    BRAND_IDENTITY_GUIDELINES.md
    assets/
      svg/
      png/
      pdf/
      icons/
```

This layout is a proposal, not a change to any GitHub repository.

## 7. Control and acceptance

| Decision | Accepted outcome |
|---|---|
| D-BRAND-001 | Independent, private technology laboratory |
| D-BRAND-002 | Electronics, embedded, software, robotics, automation, IoT and IT infrastructure |
| D-BRAND-003 | Modern, minimalist, engineering visual identity |
| D-BRAND-004 | Graphic symbol + HASIORNIK LABS wordmark |
| D-BRAND-005 | Graphite, technology blue and white |
| D-BRAND-006 | Engineering ideas into reality |
| D-BRAND-007 | English primary, Polish supplementary |
| D-BRAND-008 | Private projects, portfolio, open source and possible future commercialization |
| D-BRAND-009 | 2A — Orbital Engineering |
| D-BRAND-010 | C — Starship Systems |
| D-BRAND-011 | Typeface option A |
| D-BRAND-012 | All four logo variants |
| D-BRAND-013 | Guidelines and all proposed implementation defaults accepted; no additional remarks |
| Asset baseline | v1.0.0 released from accepted v1.0.0-rc.1; individual logo and icon files unchanged |

D-BRAND-013: APPROVED on 2026-12-19. Clear-space, minimum-size, accessible-contrast, UI component-spacing, brand wording and repository-layout recommendation are approved. Stage 4.1 is formally closed.

Before publishing new brand versions: retain the approved master; record version, change rationale and owner approval; review all variants, transparency, visual size, font licensing and actual output; test accessibility in the specific application; retain old artifacts for traceability. The accepted artwork has been promoted to release 1.0.0 at stage 4.1.8. The proposed layout remains a recommendation for implementation in stage 4.3.

Open items: independent trademark clearance, physical engraving/print proof and application-specific accessibility tests have **not** been performed. These checks remain open and are non-blocking for approval of the visual identity baseline; perform them as applicable before production, registration or claims of compliance.

### Input records

- BRAND_IDENTITY_BASELINE.md, version 1.0, approved 2026-12-19.
- HASIORNIK_LABS_Brand_Assets_v1.0.0-rc.1.zip and its README, approved by owner 2026-12-19.
- User approvals D-BRAND-009 through D-BRAND-013 and approval of the reconstructed asset pack.
- Release 1.0.0, formal acceptance on 2026-12-19.
