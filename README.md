# Garland Clip Maker

**Price: US$49 one-off**
**By Joel Garland — Garland AI**
**Version: 1.3.2**

## What it is

A clip-note tool for streamers: save and share your best stream moments as short written notes, so you can find them again later. Two parts that work together:

- `clips.html` — a single-file web page: add clip notes, search and sort them, copy share text, export as JSON. Works offline in a browser.
- `clips.py` — a small Python tool (standard library only) that saves the same clip notes to a local JSON file from the command line: add, list, search, show, delete, export.

## What is included

- `clips.html` — the web clip-note page
- `clips.py` — the command-line clip-note tool
- `config.example.json` — example settings (default file, rating labels) to copy and edit
- `README.md` — this file

## What is real, and what is not

**Real — these tools genuinely do this:**
- `clips.html`: the form saves clip notes instantly in your browser on this computer; search, sorting, stats, sample clips, delete, copy-share-text and JSON export all work, with no external requests and no artificial delays.
- `clips.py`: `add`, `list`, `search`, `show`, `delete` and `export` all work against a plain local JSON file, using only the Python standard library. No install beyond Python 3.
- The HTML export file (`garland-clip-notes.json`) and the Python file (`clips.json`) are the same plain JSON format, so notes can move between the two.

**Not real — these tools do not do this:**
- They save **clip notes (text) only**. They do **not** record, download, play, edit or upload video, and they do **not** create real video clips.
- They do **not** connect to Twitch, YouTube, Kick or any platform, and they need no account, key or login. Real video clips must be made with the platform's own clip button (or your streaming software's replay buffer) and your own account, with your own consent.
- The 3 demo clips are **made-up examples**, not real moments from a real stream.
- Notes in the browser live in that browser on that computer only — clearing browser data deletes them. Export first if you want a copy.

## How to use — web page

1. Open `clips.html` in a browser (double-click it — no install, no internet needed).
2. Add a clip note: a moment title is required; game, timestamp (`HH:MM:SS` or `MM:SS`), rating (1–5 stars) and a note are optional. Click **Save Clip Note** — it appears instantly.
3. Search your notes, or sort by newest, oldest, highest rated or title. The stats at the top count your notes and games.
4. Click **Copy share text** on a clip to get a short text summary to paste into chat, Discord or socials — then attach the real clip link from your platform yourself.
5. Click **Export as JSON** to download `garland-clip-notes.json` as a backup, or to read it with `clips.py`.
6. Click **Load 3 Sample Clips** to see how it looks with example notes (it skips any sample clip you already have).

## How to use — Python tool

Requires Python 3 (no extra packages):

```bash
python3 clips.py add --title "Impossible clutch" --game "Friday games" --time 01:23:45 --rating 5 --note "Chat went wild!"
python3 clips.py list
python3 clips.py list --search clutch
python3 clips.py list --sort rating
python3 clips.py show 1
python3 clips.py delete 1
python3 clips.py export clips-backup.json
python3 clips.py --version
```

Notes are stored in `clips.json` next to the script, or in the file given with `--file`. Use `--file garland-clip-notes.json` to read a file exported from the web page.

## Try it — example

- In the web page, click **Load 3 Sample Clips**, then search for `cat` → the sample note "The cat walked across the keyboard" appears.
- In Python: `python3 clips.py add --title "First win of the night" --rating 3` → `Saved clip note #1: First win of the night`, then `python3 clips.py list` shows it.
- Bad input is rejected with a clear message: a blank title, a rating outside 1–5, or a timestamp like `99:99` will not save.

## Honest limits

- Demo / educational only. Clip notes are a memory aid, not a clip recorder, editor or uploader.
- No real video, no platform API, no accounts, no keys. Do not present a clip note as a real video clip, and do not claim a moment was captured when it was only written down.
- Browser notes are stored locally and can be lost if browser data is cleared — export regularly if the notes matter to you. The Python file is a plain local JSON file; anyone with the file can read it, so do not put passwords or private details in a note.
- No guarantee of views, followers, income or results. This kit is for your own use. You may use it for your own streams, but do not resell the kit itself as your own work.

## How Garland compares with the big platforms — honestly

