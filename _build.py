#!/usr/bin/env python3
"""Build the static RepCar documentation site."""

from __future__ import annotations

from pathlib import Path

ROOT = Path(__file__).resolve().parent

NAV = [
    ("Start", [
        ("Overview", "overview.html"),
        ("Features", "features.html"),
        ("Installation", "installation.html"),
        ("First site checklist", "first-site.html"),
    ]),
    ("Product", [
        ("Content Studio", "content-studio.html"),
        ("Space dashboard", "dashboard.html"),
        ("Service workspace", "services.html"),
        ("Commerce", "commerce.html"),
        ("Payments", "payments.html"),
        ("Marketing", "marketing.html"),
    ]),
    ("Operations", [
        ("Editions", "editions.html"),
        ("Licensing", "licensing.html"),
        ("Package contents", "distribution.html"),
        ("Going live", "deployment.html"),
        ("Languages", "i18n.html"),
        ("Launch checklist", "testing.html"),
    ]),
    ("Gallery", [("Screenshots", "screenshots.html")]),
]

PAGES = {
    "overview.html": ("Overview", "What RepCar is, who it is for and what ships.", """
<h1>Welcome to RepCar</h1>
<p class="lead">RepCar is a complete website and back office for an independent auto service business. You receive the public site, a visual page editor, a staff console, a workshop workbench, a parts shop, payments, marketing, support and six languages — already connected.</p>
<div class="callout"><i class="fa-solid fa-circle-info"></i><div><strong>Start here.</strong> Install the edition you purchased, open the live demo, then follow the <a href="first-site.html">first-site checklist</a> to replace the demo content with the real business.</div></div>

<h2>What you receive</h2>
<div class="table-scroll"><table><thead><tr><th>Surface</th><th>What you can do</th></tr></thead><tbody>
<tr><td>Public website</td><td>Home, About, Services, Projects, Journal, Shop, Team, Reviews, Booking, Contact, Pricing, FAQ, legal pages, sitemap, style guide and a branded 404.</td></tr>
<tr><td>Content Studio</td><td>Edit every page visually, add and reorder sections, preview desktop/tablet/mobile, save drafts, publish, restore revisions and translate content.</td></tr>
<tr><td>Workshop</td><td>Take booking requests, schedule appointments, open job cards, add parts and labour, record time and notes, inspect vehicles and create estimates and invoices.</td></tr>
<tr><td>Shop</td><td>Sell parts with products, variants, stock, carts, coupons, orders and moderated reviews.</td></tr>
<tr><td>Payments</td><td>Accept hosted checkout from Stripe, PayPal or Flutterwave and reconcile the order and invoice automatically.</td></tr>
<tr><td>Marketing</td><td>Collect newsletter subscribers, design emails in a rich block editor, edit every transactional and notification email, send campaigns and see opens and clicks.</td></tr>
<tr><td>Support</td><td>Answer contact messages, support tickets and website chat from one queue.</td></tr>
<tr><td>Customer account</td><td>A rich account panel with profile photo, grouped navigation and live counters: vehicles, bookings, orders, invoices, saved Stripe cards, notifications, support, privacy export and account closure.</td></tr>
<tr><td>Brand and theme</td><td>Change the name, logos, favicon, contact details, social links, colours, fonts, radii and SEO from the console. The staff sidebar follows the same theme tokens. No code required.</td></tr>
<tr><td>Media and CDN</td><td>Upload to a local library or S3, serve through CloudFront, sync an existing local library to the CDN and keep a details drawer with dimensions, tags, variants and usage.</td></tr>
<tr><td>Languages</td><td>English, French, Spanish, German, Portuguese and Arabic, including right-to-left layout.</td></tr>
</tbody></table></div>

<h2>What you can change without touching code</h2>
<div class="feature-grid">
<article class="feature-card"><i class="fa-solid fa-pen-ruler"></i><h3>Every public page</h3><p>Rebuild the home page, service pages, About, Contact, legal copy and landing pages from sections you can move, duplicate, hide or delete.</p></article>
<article class="feature-card"><i class="fa-solid fa-palette"></i><h3>The full theme</h3><p>Staff can update colours, fonts, type scale, corner radii, shadows and light/dark tokens in Settings → Theme. The public site reads them immediately.</p></article>
<article class="feature-card"><i class="fa-solid fa-image"></i><h3>Every brand asset</h3><p>Upload the header logo, square mark, favicon and social image. Replace the display name, legal name, tagline, domain, phone, email, address and hours.</p></article>
</div>

<h2>A service job, start to finish</h2>
<ol>
<li>The customer sends a booking request from the public site.</li>
<li>Staff confirm the slot and create an appointment.</li>
<li>The advisor opens a job card and records the complaint, diagnosis, parts and labour.</li>
<li>The customer approves an estimate; the technician logs time and notes.</li>
<li>The job card becomes an invoice with a hosted payment page.</li>
<li>The payment updates the order/invoice, notifies the customer and staff, and writes an audit row.</li>
</ol>
<p><a class="btn btn-outline" href="services.html">See the workshop workflow</a></p>

<h2>Who it is for</h2>
<div class="feature-grid">
<article class="feature-card"><i class="fa-solid fa-screwdriver-wrench"></i><h3>Workshop owners</h3><p>Run the website, bookings, job cards, invoices and parts shop from one login.</p></article>
<article class="feature-card"><i class="fa-solid fa-store"></i><h3>Parts and accessory shops</h3><p>Launch a catalogue and checkout without adding a second platform.</p></article>
<article class="feature-card"><i class="fa-solid fa-briefcase"></i><h3>Agencies and freelancers</h3><p>Deliver a branded site to a client, then let the client edit pages and theme without calling you for every change.</p></article>
</div>

<h2>Which edition do I have?</h2>
<p>Dakidarts® adds licence activation. Codester does not require a key. Everything else is the same product. <a href="editions.html">Compare editions</a> or go straight to <a href="licensing.html">your licence</a>.</p>

<h2>Next steps</h2>
<p><a class="btn btn-primary" href="installation.html">Install RepCar</a> <a class="btn btn-outline" href="features.html">See all features</a> <a class="btn btn-outline" href="https://demo-repcar.dakidarts.com" target="_blank" rel="noopener">Open the live demo</a></p>
"""),
    "features.html": ("Features", "Every public surface, workshop tool and money path included in RepCar.", """
<section class="page-hero"><div class="container">
  <div>
    <span class="eyebrow" style="color:#ffd7a8"><i class="fa-solid fa-layer-group"></i> The complete feature set</span>
    <h1>One platform for the website, the workshop and the money.</h1>
    <p>RepCar is not a theme with a demo dashboard. It is a working Django application: public pages you can rebuild without code, a service workbench, a shop, payments, marketing, support, analytics and multilingual content.</p>
    <div class="hero-actions"><a class="btn btn-primary" href="https://demo-repcar.dakidarts.com" target="_blank" rel="noopener">Try the live demo <i class="fa-solid fa-arrow-right"></i></a><a class="btn btn-outline" href="installation.html">Installation guide</a></div>
    <dl class="hero-stats"><div><dt>53</dt><dd>editor sections</dd></div><div><dt>6</dt><dd>locales incl. RTL</dd></div><div><dt>3</dt><dd>payment gateways</dd></div></dl>
  </div>
  <figure class="browser-frame"><div class="browser-bar"><i class="fa-solid fa-lock"></i>demo-repcar.dakidarts.com/space/studio/</div><img src="assets/screens/studio.jpg" alt="RepCar Content Studio with sections, live preview and inspector" width="2000" height="1400"></figure>
</div></section>
<section class="landing-section"><div class="container">
  <div class="section-head"><span class="eyebrow">Design and content</span><h2>Change the site without opening a template.</h2><p>Every public page is a database record made of sections. The buyer gets a visual editor, not a folder of HTML files that only a developer can touch.</p></div>
  <div class="feature-grid">
    <article class="feature-card"><i class="fa-solid fa-pen-ruler"></i><h3>Shopify-style Content Studio</h3><p>Section list and drag reorder on the left, desktop/tablet/mobile preview in the centre, grouped field inspector on the right.</p><ul><li>Save draft, publish, discard, restore revision</li><li>Reusable sections and custom page CSS</li><li>Click a section in the preview to edit it</li></ul></article>
    <article class="feature-card"><i class="fa-solid fa-table-cells-large"></i><h3>55 section types</h3><p>Hero, rich text, image and text, stats, tabs, pricing, FAQ, team, reviews, gallery, map, booking, newsletter, contact, sitemap, style guide, 404 and more.</p></article>
    <article class="feature-card"><i class="fa-solid fa-palette"></i><h3>Dynamic design tokens</h3><p>Brand name, logos, favicon, colours, fonts, radii, shadows, SEO defaults, social links and contact details all come from SiteSettings and ThemeSettings.</p></article>
    <article class="feature-card"><i class="fa-solid fa-language"></i><h3>Content translations</h3><p>Every section stores per-language overrides in JSON. Empty overrides inherit English. Arabic switches the whole public shell to RTL.</p></article>
    <article class="feature-card"><i class="fa-regular fa-images"></i><h3>Media library and CDN</h3><p>Folders, tags, checksum, dimensions, focal point, generated sizes and usage rows in a right-side details drawer.</p><ul><li>Local disk, S3 or S3 + CloudFront</li><li>Sync an existing local library to the CDN</li><li>Serve every media URL from the CDN when configured</li></ul></article>
    <article class="feature-card"><i class="fa-regular fa-envelope"></i><h3>Email Studio</h3><p>A rich block editor for marketing, transactional and notification email, with a media picker and real preview boxes in the list.</p><ul><li>Every system email editable by key</li><li>Undo/redo, device widths, inspector</li><li>Revisions you can restore</li></ul></article>
    <article class="feature-card"><i class="fa-solid fa-rectangle-ad"></i><h3>Banner and popup Studio</h3><p>Template gallery for bars, cards, split images, video backgrounds and popups, with a live preview and real impression/click events.</p><ul><li>Popup delay, frequency and position</li><li>Image and video from the media library</li><li>Audience and schedule targeting</li></ul></article>
    <article class="feature-card"><i class="fa-solid fa-circle-user"></i><h3>Customer account panel</h3><p>A photo-led identity panel with live counters and grouped navigation for the garage, billing, inbox and settings.</p></article>
  </div>
</div></section>
<section class="landing-section section-muted"><div class="container">
  <div class="section-head"><span class="eyebrow">Workshop</span><h2>One continuous service workflow.</h2><p>Booking request, contact, appointment, job card, estimate and invoice are connected records, not separate spreadsheets.</p></div>
  <div class="feature-grid">
    <article class="feature-card"><i class="fa-regular fa-calendar-check"></i><h3>Bookings and SLA</h3><p>Customer, vehicle, service, preferred slot, priority, source, assigned advisor and response timestamps.</p></article>
    <article class="feature-card"><i class="fa-solid fa-screwdriver-wrench"></i><h3>Job cards</h3><p>Complaint, diagnosis, parts, labour, tasks, time entries, notes and customer signature in one workbench.</p></article>
    <article class="feature-card"><i class="fa-solid fa-file-invoice-dollar"></i><h3>Estimates and invoices</h3><p>Create an invoice from a job card, copy parts and labour, recalculate tax and discount, then share a hosted payment page.</p></article>
    <article class="feature-card"><i class="fa-solid fa-clipboard-check"></i><h3>Vehicle inspections</h3><p>Checklist results, measurements and a customer summary keep the diagnosis auditable and shareable.</p></article>
    <article class="feature-card"><i class="fa-solid fa-user-gear"></i><h3>Technicians and capacity</h3><p>Specialties, certifications, skills, hourly rate and daily capacity, with hours logged and QA metrics.</p></article>
    <article class="feature-card"><i class="fa-solid fa-briefcase"></i><h3>Hiring pipeline</h3><p>Job openings and applications move through configurable stages with rating, notes and audit history.</p></article>
  </div>
</div></section>
<section class="landing-section"><div class="container">
  <div class="section-head"><span class="eyebrow">Commerce</span><h2>Sell parts without a second stack.</h2><p>The catalog, cart, coupon, order and payment flow live in the same application as the workshop.</p></div>
  <div class="feature-grid">
    <article class="feature-card"><i class="fa-solid fa-box"></i><h3>Products and inventory</h3><p>Variants, gallery, pricing, SKU, fitment, specs, low-stock thresholds and an inventory movement ledger.</p></article>
    <article class="feature-card"><i class="fa-solid fa-bag-shopping"></i><h3>Guest and customer carts</h3><p>Session carts for guests, persistent carts for signed-in customers, coupons, tax and shipping in checkout.</p></article>
    <article class="feature-card"><i class="fa-solid fa-credit-card"></i><h3>Stripe, PayPal, Flutterwave</h3><p>Hosted checkout, Orders v2 and Flutterwave v4 charges with encrypted secrets and signed webhooks.</p></article>
    <article class="feature-card"><i class="fa-solid fa-receipt"></i><h3>Orders that explain themselves</h3><p>Snapshot line items, totals, payment status, fulfilment form, order events and CSV export.</p></article>
    <article class="feature-card"><i class="fa-solid fa-ticket"></i><h3>Coupons</h3><p>Percentage, fixed and free-shipping codes with minimum spend, usage caps, per-customer limits and schedules.</p></article>
    <article class="feature-card"><i class="fa-solid fa-star"></i><h3>Product reviews</h3><p>Moderated reviews recalculate the product rating and review count only when approved.</p></article>
  </div>
</div></section>
<section class="landing-section section-muted"><div class="container">
  <div class="section-head"><span class="eyebrow">Growth and support</span><h2>Marketing and customer care in the same console.</h2><p>Collect subscribers, send campaigns, answer tickets and reply to website chat without connecting a second SaaS just to start.</p></div>
  <div class="feature-grid">
    <article class="feature-card"><i class="fa-solid fa-users"></i><h3>Newsletter</h3><p>Double opt-in, confirm and unsubscribe tokens, suppression list, lists and segments.</p></article>
    <article class="feature-card"><i class="fa-regular fa-envelope"></i><h3>Email Studio</h3><p>JSON block templates, live compiled preview, subject and preheader settings, and an HTML snapshot on save.</p></article>
    <article class="feature-card"><i class="fa-solid fa-bullhorn"></i><h3>Campaigns</h3><p>Per-recipient open pixels and click links, recipient rows and event telemetry instead of guessed numbers.</p></article>
    <article class="feature-card"><i class="fa-solid fa-life-ring"></i><h3>Support inbox</h3><p>Tickets, contact messages, website chat, internal notes and canned replies in one queue.</p></article>
    <article class="feature-card"><i class="fa-regular fa-bell"></i><h3>Notifications</h3><p>In-app alerts respect per-user preferences and write delivery rows so staff can see what was sent.</p></article>
    <article class="feature-card"><i class="fa-solid fa-magnifying-glass-chart"></i><h3>First-party analytics</h3><p>Page views, unique visitors, searches, devices, top pages, conversion, revenue and booking series from your own database.</p></article>
  </div>
</div></section>
<section class="landing-section"><div class="container">
  <div class="section-head"><span class="eyebrow">For the buyer</span><h2>Built to be rebranded, resold and handed over.</h2><p>The buyer should not need the original developer to change a phone number, a colour or a home page.</p></div>
  <div class="feature-grid feature-grid--2">
    <article class="feature-card"><i class="fa-solid fa-swatchbook"></i><h3>Everything visible is editable</h3><p>Name, legal name, tagline, domain, phone, email, address, hours, currency, tax, logos, favicon, OG image, social links, colours, fonts, radii and navigation.</p></article>
    <article class="feature-card"><i class="fa-solid fa-globe"></i><h3>Six locales, RTL included</h3><p>English, French, Spanish, German, Portuguese and Arabic. UI strings use gettext; content uses per-section JSON overrides.</p></article>
    <article class="feature-card"><i class="fa-solid fa-shield-halved"></i><h3>Operational safety</h3><p>Role-based staff access, an audit log, encrypted provider secrets, signed webhooks and a read-only demo mode.</p></article>
    <article class="feature-card"><i class="fa-solid fa-code-branch"></i><h3>Two buyer editions</h3><p>Dakidarts® with licence activation and Codester with no key. Both include the same product features and the same buyer controls.</p></article>
    <article class="feature-card"><i class="fa-solid fa-book-open"></i><h3>Documentation for non-developers</h3><p>Local and server installation, deployment, first-site checklist, payment setup, licensing and troubleshooting in plain language.</p></article>
    <article class="feature-card"><i class="fa-solid fa-flask"></i><h3>Tests before packaging</h3><p>Public rendering, editor save and publish, permissions, checkout, webhooks, bookings, marketing, licensing and demo mode.</p></article>
  </div>
  <div class="stat-strip"><div><dt>Django 5.2</dt><dd>modern Python stack</dd></div><div><dt>SQLite + PostgreSQL</dt><dd>development to production</dd></div><div><dt>S3 + CloudFront</dt><dd>media option</dd></div><div><dt>No build step</dt><dd>edit, save, deploy</dd></div></div>
</div></section>
<section class="cta-band"><div class="container">
  <div><h2>See the surfaces, then read the manual.</h2><p>The gallery is captured from this running build with seeded demo content. The installation guide starts from the archive a buyer receives.</p></div>
  <div class="hero-actions"><a class="btn btn-primary" href="screenshots.html">Open the gallery</a><a class="btn btn-outline" href="editions.html">Compare editions</a></div>
</div></section>
"""),
    "installation.html": ("Installation", "Install, seed, sign in and configure the first site.", """
<h1>Local installation</h1>
<p class="lead">This guide starts with the ZIP file a buyer downloads. You do not need to be a Django expert to get RepCar running locally. Follow the steps in order and copy one command block at a time.</p>
<div class="callout"><i class="fa-solid fa-circle-info"></i><div><strong>Which edition did you buy?</strong> The archive name tells you. <code>repcar-dakidarts</code> always enforces LicenseHub. <code>repcar-codester</code> skips our LicenseHub but remains under the Codester marketplace licence. Demo mode is an environment flag, not a package you receive. See <a href="editions.html">Editions</a> for the full comparison.</div></div>

<h2 id="terminal">If you have never used a terminal</h2>
<p>A terminal is a text window where you type commands. You only need a few:</p>
<div class="table-scroll"><table><thead><tr><th>Command</th><th>What it does</th></tr></thead><tbody>
<tr><td><code>pwd</code></td><td>Prints the folder you are currently in.</td></tr>
<tr><td><code>ls</code> (macOS/Linux) or <code>dir</code> (Windows)</td><td>Lists the files in the current folder.</td></tr>
<tr><td><code>cd folder-name</code></td><td>Moves into a folder. <code>cd ..</code> moves up one level.</td></tr>
<tr><td><code>python --version</code></td><td>Shows the Python version. If it fails, try <code>python3 --version</code>.</td></tr>
</tbody></table></div>
<p>Before running a command, check that <code>pwd</code> shows the project folder (the one containing <code>manage.py</code>). If a command prints “permission denied”, do not use <code>sudo</code> inside the project; fix the folder permissions or work in your home folder instead.</p>

<h2 id="whats-in-the-archive">1. What is in the archive</h2>
<pre><code>repcar-&lt;edition&gt;-1.0.0.zip
├── .env.example          environment template
├── manage.py             Django entry point
├── config/               settings, URLs, edition marker
├── apps/                 domain applications
├── templates/            public, dashboard, studio and email HTML
├── static/               design system, dashboard and vendor assets
├── docs/                 engineering and handover notes
├── deploy/               gunicorn, nginx and demo scripts
├── requirements.txt      production dependencies
├── distribution.json     edition, version and build metadata
└── SHA-256 checksum      separate .sha256 file next to the ZIP</code></pre>
<p>You will also receive a separate checksum file. Keep it next to the ZIP; it proves the download was not corrupted.</p>
<div class="table-scroll"><table class="compare-table"><thead><tr><th>Edition</th><th>Licence behaviour</th><th>Best for</th></tr></thead><tbody>
<tr><td><code>dakidarts</code></td><td>LicenseHub is always enforced</td><td>Buyers who purchased from Dakidarts®</td></tr>
<tr><td><code>codester</code></td><td>No RepCar LicenseHub; Codester marketplace licence applies</td><td>Buyers who purchased from Codester</td></tr>
<tr><td><code>REPCAR_DEMO_MODE=1</code></td><td>Public writes blocked by middleware; not a buyer edition</td><td>A hosted showcase or staging copy</td></tr>
</tbody></table></div>

<h2 id="verify">2. Verify the download (recommended)</h2>
<p>Open a terminal in the folder that contains the ZIP and the <code>.sha256</code> file.</p>
<pre><code># macOS
shasum -a 256 -c repcar-codester-1.0.0.zip.sha256

# Linux
sha256sum -c repcar-codester-1.0.0.zip.sha256

# Windows PowerShell
Get-FileHash .\repcar-codester-1.0.0.zip -Algorithm SHA256</code></pre>
<p>macOS and Linux print <code>OK</code>. On Windows, compare the printed hash with the first value inside the <code>.sha256</code> file. If they differ, download the archive again before continuing.</p>

<h2 id="unzip">3. Unzip the project</h2>
<pre><code>unzip repcar-codester-1.0.0.zip
cd repcar-codester</code></pre>
<p>On Windows, right-click the ZIP, choose <strong>Extract All</strong>, then open the extracted folder in PowerShell. Put the project in a normal folder such as <code>Documents/repcar</code>; avoid a path with unusual permissions.</p>

<h2 id="python">4. Install Python</h2>
<p>RepCar supports Python 3.11 to 3.14. Python 3.12 is the recommended version.</p>
<ul>
<li><strong>macOS:</strong> install from <a href="https://www.python.org/downloads/" target="_blank" rel="noopener">python.org</a> or with Homebrew: <code>brew install python@3.12</code>.</li>
<li><strong>Windows:</strong> install from python.org and tick <strong>Add Python to PATH</strong> during setup.</li>
<li><strong>Ubuntu/Debian:</strong> <code>sudo apt install python3.12 python3.12-venv python3-pip</code>.</li>
</ul>
<p>Check the version before you continue:</p>
<pre><code>python3 --version</code></pre>
<p>On Windows the command is usually <code>python --version</code>.</p>

<h2 id="venv">5. Create a virtual environment</h2>
<p>A virtual environment keeps RepCar's packages separate from the rest of your computer. Create it once, then activate it whenever you work on the project.</p>
<pre><code># macOS / Linux
python3.12 -m venv .venv
source .venv/bin/activate

# Windows PowerShell
python -m venv .venv
.\\.venv\\Scripts\\Activate.ps1</code></pre>
<p>Your prompt should now start with <code>(.venv)</code>. If PowerShell blocks the script, run <code>Set-ExecutionPolicy -Scope CurrentUser RemoteSigned</code> once, then try again.</p>

<h2 id="dependencies">6. Install the dependencies</h2>
<pre><code>python -m pip install --upgrade pip
pip install -r requirements.txt</code></pre>
<h2 id="env">7. Create your environment file</h2>
<pre><code>cp .env.example .env</code></pre>
<p>On Windows: <code>Copy-Item .env.example .env</code>. Open <code>.env</code> in a text editor and set at least these values:</p>
<div class="table-scroll"><table><thead><tr><th>Variable</th><th>What to put there</th></tr></thead><tbody>
<tr><td><code>DJANGO_SECRET_KEY</code></td><td>A long random string. Never reuse the example value or commit <code>.env</code>.</td></tr>
<tr><td><code>DJANGO_DEBUG</code></td><td><code>1</code> locally. <code>0</code> on a public server.</td></tr>
<tr><td><code>DJANGO_ALLOWED_HOSTS</code></td><td><code>localhost,127.0.0.1</code> locally; your domain in production.</td></tr>
<tr><td><code>DJANGO_CSRF_TRUSTED_ORIGINS</code></td><td>Your full local or HTTPS origin, for example <code>http://127.0.0.1:8000</code>.</td></tr>
<tr><td><code>POSTGRES_DB</code></td><td>Leave empty for SQLite. Fill it in for PostgreSQL (see below).</td></tr>
</tbody></table></div>
<div class="callout callout--warn"><i class="fa-solid fa-key"></i><div><strong>Generate a secret key.</strong> Run <code>python -c "import secrets; print(secrets.token_urlsafe(64))"</code> and paste the result. Do not publish it or reuse it between sites.</div></div>

<h2 id="database">8. Choose a database</h2>
<p><strong>Local development:</strong> leave <code>POSTGRES_DB</code> empty. RepCar uses <code>db.sqlite3</code>, which is created automatically. This is the easiest option for your first run.</p>
<p><strong>PostgreSQL (recommended for production):</strong> create a database and user, then fill in the five <code>POSTGRES_*</code> values.</p>
<pre><code>sudo -u postgres psql
CREATE DATABASE repcar;
CREATE USER repcar WITH ENCRYPTED PASSWORD 'change-this';
GRANT ALL PRIVILEGES ON DATABASE repcar TO repcar;
\\q</code></pre>

<h2 id="migrate">9. Create the tables and seed the demo</h2>
<pre><code>python manage.py migrate
python manage.py seed_repcar</code></pre>
<p><code>migrate</code> creates the database structure. <code>seed_repcar</code> fills it with the demo brand, menus, pages, services, projects, journal posts, products, team, reviews, FAQs, pricing and demo users. It is idempotent: running it again updates the same records instead of duplicating them.</p>
<div class="callout"><i class="fa-solid fa-seedling"></i><div><strong>Starting a real site?</strong> Seeded content is a starting point. Replace the demo copy, images, services, products and users before launch. The <a href="first-site.html">first-site checklist</a> walks through the order.</div></div>

<h2 id="run">10. Start the development server</h2>
<pre><code>python manage.py runserver</code></pre>
<p>Open <a href="http://127.0.0.1:8000/">http://127.0.0.1:8000/</a>. The public site should load. The staff console is at <a href="http://127.0.0.1:8000/space/">/space/</a> and the editor at <a href="http://127.0.0.1:8000/space/studio/">/space/studio/</a>. Stop the server with <kbd>Ctrl</kbd> + <kbd>C</kbd>.</p>

<h2 id="sign-in">11. Sign in and secure the accounts</h2>
<div class="table-scroll"><table><thead><tr><th>Role</th><th>Email</th><th>Demo password</th></tr></thead><tbody>
<tr><td>Owner</td><td><code>owner@repcar.test</code></td><td><code>RepCarDemo!2026</code></td></tr>
<tr><td>Advisor</td><td><code>advisor@repcar.test</code></td><td><code>RepCarDemo!2026</code></td></tr>
<tr><td>Technician</td><td><code>tech@repcar.test</code></td><td><code>RepCarDemo!2026</code></td></tr>
<tr><td>Customer</td><td><code>customer@repcar.test</code></td><td><code>RepCarDemo!2026</code></td></tr>
</tbody></table></div>
<p>Sign in as the owner, open the profile menu and change the password. Then open <strong>Space → Users</strong> and change or remove every demo account you do not need. These are public sample credentials; never leave them active on a real site.</p>

<h2 id="first-hour">12. Your first hour</h2>
<ol>
<li><strong>Brand:</strong> Space → Settings → General and Brand. Set the real name, legal name, domain, phone, email, address, hours, logos and favicon.</li>
<li><strong>Colours and fonts:</strong> Settings → Theme. Use the live preview and check both light and dark public themes.</li>
<li><strong>Navigation:</strong> Content Studio → Navigation. Replace demo links and labels.</li>
<li><strong>Pages:</strong> Content Studio. Edit the home page first, then About, Services, Contact and the legal pages.</li>
<li><strong>Catalog:</strong> Space → Services and Products. Delete demo records that do not belong to the business.</li>
<li><strong>Money:</strong> Settings → Payments. Add only the providers the business can actually accept. Add the webhook URL shown in the same screen.</li>
<li><strong>Email:</strong> Settings → Email. Save credentials, run the connection test, then send a test newsletter to yourself.</li>
<li><strong>Auth:</strong> Settings → Sign-in. Add Google/GitHub/LinkedIn/Apple credentials only if the callback URL matches the real domain.</li>
<li><strong>SEO:</strong> Settings → SEO and each page's SEO tab. Set the domain, default title, description and social image.</li>
<li><strong>Checks:</strong> run the commands below before inviting anyone.</li>
</ol>
<pre><code>python manage.py check
python manage.py collectstatic --noinput</code></pre>

<h2 id="production-next">13. When you are ready for a server</h2>
<p>Local development is not a public deployment. The next guide covers a Linux VPS, PostgreSQL, Gunicorn, Nginx, HTTPS, backups, media storage and webhook URLs:</p>
<p><a class="btn btn-primary" href="deployment.html">Going-live guide <i class="fa-solid fa-arrow-right"></i></a> <a class="btn btn-outline" href="first-site.html">First-site checklist</a></p>

<h2 id="troubleshooting">Common installation problems</h2>
<div class="table-scroll"><table><thead><tr><th>Symptom</th><th>What to check</th></tr></thead><tbody>
<tr><td><code>python: command not found</code></td><td>Python is not on PATH. Reinstall it and tick “Add Python to PATH”, or use <code>python3</code>.</td></tr>
<tr><td><code>No module named django</code></td><td>The virtual environment is not active, or dependencies were installed outside it. Activate <code>.venv</code> and run <code>pip install -r requirements.txt</code> again.</td></tr>
<tr><td>DisallowedHost</td><td>Add the host you are using to <code>DJANGO_ALLOWED_HOSTS</code> (no <code>https://</code>).</td></tr>
<tr><td>CSRF verification failed</td><td>Add the full origin to <code>DJANGO_CSRF_TRUSTED_ORIGINS</code>, including scheme and port.</td></tr>
<tr><td>Static files look broken</td><td>Run <code>python manage.py collectstatic --noinput</code> and check that Nginx or WhiteNoise is serving <code>staticfiles/</code>.</td></tr>
<tr><td>Licence screen on every page</td><td>You are running Dakidarts®. Activate LicenseHub with the key from your purchase. There is no environment switch to disable enforcement; contact support if activation fails.</td></tr>
<tr><td>Changes do not appear</td><td>The Content Studio saves a draft. Click <strong>Publish</strong> for public pages. Hard-refresh the browser if CSS changed.</td></tr>
</tbody></table></div>
"""),
    "first-site.html": ("First site checklist", "The order to replace demo content, connect providers and launch safely.", """
<h1>First-site checklist</h1>
<p class="lead">A repeatable launch order for a new RepCar install. The demo content is intentionally complete, so “changing the site” mostly means replacing and deleting the right records in the right order.</p>
<div class="callout"><i class="fa-solid fa-list-check"></i><div><strong>Rule of thumb.</strong> Finish branding and navigation before content, finish content before payments, and test everything from a private browser window before launch.</div></div>

<h2 id="before">1. Before you touch the console</h2>
<ul>
<li>Real brand name, legal name, tagline and one-sentence description.</li>
<li>Logo lockup, square logo mark, favicon and a 1200×630 social image.</li>
<li>Real phone, email, workshop address, opening hours and Google Maps URL.</li>
<li>Real social profile URLs, or none. Do not publish placeholder links.</li>
<li>Payment provider credentials (Stripe, PayPal or Flutterwave) and the business bank details behind them.</li>
<li>SMTP or API credentials for the sending domain.</li>
<li>A domain with DNS access and a server if going live.</li>
</ul>

<h2 id="brand">2. Brand and theme</h2>
<div class="table-scroll"><table><thead><tr><th>Where</th><th>What to change</th><th>Check</th></tr></thead><tbody>
<tr><td>Settings → General</td><td>Brand name, legal name, tagline, domain, currency, timezone, founded year</td><td>Footer, invoices, emails and page titles use the new name</td></tr>
<tr><td>Settings → Brand</td><td>Header logo, square mark, favicon, OG image, announcement</td><td>Browser tab and social preview are correct</td></tr>
<tr><td>Settings → Theme</td><td>Light and dark palette, fonts, radii, shadows, custom CSS</td><td>Buttons, links, header, footer and forms are readable in both modes</td></tr>
<tr><td>Settings → Contact</td><td>Phone, email, address, hours, map</td><td>Topbar, footer, contact page and booking confirmation match</td></tr>
<tr><td>Settings → Social</td><td>Topbar/footer profiles</td><td>Links open the real accounts</td></tr>
<tr><td>Settings → SEO</td><td>Default title, description, social image, analytics IDs</td><td>No demo domain remains in metadata</td></tr>
</tbody></table></div>

<h2 id="navigation">3. Navigation and pages</h2>
<ol>
<li>Open <strong>Content Studio → Navigation</strong>. Rename, reorder and remove demo links.</li>
<li>Delete pages the business does not need. Keep Terms, Privacy, Contact and the 404 page.</li>
<li>Edit the home page section by section. Replace demo copy and images; keep the section structure that works.</li>
<li>Open each template page (service, project, post, product, team) and confirm the sample resource fallback looks right.</li>
<li>Publish each page. Saving alone does not change the public site.</li>
<li>Open the site in a private window and click every nav item, footer link and button.</li>
</ol>

<h2 id="content">4. Replace demo records</h2>
<div class="table-scroll"><table><thead><tr><th>Surface</th><th>Demo records to review</th><th>Notes</th></tr></thead><tbody>
<tr><td>Services</td><td>Ten services, categories and tags</td><td>Keep only services the workshop actually performs. Replace prices and durations.</td></tr>
<tr><td>Projects</td><td>Six project case studies</td><td>Use real vehicles and photos with permission.</td></tr>
<tr><td>Journal</td><td>Eight posts and taxonomy</td><td>Replace or delete. Check author names and dates.</td></tr>
<tr><td>Shop</td><td>Eight products, categories and tags</td><td>Set real stock, SKU, weight and shipping rules.</td></tr>
<tr><td>Team</td><td>Eight profiles</td><td>Use real names only with consent. Remove demo certifications.</td></tr>
<tr><td>Reviews</td><td>Six testimonials</td><td>Use real, attributable reviews. Never invent ratings.</td></tr>
<tr><td>FAQ and pricing</td><td>Demo questions and plans</td><td>Match the actual service policy.</td></tr>
<tr><td>Users</td><td>Owner, advisor, technician, customer</td><td>Change passwords or delete accounts you do not need.</td></tr>
</tbody></table></div>

<h2 id="money">5. Payments and invoices</h2>
<ol>
<li>Open <strong>Settings → Payments</strong>. Enable one provider first.</li>
<li>Paste the sandbox credentials and save. Secrets are encrypted and shown only as stored.</li>
<li>Add the webhook endpoint displayed on the same screen in the provider dashboard.</li>
<li>Create a test product or invoice and complete a sandbox payment.</li>
<li>Confirm the order becomes paid, a transaction row appears and staff/customer notifications are created.</li>
<li>Switch to live credentials only after the sandbox round trip works.</li>
<li>Open an invoice public link in a private window and pay the balance.</li>
</ol>
<p>Provider-specific endpoints and signature rules are in <a href="payments.html">Payments</a>.</p>

<h2 id="email">6. Email and newsletter</h2>
<ol>
<li>Settings → Email: choose SMTP or an API provider, save and run the connection test.</li>
<li>Set a real from name, from address and reply-to on the business domain.</li>
<li>Add SPF, DKIM and DMARC records for the sending domain.</li>
<li>Subscribe with a real address, click the confirmation link and confirm the subscriber row.</li>
<li>Open Email Studio, edit the welcome template and send a campaign to a small internal list.</li>
<li>Check open and click tracking, then unsubscribe and confirm the suppression row.</li>
</ol>

<h2 id="auth">7. Sign-in providers</h2>
<p>Only configured providers appear on the login page. For each provider, create an OAuth app and use the exact callback URL:</p>
<pre><code>https://your-domain.com/accounts/google/login/callback/
https://your-domain.com/accounts/github/login/callback/
https://your-domain.com/accounts/linkedin_oauth2/login/callback/
https://your-domain.com/accounts/apple/login/callback/</code></pre>
<p>Test each button from a private window. If a provider is not needed, leave it unconfigured; do not publish a broken button.</p>

<h2 id="legal">8. Legal and trust pages</h2>
<ul>
<li>Replace Terms and Privacy with the business's real policies.</li>
<li>Add company registration, VAT/tax or licence details where required.</li>
<li>Check the cookie/analytics statement against what the site actually loads.</li>
<li>Add real warranty, cancellation and returns language to service and shop pages.</li>
</ul>

<h2 id="launch">9. Launch gate</h2>
<ul>
<li>Every public page returns 200 and has a unique title and description.</li>
<li>No demo credentials, demo domain, placeholder phone number or lorem ipsum remains.</li>
<li>Contact, booking, newsletter, chat and review forms create real records.</li>
<li>Checkout works in sandbox with the selected provider; webhooks are reachable over HTTPS.</li>
<li>Password reset and email confirmation arrive in the inbox, not spam.</li>
<li>Mobile, tablet and desktop layouts have no horizontal scroll.</li>
<li>Arabic RTL and at least one other locale render correctly.</li>
<li>Backups exist and a restore has been tested.</li>
<li><code>DEBUG=0</code>, a unique secret key, HTTPS and secure cookies are set.</li>
</ul>

<h2 id="mistakes">Common first-site mistakes</h2>
<div class="table-scroll"><table><thead><tr><th>Mistake</th><th>Fix</th></tr></thead><tbody>
<tr><td>Editing sections but never publishing</td><td>Publish the page, then hard-refresh the public URL.</td></tr>
<tr><td>Leaving demo users active</td><td>Change the owner password and delete or disable demo staff/customers.</td></tr>
<tr><td>Using a personal Gmail as the from address</td><td>Use a domain address with SPF, DKIM and DMARC configured.</td></tr>
<tr><td>Enabling every payment provider</td><td>Enable only providers with complete, tested credentials.</td></tr>
<tr><td>Uploading huge unoptimised photos</td><td>Resize to the display size and compress before upload.</td></tr>
<tr><td>Assuming seed data is production content</td><td>Replace or delete every demo record listed above.</td></tr>
</tbody></table></div>
"""),
    "editions.html": ("Editions", "Dakidarts® and Codester: licensing, enforcement and demo mode.", """
<h1>Editions: Dakidarts® and Codester</h1>
<p class="lead">RepCar ships as two buyer editions. Every public page, the Content Studio, the workshop, commerce, payments, marketing and support work the same way. The difference is licensing. Demo mode is an environment flag for a hosted showcase, not a package you buy.</p>
<div class="table-scroll"><table class="compare-table"><thead><tr><th>Everyday use</th><th>Dakidarts®</th><th>Codester</th></tr></thead><tbody>
<tr><td>Where it is sold</td><td>dakidarts.com</td><td>Codester</td></tr>
<tr><td>Licence key</td><td><i class="fa-solid fa-check yes"></i> One key per production site</td><td><i class="fa-solid fa-xmark no"></i> No RepCar key</td></tr>
<tr><td>LicenseHub enforcement</td><td><i class="fa-solid fa-check yes"></i> Always on, cannot be disabled from <code>.env</code></td><td><i class="fa-solid fa-minus"></i> Not included</td></tr>
<tr><td>Marketplace licence</td><td>Dakidarts® licence terms</td><td><i class="fa-solid fa-check yes"></i> Codester marketplace licence still applies</td></tr>
<tr><td>Public forms and checkout</td><td><i class="fa-solid fa-check yes"></i> Live</td><td><i class="fa-solid fa-check yes"></i> Live</td></tr>
<tr><td>Content Studio saves</td><td><i class="fa-solid fa-check yes"></i> Allowed by role</td><td><i class="fa-solid fa-check yes"></i> Allowed by role</td></tr>
<tr><td>Payments, email and sign-in providers</td><td>Included</td><td>Included</td></tr>
<tr><td>Best for</td><td>Agency or client project with a Dakidarts® licence</td><td>Buyers who purchased from Codester</td></tr>
</tbody></table></div>

<h2 id="dakidarts">Dakidarts®</h2>
<p>Your purchase includes a licence key and access to the owner licence screen. Activate once on the final domain, then run the business normally. LicenseHub is <strong>always enforced</strong> in this edition; it is not an optional setting.</p>
<div class="callout callout--warn"><i class="fa-solid fa-lock"></i><div><strong>One licence, one installation.</strong> The edition marker is baked into the archive. There is no <code>.env</code> switch to disable LicenseHub or turn a Dakidarts® build into Codester. Using one key on multiple sites breaches the licence and will fail the installation or domain check.</div></div>
<ul class="check-list">
<li><i class="fa-solid fa-check"></i><span><strong>Every feature included.</strong> Pages, workshop, shop, invoices, payments, marketing, support, six languages and the staff console.</span></li>
<li><i class="fa-solid fa-check"></i><span><strong>Rebrand without code.</strong> Change the name, logo, favicon, contact details, colours, fonts, navigation and every public page from the console.</span></li>
<li><i class="fa-solid fa-check"></i><span><strong>Role-based staff access.</strong> Owners manage the licence and business settings; advisors and technicians get the workspace they need.</span></li>
<li><i class="fa-solid fa-check"></i><span><strong>Protected installation.</strong> The licence is checked against the installation fingerprint and the public domain after activation.</span></li>
</ul>
<ol>
<li>Publish the site on its final HTTPS domain.</li>
<li>Sign in as the owner and open <strong>Space → License</strong>.</li>
<li>Paste the key and activate.</li>
<li>Confirm the status is valid and the public site loads normally.</li>
</ol>
<p>Read <a href="licensing.html">Your licence and edition</a> for the activation steps.</p>

<h2 id="codester">Codester</h2>
<p>Codester packages skip our LicenseHub. There is no activation screen and no outbound licence request. The Content Studio, staff console, workshop, shop, payments, marketing, support, analytics and six languages are all included.</p>
<p>The Codester marketplace licence still applies to the download and to each site you build with it. Our code does not enforce that marketplace term; it is a legal obligation between you, Codester and the original seller.</p>
<div class="callout"><i class="fa-solid fa-circle-info"></i><div><strong>Codester buyers:</strong> ignore the Licence tab. You do not need a RepCar key, and you do not need to change any files to start.</div></div>

<h2 id="demo-mode">Demo mode is an environment, not an edition</h2>
<p>Buyers receive Dakidarts® or Codester. The hosted showcase uses <code>REPCAR_DEMO_MODE=1</code> with a separate database so visitors can explore without creating real records. Demo mode blocks public writes through middleware; it is not a package you choose or receive.</p>
<p>If you run a staging copy, demo mode is a useful safety switch. It is not a way to avoid licensing: a Dakidarts® staging site still needs a valid licence, and a Codester staging site remains under the Codester marketplace licence.</p>

<h2 id="check">Which archive do I have?</h2>
<p>The archive name and the <strong>Space → Settings → Distribution</strong> tab both show the edition. If the name is <code>repcar-dakidarts</code>, use the licence screen. If it is <code>repcar-codester</code>, there is nothing to activate with us. There is no demo archive sold to buyers.</p>

<h2 id="switch">Can I change edition later?</h2>
<p>Your purchase determines the edition. Moving between Dakidarts® and Codester is a commercial change, not a setting to flip on a live site. Contact support before replacing files or changing the edition, and always take a database and media backup first. The edition marker is baked into the package and must not be pasted over another package.</p>

<h2 id="updates">Updates and upgrades</h2>
<ol>
<li>Back up the database, <code>.env</code> and <code>media/</code>.</li>
<li>Download the update for the same edition and verify its checksum.</li>
<li>Extract it beside the live site, then copy the new code over the old code while keeping the environment file, database and media.</li>
<li>Install the updated dependencies, run the database migrations and collect static files.</li>
<li>Restart the application and check the public home page, sign-in, Content Studio, checkout and one payment webhook.</li>
<li>Keep the previous release and backup until the new version has run cleanly for several days.</li>
</ol>
<p>If your host manages the server, send them this checklist. They will recognise the steps.</p>
"""),
    "content-studio.html": ("Content Studio", "The visual page builder: sections, drafts, revisions, translations and pickers.", """
<h1>Content Studio</h1>
<p class="lead">Content Studio is the visual editor for the public website. You see the real page in the centre, choose a section on the left and edit its fields on the right. When the page looks right, publish it. No HTML or Python is required.</p>
<div class="callout"><i class="fa-solid fa-lightbulb"></i><div><strong>Safe by default.</strong> Saving keeps your changes in a draft. The public page only changes when you press <strong>Publish</strong>, so you can work without breaking the live site.</div></div>

<h2>Open the editor</h2>
<ol>
<li>Sign in and open <strong>Space → Content Studio</strong>.</li>
<li>Choose a page from the page picker, or create a new page.</li>
<li>Use the device icons in the topbar to preview desktop, tablet and mobile.</li>
<li>Click a section in the left rail or directly in the preview.</li>
<li>Edit the fields in the right inspector. Changes update the preview as you type.</li>
<li>Press <strong>Save</strong> to keep a draft, then <strong>Publish</strong> when the page is ready.</li>
</ol>

<h2 id="rebrand">Rebrand without code</h2>
<p>The same console controls the brand, the theme and every public page. Work in this order so previews stay coherent:</p>
<ol>
<li><strong>Identity.</strong> Open <strong>Space → Settings → General</strong> and set the brand name, legal name, tagline, domain and timezone. Then open <strong>Brand</strong> for the logo, logo mark, favicon and social image.</li>
<li><strong>Contact and hours.</strong> In <strong>Contact</strong>, replace the phone, email, address, map link and opening hours. These values feed the topbar, footer, booking confirmations and every email.</li>
<li><strong>Theme.</strong> In <strong>Theme</strong>, change the light and dark colour tokens, display and body fonts, Google Fonts URL, radii, shadows and button shape. Use the token preview and check both public themes.</li>
<li><strong>Navigation.</strong> In the Content Studio, open <strong>Navigation</strong>, add or reorder items, create mega-menu groups, set badges and add translated labels.</li>
<li><strong>Pages.</strong> Edit the home page, then About, Services, Contact and the legal pages. Save drafts, preview at three widths, then publish.</li>
<li><strong>SEO.</strong> Set the default title, description and social image in <strong>Settings → SEO</strong>, then refine each page in the SEO panel.</li>
</ol>
<div class="callout"><i class="fa-solid fa-palette"></i><div><strong>Nothing above needs a code change.</strong> The buyer owns the name, colours, type, navigation, copy and images. If a section needs a new field, that is a product change, not a content task.</div></div>

<h2>The workspace</h2>
<ul>
<li><strong>Topbar</strong> — page picker, device widths, undo/redo, preview language, refresh, view live page, save, publish and discard.</li>
<li><strong>Left rail</strong> — sections, navigation, reusable sections, SEO, page CSS, history and page settings.</li>
<li><strong>Section list</strong> — drag to reorder, add between sections, hide, duplicate or delete.</li>
<li><strong>Centre</strong> — live preview of the real page. Click any section to select it.</li>
<li><strong>Right inspector</strong> — content fields, repeaters, image/icon/link pickers, layout and spacing, style and advanced settings.</li>
</ul>

<h2>What you can edit</h2>
<div class="table-scroll"><table><thead><tr><th>Type</th><th>Examples</th></tr></thead><tbody>
<tr><td>Text</td><td>Headlines, body copy, button labels, eyebrows, captions and rich text.</td></tr>
<tr><td>Media</td><td>Hero images, galleries, logos, icons, videos and background images.</td></tr>
<tr><td>Links</td><td>Internal pages, services, projects, journal posts, products, team profiles or external URLs.</td></tr>
<tr><td>Repeaters</td><td>Slides, service cards, testimonials, FAQs, steps, logos, team members and gallery items.</td></tr>
<tr><td>Layout</td><td>Section spacing, backgrounds, alignment, columns, visibility and anchor IDs.</td></tr>
</tbody></table></div>

<h2>Add, move and remove sections</h2>
<ul>
<li><strong>Add:</strong> use the <strong>Add</strong> button or an insert point between sections. Choose from 55 section types: hero, rich text, image and text, feature grid, stats, tabs, pricing, FAQ, testimonials, team, gallery, map, booking, newsletter, contact, CTA and more.</li>
<li><strong>Reorder:</strong> drag the handle beside a section.</li>
<li><strong>Hide:</strong> keep the section in the draft but remove it from the published page.</li>
<li><strong>Duplicate:</strong> copy a section and change only the fields that differ.</li>
<li><strong>Delete:</strong> remove a section; publish afterwards to update the live page.</li>
</ul>

<h2>Drafts, publish and history</h2>
<ul>
<li><strong>Save draft</strong> stores your work without changing the public site.</li>
<li><strong>Publish</strong> makes the draft live and records a revision.</li>
<li><strong>Discard draft</strong> throws away unpublished changes and returns to the live version.</li>
<li><strong>History</strong> lists previous revisions. Restore creates a new revision from the old snapshot, so nothing is lost.</li>
</ul>

<h2>Media, icons and links</h2>
<p>The media picker uploads to the configured storage and stores dimensions, folder, tags and usage. The icon picker uses the included Font Awesome set. The link picker lists your real pages and records, so you do not have to type URLs.</p>

<h2>SEO and sharing</h2>
<p>Each page has its own SEO title, description, keywords, canonical URL, social image and noindex switch. The public templates use them for the page metadata and social cards. Global defaults live in Settings → SEO.</p>

<h2>Navigation</h2>
<p>The navigation editor controls the header and footer menus, labels, links, order and visibility. Labels fall back to the translated UI string when a language-specific label is empty.</p>

<h2>Languages</h2>
<p>Use the preview language selector to edit French, Spanish, German, Portuguese or Arabic content. Each section stores overrides; an empty override inherits English. The Arabic preview switches the page to RTL so you can check the layout.</p>

<h2>Reusable sections</h2>
<p>Save a section as reusable when the same band appears on several pages — a CTA, a trust strip or a warranty note. Insert it into another page, then edit the copy there without affecting the original. Reusable sections save time; they do not force every page to stay identical.</p>

<h2>Page settings and custom CSS</h2>
<p>Change the page title, slug, status, template, header/footer visibility and custom CSS per page. Custom CSS is for a trusted owner or developer; it is scoped to that page.</p>

<h2>Publishing checklist</h2>
<ul>
<li>Preview on desktop, tablet and mobile.</li>
<li>Check both light and dark public themes.</li>
<li>Open every link in the section.</li>
<li>Publish, then open the public URL in a private window.</li>
<li>Check the SEO title and social image.</li>
</ul>
<p><a class="btn btn-primary" href="https://demo-repcar.dakidarts.com" target="_blank" rel="noopener">Try it in the demo</a> <a class="btn btn-outline" href="first-site.html">First-site checklist</a></p>
"""),
    "dashboard.html": ("Space dashboard", "The staff shell, lists, forms, settings and analytics.", """
<h1>Space console</h1>
<p class="lead"><code>/space/</code> is the staff area. It is separate from the public website and from the customer account. Owners, admins, advisors and technicians see the tools their role allows; customers never enter this console.</p>
<h2>Who can do what</h2>
<div class="table-scroll"><table><thead><tr><th>Role</th><th>Typical access</th></tr></thead><tbody>
<tr><td>Owner</td><td>Everything, including licence activation, settings, users, audit log and distribution status.</td></tr>
<tr><td>Admin</td><td>Daily operations, content, commerce, marketing, support, users and settings except owner-only licence actions.</td></tr>
<tr><td>Service advisor</td><td>Bookings, appointments, customers, job cards, estimates, invoices and support.</td></tr>
<tr><td>Technician</td><td>Assigned work orders, tasks, time entries and inspection notes.</td></tr>
<tr><td>Customer</td><td>Public account only: profile, vehicles, bookings, orders, invoices and support tickets.</td></tr>
</tbody></table></div>
<h2>Shell</h2>
<ul>
<li>Navy sidebar with grouped navigation and live counts.</li>
<li>Topbar with quick create, global search, notifications, theme toggle and profile menu.</li>
<li>Page header with actions, stat cards, filter bars, paginated tables and empty states.</li>
</ul>
<h2>Sidebar behaviour</h2>
<p>The sidebar is expanded on desktop and off-canvas on tablet/mobile. The topbar button collapses or expands it; the icon changes direction and <code>aria-expanded</code> follows the state. Clicking the page content or the dimmed backdrop closes an open drawer. The same button reopens it.</p>
<ul>
<li>Desktop: 276px expanded, 0px collapsed; the content reclaims the full width.</li>
<li>Tablet/mobile: slide-in drawer with a backdrop; links close it on navigation.</li>
<li>No hover-only navigation: every section is reachable by keyboard and the toggle is a real button.</li>
</ul>
<h2>List surfaces</h2>
<p>Lists show image thumbnails for products, media, projects and team; icons for records without images. Search/filter bars are real GET forms. Row actions open, edit, view or delete with confirmation. Every list paginates.</p>
<h2>Forms</h2>
<p>Model forms use a two-column fieldset layout with a sticky save rail. JSON fields accept lists/objects. Uploads are multipart. Validation errors are inline.</p>
<h2>Settings tabs</h2>
<table><thead><tr><th>Tab</th><th>Controls</th></tr></thead><tbody>
<tr><td>General</td><td>Brand, legal name, domain, currency, locale, timezone, founded year, owner.</td></tr>
<tr><td>Brand</td><td>Logos, mark, favicon, OG image, announcement, demo notice, maintenance.</td></tr>
<tr><td>Theme</td><td>Light/dark colour tokens, fonts, radii, shadows, custom CSS/JS.</td></tr>
<tr><td>Contact</td><td>Phone, emails, address, map, hours.</td></tr>
<tr><td>Social</td><td>Topbar/footer profiles.</td></tr>
<tr><td>Commerce</td><td>Tax, stock, booking rules and feature flags.</td></tr>
<tr><td>Email</td><td>SMTP/API provider, test connection.</td></tr>
<tr><td>Payments</td><td>Stripe/PayPal/Flutterwave credentials, modes and webhook secrets.</td></tr>
<tr><td>Sign-in</td><td>Google/GitHub/LinkedIn/Apple OAuth credentials.</td></tr>
<tr><td>SEO</td><td>Default metadata and verification.</td></tr>
<tr><td>Privacy</td><td>Analytics IDs, cookie banner copy and consent behaviour.</td></tr>
<tr><td>License</td><td>Dakidarts® LicenseHub status.</td></tr>
<tr><td>Distribution</td><td>Edition and storage summary.</td></tr>
</tbody></table>
<h2>Analytics</h2>
<p>First-party page views, unique visitors, conversion, revenue, bookings, devices, top pages, referrers, searches, clicked result pages, services and products. No third-party script is required.</p>
<p>Owners and admins can freeze the current range as a saved report snapshot, download it as JSON and delete old snapshots. Snapshots store the overview, series and top tables so month-end figures do not change when older rows are archived.</p>
<h2>Notification templates</h2>
<p>Space → Notification templates edits the titles and bodies used by order, payment, booking and support notifications. Templates are matched by key, so a buyer can change the wording without touching code. Unknown placeholders render blank; an inactive or missing template falls back to the built-in message.</p>
<h2>Theme</h2>
<p>The console theme toggle stores <code>repcar-console-theme</code>. All components must be checked in light and dark mode. No decorative dots, pulsing indicators, one-corner borders or gradients.</p>
"""),
    "services.html": ("Service workspace", "Bookings, appointments, job cards, estimates and hiring.", """
<h1>Service workspace</h1>
<p>One continuous path: booking request → contact → appointment → job card → estimate → invoice.</p>
<h2>Bookings</h2>
<p>The public form creates a real <code>BookingRequest</code> with a reference, response SLA, priority, source and assigned advisor. Staff can work the queue, add internal notes and convert the request into a job card.</p>
<h2>Appointments</h2>
<p>Bay calendar with start/end, technician, advisor, check-in, mileage, keys and status. Today / checked-in / in-progress / completed counters are live.</p>
<h2>Job cards</h2>
<p><code>WorkOrder</code> stores complaint, diagnosis, vehicle, customer, service, lead technician, assigned technicians, estimated hours, labour rate, discount and signature.</p>
<ul>
<li><strong>Tasks</strong> — title, technician, estimate, status.</li>
<li><strong>Parts</strong> — name, number, qty, cost, price, status and line total.</li>
<li><strong>Time</strong> — technician, minutes, note.</li>
<li><strong>Notes</strong> — internal or customer-visible.</li>
</ul>
<p>Totals recalculate from parts + labour, discount and tax. Creating an invoice copies parts and labour into <code>InvoiceLine</code> rows and marks the job invoiced.</p>
<h2>Vehicle inspections</h2>
<p>Start a health check from any job card. The technician marks each item as pass, monitor, needs repair or not applicable, adds a measurement or note, and completes the report.</p>
<ul>
<li>The report shows checklist progress, pass count, monitor items and safety-critical findings.</li>
<li>Completed reports with sharing enabled appear in the customer account under the vehicle and on the related booking.</li>
<li>Completing a report notifies the customer and sends the branded email if they allow booking email.</li>
<li>Reopening a report keeps the history editable; deleting one is audited.</li>
</ul>
<h2>Technicians and hiring</h2>
<p>Team members carry specialties, certifications, skills, hourly rate and daily capacity. QA and hours logged roll up in the technician list. Hiring uses job openings and an application pipeline with stages, rating and notes.</p>
<h2>Reminders</h2>
<p><code>ServiceReminder</code> links a vehicle to a due date or mileage so the customer account can surface the next service.</p>
"""),
    "commerce.html": ("Commerce", "Products, inventory, carts, coupons and orders.", """
<h1>Commerce</h1>
<h2>Catalogue</h2>
<p>Products have category, tags, gallery, pricing, compare price, SKU, stock, features, specs, fitment, badge, SEO and translations. Product images use the media storage backend.</p>
<h2>Inventory</h2>
<p>Tracked products get low/out alerts. Sales decrement stock and increment sales count; manual adjustments write an <code>InventoryMovement</code> row with stock-after telemetry. The inventory list highlights low and out-of-stock rows.</p>
<h2>Carts and checkout</h2>
<ol>
<li>Guest carts use the session; signed-in carts bind to the user.</li>
<li>Checkout validates contact and shipping, applies a coupon, calculates tax from SiteSettings.</li>
<li>An <code>Order</code> and snapshot <code>OrderItem</code> rows are created.</li>
<li>Stock is decremented; coupon usage increments.</li>
<li>The order redirects to the selected payment provider.</li>
</ol>
<h2>Orders</h2>
<p>The order workbench shows line items, totals, customer, shipping address, payment intents, timeline and fulfilment form. Status changes write an <code>OrderEvent</code> and notify the customer. CSV export is available.</p>
<h2>Reviews</h2>
<p>Product reviews are moderated before publication. Approving recalculates the product's average rating and review count.</p>
<h2>Coupons</h2>
<p>Percentage, fixed and free-shipping coupons with minimum spend, usage cap, per-customer limit and schedule.</p>
"""),
    "payments.html": ("Payments", "Stripe, PayPal and Flutterwave v4 with signed webhooks.", """
<h1>Payments</h1>
<p>Checkout creates a <code>PaymentIntent</code>. Provider secrets are encrypted at rest and write-only in the console. A provider is offered only when enabled, configured and ready.</p>
<h2>Stripe</h2>
<pre><code>POST /v1/checkout/sessions
success_url = /checkout/return/&lt;order&gt;?provider=stripe&amp;session_id={CHECKOUT_SESSION_ID}
metadata[intent] = PAY-...</code></pre>
<p>Webhooks verify <code>Stripe-Signature</code> as HMAC-SHA256 of <code>timestamp.body</code> with a 5-minute tolerance. <code>checkout.session.completed</code> finalises the intent; <code>checkout.session.expired</code> cancels it.</p>
<h2>PayPal</h2>
<p>OAuth client credentials, Orders v2 create, hosted approval, capture and webhook verification through <code>/v1/notifications/verify-webhook-signature</code>.</p>
<h2>Flutterwave v4</h2>
<p>OAuth 2.0 token (10-minute lifetime), customer creation, payment method creation, charge creation, next-action handling, verification and HMAC-SHA256 webhook verification.</p>
<ul>
<li>Card fields are encrypted with AES-256-GCM using the provider encryption key.</li>
<li>Base URL is the sandbox or production v4 environment.</li>
<li><code>X-Idempotency-Key</code> and <code>X-Trace-Id</code> are sent.</li>
<li>OTP, PIN, AVS, redirect and payment-instruction next actions are handled.</li>
</ul>
<h2>Webhooks</h2>
<table><thead><tr><th>Provider</th><th>Endpoint</th></tr></thead><tbody>
<tr><td>Stripe</td><td><code>/webhooks/stripe/</code></td></tr>
<tr><td>PayPal</td><td><code>/webhooks/paypal/</code></td></tr>
<tr><td>Flutterwave</td><td><code>/webhooks/flutterwave/</code></td></tr>
</tbody></table>
<p>Events are stored in <code>WebhookEvent</code> with a unique provider/event ID. Duplicates are acknowledged without repeating fulfilment. A signed success writes a <code>Transaction</code>, updates the order/invoice, notifies customer and staff and logs an audit row.</p>
<h2>Invoices</h2>
<p>Invoices have a public token and a hosted payment page. Each provider button creates an intent for the balance. Line items, tax, discount and amount paid recalculate on save.</p>
<div class="callout callout--warn"><i class="fa-solid fa-shield-halved"></i><div><strong>Never trust an unsigned webhook.</strong> Use the raw request body for signature checks. Never log provider secrets.</div></div>
"""),
    "marketing.html": ("Marketing", "Newsletter, Email Studio, campaigns and providers.", """
<h1>Marketing</h1>
<h2>Newsletter</h2>
<p>Lists support double opt-in, confirm/unsubscribe tokens, suppression and per-recipient tracking. The public footer/section forms post to the subscribe endpoint and show a status message.</p>
<h2>Email Studio</h2>
<p>The Email Studio is a full block editor: a searchable block library (brand header, hero, text, image, button, quote, stats, two columns, divider, spacer, footer and custom HTML), drag-to-reorder structure, undo/redo, device widths, a live rendered preview and a per-block inspector. Image fields open the media library picker, so a photo is chosen once and reused everywhere.</p>
<p>Every transactional and notification email is an editable template with a stable key. The password reset, welcome, order, payment, invoice, booking, appointment, service reminder, support, contact, newsletter and staff notification defaults are seeded on install; a buyer can rewrite the copy or design without touching Python. The template list renders each design in a real preview box, and the editor keeps revisions you can restore.</p>
<figure class="browser-frame"><div class="browser-bar"><i class="fa-solid fa-lock"></i>demo-repcar.dakidarts.com/space/studio/emails/</div><img src="assets/screens/email-editor.jpg" alt="RepCar Email Studio with block library, live preview and inspector" loading="lazy"></figure>
<h2>Banners and popups</h2>
<p>The Banner Studio shares the same visual approach. Pick a template (announcement bar, card, split image, video background, popup card or popup with image), edit the copy and colours, choose media from the library, and watch the live preview. Popups have a delay, frequency (every visit, session, day or week) and position, and each impression, click and dismissal is measured.</p>
<h2>Campaigns</h2>
<ol>
<li>Choose a template, list and optional segment.</li>
<li>Set subject, preheader, from name/email and schedule.</li>
<li>Send now or let the scheduler pick it up.</li>
<li>Recipients receive per-recipient open pixels and click links.</li>
<li>Counts update from <code>CampaignRecipient</code> and <code>EmailEvent</code>.</li>
</ol>
<h2>Providers</h2>
<table><thead><tr><th>Provider</th><th>Transport</th></tr></thead><tbody>
<tr><td>SMTP</td><td>Django SMTP connection</td></tr>
<tr><td>Amazon SES</td><td>boto3 SES</td></tr>
<tr><td>SendGrid</td><td>v3 mail send API</td></tr>
<tr><td>Mailgun</td><td>Messages API</td></tr>
<tr><td>Postmark</td><td>Email API</td></tr>
<tr><td>Resend</td><td>Emails API</td></tr>
</tbody></table>
<p>Secrets are encrypted. The settings screen tests SMTP by opening a connection. Marketing mail always includes an unsubscribe link and respects suppression.</p>
"""),
    "licensing.html": ("Licensing", "Dakidarts® LicenseHub, Codester marketplace licensing and demo mode.", """
<h1>Your licence and edition</h1>
<p class="lead">Thank you for choosing RepCar. Your purchase includes a complete workshop platform, a visual page editor and a staff console. This page explains the two buyer editions, how Dakidarts® enforcement works and what your team can change without writing code.</p>
<div class="table-scroll"><table><thead><tr><th>Edition</th><th>Best for</th><th>LicenseHub key</th><th>Same product features</th></tr></thead><tbody>
<tr><td><strong>Dakidarts®</strong></td><td>Buyers who purchased from dakidarts.com</td><td>Yes, enter it once in the console</td><td>Yes</td></tr>
<tr><td><strong>Codester</strong></td><td>Buyers who purchased from Codester</td><td>No RepCar key; Codester marketplace licence applies</td><td>Yes</td></tr>
</tbody></table></div>

<h2 id="enforcement">How Dakidarts® enforcement works</h2>
<p>LicenseHub is always enforced in the Dakidarts® edition. The edition marker is baked into the archive, and there is no environment variable that disables enforcement or switches the build to Codester. A valid licence is checked against the installation fingerprint and the public domain.</p>
<ul>
<li><strong>Activation</strong> binds the key to this installation and domain.</li>
<li><strong>Revalidation</strong> checks the licence on a schedule and allows a short offline grace window.</li>
<li><strong>Lock screen</strong> replaces the public site and redirects staff to the licence screen until the licence is valid.</li>
<li><strong>One key per production site.</strong> Using one purchase on multiple domains breaches the licence and fails the domain check.</li>
</ul>
<div class="callout callout--warn"><i class="fa-solid fa-lock"></i><div><strong>No buyer bypass.</strong> There is no edition switch or enforcement toggle in <code>.env</code>. Those do not exist in a Dakidarts® package. If you need a development copy, use the edition and licence terms that came with your purchase.</div></div>

<h2 id="benefits">What your Dakidarts® licence gives you</h2>
<p>The licence adds activation and installation protection. It does <strong>not</strong> remove features. Everything below is included and works end to end:</p>
<div class="feature-grid">
  <article class="feature-card"><i class="fa-solid fa-pen-ruler"></i><h3>Edit every page visually</h3><p>Open Content Studio, change sections, preview at desktop/tablet/mobile, save a draft and publish. No template files, no build step.</p></article>
  <article class="feature-card"><i class="fa-solid fa-palette"></i><h3>Change the theme from the dashboard</h3><p>Staff with console access can update brand colours, fonts, radii, shadows, light/dark tokens and custom CSS in <strong>Settings → Theme</strong>. The public site reads those tokens immediately.</p></article>
  <article class="feature-card"><i class="fa-solid fa-image"></i><h3>Replace the brand</h3><p>Upload the logo lockup, square mark, favicon and social image. Update the display name, legal name, tagline, domain, contact details and social profiles.</p></article>
  <article class="feature-card"><i class="fa-solid fa-screwdriver-wrench"></i><h3>Run the workshop</h3><p>Bookings, appointments, job cards, parts, labour, inspections, estimates and invoices are part of the same console.</p></article>
  <article class="feature-card"><i class="fa-solid fa-bag-shopping"></i><h3>Sell parts and take payment</h3><p>Products, stock, carts, coupons, orders, invoices and hosted checkout through enabled providers.</p></article>
  <article class="feature-card"><i class="fa-solid fa-bullhorn"></i><h3>Run marketing and support</h3><p>Newsletter, Email Studio, campaigns, tickets, contact messages, website chat and notifications.</p></article>
</div>

<h2 id="no-code">What staff can change without touching code</h2>
<div class="table-scroll"><table><thead><tr><th>Surface</th><th>What the buyer controls</th></tr></thead><tbody>
<tr><td>Settings → General</td><td>Brand name, legal name, tagline, domain, currency, language, timezone, founded year, owner name</td></tr>
<tr><td>Settings → Brand</td><td>Header logo, square mark, favicon, social image, announcement, maintenance message</td></tr>
<tr><td>Settings → Theme</td><td>All public colour tokens for light and dark, font pair, Google Fonts URL, type scale, radii, shadows, custom CSS/JS</td></tr>
<tr><td>Settings → Contact</td><td>Phone, email, address, map, opening hours</td></tr>
<tr><td>Settings → Social</td><td>Topbar and footer profile links</td></tr>
<tr><td>Settings → Commerce</td><td>Tax, stock rules, booking rules and feature flags</td></tr>
<tr><td>Settings → SEO</td><td>Default title, description and verification</td></tr>
<tr><td>Settings → Privacy</td><td>Analytics IDs, cookie banner copy and consent behaviour</td></tr>
<tr><td>Content Studio</td><td>Every page, section, navigation menu, SEO block, page CSS and per-language content</td></tr>
<tr><td>Space lists</td><td>Services, projects, journal posts, products, team, reviews, FAQs, pricing, orders, bookings and invoices</td></tr>
</tbody></table></div>
<div class="callout"><i class="fa-solid fa-check"></i><div><strong>End to end:</strong> the theme screen saves your tokens to the database and the public base template prints them after the stock stylesheet. You do not edit Python, HTML or CSS to rebrand the site.</div></div>

<h2 id="dakidarts">Activate your Dakidarts® licence</h2>
<p>A licence is tied to the installation and the domain. Activate after the site is reachable on its real HTTPS address.</p>
<ol>
<li>Sign in as the owner. Only the owner can manage licence operations.</li>
<li>Open <strong>Space → License</strong>.</li>
<li>Paste the key from your purchase email and select <strong>Activate</strong>.</li>
<li>Confirm the status, domain and installation ID shown in the console.</li>
<li>Open the public site in a private window. It should load normally, with no licence screen.</li>
</ol>
<div class="callout callout--warn"><i class="fa-solid fa-key"></i><div><strong>Changing domain?</strong> Activate on the final domain. If you move the site, update the licence in the console or contact Dakidarts® support. Do not share your key with another installation.</div></div>

<h2 id="codester">If you bought Codester</h2>
<p>The Codester edition does not use our LicenseHub. There is no activation screen and no outbound licence request. The editor, workshop, shop, payments, marketing, support and console are the same product features.</p>
<p>The Codester marketplace licence still applies to the download and to each site you build with it. Our code does not enforce that marketplace term; it is a legal obligation between you, Codester and the original seller.</p>

<h2 id="demo-mode">Demo mode is an environment flag</h2>
<p><code>REPCAR_DEMO_MODE=1</code> makes a hosted showcase read-only. Visitors can browse, sign in with sample accounts and explore the editor, but saving, publishing, booking, ordering and settings changes are blocked. Use a separate database and never place real customer data in a demo.</p>
<p>Demo mode is not a buyer edition. Buyers receive Dakidarts® or Codester. A Dakidarts® demo still requires a valid licence; a Codester demo remains under the Codester marketplace licence.</p>

<h2 id="care">Caring for your installation</h2>
<ul>
<li><strong>Change the demo accounts.</strong> Replace the seeded owner, advisor, technician and customer credentials before launch.</li>
<li><strong>Keep backups.</strong> Back up the database and media on a schedule. Test a restore.</li>
<li><strong>Protect your key.</strong> Treat the licence key like a password.</li>
<li><strong>Use HTTPS.</strong> Required for secure sign-in, payment webhooks and OAuth callbacks.</li>
<li><strong>Review provider secrets.</strong> Payment and email credentials are write-only in the console; re-enter them if you rotate a key.</li>
<li><strong>Test before launch.</strong> Follow the <a href="first-site.html">first-site checklist</a> and pay a sandbox invoice.</li>
</ul>

<h2 id="more">Need more detail?</h2>
<p><a class="btn btn-primary" href="editions.html">Compare editions side by side</a> <a class="btn btn-outline" href="installation.html">Install locally</a> <a class="btn btn-outline" href="deployment.html">Deploy to a server</a></p>
"""),
    "distribution.html": ("Package contents", "What is in your download, how to verify it and how to keep it safe.", """
<h1>What is in your download</h1>
<p class="lead">Your RepCar archive contains the complete public site, staff console, Content Studio and every connected app. This page explains what each folder is for, how to verify a download and what to back up before an update.</p>

<h2 id="folders">The folders that matter</h2>
<div class="table-scroll"><table><thead><tr><th>Folder or file</th><th>What it does</th><th>Edit it?</th></tr></thead><tbody>
<tr><td><code>apps/</code></td><td>Accounts, pages, catalogue, shop, payments, marketing, support, analytics and licensing.</td><td>No</td></tr>
<tr><td><code>config/</code></td><td>Application settings, URL routing and the production overlay.</td><td>Only with a developer</td></tr>
<tr><td><code>templates/</code></td><td>The page shells and Content Studio section templates.</td><td>No — use the Content Studio</td></tr>
<tr><td><code>static/</code></td><td>The public design system, dashboard assets and images.</td><td>No — upload brand assets in the console</td></tr>
<tr><td><code>locale/</code></td><td>The six interface language catalogues.</td><td>No — page content is translated in the studio</td></tr>
<tr><td><code>deploy/</code></td><td>Reference service files for a Linux server.</td><td>Yes, if you self-host</td></tr>
<tr><td><code>.env.example</code></td><td>The environment template: domain, database, email and package settings.</td><td>Copy to <code>.env</code>, then edit</td></tr>
<tr><td><code>distribution.json</code></td><td>The package name, version and the behaviour flags for this download.</td><td>No — it identifies the release</td></tr>
</tbody></table></div>

<h2 id="verify">Verify the download</h2>
<p>Every archive ships with a matching checksum file. On macOS or Linux, run this in the folder that contains both files:</p>
<pre><code>shasum -a 256 -c repcar-codester-1.0.0.zip.sha256</code></pre>
<p>On Windows PowerShell:</p>
<pre><code>Get-FileHash .\\repcar-codester-1.0.0.zip -Algorithm SHA256</code></pre>
<p>Compare the printed hash with the <code>.sha256</code> file. If it does not match, download the archive again before installing.</p>

<h2 id="safe">Keep these safe</h2>
<ul>
<li><strong>Your <code>.env</code> file</strong> holds the secret key, database password and provider credentials. It is not in the archive and must never be shared.</li>
<li><strong>The database</strong> is the business record: bookings, customers, orders, invoices, pages and settings. Back it up before every update.</li>
<li><strong><code>media/</code></strong> holds uploaded logos, vehicle photos, product images and documents. If you use S3, back up the bucket instead.</li>
<li><strong><code>distribution.json</code></strong> tells you which package and version is installed. Keep it when you copy a new release.</li>
</ul>

<h2 id="updates">Install an update safely</h2>
<ol>
<li>Back up the database, <code>.env</code> and media.</li>
<li>Download the update for the same package and verify the checksum.</li>
<li>Extract the new archive outside the live site.</li>
<li>Copy the new code over the live code, keeping <code>.env</code>, the database and media.</li>
<li>Install dependencies, migrate the database and collect static files.</li>
<li>Restart the site and check the public home page, sign-in, Content Studio, checkout and one payment webhook.</li>
<li>Keep the old release and backup until the new version has been stable for several days.</li>
</ol>

<h2 id="support">When something is missing</h2>
<p>If a folder is absent from your archive, stop before installing. A complete package always contains <code>manage.py</code>, <code>requirements.txt</code>, <code>apps/</code>, <code>templates/</code>, <code>static/</code> and <code>distribution.json</code>. Contact the seller with the archive name and checksum result.</p>
"""),
    "deployment.html": ("Going live", "Put RepCar on a real domain with HTTPS, backups and working webhooks.", """
<h1>Going live</h1>
<p class="lead">This guide takes a working local install to a public HTTPS site: a Linux server, PostgreSQL, Gunicorn, Nginx, a real domain and backups. If your hosting provider offers a managed Python host, use their equivalent controls and keep the same checklist.</p>
<div class="callout"><i class="fa-solid fa-circle-info"></i><div><strong>Before you start.</strong> Finish the <a href="installation.html">local installation</a>, replace the demo content and complete the <a href="first-site.html">first-site checklist</a>. Deploying unfinished content only creates a public demo.</div></div>

<h2 id="architecture">1. How the pieces fit</h2>
<pre><code>Browser
  │ HTTPS 443
  ▼
Nginx  ── /static/ ──► staticfiles/
  │      ── /media/  ──► media/ or S3/CloudFront
  ▼
Gunicorn 127.0.0.1:8000
  ▼
Django (RepCar) ──► PostgreSQL
                ──► SMTP / payment APIs
                ──► LicenseHub (Dakidarts® only)</code></pre>
<p>Nginx accepts public traffic and serves files. Gunicorn runs the application on a private port. PostgreSQL stores the business data. Only Nginx is exposed to the internet.</p>

<h2 id="requirements">2. What you need</h2>
<ul>
<li>Ubuntu 24.04 LTS or a comparable Linux server, 2 GB RAM minimum (4 GB comfortable).</li>
<li>A domain or subdomain, for example <code>shop.example.com</code>.</li>
<li>DNS access to point an <code>A</code> record at the server IP.</li>
<li>SSH access and a non-root user with sudo.</li>
<li>The RepCar archive for your package and its checksum.</li>
</ul>
<pre><code>sudo apt update
sudo apt install python3.12 python3.12-venv python3-pip postgresql nginx certbot python3-certbot-nginx rsync curl</code></pre>

<h2 id="dns">3. Point DNS first</h2>
<p>Create an <code>A</code> record for the domain and confirm it resolves to the server before requesting a certificate:</p>
<pre><code>dig +short shop.example.com</code></pre>

<h2 id="upload">4. Create the app user and upload the archive</h2>
<pre><code>sudo adduser --system --group --home /home/repcar repcar
sudo mkdir -p /home/repcar/apps
sudo chown -R repcar:repcar /home/repcar</code></pre>
<p>From your computer:</p>
<pre><code>scp repcar-codester-1.0.0.zip repcar-codester-1.0.0.zip.sha256 repcar@SERVER_IP:/home/repcar/apps/</code></pre>
<p>On the server, verify and extract:</p>
<pre><code>cd /home/repcar/apps
sha256sum -c repcar-codester-1.0.0.zip.sha256
unzip repcar-codester-1.0.0.zip
mv repcar-codester app
cd app</code></pre>

<h2 id="venv">5. Install Python dependencies</h2>
<pre><code>python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt</code></pre>

<h2 id="postgres">6. Create the PostgreSQL database</h2>
<pre><code>sudo -u postgres psql
CREATE DATABASE repcar;
CREATE USER repcar WITH ENCRYPTED PASSWORD 'use-a-long-password';
ALTER ROLE repcar SET client_encoding TO 'utf8';
ALTER ROLE repcar SET default_transaction_isolation TO 'read committed';
ALTER ROLE repcar SET timezone TO 'UTC';
GRANT ALL PRIVILEGES ON DATABASE repcar TO repcar;
\\q</code></pre>
<p>PostgreSQL 15+ also needs schema ownership:</p>
<pre><code>sudo -u postgres psql -d repcar -c "GRANT ALL ON SCHEMA public TO repcar;"</code></pre>

<h2 id="env">7. Write the production environment file</h2>
<pre><code>cp .env.example .env
nano .env</code></pre>
<p>At minimum:</p>
<pre><code>DJANGO_SECRET_KEY=PASTE_A_LONG_RANDOM_VALUE
DJANGO_DEBUG=0
DJANGO_ALLOWED_HOSTS=shop.example.com
DJANGO_CSRF_TRUSTED_ORIGINS=https://shop.example.com
DJANGO_TIMEZONE=America/New_York

# The edition is baked into the archive. Do not add an edition override.
REPCAR_DEMO_MODE=0

POSTGRES_DB=repcar
POSTGRES_USER=repcar
POSTGRES_PASSWORD=THE_SAME_PASSWORD_AS_ABOVE
POSTGRES_HOST=127.0.0.1
POSTGRES_PORT=5432

DEFAULT_FROM_EMAIL=RepCar &lt;hello@example.com&gt;</code></pre>
<p>Use the package named in your archive. For a Dakidarts® install, activate the licence after the site is reachable on HTTPS. Never paste <code>.env</code> into a ticket or commit it to version control.</p>
<pre><code>chmod 600 .env</code></pre>

<h2 id="migrate">8. Migrate, seed and collect static</h2>
<pre><code>source .venv/bin/activate
python manage.py migrate --noinput
python manage.py seed_repcar
python manage.py collectstatic --noinput</code></pre>
<p>The first seed creates the demo content and accounts. Replace them before launch. On later deploys, skip <code>seed_repcar</code> unless you deliberately want to restore missing seeded records.</p>
<pre><code>chmod -R u+rwX,g+rX staticfiles media
sudo usermod -aG repcar www-data</code></pre>

<h2 id="gunicorn">9. Run Gunicorn with systemd</h2>
<p>Create <code>/etc/systemd/system/repcar.service</code>:</p>
<pre><code>[Unit]
Description=RepCar Gunicorn
After=network.target

[Service]
Type=notify
User=repcar
Group=www-data
WorkingDirectory=/home/repcar/apps/app
EnvironmentFile=/home/repcar/apps/app/.env
Environment=PYTHONUNBUFFERED=1
ExecStart=/home/repcar/apps/app/.venv/bin/gunicorn config.wsgi:application \\
    --workers 3 \\
    --bind 127.0.0.1:8000 \\
    --timeout 90 \\
    --access-logfile - \\
    --error-logfile -
Restart=always

[Install]
WantedBy=multi-user.target</code></pre>
<pre><code>sudo systemctl daemon-reload
sudo systemctl enable --now repcar
sudo systemctl status repcar</code></pre>
<p>Three workers are enough for a workshop site. Increase only after measuring memory and traffic.</p>

<h2 id="nginx">10. Put Nginx in front</h2>
<pre><code>server {
    listen 80;
    server_name shop.example.com;
    client_max_body_size 20m;

    location /static/ { alias /home/repcar/apps/app/staticfiles/; }
    location /media/  { alias /home/repcar/apps/app/media/; }

    location / {
        proxy_pass http://127.0.0.1:8000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }
}</code></pre>
<pre><code>sudo ln -s /etc/nginx/sites-available/repcar /etc/nginx/sites-enabled/repcar
sudo nginx -t
sudo systemctl reload nginx
sudo certbot --nginx -d shop.example.com</code></pre>
<p>After HTTPS works, add <code>SECURE_PROXY_SSL_HEADER</code> handling if your host requires it and confirm <code>DJANGO_CSRF_TRUSTED_ORIGINS</code> uses the HTTPS origin.</p>

<h2 id="storage">11. Media storage</h2>
<p>Local media is fine for one server. For multiple app servers or a CDN, configure the S3 and CloudFront values in <code>.env</code>, move the existing media, then test an upload and a public image URL. Keep the bucket private except for the intended public assets.</p>

<h2 id="webhooks">12. Webhooks and email</h2>
<ol>
<li>Open <strong>Space → Settings → Payments</strong> and save each provider in test mode first.</li>
<li>Copy the webhook URL shown next to the provider into that provider's dashboard.</li>
<li>Run the console connection test, then pay a sandbox invoice and confirm the ledger shows a valid signature.</li>
<li>Switch the provider to live only when the sandbox path works end to end.</li>
<li>Open <strong>Settings → Email</strong>, save the provider, run the connection test and send a real message.</li>
</ol>

<h2 id="updates">13. Deploy an update</h2>
<pre><code>cd /home/repcar/apps
# back up the database and media first
unzip repcar-codester-1.0.1.zip
rsync -a --exclude '.env' --exclude 'db.sqlite3' --exclude 'media' repcar-codester/ app/
cd app
source .venv/bin/activate
pip install -r requirements.txt
python manage.py migrate --noinput
python manage.py collectstatic --noinput
sudo systemctl restart repcar</code></pre>
<p>Check the public home page, sign-in, Content Studio save/publish, checkout and one payment webhook after every deploy.</p>

<h2 id="scheduled">14. Scheduled work</h2>
<p>RepCar ships management commands for recurring work. Run them from cron, systemd timers or your host's scheduler. Always <code>cd</code> into the app directory and use the virtual environment.</p>
<pre><code># every 15 minutes: scheduled campaigns and queued sends
*/15 * * * * cd /home/repcar/apps/app && .venv/bin/python manage.py send_scheduled_campaigns

# daily at 08:00: appointment reminders for the next day
0 8 * * * cd /home/repcar/apps/app && .venv/bin/python manage.py send_appointment_reminders

# weekly: service-due reminders
0 9 * * 1 cd /home/repcar/apps/app && .venv/bin/python manage.py send_service_reminders

# nightly: analytics rollups and notification digests
10 0 * * * cd /home/repcar/apps/app && .venv/bin/python manage.py build_daily_metrics
0 7 * * * cd /home/repcar/apps/app && .venv/bin/python manage.py send_notification_digests

# daily: licence revalidation for Dakidarts®
0 6 * * * cd /home/repcar/apps/app && .venv/bin/python manage.py validate_license</code></pre>
<p>Run each command once by hand after launch, then check the log after the first scheduled run. A silent cron is usually a missing environment file or the wrong working directory.</p>

<h2 id="backups">15. Backups and monitoring</h2>
<ul>
<li>Run <code>pg_dump</code> daily, encrypt the dump and copy it off the server.</li>
<li>Back up <code>media/</code> or version the S3 bucket.</li>
<li>Keep the last two releases so a rollback is a directory swap and a restart.</li>
<li>Monitor disk space, Gunicorn memory, HTTPS expiry and failed payment webhooks.</li>
<li>Test a restore before you need one.</li>
</ul>

<h2 id="troubleshooting">Common production problems</h2>
<div class="table-scroll"><table><thead><tr><th>Symptom</th><th>What to check</th></tr></thead><tbody>
<tr><td>502 Bad Gateway</td><td><code>sudo systemctl status repcar</code>; Gunicorn must be listening on the private port.</td></tr>
<tr><td>DisallowedHost</td><td>Add the exact host to <code>DJANGO_ALLOWED_HOSTS</code>, without <code>https://</code>.</td></tr>
<tr><td>CSRF verification failed</td><td>Set <code>DJANGO_CSRF_TRUSTED_ORIGINS</code> to the full HTTPS origin.</td></tr>
<tr><td>Static files missing</td><td>Run <code>collectstatic</code> and confirm Nginx points at <code>staticfiles/</code>.</td></tr>
<tr><td>Uploads fail</td><td>Raise <code>client_max_body_size</code>, check folder ownership and the storage credentials.</td></tr>
<tr><td>Webhook signature invalid</td><td>Use the raw request body, the correct signing secret and the live/test mode that matches the key.</td></tr>
<tr><td>Licence 402</td><td>Activate the key on the final domain, or contact support if the domain changed.</td></tr>
</tbody></table></div>
"""),
    "i18n.html": ("Languages", "Switch languages, translate page content and keep Arabic RTL intact.", """
<h1>Languages</h1>
<p class="lead">RepCar ships with English, French, Spanish, German, Portuguese and Arabic interfaces. Arabic lays out right to left automatically. Your pages, navigation and messages can be translated without touching code.</p>

<h2 id="switch">Switch the public language</h2>
<p>The language control in the public header changes the interface and remembers the choice for the visitor. Every public page, form, validation message and email template follows the selected language.</p>
<div class="callout"><i class="fa-solid fa-lightbulb"></i><div><strong>Two layers.</strong> The interface (buttons, labels, error messages) is translated for you. The content (headlines, service descriptions, page sections) is translated by your team in the Content Studio.</div></div>

<h2 id="content">Translate page content</h2>
<ol>
<li>Open <strong>Space → Content Studio</strong> and choose the page.</li>
<li>Use the language selector in the topbar to choose French, Spanish, German, Portuguese or Arabic.</li>
<li>Edit the fields you want to override. Fields left empty inherit the English source.</li>
<li>Save the draft, preview on desktop and mobile, then publish.</li>
</ol>
<p>Translations are stored per section, so you can translate the headline of one section without touching the rest of the page. Repeatable items, buttons and alt text can be translated too.</p>

<h2 id="navigation">Translate navigation and labels</h2>
<p>Open the <strong>Navigation</strong> panel in the Content Studio. Each menu item has a translations area for the six languages. Leave a language blank to fall back to the English label. Badges, mega-menu groups and footer links use the same editor.</p>

<h2 id="rtl">Arabic and right-to-left layout</h2>
<p>Arabic switches the page direction to right-to-left. Menus, forms, tables, cards, the Content Studio and the staff console use logical spacing so they mirror correctly. After translating Arabic content, check:</p>
<ul>
<li>The header, account menu and mobile menu.</li>
<li>Forms and their validation messages.</li>
<li>Tables in the staff console and the invoice page.</li>
<li>The Content Studio section list, inspector and preview.</li>
</ul>

<h2 id="emails">Emails and customer messages</h2>
<p>Booking acknowledgements, invoices, support replies, campaign emails and password messages use the customer's language where a translation exists. Brand names and addresses come from <strong>Settings → General and Contact</strong>, so update those once and every language follows.</p>

<h2 id="checklist">Translation checklist</h2>
<ul class="check-list">
<li><i class="fa-solid fa-check"></i><span>Home, About, Services, Contact, Booking, Pricing, FAQ, Privacy and Terms pages.</span></li>
<li><i class="fa-solid fa-check"></i><span>Menu labels, footer links and the booking button.</span></li>
<li><i class="fa-solid fa-check"></i><span>Service names, descriptions and included-items lists.</span></li>
<li><i class="fa-solid fa-check"></i><span>Product names, fitment notes and care instructions.</span></li>
<li><i class="fa-solid fa-check"></i><span>Legal pages, with locally correct wording.</span></li>
<li><i class="fa-solid fa-check"></i><span>One test booking and one test support reply in each language.</span></li>
</ul>
"""),
    "testing.html": ("Launch checklist", "The buyer-side checks that catch broken launches before customers do.", """
<h1>Launch checklist</h1>
<p class="lead">A launch is not finished when the home page looks right. Work through this list in order, test from a private browser window, and keep a copy of every result.</p>

<h2 id="content">1. Content and brand</h2>
<ul class="check-list">
<li><i class="fa-solid fa-check"></i><span>Brand name, legal name, tagline, logo, logo mark, favicon and social image are real, not demo assets.</span></li>
<li><i class="fa-solid fa-check"></i><span>Phone, email, address, opening hours, map and social links are correct in <strong>Settings → Contact</strong>.</span></li>
<li><i class="fa-solid fa-check"></i><span>Home, About, Services, Projects, Team, Reviews, Pricing, FAQ, Contact, Privacy and Terms pages are rewritten.</span></li>
<li><i class="fa-solid fa-check"></i><span>Demo services, projects, products, team members and reviews are deleted or replaced.</span></li>
<li><i class="fa-solid fa-check"></i><span>Every image has useful alt text. No image is a stretched or broken placeholder.</span></li>
</ul>

<h2 id="navigation">2. Navigation and pages</h2>
<ul class="check-list">
<li><i class="fa-solid fa-check"></i><span>Main menu, footer links and booking button point to real pages.</span></li>
<li><i class="fa-solid fa-check"></i><span>Mega-menu groups, badges and translated labels display correctly.</span></li>
<li><i class="fa-solid fa-check"></i><span>No page returns a 404 from the menu, sitemap or footer.</span></li>
<li><i class="fa-solid fa-check"></i><span>Every public page looks correct at desktop, tablet and phone widths, in light and dark themes.</span></li>
<li><i class="fa-solid fa-check"></i><span>Revisions restore the right title, SEO fields and sections.</span></li>
</ul>

<h2 id="money">3. Booking, shop and money</h2>
<ul class="check-list">
<li><i class="fa-solid fa-check"></i><span>Submit a booking from a private window. Confirm the acknowledgement email, staff notification and the request inside <strong>Space → Bookings</strong>.</span></li>
<li><i class="fa-solid fa-check"></i><span>Convert the booking to an appointment and a job card. Add a part and labour, then create an estimate and an invoice.</span></li>
<li><i class="fa-solid fa-check"></i><span>Place a shop order as a guest and as a signed-in customer. Check stock, shipping, tax and the order email.</span></li>
<li><i class="fa-solid fa-check"></i><span>Pay a sandbox invoice with each enabled provider, then refund a small amount from <strong>Space → Payments</strong>.</span></li>
<li><i class="fa-solid fa-check"></i><span>The payment ledger shows the intent, charge, refund and webhook with a valid signature.</span></li>
</ul>

<h2 id="messages">4. Email, marketing and support</h2>
<ul class="check-list">
<li><i class="fa-solid fa-check"></i><span>Run the email provider connection test, then send a campaign preview to yourself and a real test to a second address.</span></li>
<li><i class="fa-solid fa-check"></i><span>Subscribe to the newsletter, confirm the opt-in, click the tracking link and unsubscribe.</span></li>
<li><i class="fa-solid fa-check"></i><span>Open a support ticket and a website chat. Reply as staff and confirm the customer receives email and an in-app notification.</span></li>
<li><i class="fa-solid fa-check"></i><span>Send a contact message, reply as staff and check the delivery copy.</span></li>
</ul>

<h2 id="seo">5. Search and sharing</h2>
<ul class="check-list">
<li><i class="fa-solid fa-check"></i><span>The domain in <strong>Settings → General</strong> is the final public URL.</span></li>
<li><i class="fa-solid fa-check"></i><span>Every page has a unique title and description. The social image preview looks correct.</span></li>
<li><i class="fa-solid fa-check"></i><span><code>/sitemap.xml</code>, <code>/robots.txt</code>, the journal RSS feed and the HTML sitemap load.</span></li>
<li><i class="fa-solid fa-check"></i><span>Structured data for products, services and articles is present when the page type calls for it.</span></li>
<li><i class="fa-solid fa-check"></i><span>No hidden demo or staging page is listed in the sitemap.</span></li>
</ul>

<h2 id="security">6. Accounts and security</h2>
<ul class="check-list">
<li><i class="fa-solid fa-check"></i><span>Every demo account is deleted, renamed or has a new password.</span></li>
<li><i class="fa-solid fa-check"></i><span>Owner and admin accounts use two-factor authentication where possible.</span></li>
<li><i class="fa-solid fa-check"></i><span>Staff roles are correct: advisors cannot open owner settings or the licence screen.</span></li>
<li><i class="fa-solid fa-check"></i><span>Provider secrets are entered fresh and never left in a screenshot or ticket.</span></li>
<li><i class="fa-solid fa-check"></i><span>Account closure and privacy export work from a test customer.</span></li>
</ul>

<h2 id="backups">7. Backups and monitoring</h2>
<ul class="check-list">
<li><i class="fa-solid fa-check"></i><span>A database backup runs daily and a restore has been tested.</span></li>
<li><i class="fa-solid fa-check"></i><span>Media or the S3 bucket is backed up with the same schedule.</span></li>
<li><i class="fa-solid fa-check"></i><span>Someone receives the payment, email and licence alerts.</span></li>
<li><i class="fa-solid fa-check"></i><span>The previous release can be restored if the next update fails.</span></li>
</ul>

<h2 id="after">After launch week</h2>
<ul>
<li>Watch the first real bookings, orders and support tickets for broken assumptions.</li>
<li>Review the payment ledger for failed intents and webhook errors.</li>
<li>Check spam and deliverability after the first campaign.</li>
<li>Ask a customer to complete one path on a phone and report anything confusing.</li>
<li>Re-run this list after any theme, navigation or provider change.</li>
</ul>
"""),
    "screenshots.html": ("Screenshots", "The running demo, not mockups: public site, Content Studio, Space console and money paths.", """
<h1>Screenshots</h1>
<p class="lead">Every capture below comes from the running RepCar build with seeded demo content. Open the <a href="https://demo-repcar.dakidarts.com" target="_blank" rel="noopener">live demo</a> to click the same surfaces yourself.</p>
<div class="callout"><i class="fa-solid fa-camera"></i><div>Screens are shown at 2000×1400 for documentation. The product is responsive; the public site and console are tested at desktop, tablet and mobile widths.</div></div>

<div class="shot-group">
  <h2>Public site</h2>
  <p>Photography-led pages, real forms and database-driven sections. Every page below is editable in the Content Studio.</p>
  <div class="shot-grid shot-grid--3">
    <figure class="shot-card"><img src="assets/screens/home.jpg" alt="RepCar public home page" loading="lazy"><figcaption><strong>Home</strong><span>Editorial hero, booking rail, services and journal.</span></figcaption></figure>
    <figure class="shot-card"><img src="assets/screens/services.jpg" alt="RepCar services archive" loading="lazy"><figcaption><strong>Services</strong><span>Categories, filters and service cards.</span></figcaption></figure>
    <figure class="shot-card"><img src="assets/screens/service-detail.jpg" alt="RepCar service detail page" loading="lazy"><figcaption><strong>Service detail</strong><span>Scope, pricing, symptoms and booking CTA.</span></figcaption></figure>
    <figure class="shot-card"><img src="assets/screens/projects.jpg" alt="RepCar project archive" loading="lazy"><figcaption><strong>Projects</strong><span>Case studies with vehicle and category filters.</span></figcaption></figure>
    <figure class="shot-card"><img src="assets/screens/project-detail.jpg" alt="RepCar project detail" loading="lazy"><figcaption><strong>Project detail</strong><span>Before/after story and specification rail.</span></figcaption></figure>
    <figure class="shot-card"><img src="assets/screens/journal.jpg" alt="RepCar journal" loading="lazy"><figcaption><strong>Journal</strong><span>Editorial archive with categories and tags.</span></figcaption></figure>
    <figure class="shot-card"><img src="assets/screens/journal-article.jpg" alt="RepCar journal article" loading="lazy"><figcaption><strong>Journal article</strong><span>Long-form story with author and related reading.</span></figcaption></figure>
    <figure class="shot-card"><img src="assets/screens/journal-comments.jpg" alt="RepCar journal comments" loading="lazy"><figcaption><strong>Comments</strong><span>Moderated reader questions and technician replies.</span></figcaption></figure>
    <figure class="shot-card"><img src="assets/screens/shop.jpg" alt="RepCar shop" loading="lazy"><figcaption><strong>Shop</strong><span>Photography-led catalogue with filters.</span></figcaption></figure>
    <figure class="shot-card"><img src="assets/screens/product.jpg" alt="RepCar product detail" loading="lazy"><figcaption><strong>Product detail</strong><span>Gallery, fitment, specs, stock and add-to-cart.</span></figcaption></figure>
    <figure class="shot-card"><img src="assets/screens/booking.jpg" alt="RepCar booking" loading="lazy"><figcaption><strong>Booking</strong><span>Vehicle, service, slot and contact request.</span></figcaption></figure>
    <figure class="shot-card"><img src="assets/screens/contact.jpg" alt="RepCar contact page" loading="lazy"><figcaption><strong>Contact</strong><span>Message form, hours, map and direct channels.</span></figcaption></figure>
    <figure class="shot-card"><img src="assets/screens/cookie-consent.jpg" alt="RepCar cookie consent banner" loading="lazy"><figcaption><strong>Cookie consent</strong><span>Optional analytics and advertising stay blocked until a visitor chooses.</span></figcaption></figure>
    <figure class="shot-card"><img src="assets/screens/team.jpg" alt="RepCar team page" loading="lazy"><figcaption><strong>Team</strong><span>Technicians, specialties and certifications.</span></figcaption></figure>
    <figure class="shot-card"><img src="assets/screens/pricing.jpg" alt="RepCar pricing page" loading="lazy"><figcaption><strong>Pricing</strong><span>Service plans and comparison bands.</span></figcaption></figure>
    <figure class="shot-card"><img src="assets/screens/faq.jpg" alt="RepCar FAQ page" loading="lazy"><figcaption><strong>FAQ</strong><span>Grouped questions with accessible disclosures.</span></figcaption></figure>
    <figure class="shot-card"><img src="assets/screens/invoice.jpg" alt="RepCar public invoice" loading="lazy"><figcaption><strong>Invoice</strong><span>Line items, balance and hosted payment page.</span></figcaption></figure>
    <figure class="shot-card"><img src="assets/screens/careers.jpg" alt="RepCar careers page" loading="lazy"><figcaption><strong>Careers</strong><span>Live roles, perks and the application form.</span></figcaption></figure>
  </div>
</div>

<div class="shot-group">
  <h2>Content Studio and media</h2>
  <p>The editing surface: section list, live preview, inspector, media library and Email Studio.</p>
  <div class="shot-grid shot-grid--3">
    <figure class="shot-card"><img src="assets/screens/studio.jpg" alt="RepCar Content Studio" loading="lazy"><figcaption><strong>Content Studio</strong><span>Left rail, live preview and right inspector.</span></figcaption></figure>
    <figure class="shot-card"><img src="assets/screens/media.jpg" alt="RepCar media library with details drawer" loading="lazy"><figcaption><strong>Media library</strong><span>Facets, bulk actions and a drawer with dimensions, variants, tags, CDN state and usage.</span></figcaption></figure>
    <figure class="shot-card"><img src="assets/screens/emails.jpg" alt="RepCar Email Studio template list" loading="lazy"><figcaption><strong>Email Studio</strong><span>Every transactional, notification and marketing template with a rendered preview box.</span></figcaption></figure>
    <figure class="shot-card"><img src="assets/screens/email-editor.jpg" alt="RepCar Email Studio block editor" loading="lazy"><figcaption><strong>Email editor</strong><span>Block library, drag reorder, undo/redo, device preview, inspector and media picker.</span></figcaption></figure>
    <figure class="shot-card"><img src="assets/screens/banners.jpg" alt="RepCar Banner Studio list" loading="lazy"><figcaption><strong>Banner studio</strong><span>Announcement bars, cards, video and popups with real impressions and clicks.</span></figcaption></figure>
    <figure class="shot-card"><img src="assets/screens/banner-editor.jpg" alt="RepCar Banner Studio editor" loading="lazy"><figcaption><strong>Banner editor</strong><span>Template gallery, live preview, popup scheduling and library media.</span></figcaption></figure>
  </div>
</div>

<div class="shot-group">
  <h2>Space console</h2>
  <p>Staff surfaces with real aggregates, paginated lists, drawers, tabs and provider health.</p>
  <div class="shot-grid shot-grid--3">
    <figure class="shot-card"><img src="assets/screens/dashboard.jpg" alt="RepCar Space dashboard" loading="lazy"><figcaption><strong>Dashboard</strong><span>Revenue, bookings, traffic and operations.</span></figcaption></figure>
    <figure class="shot-card"><img src="assets/screens/dashboard-light.jpg" alt="RepCar dashboard in light theme" loading="lazy"><figcaption><strong>Light theme</strong><span>The same console with the light token set.</span></figcaption></figure>
    <figure class="shot-card"><img src="assets/screens/dashboard-bookings.jpg" alt="RepCar booking queue" loading="lazy"><figcaption><strong>Booking queue</strong><span>New, scheduled and contacted requests.</span></figcaption></figure>
    <figure class="shot-card"><img src="assets/screens/workorder.jpg" alt="RepCar work order" loading="lazy"><figcaption><strong>Job card</strong><span>Parts, labour, tasks, time and invoice handoff.</span></figcaption></figure>
    <figure class="shot-card"><img src="assets/screens/inspection.jpg" alt="RepCar vehicle inspection checklist" loading="lazy"><figcaption><strong>Vehicle inspection</strong><span>Checklist results, measurements and a shared customer summary.</span></figcaption></figure>
    <figure class="shot-card"><img src="assets/screens/order.jpg" alt="RepCar order detail" loading="lazy"><figcaption><strong>Order detail</strong><span>Line items, payment, fulfilment and events.</span></figcaption></figure>
    <figure class="shot-card"><img src="assets/screens/products.jpg" alt="RepCar product list" loading="lazy"><figcaption><strong>Products</strong><span>Thumbnails, stock, price and filters.</span></figcaption></figure>
    <figure class="shot-card"><img src="assets/screens/analytics.jpg" alt="RepCar analytics" loading="lazy"><figcaption><strong>Analytics</strong><span>First-party traffic, revenue and bookings.</span></figcaption></figure>
    <figure class="shot-card"><img src="assets/screens/analytics-reports.jpg" alt="RepCar analytics saved reports and search clicks" loading="lazy"><figcaption><strong>Reports &amp; search clicks</strong><span>Frozen snapshots, downloadable JSON and the result pages visitors open.</span></figcaption></figure>
    <figure class="shot-card"><img src="assets/screens/settings.jpg" alt="RepCar settings" loading="lazy"><figcaption><strong>Settings</strong><span>Brand, theme, contact, payments and auth.</span></figcaption></figure>
    <figure class="shot-card"><img src="assets/screens/settings-privacy.jpg" alt="RepCar privacy and consent settings" loading="lazy"><figcaption><strong>Privacy settings</strong><span>Analytics IDs, cookie banner copy and consent behaviour.</span></figcaption></figure>
    <figure class="shot-card"><img src="assets/screens/notification-templates.jpg" alt="RepCar notification templates" loading="lazy"><figcaption><strong>Notification templates</strong><span>Editable titles and bodies for order, payment, booking and support notices.</span></figcaption></figure>
    <figure class="shot-card"><img src="assets/screens/support.jpg" alt="RepCar support inbox" loading="lazy"><figcaption><strong>Support</strong><span>Tickets, messages and website chat.</span></figcaption></figure>
    <figure class="shot-card"><img src="assets/screens/payments.jpg" alt="RepCar payment ledger" loading="lazy"><figcaption><strong>Payments</strong><span>Intents, charges, refunds and signed webhooks.</span></figcaption></figure>
  </div>
</div>

<div class="shot-group">
  <h2>Customer account</h2>
  <p>Secure sign-in on the public shell, then a connected account for vehicles, bookings, orders, invoices, support, notifications and privacy.</p>
  <div class="shot-grid shot-grid--3">
    <figure class="shot-card"><img src="assets/screens/auth.jpg" alt="RepCar sign-in" loading="lazy"><figcaption><strong>Sign in</strong><span>Split layout with secure account context.</span></figcaption></figure>
    <figure class="shot-card"><img src="assets/screens/signup.jpg" alt="RepCar create account" loading="lazy"><figcaption><strong>Create account</strong><span>Real validation, terms and marketing opt-in.</span></figcaption></figure>
    <figure class="shot-card"><img src="assets/screens/account.jpg" alt="RepCar customer account home" loading="lazy"><figcaption><strong>Account home</strong><span>Profile panel with counters, grouped navigation, appointments, balance and support.</span></figcaption></figure>
    <figure class="shot-card"><img src="assets/screens/account-profile.jpg" alt="RepCar account profile page" loading="lazy"><figcaption><strong>Profile</strong><span>Profile photo, contact details, locale, timezone and marketing preference.</span></figcaption></figure>
    <figure class="shot-card"><img src="assets/screens/vehicle-history.jpg" alt="RepCar customer vehicle history" loading="lazy"><figcaption><strong>Vehicle history</strong><span>Health checks, reminders, job cards and bookings.</span></figcaption></figure>
    <figure class="shot-card"><img src="assets/screens/payment-methods.jpg" alt="RepCar saved payment methods" loading="lazy"><figcaption><strong>Saved cards</strong><span>Stripe-backed cards, default choice and remote detach.</span></figcaption></figure>
    <figure class="shot-card"><img src="assets/screens/account-privacy.jpg" alt="RepCar account privacy controls" loading="lazy"><figcaption><strong>Privacy controls</strong><span>Data export, consent choices and account closure.</span></figcaption></figure>
  </div>
</div>
"""),
}

