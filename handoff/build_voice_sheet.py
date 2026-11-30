"""One-page sell sheet for the personal-brand content engine.

Follows the house brochure format already on the site (Verdict Board, Pillars,
Chamber): navy header band, hero with callout pills, numbered middle, tier
table against a reasons checklist, navy footer with the price, a QR and a
"presented by" box the salesperson fills in by hand.

BRAND is swappable so the same sheet can be rebuilt for comosion once its
logo and contact number are in hand.
"""
import pathlib, subprocess, sys, base64, json

OUT = pathlib.Path('$(REPO)/public')
WORK = pathlib.Path('$(WORK)/sheet')
WORK.mkdir(parents=True, exist_ok=True)

BRAND = {
    'name': 'Blue Bison Media',
    'phone': '702-400-6660',
    'place': 'Las Vegas, Nevada',
    'qr_url': 'https://blue-bison-media.netlify.app/services#voice',
    'file': 'BlueBison-StandingInterview-Brochure.pdf',
}
if len(sys.argv) > 1:
    BRAND.update(json.loads(pathlib.Path(sys.argv[1]).read_text()))

# ---------------------------------------------------------------- QR
import qrcode, cv2, numpy as np
qr = qrcode.QRCode(version=None, error_correction=qrcode.constants.ERROR_CORRECT_Q, box_size=10, border=2)
qr.add_data(BRAND['qr_url']); qr.make(fit=True)
img = qr.make_image(fill_color='#0B2545', back_color='white').convert('RGB')
qr_path = WORK / 'qr.png'
img.save(qr_path)
decoded, *_ = cv2.QRCodeDetector().detectAndDecode(cv2.imread(str(qr_path)))
if decoded != BRAND['qr_url']:
    sys.exit(f'  !! QR decodes to {decoded!r}, not the target URL')
print(f'  QR verified -> {decoded}')


def b64(p, mime):
    return f'data:{mime};base64,' + base64.b64encode(pathlib.Path(p).read_bytes()).decode()


HERO = b64(OUT / 'vid/bv-gideon.jpg', 'image/jpeg')
QR = b64(qr_path, 'image/png')
FONTS = pathlib.Path('$(FONTS)/node_modules/@fontsource')
FACES = ''.join(
    f"@font-face{{font-family:'{fam}';font-weight:{w};font-style:normal;src:url({b64(f, 'font/woff2')}) format('woff2')}}"
    for fam, w, f in [
        ('ArchivoL', 400, FONTS / 'archivo/files/archivo-latin-400-normal.woff2'),
        ('ArchivoL', 700, FONTS / 'archivo/files/archivo-latin-700-normal.woff2'),
        ('ArchivoL', 800, FONTS / 'archivo/files/archivo-latin-800-normal.woff2'),
        ('ArchivoL', 900, FONTS / 'archivo/files/archivo-latin-900-normal.woff2'),
        ('NewsreaderL', 400, FONTS / 'newsreader/files/newsreader-latin-400-normal.woff2'),
        ('NewsreaderL', 500, FONTS / 'newsreader/files/newsreader-latin-500-normal.woff2'),
    ] if f.exists())

STEPS = [
 ('We interview you', 'One recorded conversation a month. It is the only thing we need from you, '
  'and it is the thing that makes everything else sound like a person.'),
 ('We build the month', 'Posts, a long-form piece and video clips of you saying it on camera &mdash; '
  'all cut from that one hour, in the words you actually used.'),
 ('You read it, then it goes', 'The whole calendar comes to you before anything publishes. '
  'Two days to change your mind. Then it runs.'),
]

TIERS = [
 ('Voice', '$1,500', '1 interview &middot; 2 channels &middot; 12&ndash;16 posts &middot; 4 video clips'),
 ('Authority', '$3,000', '2 interviews &middot; 4 channels &middot; 20+ posts &middot; newsletter &middot; 8 clips'),
 ('Executive', '$5,500', 'Weekly everywhere &middot; monthly on-camera segment &middot; your whole leadership team'),
]

WHY = [
 ('It is actually your voice', 'Everything published traces back to a sentence you said out loud.'),
 ('Video nobody else offers', 'Your competitors post text. You post yourself, because the interview was filmed.'),
 ('One hour a month', 'No drafting, no calendar, no posting. The interview is the entire ask.'),
 ('You own the voice profile', 'How you phrase things and what you refuse to say. It leaves with you.'),
 ('Four clients at a time', 'This is not a content farm. We take four, so the work stays yours.'),
]

