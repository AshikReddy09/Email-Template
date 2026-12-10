# VARNIO ecosystem email campaign

The `varnio-ecosystem-campaign/` folder is published as a static GitHub Pages site. Its page is a browser preview of the email; the files in `varnio-ecosystem-campaign/assets/` are also the public HTTPS image host used by Gmail.

## Publish with GitHub Pages

The repository workflow deploys this folder whenever changes are pushed to `main` (or when manually run). In GitHub, enable **Settings → Pages → Build and deployment → Source: GitHub Actions**. After the first successful workflow, the campaign page is available at:

`https://ashikreddy09.github.io/VARNIO-v3-Email-Template/`

Allow a minute or two after a push for the deployment to finish. The image files are under `/assets/` on that Pages site.

## Add the email to Gmail

Gmail does not import a raw `.html` file into its compose editor. To use the campaign:

1. Open the published Pages campaign in Chrome after deployment and confirm the images load.
2. Open `index.html` from this folder in Chrome, select the rendered page (`Cmd+A`), copy (`Cmd+C`), then paste into the Gmail message body (`Cmd+V`). The page's email HTML is already built with inline styles and published image URLs.
3. Add a subject. Suggested: **Four technology ecosystems. One bigger vision.**
4. Send a test to yourself and inspect it in Gmail web and mobile. Gmail may adjust colors in dark mode.
5. Use Gmail's mail merge or an email platform for personalization and unsubscribe handling at scale. Test the merge fields and unsubscribe link before sending.

## Before sending

The HTML intentionally keeps these campaign-specific fields visible for review:

- `[REGISTERED_OFFICE_ADDRESS]` — replace with VARNIO's registered office address.
- `[UNSUBSCRIBE_LINK]` — replace with the unsubscribe URL provided by your sending platform. Do not send while this placeholder remains.
- `{{First_Name}}` and `{{Company_Name}}` — use the merge syntax supported by your sending platform, or replace with suitable generic wording for a one-to-one Gmail send.

Do not publish a final send version with unresolved placeholders. GitHub Pages is a static host: it serves the preview and images, but does not send email, process opt-outs, or personalize messages.

## Files

- `index.html` — browser preview and copy source for Gmail
- `assets/` — images, including the animated hero and static fallbacks
- `previews/` — desktop and mobile reference images
- `tools/build_email.py` — generator for the longer campaign variant; accepts an image base URL and output path
- `tools/build_assets.py` — asset generator; requires the fonts described in the script

The email uses table based layout and inline styles for broad email-client support. External image loading depends on the recipient's email client and image settings. Partner names are text and their mention does not imply endorsement or a joint offering.
