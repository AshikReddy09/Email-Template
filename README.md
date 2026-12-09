# VARNIO Ecosystem Campaign – "Five Ecosystems. One Vision. A Bigger Future."

## Files
- `index.html` – email using local `assets/` paths (for preview in a browser only)
- `assets/` – hero-animation.gif (0.6 MB, 720 px wide for sharp display), hero-static.png (Outlook / fallback), 6 line-art capability tiles, scroll-cue.gif, signal-line.gif, v3-progress.gif, cta-rings.gif, varnio-logo.png
- `previews/` – desktop-preview.png, mobile-preview.png (rendered with the static hero)
- `tools/build_email.py` – regenerates the HTML with your hosted image URL
- `tools/build_assets.py` – regenerates the animated assets (needs Bricolage Grotesque + DM Mono in a `fonts/` folder two levels up)

## Before you send – 4 placeholders
| Placeholder | Replace with |
|---|---|
| `[REGISTERED_OFFICE_ADDRESS]` | Registered office address (required for bulk-mail compliance) |
| `[UNSUBSCRIBE_LINK]` | Unsubscribe URL (most mail-merge tools insert this for you) |
| `{{First_Name}}`, `{{Company_Name}}` | Merge fields – rename to match your mail-merge tool's syntax |

Already filled: hello@varnio.co.in, https://varnio.co.in/, LinkedIn company page, booking link.

## Using this in Gmail
Gmail's compose window is a visual editor and cannot accept raw HTML or uploaded .html files. These steps work reliably:

1. **Host the images (mandatory).** Upload the whole `assets/` folder to any HTTPS location you control (your website server, Cloudinary, GitHub Pages, etc.). Images pasted from your computer or as base64 will not display reliably for recipients.
2. **Build the production HTML:**
   `python3 tools/build_email.py https://YOUR-HOST/PATH/assets/ index.production.html`
3. Replace the two placeholders above in `index.production.html` (or leave `[UNSUBSCRIBE_LINK]` for your mail-merge tool).
4. **Open `index.production.html` in Chrome**, wait for images to load, press Ctrl/Cmd+A then Ctrl/Cmd+C.
5. In Gmail: Compose → click in the body → Ctrl/Cmd+V. Add the subject line. Optional: ⋮ → *Save as template* so the layout can be reused.
6. **Send a test to yourself** (Gmail web, Gmail mobile app, and an Outlook/Apple Mail account) and check images, buttons and layout.
7. For personalisation at scale, use a Gmail mail-merge add-on (e.g. GMass or YAMM) with a sheet containing First_Name and Company_Name columns. Paste the email into the add-on's compose window the same way.

**Know the limits:**
- Gmail strips `<style>` blocks on paste, so this email is built with inline styles only and a fluid layout. The motion comes from GIFs, not CSS animation.
- Bricolage Grotesque / Instrument Sans (the varnio.co.in fonts) are not loaded by Gmail; live text falls back to Manrope / Segoe UI / Helvetica / Arial. The hero GIF carries the true typography.
- Gmail dark mode may adjust the warm-white section. Test it.
- Outlook desktop shows only a GIF's first frame, so the HTML serves `hero-static.png` to Outlook instead.
- The hero loops 3 times then rests on the final frame (accessible and not distracting).
- Gmail clips messages over ~102 KB of HTML (this one is ~22 KB before Gmail's own additions).
- Sending limits: roughly 500 recipients/day on a free Gmail account and 2,000/day on Google Workspace. Verify current limits, and send in batches.
- Deliverability: make sure SPF, DKIM and DMARC are set up for varnio.co.in. Bulk senders to Gmail need a working unsubscribe.

## Subject lines (pick one)
1. **Five Ecosystems. One Vision. Introducing VARNIO's Expanding Technology Network.** ← recommended (curiosity + clarity, matches the hero)
2. Five platforms. One vision. See what's expanding at VARNIO.
3. {{First_Name}}, VARNIO's technology ecosystem is growing
4. Beyond technology: how VARNIO is expanding its ecosystem
5. Complexity, clarified: VARNIO's expanding technology network

**Preheader:** Discover the technology ecosystem strengthening VARNIO's approach to business transformation.
*(Already embedded in the HTML as hidden text. Gmail uses it as the inbox preview.)*

**Best combination:** Subject 1 + the suggested preheader.

## Compliance notes
- Partner names appear as text, not logos. Add official logos in `assets/partner-logos/` only after confirming each company's brand-usage permission.
- The email makes no claim of endorsement, integration, certification, reseller status or partner tier. If you hold a formal programme designation (e.g. "Google Cloud Partner"), add the exact wording granted by that company.
- V3 is mentioned without a link or URL, as specified.

## QA checklist
- [ ] Images load on Gmail web + mobile; hero animates
- [ ] LET'S TALK BUSINESS opens a new mail to hello@varnio.co.in with subject "Business Enquiry – VARNIO"
- [ ] BOOK A SLOT and EXPLORE VARNIO open correctly
- [ ] {{First_Name}} / {{Company_Name}} populate (test a row with an empty company name)
- [ ] No `[ ]` placeholders left in the sent version
- [ ] Unsubscribe link and address visible in the footer
