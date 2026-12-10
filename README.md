# darsh.app

My personal site: SvelteKit 3 + Svelte 5, prerendered to static files with `adapter-static`.
The look is the "sunny" concept: a real sky photo, and every panel is a circuit board with plated mounting holes.

```sh
npm install
npm run dev       # local dev
npm run build     # static site in build/
npm run check     # types
```

## Where things live

| What | File |
|---|---|
| every project, in display order (most effort / current first) | `src/lib/data/projects.ts` |
| events i run and events i went to, each with a theme | `src/lib/data/events.ts` |
| roles, FRC, awards | `src/lib/data/about.ts` |
| event themes (colours, fonts, textures borrowed from each event's site) | `src/lib/styles/themes.css` |
| the board look | `src/app.css` |

Pages: `/` home, `/projects` (filterable grid), `/events` (themed cards), `/about`.
A project card links to the project's GitHub repo (its first GitHub link) and lists the events it went to; an event
card links to the event's own site (its `url`).

A project can have its own writeup page instead: set `page: '/<slug>'` on it, write the body as plain markdown in
`src/lib/content/writeups/<slug>.md`, and add `src/routes/<slug>/+page.svelte` (copy `src/routes/countless/`). The
header (title, status, stack, links, cover) comes from `projects.ts`. In the markdown, ```` ```lang path#L10-L12 ````
gives a code block with real line numbers that links to those lines on GitHub (at the `ref` the route passes),
`![alt](src "caption")` makes a captioned figure, and a line that's just `{{name}}` drops in a figure component.

`/countless` is the first one. `scripts/countless-writeup.py` builds its markdown from countless's `docs/writeup.md`,
copying the writing as is and putting short snippets from the repo after the sentences they show. Its figures
(`src/lib/components/countless/`) are `waveform` (the RTL test's pins, `src/lib/data/countless-wave.json` from
`scripts/countless-wave.py`), `fpga-online` and `icey`, the two hardware runs (`src/lib/data/countless-proof.json` from
`scripts/countless-proof.py`, videos in `static/video/countless-*.mp4`), and `layout`, the GDS renders from the Tiny
Tapeout action. Figures only carry 1-2 word labels; the words on the page are the writeup's. The datasheet and the `.oas` for Tiny Tapeout's 3D viewer are in
`static/files/countless/`; `vercel.json` adds the CORS header the viewer needs to load it.

## Images

`scripts/images.sh` builds `static/img/**.webp` from the archived catalogue in `archive/content` (repo images,
contributions, and `archive/content/remote/` for event photos, logos and site screenshots). Add a line to its
manifest and re-run it. Videos in `static/video/` were re-encoded from the repos and the Off-Script recap.

## Status labels

Project status is deliberately honest: **built** means it physically exists and works, **designed** means
CAD/PCB/BOM only, **assembled, debugging** is Minicopter, **working on it now** is current work.

## archive/

Everything that was in this folder before the site: the design concepts (`concept/`, including `sunny/`), the
inspiration screenshots, and the full content catalogue (`content/CATALOGUE.md`, every repo's README, journal
and images).

## term/ (the site over SSH)

`ssh darsh.app` is the site as a terminal app, styled after term.samliu.dev. The landing is the sky photo as
coloured ASCII with a `+---+` panel (figlet name, nav, email), a live box (Mississauga time and what i'm up to, flipped
with the arrow keys) and a hint. The inner pages (about, projects, events, contact) read like a terminal document: a
strip of the sky with the nav hanging off it, `====` headings, wrapped text and a `~ / page` breadcrumb, with the
site's colours as accents (projects in their solder-mask colours, events in their own, yellow for what's picked).
Projects open into their own page. It's a Go server on [Wish](https://github.com/charmbracelet/wish) and
[Bubble Tea](https://github.com/charmbracelet/bubbletea); the figlet font is `small` from the FIGlet distribution.

It reads `term/content.json` and `term/assets/img/sky.jpg`, both written by `npm run term:export` from
`src/lib/data` and `static/img`, so re-export after editing the data. The words that live in the Svelte pages rather
than the data (the about intro, page intros, the landing's tagline and "what i'm up to") are copied into `term/pages.go` and
`term/landing.go`, so update both.

```sh
npm run term:export                       # src/lib/data + the sky photo -> term/
cd term && go run .                       # listens on :2222, host key in term/.ssh/
ssh -p 2222 localhost
go run . -preview 120x40 -keys "2 down enter"   # print one frame without ssh
go test ./...                             # every page and project at 60x20 to 200x60, and the ANSI size budget
```

It runs on a free Google Cloud e2-micro (project `darsh-term-5d0b61`, VM `term`, us-central1-a, 35.209.174.254).
`darsh.app`'s A record points at the VM so `ssh darsh.app` works; Caddy on the VM (`term/Caddyfile`) redirects web
visitors to `www.darsh.app`, which Vercel serves. The VM's own admin SSH is on port 2200. After editing the data,
`term/deploy.sh` re-exports, rebuilds and restarts it (needs `go` and `gcloud` on the PATH). A billing budget emails
if the project ever costs anything.
