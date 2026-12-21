# koma_branding — Polyclinique Koma visual identity for Odoo 19

Replaces Odoo's default branding with Polyclinique Koma's across the back-office,
the login page and the website/portal frontend. No Python code, no new models.

## What it changes

| Surface | Change |
|---|---|
| Back-office navbar, primary buttons, links | Koma navy `#363865` (from the logo seal) instead of Odoo purple `#71639e`, via `$o-community-color` |
| Navbar | 2 px crimson `#961d20` underline (the cross in the logo) |
| Headings (app name, form titles, dialog titles) | Montserrat 600/700, matching koma-ga.com |
| Browser tab | `<page> - Polyclinique Koma`; never "Odoo" |
| Dialogs without a title | "Polyclinique Koma" instead of "Odoo" |
| Favicon | Koma seal (16/32/48/64 px `.ico`) |
| Login page | Card with crimson top rule, navy button, Koma fonts; "Powered by Odoo" removed |
| Website / portal header | Koma seal at 56 px, navy palette, Open Sans text + Montserrat headings |
| Footers | "Powered by Odoo" badge removed |
| Company & website records | Renamed "Polyclinique Koma"; logo, colours and font set |

## Design decisions

- **Navy is primary; crimson is accent only.** Odoo uses red for danger and delete
  actions. A crimson "Save" button would read as destructive, so crimson appears
  only in non-interactive accents (navbar rule, login card rule).
- **Contrast (WCAG 2.x, computed):** white on navy 10.99:1, white on hover navy
  `#26284a` 14.14:1, navy text on white 10.99:1, footer grey `#5c5e7a` on white
  6.29:1. All pass AAA for body text, except the footer grey, which passes AA.
  Odoo's own purple gives 5.28:1.
- **Montserrat for headings only in the back-office.** Body text keeps Odoo's
  system font stack: lists and forms are dense, and a webfont there costs both
  compactness and a download on every screen.
- **No third-party requests.** Every font is served from Odoo's own bundled TTFs
  (`/web/static/fonts/google/...`). Website's default Inter/Inter Tight are
  replaced by font configs that have no `url` key, which is what stops website
  from `@import`ing `fonts.googleapis.com`; the `preconnect` to
  `fonts.gstatic.com` in `website.layout` is removed too. Verified in a headless
  browser: the login page makes zero requests outside the Odoo origin. This
  matters for patient-facing pages (APDPVP / health-data confidentiality: a
  Google font request leaks visitor IP and page to a third party).
- **Editor still wins.** Colours and fonts are set through website's own
  `$o-user-color-palette` / `$o-website-values-palettes` hooks, so an
  administrator who later picks colours in the website editor overrides them.

## Install / upgrade

```bash
docker exec odoo-odoo-1 odoo -c /etc/odoo/odoo.conf -d odopk -i koma_branding --stop-after-init --no-http
docker compose restart odoo
```

`data/branding_data.xml` is `noupdate="1"`: it seeds the company and website on
install and is never re-applied on upgrade, so an administrator's later edits to
the company name, logo or address are not overwritten.

## Uninstall

Uninstalling removes all styling, templates and the title/dialog patch. It does
**not** revert the company/website records (name, logo, colours, favicon): those
are data, and reverting them would overwrite whatever the clinic entered since.

## Assets

`static/img/logo.png`, `favicon.ico`, `apple-touch-icon.png` and
`static/description/icon.png` are generated from `koma-spa/public/logo.png`
(cropped to the seal, centred on a transparent square). Regenerate from that
source rather than editing them by hand.
