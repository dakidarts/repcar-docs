<p align="center">
  <img src="assets/favicon.svg" width="88" height="88" alt="RepCar logo">
</p>

<h1 align="center">RepCar Documentation</h1>

<p align="center">
  The buyer-facing manual for <strong>RepCar</strong> — a production-grade Django 5.2 automotive service platform
  with a visual Content Studio, workshop workbench, commerce, payments, marketing, support and six locales.
</p>

<p align="center">
  <img alt="Version 1.0.0" src="https://img.shields.io/badge/version-1.0.0-d81324?style=flat-square">
  <a href="https://repcar.dakidarts.com"><img alt="Documentation" src="https://img.shields.io/badge/docs-repcar.dakidarts.com-0b2154?style=flat-square"></a>
  <img alt="Django 5.2" src="https://img.shields.io/badge/Django-5.2-0b2154?style=flat-square&logo=django&logoColor=white">
  <img alt="Python 3.11–3.14" src="https://img.shields.io/badge/Python-3.11%E2%80%933.14-3776AB?style=flat-square&logo=python&logoColor=white">
  <img alt="PostgreSQL or SQLite" src="https://img.shields.io/badge/database-PostgreSQL%20%7C%20SQLite-336791?style=flat-square&logo=postgresql&logoColor=white">
  <img alt="Commercial license" src="https://img.shields.io/badge/license-commercial-0b2154?style=flat-square">
</p>

<p align="center">
  <a href="https://demo-repcar.dakidarts.com"><strong>Live demo</strong></a> ·
  <a href="https://repcar.dakidarts.com">Published docs</a> ·
  <a href="https://dakidarts.com">Dakidarts storefront</a>
</p>

---

## What lives here

This repository is the static documentation site for RepCar. It is plain HTML, CSS and JavaScript generated from `_build.py` — no framework, no build tooling beyond the Python standard library.

| Path | Purpose |
| --- | --- |
| `_build.py` | Single source for every page, the navigation, metadata and the shared shell. |
| `*.html` | Generated pages. Edit `_build.py`, never the generated HTML. |
| `assets/docs.css` | The documentation design system (light and dark themes). |
| `assets/docs.js` | Theme switch, mobile navigation, search, code copy and the screenshot lightbox. |
| `assets/screens/` | Screenshots captured from the running RepCar build. |
| `robots.txt`, `sitemap.xml` | Crawler hints for the published site. |

## Rebuild

```bash
cd documentations
python3 _build.py
```

The command rewrites every HTML page in place. Commit the source change and the generated HTML together.

Preview locally with any static server:

```bash
python3 -m http.server 8090
# open http://localhost:8090
```

## Screenshots

<p align="center">
  <img src="assets/screens/studio.jpg" width="49%" alt="Content Studio">
  <img src="assets/screens/email-editor.jpg" width="49%" alt="Email Studio block editor">
</p>
<p align="center">
  <img src="assets/screens/banner-editor.jpg" width="49%" alt="Banner Studio editor">
  <img src="assets/screens/media.jpg" width="49%" alt="Media library details drawer">
</p>
<p align="center">
  <img src="assets/screens/account.jpg" width="49%" alt="Customer account panel">
  <img src="assets/screens/dashboard.jpg" width="49%" alt="Space staff console">
</p>

## Documentation principles

- **Written for the buyer, not the vendor.** Every page explains what a feature does, where to find it and what to do when it fails.
- **Screens come from the running build.** Captions describe the real surface, not a mockup.
- **Editions are explicit.** Dakidarts® enforces LicenseHub; Codester does not. Demo mode is an environment mode, not a package.
- **Nothing depends on a third-party translation service.** UI catalogues are written and reviewed by hand.
- **Light and dark themes are both first-class.** The docs follow the same tokens as the product.

## Publishing

The site is deployed as static files at **[repcar.dakidarts.com](https://repcar.dakidarts.com)**. Copy or deploy the repository root (HTML, `assets/`, `robots.txt`, `sitemap.xml`). No server-side runtime is required.

---

<p align="center"><sub>RepCar · built by <a href="https://dakidarts.com">Dakidarts</a> · Brooklyn, NY</sub></p>