HTML = f'''<!doctype html><html><head><meta charset="utf-8"><title>sheet</title><style>
{FACES}
@page{{size:letter;margin:0}}
*{{box-sizing:border-box;margin:0;padding:0}}
:root{{--night:#061A33;--ink:#0B2545;--gold:#D9A93F;--gold-lit:#F2D190;--gold-deep:#8F6C1E;
 --body:#2C3644;--onnight:#C9DAEE;--rule:#E4E1D8;--sand:#FAF8F3}}
body{{width:8.5in;height:11in;font-family:'ArchivoL',sans-serif;color:var(--body);
 background:#fff;-webkit-font-smoothing:antialiased}}
.band{{background:var(--night);color:#fff;padding:20px 40px 18px}}
.eyebrow{{font-size:9.5px;font-weight:800;letter-spacing:.22em;color:var(--gold);
 text-transform:uppercase;margin-bottom:9px}}
h1{{font-size:40px;font-weight:900;letter-spacing:-.03em;line-height:.95;color:#fff}}
h1 em{{font-style:normal;color:var(--gold)}}
.sub{{font-family:'NewsreaderL',serif;font-size:16.5px;line-height:1.35;color:var(--gold-lit);
 margin-top:10px;max-width:62ch}}
.hero{{position:relative;height:2.15in;overflow:hidden;border-top:3px solid var(--gold)}}
.hero img{{width:100%;height:100%;object-fit:cover;object-position:50% 38%}}
.pill{{position:absolute;bottom:14px;background:rgba(6,26,51,.92);border:1px solid var(--gold);
 color:#fff;font-size:10px;font-weight:800;letter-spacing:.07em;text-transform:uppercase;
 padding:7px 13px;border-radius:3px}}
.pill.l{{left:18px}} .pill.r{{right:18px}} .pill b{{color:var(--gold-lit)}}
.body{{padding:20px 40px 0}}
h2{{font-size:17px;font-weight:900;letter-spacing:-.02em;color:var(--ink);margin-bottom:11px}}
h2 em{{font-style:normal;color:var(--gold-deep)}}
.steps{{display:grid;grid-template-columns:repeat(3,1fr);gap:16px;margin-bottom:19px}}
.step{{border-top:2px solid var(--gold);padding-top:9px}}
.num{{display:inline-flex;width:17px;height:17px;border-radius:50%;background:var(--ink);color:#fff;
 font-size:10px;font-weight:800;align-items:center;justify-content:center;margin-right:6px}}
.step h3{{display:inline;font-size:12.5px;font-weight:800;color:var(--ink)}}
.step p{{font-family:'NewsreaderL',serif;font-size:11.5px;line-height:1.42;margin-top:6px}}
.cols{{display:grid;grid-template-columns:1.02fr 1fr;gap:26px;margin-bottom:17px}}
.tier{{display:flex;justify-content:space-between;align-items:baseline;gap:10px;
 border-bottom:1px solid var(--rule);padding:8px 0}}
.tier:first-of-type{{border-top:1px solid var(--rule)}}
.tier .n{{font-size:13px;font-weight:900;color:var(--ink);white-space:nowrap}}
.tier .d{{font-family:'NewsreaderL',serif;font-size:10.5px;line-height:1.3;flex:1}}
.tier .p{{font-size:14px;font-weight:900;color:var(--gold-deep);white-space:nowrap}}
.setup{{font-family:'NewsreaderL',serif;font-size:11px;margin-top:9px;color:var(--body)}}
.setup b{{font-family:'ArchivoL';font-weight:800;color:var(--ink)}}
.why li{{list-style:none;display:flex;gap:8px;margin-bottom:8px}}
.tick{{flex:0 0 14px;height:14px;border-radius:50%;background:var(--gold);color:var(--night);
 font-size:9px;font-weight:900;display:flex;align-items:center;justify-content:center;margin-top:1px}}
.why b{{font-size:11.5px;font-weight:800;color:var(--ink);display:block}}
.why span{{font-family:'NewsreaderL',serif;font-size:10.5px;line-height:1.34}}
.honest{{background:var(--sand);border-left:3px solid var(--gold);padding:11px 14px;
 font-family:'NewsreaderL',serif;font-size:11px;line-height:1.42;margin-bottom:16px}}
.honest b{{font-family:'ArchivoL';font-weight:800;color:var(--ink)}}
.foot{{background:var(--night);color:#fff;padding:17px 40px 15px;display:grid;
 grid-template-columns:1fr auto auto;gap:24px;align-items:center;
 position:absolute;bottom:19px;left:0;right:0}}
.foot .lab{{font-size:9px;font-weight:800;letter-spacing:.2em;color:var(--gold);
 text-transform:uppercase;margin-bottom:5px}}
.big{{font-size:33px;font-weight:900;letter-spacing:-.03em;line-height:1}}
.big span{{font-size:13px;font-weight:700;color:var(--onnight);letter-spacing:0}}
.foot p{{font-family:'NewsreaderL',serif;font-size:10.5px;color:var(--onnight);
 margin-top:6px;max-width:34ch;line-height:1.35}}
.qrbox{{text-align:center}} .qrbox img{{width:74px;height:74px;display:block;
 border:3px solid var(--gold);background:#fff;image-rendering:pixelated}}
.qrbox div{{font-size:8px;font-weight:800;letter-spacing:.12em;color:var(--gold-lit);
 margin-top:5px;text-transform:uppercase}}
.pres{{border:1px solid rgba(217,169,63,.5);border-radius:3px;padding:10px 13px;width:2.05in}}
.pres .lab{{margin-bottom:7px}}
.pres .row{{border-bottom:1px solid rgba(201,218,238,.35);height:17px;font-size:8.5px;
 color:var(--onnight);letter-spacing:.08em;text-transform:uppercase;padding-bottom:1px}}
.credit{{position:absolute;bottom:0;left:0;right:0;height:19px;background:#04101F;
 color:#7F98B5;font-size:8px;padding:5px 40px;display:flex;
 justify-content:space-between;align-items:center}}
.credit b{{color:var(--onnight);font-weight:700}}
</style></head><body>

<div class="band">
  <div class="eyebrow">A standing monthly interview &nbsp;&middot;&nbsp; four clients at a time</div>
  <h1>You already know<br>what to <em>say</em>.</h1>
  <div class="sub">You are the most interesting thing your company has, and nobody hears from you,
    because being visible turned into a second job somewhere around the third draft.
    So we take the hour instead.</div>
</div>

<div class="hero">
  <img src="{HERO}" alt="">
  <div class="pill l">One conversation <b>a month</b></div>
  <div class="pill r">Written in your words <b>&middot; filmed in your face</b></div>
</div>

<div class="body">
  <h2>How the month works</h2>
  <div class="steps">
    {''.join(f'<div class="step"><span class="num">{i}</span><h3>{h}</h3><p>{b}</p></div>'
             for i, (h, b) in enumerate(STEPS, 1))}
  </div>

  <div class="cols">
    <div>
      <h2>What it costs <em>per month</em></h2>
      {''.join(f'<div class="tier"><span class="n">{n}</span><span class="d">{d}</span>'
               f'<span class="p">{p}</span></div>' for n, p, d in TIERS)}
      <p class="setup"><b>First month includes setup</b> &mdash; the longer opening interview,
        your voice profile, channels and the first calendar, $1,500 one time.</p>
    </div>
    <div>
      <h2>Why they say yes</h2>
      <ul class="why">
        {''.join(f'<li><span class="tick">&#10003;</span><span><b>{a}</b>{b}</span></li>'
                 for a, b in WHY)}
      </ul>
    </div>
  </div>

  <div class="honest"><b>What we will not do.</b> We will not scrape the people who engage with your
    posts, enrich their profiles and sell them back to you as leads. Most platforms forbid it, the
    data is worse than it looks, and the exposure lands on you. We tell you what got read and by
    what kind of reader. Turning that into a pipeline is a conversation, not a scraper.</div>
</div>

<div class="foot">
  <div>
    <div class="lab">Starting at</div>
    <div class="big">$1,500 <span>per month</span></div>
    <p>Month to month. No long contract, no minimum term, and the voice profile is yours
      whenever you go.</p>
  </div>
  <div class="qrbox"><img src="{QR}" alt=""><div>See it online</div></div>
  <div class="pres">
    <div class="lab">Presented by</div>
    <div class="row">Name</div><div class="row">Phone</div><div class="row">Email</div>
  </div>
</div>

<div class="credit">
  <span>Produced by <b>{BRAND['name']}</b> &nbsp;&middot;&nbsp; {BRAND['place']}
    &nbsp;&middot;&nbsp; {BRAND['phone']}</span>
  <span>Published content is reviewed and approved by the client before it goes out.</span>
</div>
</body></html>'''

src = WORK / 'sheet.html'
src.write_text(HTML)

JS = f'''const {{ chromium }} = require('playwright');
(async () => {{
  const b = await chromium.launch();
  const pg = await b.newPage();
  await pg.goto('file://{src}', {{ waitUntil: 'load' }});
  await pg.waitForTimeout(700);
  await pg.pdf({{ path: '{OUT / BRAND["file"]}', width: '8.5in', height: '11in',
                 printBackground: true, pageRanges: '1' }});
  await b.close();
}})();'''
js = WORK / 'pdf.js'
js.write_text(JS)
subprocess.run(['node', str(js)], check=True)

pdf = OUT / BRAND['file']
info = subprocess.run(['pdfinfo', str(pdf)], capture_output=True, text=True).stdout
print(f'  {BRAND["file"]}  {pdf.stat().st_size // 1024} KB')
print('  ' + ' | '.join(l for l in info.split('\n') if l.startswith(('Pages', 'Page size'))))
