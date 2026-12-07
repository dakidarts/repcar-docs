#!/usr/bin/env python3
"""Build the static RepCar documentation site."""

from __future__ import annotations

from pathlib import Path

ROOT = Path(__file__).resolve().parent

NAV = [
    ("Start", [("Overview", "overview.html"), ("Installation", "installation.html")]),
    ("Product", [
        ("Content Studio", "content-studio.html"),
        ("Space dashboard", "dashboard.html"),
        ("Service workspace", "services.html"),
        ("Commerce", "commerce.html"),
        ("Payments", "payments.html"),
        ("Marketing", "marketing.html"),
    ]),
    ("Operations", [
        ("Licensing", "licensing.html"),
        ("Distribution", "distribution.html"),
        ("Deployment", "deployment.html"),
        ("Internationalisation", "i18n.html"),
        ("Testing", "testing.html"),
    ]),
    ("Gallery", [("Screenshots", "screenshots.html")]),
]

PAGES = {
    "overview.html": ("Overview", "What RepCar is, who it is for and what ships.", """
<h1>RepCar, end to end</h1>
<p class="lead">RepCar is a Django 5.2 automotive service platform built from a polished static HTML template. It is not a UI kit with empty placeholders: public pages, the visual editor, the workshop workbench, commerce, payments, marketing, support, notifications and analytics are wired.</p>
<div class="callout"><i class="fa-solid fa-circle-info"></i><div><strong>Start here.</strong> Run the quick start, seed the demo, then open <code>/space/studio/</code> and rebuild a page.</div></div>
<h2>What ships</h2>
<table><thead><tr><th>Surface</th><th>What is included</th></tr></thead><tbody>
<tr><td>Public site</td><td>Home, about, services, categories, tags, projects, journal, shop, team, reviews, booking, contact, pricing, FAQ, legal, sitemap, style guide and 404.</td></tr>
<tr><td>Content Studio</td><td>Page/section JSON, draft/publish, revisions, Shopify-style editor, live preview, media/icon/link pickers, reusable sections, per-page CSS, translations.</td></tr>
<tr><td>Service workspace</td><td>Bookings, SLA, appointments, job cards, tasks, parts, time entries, notes, inspections, invoices, estimates, technicians, hiring.</td></tr>
<tr><td>Commerce</td><td>Products, variants, stock movements, carts, coupons, orders, reviews, invoices.</td></tr>
<tr><td>Payments</td><td>Stripe Checkout, PayPal Orders v2, Flutterwave v4 OAuth/charges with signed, idempotent webhooks.</td></tr>
<tr><td>Marketing</td><td>Newsletter double opt-in, segments, Email Studio, campaigns, SMTP/API providers, open/click tracking.</td></tr>
<tr><td>Support</td><td>Tickets, contact messages, website chat, canned responses, notification fan-out.</td></tr>
<tr><td>Branding</td><td>Site name, legal name, contact, hours, logos, favicon, social, palette, fonts, radii, SEO and feature flags from the console.</td></tr>
<tr><td>Locales</td><td>English, French, Spanish, German, Portuguese and Arabic with RTL.</td></tr>
</tbody></table>
<h2>Who it is for</h2>
<div class="feature-grid">
<article class="feature-card"><i class="fa-solid fa-screwdriver-wrench"></i><h3>Independent workshops</h3><p>Bookings, job cards, estimates and invoices in one workbench.</p></article>
<article class="feature-card"><i class="fa-solid fa-store"></i><h3>Parts shops</h3><p>Products, stock and hosted checkout without a second stack.</p></article>
<article class="feature-card"><i class="fa-solid fa-pen-ruler"></i><h3>Agencies and buyers</h3><p>Rebrand everything, rebuild every page and resell the setup.</p></article>
</div>
<h2>Architecture in one minute</h2>
<ul>
<li><strong>Pages</strong> are database records with JSON sections; <strong>template pages</strong> are shared layouts for service/project/post/product/team detail and archive routes.</li>
<li><strong>Ops</strong> live in services, not views: payments, email, notifications, licensing.</li>
<li><strong>Space</strong> is the only staff shell, built on the Spark-derived dashboard in <code>static/dashboard/</code>.</li>
<li><strong>Three editions</strong> share one codebase: Dakid Arts (licence enforced), Codester (no enforcement), demo (read-only).</li>
</ul>
<h2>Next steps</h2>
<p><a class="btn btn-primary" href="installation.html">Install RepCar</a> <a class="btn btn-outline" href="content-studio.html">Tour Content Studio</a></p>
"""),
    "installation.html": ("Installation", "Install, seed, sign in and configure the first site.", """
<h1>Installation</h1>
<p>The source checkout runs on Python 3.11–3.14. SQLite is fine for development; use PostgreSQL in production.</p>
<h2>1. Create the environment</h2>
<pre><code>python3.12 -m venv .venv
.venv/bin/pip install -r requirements-dev.txt
cp .env.example .env</code></pre>
<p>Set a unique <code>DJANGO_SECRET_KEY</code> in <code>.env</code>. Leave <code>POSTGRES_DB</code> empty to use SQLite.</p>
<h2>2. Migrate and seed</h2>
<pre><code>.venv/bin/python manage.py migrate
.venv/bin/python manage.py seed_repcar
.venv/bin/python manage.py runserver</code></pre>
<p><code>seed_repcar</code> is idempotent. It creates the brand settings, menus, pages, section layouts, services, projects, journal posts, products, team, reviews, FAQs, pricing, providers, demo users and sample activity.</p>
<h2>3. Sign in</h2>
<table><thead><tr><th>Role</th><th>Email</th><th>Password</th></tr></thead><tbody>
<tr><td>Owner</td><td><code>owner@repcar.test</code></td><td><code>RepCarDemo!2026</code></td></tr>
<tr><td>Advisor</td><td><code>advisor@repcar.test</code></td><td><code>RepCarDemo!2026</code></td></tr>
<tr><td>Customer</td><td><code>customer@repcar.test</code></td><td><code>RepCarDemo!2026</code></td></tr>
</tbody></table>
<div class="callout callout--warn"><i class="fa-solid fa-triangle-exclamation"></i><div><strong>Change these immediately.</strong> Demo accounts are seeded content, not production credentials.</div></div>
<h2>4. Configure the buyer's brand</h2>
<ol>
<li>Space → Settings → General: name, legal name, domain, currency, timezone.</li>
<li>Settings → Brand: logo lockup, mark, favicon, OG image, announcement.</li>
<li>Settings → Theme: palette, font pair, radii.</li>
<li>Settings → Contact: phone, email, address, hours.</li>
<li>Settings → Social: real profiles.</li>
</ol>
<h2>5. Connect the money and messaging paths</h2>
<p>Settings → Payments holds Stripe, PayPal and Flutterwave credentials. Settings → Email holds SMTP/API provider credentials. Settings → Sign-in holds Google, GitHub, LinkedIn and Apple OAuth apps. All secrets are write-only and encrypted at rest.</p>
<h2>6. Collect static</h2>
<pre><code>.venv/bin/python manage.py collectstatic --noinput</code></pre>
<h2>Checks</h2>
<pre><code>.venv/bin/python manage.py check
.venv/bin/python manage.py makemigrations --check
.venv/bin/pytest</code></pre>
"""),
    "content-studio.html": ("Content Studio", "The visual page builder: sections, drafts, revisions, translations and pickers.", """
<h1>Content Studio</h1>
<p>Every public page is a <code>cms.Page</code> with a JSON list of sections. Template pages are shared layouts for service/project/post/product/team detail and archive routes. The editor is a three-column Shopify-style workspace.</p>
<h2>The workspace</h2>
<ul>
<li><strong>Topbar</strong> — page picker, device widths, undo/redo, preview language, refresh, view, save, publish, discard.</li>
<li><strong>Left rail</strong> — sections, navigation, reusable sections, SEO, page CSS, history, page settings.</li>
<li><strong>Left panel</strong> — drag-reorder section list, visibility, duplicate/delete and insert points.</li>
<li><strong>Centre</strong> — live iframe preview. Click a section to select it; field edits replace the section without reloading the page.</li>
<li><strong>Right inspector</strong> — grouped fields, repeaters, image/icon/link pickers and advanced controls.</li>
</ul>
<h2>Draft and publish</h2>
<p>Save writes a draft. The live page stays unchanged. Publish promotes the draft, bumps the content version and writes a revision. Restore copies a revision back and creates a new revision. Discard drops the draft.</p>
<pre><code>Page.route                  public path
Page.get_sections()         published sections
Page.get_draft_sections()   draft fallback
Page.publish()              promote + revision
Page.create_revision()      immutable snapshot</code></pre>
<h2>Section JSON</h2>
<pre><code>{
  "id": "sec_a1b2c3",
  "type": "hero",
  "visible": true,
  "settings": {"title": "Auto care that keeps you moving."},
  "items": [{"title": "Slide one", "image": "/media/..."}],
  "translations": {
    "fr": {"settings": {"title": "..."}, "items": [...]}
  }
}</code></pre>
<h2>Section library</h2>
<p>There are 53 shipped section types: headers, rich text, image/text, feature grids, stats, process steps, values, timeline, services tabs, service detail, FAQ, pricing, testimonials, team, blog listings, article body/footer, project detail, product detail, CTA, booking, newsletter, contact, map, gallery, video, quote, logos, sitemap, style guide, 404, spacer and custom HTML.</p>
<h2>Adding a section</h2>
<ol>
<li>Add the definition in <code>apps/cms/section_library.py</code>.</li>
<li>Add <code>templates/cms/sections/&lt;type&gt;.html</code>.</li>
<li>Add object context in <code>renderer.section_data</code> if it queries models.</li>
<li>Seed a default layout if it ships on a page.</li>
<li>Add render + editor tests.</li>
</ol>
<h2>Media, icons and links</h2>
<p>The media picker lists and uploads to the configured storage (local, S3 or CloudFront). The icon picker is a curated Font Awesome 6 Free set. The link picker lists pages, services, projects, journal posts, products and team profiles.</p>
<h2>Translations</h2>
<p>The preview language selector edits per-section overrides. Empty overrides inherit English. UI strings are handled separately by gettext.</p>
<div class="callout"><i class="fa-solid fa-lightbulb"></i><div><strong>Inline live editing.</strong> Field changes are debounced, rendered by the section preview endpoint and posted into the iframe. Structural changes reload the preview.</div></div>
"""),
    "dashboard.html": ("Space dashboard", "The staff shell, lists, forms, settings and analytics.", """
<h1>Space dashboard</h1>
<p><code>/space/</code> is the only staff surface. It uses the Spark-derived dashboard framework in <code>static/dashboard/</code> with RepCar colours, Font Awesome icons and light/dark themes.</p>
<h2>Shell</h2>
<ul>
<li>Navy sidebar with grouped navigation and live counts.</li>
<li>Topbar with quick create, global search, notifications, theme toggle and profile menu.</li>
<li>Page header with actions, stat cards, filter bars, paginated tables and empty states.</li>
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
<tr><td>SEO</td><td>Default metadata and analytics IDs.</td></tr>
<tr><td>License</td><td>Dakid Arts LicenseHub status.</td></tr>
<tr><td>Distribution</td><td>Edition and storage summary.</td></tr>
</tbody></table>
<h2>Analytics</h2>
<p>First-party page views, unique visitors, conversion, revenue, bookings, devices, top pages, referrers, searches, services and products. No third-party script is required.</p>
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
<p>Email templates are JSON block lists: hero, text, image, button, divider, spacer, footer and HTML. The editor has a block palette, sortable block list, subject/preheader settings and a live compiled preview. Saving stores the block JSON and an HTML snapshot.</p>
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
    "licensing.html": ("Licensing", "Dakid Arts LicenseHub, Codester and the read-only demo.", """
<h1>Licensing and editions</h1>
<h2>Dakid Arts</h2>
<p>The source checkout is <code>dakidarts</code>. In production, set <code>REPCAR_LICENSE_ENFORCED=1</code> or enable LicenseHub in settings. The middleware allows auth, licence, static, media, health and webhooks; other staff paths redirect to <code>/space/license/</code> and public pages show a 402 licence screen until a valid key is verified.</p>
<p>Activation posts the key, installation ID, domain, environment, version and product <code>repcar</code> to LicenseHub. Certificates are verified with Ed25519 when present. Status is cached for 60 seconds.</p>
<h2>Codester</h2>
<p>The distribution builder rewrites the edition to <code>codester</code>. Licence middleware returns immediately. No licence screens are advertised.</p>
<h2>Demo</h2>
<p>Edition <code>demo</code> (or <code>REPCAR_DEMO_MODE=1</code>) blocks every non-safe method except auth, language, health and webhooks. The demo is read-only even for staff.</p>
<div class="callout"><i class="fa-solid fa-key"></i><div><strong>Never add a hidden bypass.</strong> All edition gates read <code>config/edition.py</code>.</div></div>
"""),
    "distribution.html": ("Distribution", "Build the Dakid Arts, Codester and demo archives.", """
<h1>Distribution</h1>
<pre><code>python3 scripts/build_distribution.py</code></pre>
<p>The builder copies the source without <code>.venv</code>, database, media, staticfiles, caches or this docs site. It rewrites <code>config/edition.py</code> and <code>.env.example</code>, adds <code>distribution.json</code> and writes SHA-256 checksums.</p>
<table><thead><tr><th>Archive</th><th>Licence</th><th>Demo</th></tr></thead><tbody>
<tr><td><code>repcar-dakidarts-1.0.0.zip</code></td><td>Enforced in production</td><td>No</td></tr>
<tr><td><code>repcar-codester-1.0.0.zip</code></td><td>None</td><td>No</td></tr>
<tr><td><code>repcar-demo-1.0.0.zip</code></td><td>None</td><td>Read-only</td></tr>
</tbody></table>
<h2>Release checklist</h2>
<ol>
<li><code>python manage.py check</code></li>
<li><code>pytest</code></li>
<li><code>python manage.py makemigrations --check</code></li>
<li><code>python manage.py collectstatic --noinput</code></li>
<li><code>python3 scripts/build_distribution.py</code></li>
<li>Smoke-test the demo archive with <code>REPCAR_EDITION=demo</code>.</li>
<li>Upload the archive and checksum to Dakid Arts/Codester.</li>
<li>Deploy the demo with <code>deploy/demo/release.sh</code>.</li>
</ol>
"""),
    "deployment.html": ("Deployment", "The demo VPS, gunicorn, nginx and the docs host.", """
<h1>Deployment</h1>
<table><thead><tr><th>Target</th><th>Value</th></tr></thead><tbody>
<tr><td>App directory</td><td><code>/home/dakid/djapps/repcar</code></td></tr>
<tr><td>Gunicorn</td><td><code>127.0.0.1:8067</code></td></tr>
<tr><td>Demo</td><td><code>https://demo-repcar.dakidarts.com</code></td></tr>
<tr><td>Docs</td><td><code>https://repcar.dakidarts.com</code></td></tr>
</tbody></table>
<h2>Provision</h2>
<pre><code>bash deploy/demo/prepare.sh</code></pre>
<p>Copies the repo, creates the venv, installs requirements, migrates, collects static, seeds, installs the systemd unit and starts gunicorn.</p>
<h2>Nginx</h2>
<pre><code>sudo cp deploy/nginx-demo-repcar.conf /etc/nginx/sites-available/repcar-demo
sudo ln -s /etc/nginx/sites-available/repcar-demo /etc/nginx/sites-enabled/
sudo nginx -t &amp;&amp; sudo systemctl reload nginx
sudo certbot --nginx -d demo-repcar.dakidarts.com</code></pre>
<h2>Docs</h2>
<p>Publish this <code>documentations/</code> folder to <code>/home/dakid/djapps/repcar-docs</code> and enable <code>deploy/nginx-docs-repcar.conf</code>.</p>
<h2>Storage</h2>
<p>Set <code>USE_S3_MEDIA=1</code>, bucket, region, keys and <code>AWS_CLOUDFRONT_DOMAIN</code> in <code>.env</code>. Django switches to S3 storage without a migration. CloudFront becomes the public media domain.</p>
<h2>Backups and health</h2>
<ul>
<li><code>/health/</code> checks database and cache.</li>
<li>Back up SQLite/PostgreSQL and media (or enable S3 versioning).</li>
<li>Review Space → System health, webhook events and the audit log.</li>
</ul>
"""),
    "i18n.html": ("Internationalisation", "Six languages, RTL and content translations.", """
<h1>Internationalisation</h1>
<p>RepCar ships <strong>English, French, Spanish, German, Portuguese and Arabic</strong>. Arabic is RTL.</p>
<h2>UI catalogues</h2>
<pre><code>.venv/bin/python manage.py makemessages -l fr -l es -l de -l pt -l ar
.venv/bin/python scripts/fill_translations.py
.venv/bin/python manage.py compilemessages</code></pre>
<p><code>scripts/fill_translations.py</code> is a reviewed, manually written dictionary for chrome, auth, dashboard and status strings. Do not use a translation service. Add new entries by hand.</p>
<h2>Content</h2>
<p>Page and section translations are JSON overrides. The Content Studio language selector edits them. Empty overrides inherit English. Navigation labels fall back to gettext when no explicit translation exists.</p>
<h2>RTL</h2>
<p>Base templates set <code>dir="rtl"</code> for Arabic. Use logical CSS properties. Test the editor, tables, menus and forms in Arabic.</p>
<h2>Language switch</h2>
<p>The public topbar posts to <code>set_language</code> with a <code>next</code> URL. Session/cookie persistence is handled by Django.</p>
"""),
    "testing.html": ("Testing", "Commands, coverage areas and the release gate.", """
<h1>Testing</h1>
<pre><code>.venv/bin/python manage.py check
.venv/bin/python manage.py makemigrations --check
.venv/bin/pytest</code></pre>
<h2>Covered</h2>
<ul>
<li>Public pages and section rendering.</li>
<li>Editor draft/save/publish/revision and permissions.</li>
<li>Section schema vs templates.</li>
<li>Media upload.</li>
<li>Space access, settings and CRUD.</li>
<li>Cart, checkout, coupon and order.</li>
<li>Booking conversion, job totals and invoices.</li>
<li>Stripe signature/idempotency and Flutterwave card encryption.</li>
<li>Newsletter opt-in, confirm/unsubscribe and campaigns.</li>
<li>Support tickets, contact messages and chat.</li>
<li>Licence middleware and demo read-only.</li>
<li>Login, signup and hidden unconfigured socials.</li>
<li>Language switching and RTL.</li>
</ul>
<h2>Rules</h2>
<ul>
<li>Never call real providers in tests.</li>
<li>Mock <code>apps.core.outbound.safe_request</code>.</li>
<li>Add a regression test with every bug fix.</li>
<li>Keep the suite green before packaging.</li>
</ul>
"""),
    "screenshots.html": ("Screenshots", "The running demo, not mockups.", """
<h1>Screenshots</h1>
<p>These are captures of the running RepCar build with seeded demo data.</p>
<div class="shot-grid">
<figure class="shot-card"><img src="assets/screens/home.jpg" alt="RepCar public home page" loading="lazy"><figcaption><strong>Public home</strong><span>Editorial hero, services tabs and booking rail.</span></figcaption></figure>
<figure class="shot-card"><img src="assets/screens/studio.jpg" alt="RepCar Content Studio" loading="lazy"><figcaption><strong>Content Studio</strong><span>Left rail, live preview and right inspector.</span></figcaption></figure>
<figure class="shot-card"><img src="assets/screens/dashboard.jpg" alt="RepCar Space dashboard" loading="lazy"><figcaption><strong>Space dashboard</strong><span>Revenue, bookings, traffic and operational health.</span></figcaption></figure>
<figure class="shot-card"><img src="assets/screens/auth.jpg" alt="RepCar sign-in" loading="lazy"><figcaption><strong>Auth</strong><span>Split layout with secure account context.</span></figcaption></figure>
<figure class="shot-card"><img src="assets/screens/shop.jpg" alt="RepCar shop" loading="lazy"><figcaption><strong>Shop</strong><span>Photography-led catalogue with filters.</span></figcaption></figure>
<figure class="shot-card"><img src="assets/screens/booking.jpg" alt="RepCar booking" loading="lazy"><figcaption><strong>Booking</strong><span>Full booking request workbench.</span></figcaption></figure>
</div>
"""),
}

TOPBAR = [("Overview", "overview.html"), ("Content Studio", "content-studio.html"), ("Payments", "payments.html"), ("Licensing", "licensing.html"), ("Deploy", "deployment.html"), ("Screenshots", "screenshots.html")]


def shell(title: str, description: str, current: str, body: str, *, landing: bool = False, canonical: str = "") -> str:
    canonical = canonical or f"https://repcar.dakidarts.com/{current or ''}"
    nav = "".join(f'<a href="{url}" class="{"active" if current == url else ""}">{label}</a>' for label, url in TOPBAR)
    if landing:
        main = body
    else:
        groups = ""
        for group, links in NAV:
            groups += f'<div class="docs-group">{group}</div>'
            groups += "".join(f'<a href="{url}" class="{"active" if current == url else ""}">{label}</a>' for label, url in links)
        main = f'''<div class="docs-layout">
  <aside class="docs-sidebar" aria-label="Documentation">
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
  <button class="icon-btn mobile-toggle" type="button" data-nav-toggle aria-label="Open documentation menu"><i class="fa-solid fa-bars"></i></button>
  <a class="brand" href="index.html"><i class="fa-solid fa-car-side" style="color:var(--brand);font-size:1.3rem"></i><div><strong>RepCar</strong><span>Documentation</span></div></a>
  <nav class="topnav" aria-label="Primary">{nav}</nav>
  <div class="top-actions">
    <button class="icon-btn" type="button" data-theme-toggle aria-label="Toggle colour theme"><i class="fa-regular fa-moon"></i></button>
    <a class="btn btn-sm btn-outline" href="https://demo-repcar.dakidarts.com" target="_blank" rel="noopener">Live demo <i class="fa-solid fa-arrow-up-right-from-square"></i></a>
    <a class="btn btn-sm btn-primary" href="https://dakidarts.com" target="_blank" rel="noopener">Buy</a>
  </div>
</div></header>
<main id="main">{main}</main>
<footer class="footer"><div class="footer-inner"><span>RepCar · Django 5.2 · v1.0.0</span><span><a href="overview.html">Manual</a> · <a href="deployment.html">Deploy</a> · <a href="licensing.html">License</a> · <a href="https://dakidarts.com" target="_blank" rel="noopener">Dakid Arts</a></span></div></footer>
<script src="assets/docs.js"></script>
</body>
</html>'''


def landing() -> str:
    body = '''
<section class="hero"><div class="container">
  <div>
    <span class="eyebrow"><i class="fa-solid fa-wrench"></i> Django 5.2 · automotive service platform</span>
    <h1>Run the workshop.<br>Not another admin panel.</h1>
    <p>RepCar is the complete Django template behind a working independent auto shop: editable pages, a service workbench, commerce, payments, marketing, support and six locales — already wired.</p>
    <div class="hero-actions"><a class="btn btn-primary" href="https://demo-repcar.dakidarts.com" target="_blank" rel="noopener">Open the live demo <i class="fa-solid fa-arrow-right"></i></a><a class="btn btn-outline" href="installation.html">Install RepCar</a><a class="btn btn-outline" href="content-studio.html">Tour Content Studio</a></div>
    <dl class="hero-stats"><div><dt>53</dt><dd>editor sections</dd></div><div><dt>6</dt><dd>locales incl. RTL</dd></div><div><dt>3</dt><dd>payment gateways</dd></div></dl>
  </div>
  <div class="browser-frame"><div class="browser-bar"><i class="fa-solid fa-lock"></i>demo-repcar.dakidarts.com</div><img src="assets/screens/home.jpg" alt="RepCar public home page" width="1440" height="1000"></div>
</div></section>
<section class="landing-section"><div class="container">
  <div class="section-head"><span class="eyebrow">What ships</span><h2>The hard parts are already finished.</h2><p>Not a UI kit with a README. A usable workshop platform with the data model, services, consoles, money paths and operator tooling in place.</p></div>
  <div class="feature-grid">
    <article class="feature-card"><i class="fa-solid fa-pen-ruler"></i><h3>Shopify-style Content Studio</h3><p>Left rail, live iframe, right inspector, repeaters, device sizes, drafts, revisions, media and translations.</p></article>
    <article class="feature-card"><i class="fa-solid fa-screwdriver-wrench"></i><h3>A real service workbench</h3><p>Bookings, SLA, appointments, job cards, parts, time, notes, estimates and invoices.</p></article>
    <article class="feature-card"><i class="fa-solid fa-credit-card"></i><h3>Money paths included</h3><p>Stripe, PayPal and Flutterwave v4 with signed, idempotent webhooks and hosted invoices.</p></article>
    <article class="feature-card"><i class="fa-solid fa-bullhorn"></i><h3>Marketing studio</h3><p>Newsletter, segments, Email Studio, campaigns, SMTP/API providers and tracking.</p></article>
    <article class="feature-card"><i class="fa-solid fa-database"></i><h3>First-party telemetry</h3><p>Page views, searches, conversion, revenue and booking analytics without a third-party script.</p></article>
    <article class="feature-card"><i class="fa-solid fa-globe"></i><h3>Six locales, RTL ready</h3><p>English, French, Spanish, German, Portuguese and Arabic with manual UI translations.</p></article>
  </div>
</div></section>
<section class="landing-section" style="background:var(--surface);border-top:1px solid var(--border);border-bottom:1px solid var(--border)"><div class="container">
  <div class="section-head"><span class="eyebrow">Product tour</span><h2>Running demo, not mockups.</h2><p>Every screenshot is the seeded build. No invented charts.</p></div>
  <div class="shot-grid">
    <figure class="shot-card"><img src="assets/screens/studio.jpg" alt="Content Studio"><figcaption><strong>Content Studio</strong><span>Page structure, live preview and inspector.</span></figcaption></figure>
    <figure class="shot-card"><img src="assets/screens/dashboard.jpg" alt="Space dashboard"><figcaption><strong>Space dashboard</strong><span>Revenue, bookings, traffic and health.</span></figcaption></figure>
    <figure class="shot-card"><img src="assets/screens/shop.jpg" alt="Shop"><figcaption><strong>Shop</strong><span>Photography-led catalogue.</span></figcaption></figure>
    <figure class="shot-card"><img src="assets/screens/auth.jpg" alt="Sign in"><figcaption><strong>Auth</strong><span>Split layout with secure account context.</span></figcaption></figure>
  </div>
</div></section>
<section class="hero" style="padding:3rem 0"><div class="container" style="grid-template-columns:1fr">
  <div><span class="eyebrow" style="color:#ffd7a8">Start now</span><h2 style="color:#fff">Clone, seed, publish.</h2><p>Read the manual, run the demo, then rebuild the home page in the Content Studio.</p><div class="hero-actions"><a class="btn btn-primary" href="installation.html">Installation guide</a><a class="btn btn-outline" href="deployment.html">Deployment</a></div></div>
</div></section>
'''
    return shell("RepCar documentation", "RepCar is a production-grade Django 5.2 automotive service platform with an editable Content Studio, workshop workbench, commerce, payments, marketing and six locales.", "", body, landing=True, canonical="https://repcar.dakidarts.com/")


def main():
    (ROOT / "index.html").write_text(landing())
    for filename, (title, description, content) in PAGES.items():
        (ROOT / filename).write_text(shell(title, description, filename, content))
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
