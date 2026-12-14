Trigger: when the user types "update" in this Project, run this workflow exactly.

Update my portfolio website, Kunaddo Design Studio (live at https://kunaddo-studio.pages.dev), with my newest case studies from Notion, then redeploy it.

SOURCE FILES
The site's source is saved in this Project's docs: kunaddo-site/data.py, kunaddo-site/build.py, kunaddo-site/style.css, kunaddo-site/main.js. Read all four with the Projects tool. Recreate them in the working directory as:
- data.py and build.py in the working directory
- site/assets/style.css and site/assets/main.js
build.py reads data.py and writes a multi-page site to dist/: index.html, one page per project at work/<slug>/index.html, about/, privacy/, 404.html, sitemap.xml, robots.txt, llms.txt, _headers and assets/ (style.css, main.js, favicon.svg, logo.svg, og.png). If site/assets/og.png is missing, the share image is skipped; recreate it only if needed.
FONTS: the site self-hosts its brand fonts (Space Grotesk and Manrope). Before building, run: npm i @fontsource-variable/space-grotesk@5 @fontsource-variable/manrope@5 in a scratch folder, then copy files/space-grotesk-latin-wght-normal.woff2 to site/assets/fonts/space-grotesk.woff2 and files/manrope-latin-wght-normal.woff2 to site/assets/fonts/manrope.woff2. If that fails, build.py falls back to Google Fonts automatically.
PHOTOS: site/assets/jeremiah-headshot.* and jeremiah-portrait.* are not in the Project docs. If they are missing, download them from the live site (https://kunaddo-studio.pages.dev/assets/jeremiah-headshot.webp, .jpg, -512.webp and the same for jeremiah-portrait) through Chrome, or keep the live copies by including them in the upload.
DESIGN: the November 17 redesign is mobile-first. Brand colours #4B5320, #FFFFFF, #303821, #E2E8D3, #657037; fonts Space Grotesk and Manrope. Do not change them. New projects appear first in the work grid automatically.

STEP 1: FIND NEW CASE STUDIES
Query the Notion "Squarespace Case Studies" database (collection://1058b353-ccc9-4865-9b74-8bc19a23eced) and list every page in it. Compare against the projects already in PROJECTS in data.py (match by project, since titles on the site may be generic versions of the Notion names). Any portfolio case study not yet on the site is new.
- Skip pages that are not portfolio projects, such as "Kunaddo Creative Studio, Live Portfolio & Editing Guide".
- BATCH SIZE: add up to 5 new case studies per update, oldest first by Date Created. If more than 5 are waiting, add the first 5 and list the rest so they go in the next update.
- Show me the list of the ones being added.

STEP 2: ADD EACH NEW ONE TO data.py
Append a dict to PROJECTS for each, using this exact shape:
dict(slug="kebab-case-name", title="Project Title", industry="Industry from the Notion Industry field",
  summary="One sentence on what the project is.",
  impl="HTML, CSS & JavaScript" or "Design concept", services="Website design · UI/UX" (add Booking journeys, Ecommerce, Automation, Conversion tracking or Website migration where true), tags=["Website design"],
  live="the Live website link from the Notion page" or None, img=None, accent="#657037",
  sections=[("Website Overview",[...]),("Project Scope",[...]),("Problem & Challenge",[...]),("Design Solution",[...]),("Design Value",[...])])
Rules:
- Take the text from sections 01 to 05 of the Notion case study. Condense each section to 2 to 4 sentences. For bullet lists, start the list with "__list__" followed by one string per bullet (the "What the project shows" list works well for Design Solution).
- Leave img=None. The site then shows the live website's hero section as the thumbnail automatically.
- Never use the word "demo". The project type is always "Concept project created for client (not commissioned work)".
- Never invent results, testimonials, client names or numbers.
- If a case study uses a real business's name and wasn't commissioned, keep the real name out of the title and summary (use the generic project title from the Notion Upwork Portfolio Package).
- Never use em dashes or arrow characters anywhere. Use commas, periods or parentheses.
- If a case study has no Live website link, set live=None and tell me.

STEP 3: BUILD AND CHECK
Run python3 build.py. Then:
- Confirm no HTML file in dist has em dashes or arrow characters (↗ ↘).
- Confirm the project count went up by the right number (count of class="card" in dist/index.html) and that each new project has dist/work/<slug>/index.html.
- Confirm main.js parses.

STEP 4: PACKAGE
Zip the contents of dist (not the folder itself) as kunaddo-design-studio-cloudflare.zip in the working directory: cd dist && zip -r ../kunaddo-design-studio-cloudflare.zip .

STEP 5: DEPLOY THROUGH MY CHROME
I'm signed in to Cloudflare in Chrome (account contact.kunaddotech@gmail.com). If several browsers are connected, use switch_browser so I can pick the one I'm on.
1. Go to https://dash.cloudflare.com/da60c448d0e6373f6ade6a418cc81e6e/pages/view/kunaddo-studio/deployments/new (the dashboard loads slowly; wait up to 30 seconds).
2. Find the file input in the upload drop zone and upload the zip.
3. Wait for "N/N files uploaded" (all files) and "All files were successfully uploaded", scroll to "Save and deploy" and click it. Confirm the "Success!" screen appears; if it doesn't, the click didn't register, so repeat from step 1.
4. Open https://kunaddo-studio.pages.dev/?v=<any number> and confirm the new projects appear in the work grid and their /work/<slug>/ pages load. If Chrome is signed out of Cloudflare, ask me to sign in (never enter passwords).
Do not create a new Cloudflare project. Always deploy to kunaddo-studio so the address stays the same. The Cloudflare connector cannot deploy Pages sites, so always use Chrome.

STEP 6: SAVE THE UPDATED SOURCE
Write the updated data.py back to this Project's docs at kunaddo-site/data.py with the Projects tool, so the next update starts from the latest version. If you changed build.py, style.css or main.js, save those back too.

When finished, tell me in two or three lines which projects were added and confirm the live link.