TOPBAR = [("Features", "features.html"), ("Install", "installation.html"), ("Content Studio", "content-studio.html"), ("Editions", "editions.html"), ("Going live", "deployment.html"), ("Screenshots", "screenshots.html")]


def shell(title: str, description: str, current: str, body: str, *, landing: bool = False, canonical: str = "") -> str:
    canonical = canonical or f"https://repcar.dakidarts.com/{current or ''}"
    nav = "".join(f'<a href="{url}" class="{"active" if current == url else ""}">{label}</a>' for label, url in TOPBAR)
    nav_controls = "primaryNav" if landing else "docsSidebar"
    if landing:
        main = body
    else:
        groups = ""
        for group, links in NAV:
            groups += f'<div class="docs-group">{group}</div>'
            groups += "".join(f'<a href="{url}" class="{"active" if current == url else ""}">{label}</a>' for label, url in links)
        main = f'''<div class="docs-layout">
  <aside class="docs-sidebar" id="docsSidebar" aria-label="Documentation">
    <div class="docs-search"><i class="fa-solid fa-magnifying-glass"></i><input type="search" placeholder="Search the manual…" aria-label="Search documentation" data-docs-search></div>
    <nav class="docs-nav">{groups}</nav>
  </aside>
  <main class="docs-main"><article>{body}</article></main>
</div>'''
    return f'''<!doctype html>
<html lang="en" data-theme="light">
<head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} — RepCar documentation</title>
<meta name="description" content="{description}">
<meta name="robots" content="index,follow">
<link rel="canonical" href="{canonical}">
<meta property="og:title" content="{title} — RepCar"><meta property="og:description" content="{description}">
<meta property="og:type" content="website"><meta property="og:url" content="{canonical}">
<meta name="theme-color" content="#0b2154">
<link rel="icon" href="assets/favicon.svg">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&family=Sora:wght@500;600;700&display=swap" rel="stylesheet">
<link href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.7.2/css/all.min.css" rel="stylesheet">
<link rel="stylesheet" href="assets/docs.css">
</head>
<body>
<a class="skip-link" href="#main">Skip to content</a>
<header class="topbar"><div class="topbar-inner">
  <button class="icon-btn mobile-toggle" type="button" data-nav-toggle aria-label="Open documentation menu" aria-controls="{nav_controls}" aria-expanded="false"><i class="fa-solid fa-bars"></i></button>
  <a class="brand" href="index.html"><img src="assets/favicon.svg" alt="" width="32" height="32"><div><strong>RepCar</strong><span>Documentation</span></div></a>
  <nav class="topnav" id="primaryNav" aria-label="Primary">{nav}</nav>
  <div class="top-actions">
    <button class="icon-btn" type="button" data-theme-toggle aria-label="Toggle colour theme"><i class="fa-regular fa-moon"></i></button>
    <a class="btn btn-sm btn-outline" href="https://demo-repcar.dakidarts.com" target="_blank" rel="noopener">Live demo <i class="fa-solid fa-arrow-up-right-from-square"></i></a>
    <a class="btn btn-sm btn-primary" href="https://dakidarts.com" target="_blank" rel="noopener">Buy</a>
  </div>
</div></header>
<main id="main">{main}</main>
<dialog class="lightbox" data-lightbox-dialog aria-labelledby="lightboxTitle">
  <div class="lightbox__bar"><span class="lightbox__title" id="lightboxTitle">Screenshot</span><div class="lightbox__actions"><button class="lightbox__btn" type="button" data-lightbox-prev aria-label="Previous screenshot"><i class="fa-solid fa-chevron-left"></i></button><button class="lightbox__btn" type="button" data-lightbox-next aria-label="Next screenshot"><i class="fa-solid fa-chevron-right"></i></button><button class="lightbox__btn" type="button" data-lightbox-close aria-label="Close preview"><i class="fa-solid fa-xmark"></i></button></div></div>
  <div class="lightbox__stage"><img data-lightbox-image src="" alt=""><p class="lightbox__caption" data-lightbox-caption></p></div>
</dialog>
<footer class="footer"><div class="footer-inner"><span>RepCar · Django 5.2 · v1.0.0</span><span><a href="overview.html">Manual</a> · <a href="deployment.html">Going live</a> · <a href="licensing.html">License</a> · <a href="https://dakidarts.com" target="_blank" rel="noopener">Dakidarts®</a></span></div></footer>
<script src="assets/docs.js"></script>
</body>
</html>'''


