# HASIORNIK LABS — Brand Assets

Version: 1.0.0<br>
Date: 2026-12-19<br>
Status: APPROVED — ACCEPTED BRAND IDENTITY BASELINE

## Approved decisions

- D-BRAND-009: 2A — Orbital Engineering.
- D-BRAND-010: C — Starship Systems.
- D-BRAND-011: A — Orbitron + Rajdhani + Space Grotesk + IBM Plex Mono.
- D-BRAND-012: ALL — primary light, primary dark, monochrome and symbol only.
- D-BRAND-013: APPROVED — Brand Identity Guidelines and final baseline.

Official name: HASIORNIK LABS<br>
Tagline: Engineering ideas into reality<br>
Domain: hasiornik.com

## Contents

| Folder / file | Purpose |
|---|---|
| svg/ | Editable scalable vector artwork; shapes and lettering are outlines, with no external font dependency. |
| png/ | Horizontal artwork at 2800 × 600 px; symbol artwork at 1024 × 1024 px; avatar at 512 × 512 px. Horizontal and symbol logos have transparent backgrounds; the avatar has an opaque graphite background. |
| pdf/ | Individual vector print proofs. Dark variants have an explicit graphite background for correct on-screen and print preview. |
| icons/favicon.ico | Multi-resolution Windows/web icon (16, 32, 48, 64 px). |
| icons/favicon.svg | Scalable favicon with the same symbol paths, fitted more tightly to the small canvas. |
| icons/icon-*.png | Raster icon sizes for web and devices (16, 32, 48, 64, 180, 192, 512 px). |
| LOGO_VARIANTS.pdf / .png | Approved visual proof sheet. |

## Usage

| Variant | File stem | Intended background |
|---|---|---|
| LOGO-01 | hasiornik-labs-primary-light | Light |
| LOGO-02 | hasiornik-labs-primary-dark | Dark |
| LOGO-03 | hasiornik-labs-monochrome | Light; monochrome print or engraving |
| LOGO-04 (light) | hasiornik-labs-symbol-light | Light |
| LOGO-04 (dark) | hasiornik-labs-symbol-dark | Dark |
| LOGO-04 (avatar) | hasiornik-labs-avatar | Graphite, ready for upload |

Prefer SVG for websites and documentation where supported, PNG where raster files are required.
For GitHub organization avatar use png/hasiornik-labs-avatar.png.
For browser favicon use icons/favicon.svg or icons/favicon.ico.
Do not stretch, recolor or rotate the logo. Preserve proportions and sufficient clear space.
The 16 px fallback necessarily loses fine detail; prefer SVG or 32 px and above when possible.

## Palette

| Color | HEX | Use |
|---|---|---|
| Graphite | #20252D | Primary brand and dark surface |
| Technology Blue | #247BD3 | Orbital mark and primary visual accent |
| Lavender | #A49BEB | Auxiliary UI only |
| Amber | #FFB45C | Auxiliary UI only |
| Pure White | #FFFFFF | Light surfaces and inverse wordmark |
| Black | #000000 | Monochrome variant only |

## Typography and provenance

- Wordmark: Orbitron 700, outlined from the original variable font.
- Tagline: Space Grotesk 400 with added tracking; outlined.
- UI headings: Rajdhani 600–700.
- UI and documentation: Space Grotesk 400–600.
- Code, logs and telemetry: IBM Plex Mono 400–500.

The provided logo files do not distribute font binaries. Font families are distributed under SIL OFL in their source repositories:

- https://github.com/google/fonts/tree/main/ofl/orbitron
- https://github.com/google/fonts/tree/main/ofl/rajdhani
- https://github.com/floriankarsten/space-grotesk
- https://github.com/google/fonts/tree/main/ofl/ibmplexmono

Font cmap check: sampled Space Grotesk 400, Rajdhani 600 and IBM Plex Mono 400 contain all 18 Polish uppercase and lowercase diacritics. Orbitron 700 is missing 16 of those characters (ĄĆĘŁŃŚŹŻąćęłńśźż); use it only for the English brand wordmark / English display text.

## Implementation notes

The original generated 2A presentation was used as the design reference. The symbol was manually reconstructed with vector paths and slightly regularized to make all variants use precisely the same geometry. The lettering was rebuilt with the approved font rather than copied as pixels. This is a faithful vector interpretation, not a byte-for-byte reproduction of the concept art.

The approval of the conceptual variants is recorded above. The owner accepted the reconstructed artwork and the Brand Identity Guidelines on 2026-12-19, without additional remarks. The individual logo and icon files are unchanged from the accepted release candidate. See ../BRAND_IDENTITY_GUIDELINES.md. No third-party trademark clearance search or physical engraving print test has been performed. Interface styling is independently designed with a general retro-futuristic command-console influence.