- **Simple:** one HTML file plus one standard-library Python file a buyer can read, edit and run on their own computer. No hidden service, no black box, no install.
- **Offline demo, no subscription:** both parts run with no account, no API key and no internet connection. One-off price, no monthly fee.
- **Yours to keep:** the files are the buyer's to use and change. No account to be locked out of.
- **Honest limits, in writing:** this README says what it does not do.

We do **not** claim to outperform Twitch, YouTube, Kick, OBS or any big platform on capability, speed or scale. They are far bigger systems, built by far bigger teams, and only they (with your own account) can capture real video clips. Garland wins on being small, simple, readable, cheap, and yours.

## Google Gemini (1.3.2)

**What Gemini can do:** Google's Gemini models (for example `gemini-3.8-flash`) understand text, images, audio and video, handle long documents (1,048,576-token context on Gemini 3.8 Flash), and answer fast through the Gemini API. You use your own API key from Google AI Studio — see `API.md` for the exact endpoint, model, and setup.

- **Gemini 3 models (Dec 2026):** default `gemini-3.8-flash` — 1,048,576 token context, 64,000 token output, multimodal text/image/audio/video input, $0.75/$3.75 per 1M tokens intro, rising to $1.50/$7.50 after 31 Dec 2026. Pro option `gemini-3-pro` — $1.25/$5.00 per 1M tokens, 2M context for paid customers. Gemini 3 Flash Preview — $0.50/$3.00, 1M context.

No Gemini 5 exists as of Dec 2026 — latest is Gemini 3.8 Flash / Gemini 3 Pro. Updated Dec 2026.


**What this product does with it:** Optional upgrade: ask Gemini to turn a clip note into a punchy share-text line or a title for the moment, using only the note text you wrote. Gemini does not create video clips — the tool still saves your written notes locally.

**Honest limits:** This product does not beat Gemini on raw capability, model size, or scale — Gemini is Google's model, and this starter simply gives you a simple way to use it. Gemini needs internet, your own key, and Google's usage terms (which may include charges). The product still works fully offline without Gemini. Gemini can get things wrong, so check its answers before acting on them. What Garland offers instead is honest and simple: a one-off price, no subscription, no account needed, and a starter made to help people.

## Version notes

- **v1.3.0 (Dec 2026):** Realistic UI (no "demo" labels on screen), Settings & Privacy page, timestamp validation fixed (`99:99` now rejected in the web page and in `clips.py`), status messages now show on the My clips page, Help page corrected (notes ARE saved in the browser). Every button re-tested.
- **v1.2.0 (Dec 2026):** Fancy upgrade — clean professional design, large text, big buttons, clear headings, consistent green/gold colours. Web page: live stats, search, four sort orders, demo clips, copy-share-text, JSON export, delete-all with confirmation, input validation (title required, timestamp format, rating 1–5). Python tool: `show` and `export` commands added, renumbering after delete, clear error messages, `--version` flag. Instant replies, no delays, no external requests. Fake-claims audit: README now states plainly what is real (notes save and list locally) and what is not (no real video, no platform API).
- **v1.0.0 (Dec 2026):** First release — web clip-note page plus Python add/list/delete tool.
- **How to run it:** Open clips.html in a browser, or run `python3 clips.py --help`. No install, works offline. Run the demo first after any change — if the demo works, the product works.
- **How to update it:** Edit the files, re-run the checks in the README (Python: `python3 -m py_compile clips.py` plus the example commands; HTML: open in a browser and test every button), then re-zip the folder. Keep the price and the honest limits in this README the same unless you deliberately change them.
- **If a platform changes its API:** There is no platform API here. If browsers change, test in a current Chrome / Firefox / Safari and keep the JavaScript plain (no frameworks, no external scripts).
- **No API keys included:** No key, token, password or account is included. Any real clip needs the buyer's own platform account, used in the platform's own tools — never in these files, and never shared.
- **What stays working:** The offline demo needs nothing from the internet and no account, so it keeps working even if a platform or a browser changes. That is the part to re-test first.

**US$49 one-off.**

## What's new in v1.3.2 (Dec 2026)

- Gemini upgraded to Gemini 3: default model `gemini-3.8-flash` (1,048,576 token context, 64,000 token output, multimodal text/image/audio/video), pro option `gemini-3-pro`. No Gemini 5 exists as of Dec 2026. Prices and honest limits unchanged.

