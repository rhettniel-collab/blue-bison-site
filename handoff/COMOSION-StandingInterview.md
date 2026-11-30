# Handoff — the Standing Interview service, for the comosion site

Everything needed to add this service to comosion. Nothing here has to come
back from the conversation that wrote it.

This folder sits outside `public/`, so none of it is deployed.

## What it is

A personal-brand content engine, sold as a **service**, not software. Modeled
on what pressmaster.ai does, minus the part of pressmaster worth refusing (see
*What not to copy*).

One recorded interview a month with the client becomes that month's content:
posts in their own words, a long-form piece, and video clips of them saying it
on camera. They approve the calendar before anything publishes.

The thing no competitor can answer is the **video**. Pressmaster and every
agency in the category output text and static images. This outputs the client
on camera, because the interview was already filmed.

## Where it lives on Blue Bison

`public/services.html`, section `id="voice"`, placed after `#social`.

- `#social` sells the **company's** feed. `#voice` sells **the person**.
- That mirrors the split already on the business side: `#aiv` asks whether an
  assistant recommends your company, `/visibility` handles your own name.
- It cross-links to `/visibility` at the bottom, the same way `#aiv` does.

Built by `handoff/add_voice.py` (idempotent — strips and reinserts).

The copy carries **no brand name, no phone number and no place**, deliberately,
so it ports to comosion with nothing to rewrite. The only brand-bound things in
the section are the two CTA button targets:

- `tel:17024006660` → change to comosion's `tel:17025273348`
- `/BlueBison-StandingInterview-Brochure.pdf` → change to the comosion file

## Pricing (set Nov 29 2026)

| Tier | Price | What it is |
|---|---|---|
| Voice | $1,500 / month | 1 interview · 2 channels · 12–16 posts · 4 video clips |
| Authority | $3,000 / month | 2 interviews · 4 channels · 20+ posts · newsletter · 8 clips |
| Executive | $5,500 / month | Weekly everywhere · monthly on-camera segment · whole leadership team |
| Setup | $1,500 one time | Longer opening interview, voice profile, channels, first calendar |

These sit deliberately under the social-management tiers ($1,200–$5,000+): this
is one person, not a brand. Entry is above $1,200 so it does not undercut
social; Executive tops out above it because carrying the leadership team is
where the real work is.

## The capacity rule — keep it

**Four clients at a time.** Rhett said he can run three or four at once
(Nov 29 2026), and the page states four as a cap:

> when the four are full the answer is a waiting list, not a worse version of
> the work.

This is a selling point, not an apology. A stated cap is worth more than an
unstated one, and it stops the service being oversold before anyone can
deliver it.

## What not to copy

Pressmaster's lead feature identifies people who engage with your posts,
enriches their profiles and pushes them to a CRM. **Do not build or promise
this.** Most platforms forbid it, the enrichment data is poor, and the
liability lands on the seller rather than the vendor.

The page says so out loud, in a `.honest` block, and that refusal is doing
work — it is the same move as "never a position" on the AI visibility audit and
"we cannot buy you a panel" on `/visibility`. It has become a recognizable
thing these pages do. Keep it.

## The sell sheet

`handoff/comosion-StandingInterview-Brochure.pdf` is built and ready to drop
into comosion's `public/`. One letter page, house brochure format (same shape
as Verdict Board, Pillars, Chamber): navy header band, hero with callout pills,
numbered middle, tiers against a reasons checklist, navy footer with the price,
a QR and a blank "presented by" box for whoever is carrying it.

- Credited to **comosion · Las Vegas, Nevada · 702-527-3348**
- QR is **decode-verified** against `https://comosion.netlify.app/services#voice`
  (it lands on `/services` harmlessly until the section exists)
- Hero image is `public/vid/bv-gideon.jpg` from the Blue Bison repo — a real
  interview still, guest on the studio monitor. Swap it if comosion has better.

To rebuild it for any other brand:

```bash
pip install qrcode pillow opencv-python-headless --break-system-packages
cd /some/work/dir && npm install @fontsource/archivo @fontsource/newsreader
python3 handoff/build_voice_sheet.py handoff/comosion-brand.json
```

`brand.json` takes `name`, `phone`, `place`, `qr_url`, `file`. The script
refuses to finish if the QR does not decode back to the target URL.

## Traps, learned the hard way on this site

1. **`.btn-ghost` is white by default.** On a light section it is invisible.
   `#voice` is light, so it needs `#voice .btn-ghost{color:var(--ink)}`. This
   exact bug already shipped once on `#aiv`.
2. **A Netlify deploy replaces the whole site.** Never deploy a partial folder.
3. **Count cards inside their grid in a real browser**, not `<div>` opens
   against closes. Cards have twice landed outside a grid with the tag count
   perfectly balanced.
4. **No earnings claims anywhere.** Pressmaster leans on "$30k/month agency"
   and testimonial metrics; these pages have stayed clean of that and should.
5. **American spelling** in all marketing copy — "license", not "licence".

## The thing actually worth doing first

**Put the comosion site in its own GitHub repo.**

As of Nov 29 2026 it has none, and `comosion.netlify.app` is not on the
session network allowlist, so no other conversation can reach it. It exists
only in the workspace that built it — which is exactly where Blue Bison was
before it was lost and had to be rebuilt from the live server. Blue Bison has
since been restored from `rhettniel-collab/blue-bison-site` twice.

comosion is the newer site and, with Jeremiah selling this week, the more
important one.

---

*The two scripts in this folder have their absolute paths replaced with
`$(REPO)`, `$(WORK)` and `$(FONTS)` placeholders, because they were written
against one container's filesystem. Set those to real paths before running
them, or just use the finished PDF.*