def landing() -> str:
    body = '''
<section class="hero"><div class="container">
  <div>
    <span class="eyebrow"><i class="fa-solid fa-wrench"></i> Django 5.2 · automotive service platform</span>
    <h1>The workshop site.<br>The back office.<br>The money path.</h1>
    <p>RepCar is a complete Django application for an independent auto shop: visual pages, a service workbench, commerce, payments, marketing, support and six locales. Launch the demo, open the editor, change the business — without touching Python.</p>
    <div class="hero-actions"><a class="btn btn-primary" href="https://demo-repcar.dakidarts.com" target="_blank" rel="noopener">Open the live demo <i class="fa-solid fa-arrow-right"></i></a><a class="btn btn-outline" href="features.html">See all features</a><a class="btn btn-outline" href="installation.html">Install RepCar</a></div>
    <div class="hero-proof"><span><i class="fa-solid fa-check"></i> 55 editor sections</span><span><i class="fa-solid fa-check"></i> Stripe, PayPal, Flutterwave</span><span><i class="fa-solid fa-check"></i> 6 locales incl. RTL</span><span><i class="fa-solid fa-check"></i> Dakidarts® and Codester</span></div>
  </div>
  <figure class="browser-frame" style="margin:0"><div class="browser-bar"><i class="fa-solid fa-lock"></i>demo-repcar.dakidarts.com</div><img src="assets/screens/home.jpg" alt="RepCar public home page" width="2000" height="1400"></figure>
</div></section>

<section class="landing-section"><div class="container">
  <div class="section-head"><span class="eyebrow">Built for the whole business</span><h2>Not a theme. A working workshop platform.</h2><p>Most templates stop at the marketing page. RepCar continues into the booking queue, the job card, the estimate, the invoice and the payment webhook.</p></div>
  <div class="feature-grid">
    <article class="feature-card"><i class="fa-solid fa-pen-ruler"></i><h3>Shopify-style editor</h3><p>Left rail, live iframe, right inspector, repeaters, device sizes, drafts, revisions, media and per-language overrides.</p></article>
    <article class="feature-card"><i class="fa-solid fa-screwdriver-wrench"></i><h3>Service workbench</h3><p>Bookings, SLA, appointments, job cards, parts, time, notes, inspections, estimates and invoices.</p></article>
    <article class="feature-card"><i class="fa-solid fa-credit-card"></i><h3>Money paths included</h3><p>Stripe Checkout, PayPal Orders v2 and Flutterwave v4 with signed, idempotent webhooks and hosted invoices.</p></article>
    <article class="feature-card"><i class="fa-solid fa-bullhorn"></i><h3>Marketing studio</h3><p>Newsletter double opt-in, segments, Email Studio, campaigns, SMTP/API providers and tracking.</p></article>
    <article class="feature-card"><i class="fa-solid fa-chart-line"></i><h3>First-party telemetry</h3><p>Page views, searches, conversion, revenue and booking analytics from your own database. No third-party tracker required.</p></article>
    <article class="feature-card"><i class="fa-solid fa-globe"></i><h3>Six locales, RTL ready</h3><p>English, French, Spanish, German, Portuguese and Arabic with manually written UI catalogues.</p></article>
  </div>
</div></section>

<section class="landing-section section-muted"><div class="container">
  <div class="split-feature">
    <figure class="split-media" style="margin:0"><img src="assets/screens/studio.jpg" alt="Content Studio with sections, live preview and inspector" loading="lazy"><figcaption>The editor that ships with the site: sections, live preview, inspector, publish.</figcaption></figure>
    <div class="split-copy"><span class="eyebrow">Content Studio</span><h2>Rebuild a page in an afternoon.</h2><p>Every public page is a database record made of sections. Change the hero, reorder the services, add a testimonial band and publish when it is ready. The live page stays untouched while you work on a draft.</p><ul class="check-list"><li><i class="fa-solid fa-check"></i><span><strong>Three-column workspace</strong> with click-to-select preview and grouped fields.</span></li><li><i class="fa-solid fa-check"></i><span><strong>Drafts and revisions</strong> so a bad edit never becomes the live page.</span></li><li><i class="fa-solid fa-check"></i><span><strong>Media, icons and links</strong> with a picker instead of path typing.</span></li><li><i class="fa-solid fa-check"></i><span><strong>Per-language content</strong> overrides without duplicating the page.</span></li></ul><a class="btn btn-primary" href="content-studio.html">Tour the editor <i class="fa-solid fa-arrow-right"></i></a></div>
  </div>
  <div class="split-feature split-feature--flip">
    <figure class="split-media" style="margin:0"><img src="assets/screens/workorder.jpg" alt="Job card with parts, labour, notes and totals" loading="lazy"><figcaption>A job card with real parts, labour, tax and invoice handoff.</figcaption></figure>
    <div class="split-copy"><span class="eyebrow">Workshop</span><h2>From booking to invoice, one record.</h2><p>The public booking form creates a request. Staff convert it into an appointment and a job card, add parts and labour, then create an invoice from the same work. No re-typing the vehicle or the customer.</p><ul class="check-list"><li><i class="fa-solid fa-check"></i><span>Response SLA, priority, source and assigned advisor.</span></li><li><i class="fa-solid fa-check"></i><span>Parts, tasks, time entries, internal notes and inspection.</span></li><li><i class="fa-solid fa-check"></i><span>Totals recalculate from parts and labour, discount and tax.</span></li><li><i class="fa-solid fa-check"></i><span>Hosted invoice with a public payment page.</span></li></ul><a class="btn btn-primary" href="services.html">See the service workspace</a></div>
  </div>
  <div class="split-feature">
    <figure class="split-media" style="margin:0"><img src="assets/screens/dashboard.jpg" alt="Space dashboard with revenue, bookings and operational health" loading="lazy"><figcaption>The console: revenue, bookings, traffic and provider health in one view.</figcaption></figure>
    <div class="split-copy"><span class="eyebrow">Space console</span><h2>A back office staff can actually use.</h2><p>Navy sidebar, quiet surfaces, real counts and paginated lists. Purpose-built console components with RepCar colours, Font Awesome icons and light/dark themes. No Django admin screens.</p><ul class="check-list"><li><i class="fa-solid fa-check"></i><span>Bookings, orders, job cards, invoices and estimates.</span></li><li><i class="fa-solid fa-check"></i><span>Products, inventory, coupons and moderated reviews.</span></li><li><i class="fa-solid fa-check"></i><span>Email Studio, campaigns, support inbox and media library.</span></li><li><i class="fa-solid fa-check"></i><span>Settings, users, audit log, system health and licence status.</span></li></ul><a class="btn btn-primary" href="dashboard.html">Tour the console</a></div>
  </div>
</div></section>

<section class="landing-section"><div class="container">
  <div class="section-head"><span class="eyebrow">Product tour</span><h2>Captured from the running build.</h2><p>These are not mockups. Every screenshot comes from the seeded demo with the same code that ships in the archive.</p></div>
  <div class="shot-grid shot-grid--3">
    <figure class="shot-card"><img src="assets/screens/services.jpg" alt="Services page" loading="lazy"><figcaption><strong>Services</strong><span>Categories, comparisons and a booking rail.</span></figcaption></figure>
    <figure class="shot-card"><img src="assets/screens/shop.jpg" alt="Shop" loading="lazy"><figcaption><strong>Shop</strong><span>Photography-led catalogue with filters.</span></figcaption></figure>
    <figure class="shot-card"><img src="assets/screens/booking.jpg" alt="Booking" loading="lazy"><figcaption><strong>Booking</strong><span>Vehicle, service, slot and contact in one request.</span></figcaption></figure>
    <figure class="shot-card"><img src="assets/screens/media.jpg" alt="Media library" loading="lazy"><figcaption><strong>Media library</strong><span>Folders, dimensions and usage.</span></figcaption></figure>
    <figure class="shot-card"><img src="assets/screens/emails.jpg" alt="Email Studio" loading="lazy"><figcaption><strong>Email Studio</strong><span>Blocks, live preview and compiled HTML.</span></figcaption></figure>
    <figure class="shot-card"><img src="assets/screens/invoice.jpg" alt="Public invoice" loading="lazy"><figcaption><strong>Invoice</strong><span>Line items and a hosted payment page.</span></figcaption></figure>
  </div>
  <p style="margin-top:1rem"><a class="btn btn-outline" href="screenshots.html">Open the full gallery <i class="fa-solid fa-arrow-right"></i></a></p>
</div></section>

<section class="landing-section section-muted"><div class="container">
  <div class="section-head"><span class="eyebrow">Editions</span><h2>Buy the edition that matches the licence.</h2><p>The product is the same. The runtime behaviour around licensing is not. Pick the archive you purchased and follow its guide.</p></div>
  <div class="edition-grid">
    <article class="edition-card edition-card--featured"><span class="edition-tag"><i class="fa-solid fa-key"></i> Dakidarts®</span><h3>Licence enforced</h3><p>Sold on dakidarts.com. LicenseHub activation binds the installation to the domain in production.</p><ul><li><i class="fa-solid fa-check"></i> Activation and certificate verification</li><li><i class="fa-solid fa-check"></i> Public 402 screen until valid</li><li><i class="fa-solid fa-check"></i> Same features and updates</li></ul><a class="btn btn-primary" href="editions.html">Compare editions</a></article>
    <article class="edition-card"><span class="edition-tag"><i class="fa-solid fa-bag-shopping"></i> Codester</span><h3>Marketplace licensed</h3><p>Sold on Codester. Our LicenseHub returns immediately, but the Codester marketplace licence still applies to the download and each site.</p><ul><li><i class="fa-solid fa-check"></i> No RepCar key</li><li><i class="fa-solid fa-check"></i> Identical product features</li><li><i class="fa-solid fa-check"></i> Codester marketplace terms</li></ul><a class="btn btn-outline" href="editions.html#codester">Codester details</a></article>
    <article class="edition-card"><span class="edition-tag"><i class="fa-solid fa-flask"></i> Demo mode</span><h3>Environment flag</h3><p>Set <code>REPCAR_DEMO_MODE=1</code> on a separate database for a read-only showcase. It is not a buyer edition.</p><ul><li><i class="fa-solid fa-check"></i> No real customer data</li><li><i class="fa-solid fa-check"></i> Safe for public traffic</li><li><i class="fa-solid fa-check"></i> Works on staging copies</li></ul><a class="btn btn-outline" href="editions.html#demo-mode">Demo mode details</a></article>
  </div>
</div></section>

<section class="landing-section"><div class="container">
  <div class="section-head"><span class="eyebrow">From purchase to live</span><h2>Four steps, documented in plain language.</h2><p>You do not need to be a Django expert. The manual explains the terminal commands, the environment file and the production server one step at a time.</p></div>
  <div class="steps-grid">
    <article class="step-card"><div class="step-card__num">1</div><h3>Unzip and verify</h3><p>Check the SHA-256 checksum and extract the archive for your edition.</p></article>
    <article class="step-card"><div class="step-card__num">2</div><h3>Run locally</h3><p>Create a virtual environment, install requirements, migrate and seed.</p></article>
    <article class="step-card"><div class="step-card__num">3</div><h3>Rebrand</h3><p>Replace the brand, colours, pages, catalog and demo accounts in the console.</p></article>
    <article class="step-card"><div class="step-card__num">4</div><h3>Deploy</h3><p>PostgreSQL, Gunicorn, Nginx, HTTPS, email, payments and backups.</p></article>
  </div>
  <p style="margin-top:1.2rem"><a class="btn btn-primary" href="installation.html">Start the installation guide</a> <a class="btn btn-outline" href="first-site.html">First-site checklist</a></p>
</div></section>

<section class="landing-section section-muted"><div class="container">
  <div class="section-head"><span class="eyebrow">Questions buyers ask</span><h2>Before you install.</h2></div>
  <div class="faq-list">
    <details><summary>Can I change every page without code?</summary><p>Yes. Public pages are database records with JSON sections. The Content Studio exposes the schema fields, media pickers, SEO, navigation and per-language overrides. Template pages cover service, project, journal, product and team detail routes.</p></details>
    <details><summary>Do I need a licence key for Codester?</summary><p>No. The Codester archive is set to <code>codester</code>, and the licence middleware returns immediately. There is no activation screen, no outbound licence call and no 402 page.</p></details>
    <details><summary>Which payment providers work out of the box?</summary><p>Stripe Checkout, PayPal Orders v2 and Flutterwave v4. Each adapter uses real HTTP calls, encrypted secrets, signed webhooks and idempotent fulfilment. A provider is only offered at checkout when it is enabled, configured and ready.</p></details>
    <details><summary>Can I use my own domain and branding?</summary><p>Yes. SiteSettings and ThemeSettings are the single source of truth for name, legal name, domain, contact details, logos, favicon, social links, colours, fonts, radii and SEO. No brand values are hardcoded in the templates.</p></details>
    <details><summary>What happens to the demo content?</summary><p><code>seed_repcar</code> creates a complete starting site. Replace or delete the demo services, projects, posts, products, team, reviews, pages and accounts before launch. The first-site checklist lists every surface.</p></details>
    <details><summary>Is there a build step for the frontend?</summary><p>No. Public and dashboard assets are checked in. Font Awesome and Bootstrap are local or CDN as in the original template. The editor and dashboard use plain JavaScript, not a framework.</p></details>
  </div>
</div></section>

<section class="cta-band"><div class="container">
  <div><h2>Open the demo. Then read the manual.</h2><p>Click through the public site, the editor, the workshop and the shop. When you are ready, the installation guide starts from the archive you received.</p></div>
  <div class="hero-actions"><a class="btn btn-primary" href="https://demo-repcar.dakidarts.com" target="_blank" rel="noopener">Live demo <i class="fa-solid fa-arrow-up-right-from-square"></i></a><a class="btn btn-outline" href="installation.html">Installation guide</a></div>
</div></section>
'''
    return shell("RepCar documentation", "RepCar is a production-grade Django 5.2 automotive service platform with an editable Content Studio, workshop workbench, commerce, payments, marketing and six locales.", "", body, landing=True, canonical="https://repcar.dakidarts.com/")


def main():
    (ROOT / "index.html").write_text(landing())
    full_width = {"features.html"}
    for filename, (title, description, content) in PAGES.items():
        (ROOT / filename).write_text(shell(title, description, filename, content, landing=filename in full_width))
    (ROOT / "404.html").write_text(shell("Page not found", "The page you requested could not be found.", "404.html", '<h1>404</h1><p>That page is not in the manual. <a href="index.html">Return to the docs home</a>.</p>'))
    sitemap = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for filename in ["index.html"] + list(PAGES):
        url = "https://repcar.dakidarts.com/" + ("" if filename == "index.html" else filename)
        sitemap.append(f"<url><loc>{url}</loc><changefreq>monthly</changefreq><priority>{'1.0' if filename == 'index.html' else '0.7'}</priority></url>")
    sitemap.append("</urlset>")
    (ROOT / "sitemap.xml").write_text("\n".join(sitemap))
    (ROOT / "robots.txt").write_text("User-agent: *\nAllow: /\nSitemap: https://repcar.dakidarts.com/sitemap.xml\n")
    print(f"built {len(PAGES) + 2} documentation pages")


if __name__ == "__main__":
    main()