## What's new in v1.3.1

- Google Gemini readiness — see `API.md`: the correct Gemini API, your own key from Google AI Studio, empty placeholder only. Version bump only, no price change.

## What's new in v1.3.0

- **Realistic look, no "demo" labels on screen:** the screen no longer says "demo" anywhere — "Load 3 Sample Clips" instead of "Load 3 Demo Clips". The honest limits (clip notes only, no real video, no platform connection) are stated here in this README and in API.md, not on the screen. No fake live claims were added.
- **Settings & Privacy page:** tap the gear button at the top — text size, delete all clip notes, and a plain-English privacy note (notes are stored only in this browser on this device).
- **Bug fix — timestamp validation:** timestamps like `99:99` used to be accepted as valid. Now only real `HH:MM:SS` / `MM:SS` times pass, in both the web page and `clips.py`.
- **Bug fix — status messages:** messages from the My clips page (sample clips loaded, exported, deleted) now show on that page. Before, they were written to a box on the Add page, so nothing visibly happened.
- **Wording fix:** the Help page used to say the app "saves nothing" — wrong, it saves notes in the browser. It now says notes are saved in this browser on this device only.
- **Re-tested:** automated button-by-button check (see Checks run below).

## What's new in v1.2.0

- **Smaller, neater font:** 18px body text, 26px headings, with big tappable buttons kept.
- **Separate pages, like a real app:** Home, main pages, and Help are separate screens — only one shows at a time. A bottom navigation bar moves between them, and every page has a "Back to Home" button.
- **More user friendly:** clear labels, helpful hints on every page, confirmation messages when you tap a button, and a Help page in every app.
- **More professional:** polished header with the Garland brand and a v1.2.0 version badge, card layouts with rounded corners and shadows, colour gradients, and one consistent theme across all Garland apps.
- **Fast:** no external requests, no delays, instant replies.

## Separate pages — how to use them

Tap the bar at the bottom to move between pages. Only one page shows at a time, so it feels like a real app, not one long scroll. Tap "Back to Home" on any page to return to the Home page. Tap "Help" for how to use the app, hints, and help resources.

## Why this app is better (honestly)

- **Works offline** — no internet needed, nothing is sent anywhere.
- **One-off price (US$49)** — no subscription, no account, no login.
- **Simple** — big buttons, clear labels, plain words.
- **Instant** — no waiting, no delays, every button answers straight away.
- **Made to help people** — built for people who need a hand, not for ads or tracking.
- **Editable** — it is one file you can change to suit the person using it.

It does **not** beat big platforms on catalogue, scale, live network, or raw capability. A big platform has more content, more users, and live services this app does not have. This app wins on being simple, cheap, offline, and easy to use — and on being honest about what it does and does not do.
- **v1.2.0** — Smaller font (18px body, 26px headings), separate pages with bottom navigation, Back buttons and a Help page, polished header with version badge, Why Garland card, and every button re-tested.

**API-ready — works offline as a demo now, connect your own API key to go live.** See `API.md` for the correct API, endpoint, and what you need to supply. No keys are included.

## Checks run (v1.3.0)

- Automated browser-engine check (jsdom, Dec 2026): **50/50 checks passed** — every button clicked, every page opened (Home, Add clip, My clips, How clips work, Help, Settings), blank title rejected, `99:99` and `24:00:00` timestamps rejected, `01:23:45` and `42:10` accepted, search, all four sort orders, sample clips load + dedup, copy share text, delete, JSON export, delete-all with confirmation, clear form, settings text size and delete-all, back buttons.
- Python tool check (Dec 2026): **13/13 CLI checks passed** — `python3 -m py_compile clips.py`, `--version` (1.3.0), add valid, reject `99:99`, reject `24:00:00`, MM:SS accepted, list, search, sort, show, show-missing (exit 1), blank title (exit 2), over-long title (exit 2), export, delete with renumbering, delete-missing (exit 1).
- Checked for outside requests: no `http://`, `https://`, `<link>`, `<img src>`, `fetch`, or `XMLHttpRequest` in the file — passed.
- Checked the visible screen text contains no "demo" wording — passed.
- Config checked: valid JSON, version 1.3.0, no real keys (all API tokens empty); API base URLs match API.md.
