"""The Standing Interview — a personal-brand content engine, sold as a service.

Sits after #social on services.html: #social is the business feed, this is the
person. Light section so it alternates against the dark social block above it.

Copy is deliberately brand-free so it ports to comosion unchanged.
Idempotent: strip then reinsert.
"""
import pathlib, re, sys

P = pathlib.Path('$(REPO)/public/services.html')
s = P.read_text()

if 'id="voice"' in s:
    s = re.sub(r'<section class="light" id="voice">.*?</section>\n*', '', s, flags=re.S)
    s = re.sub(r'\n/\* ---- voice ---- \*/.*?/\* ---- end voice ---- \*/\n', '\n', s, flags=re.S)
    print('  rebuilding existing section')

CSS = """
/* ---- voice ---- */
#voice .svcgrid{grid-template-columns:repeat(3,1fr)}
#voice .cadence{display:block;font-size:12px;font-weight:700;letter-spacing:.1em;
 text-transform:uppercase;color:var(--gold-deep);margin-top:3px}
#voice .grp{font-family:var(--sans);font-weight:900;font-size:clamp(19px,2.2vw,23px);
 letter-spacing:-.025em;color:var(--ink);margin:38px 0 6px}
#voice .grpl{font-size:15.5px;color:var(--body);max-width:62ch;margin:0 0 16px}
#voice .terms{display:grid;grid-template-columns:repeat(2,1fr);gap:18px 40px;max-width:80ch;
 margin-top:4px}
#voice .terms div{border-top:1px solid var(--rule);padding-top:12px}
#voice .terms b{display:block;font-family:var(--sans);font-weight:800;font-size:15.5px;
 color:var(--ink);margin-bottom:4px}
#voice .terms p{font-size:14.5px;line-height:1.5;color:var(--body);margin:0}
#voice .setup{margin-top:30px;border-top:2px solid var(--gold);padding-top:16px;max-width:70ch}
#voice .setup b{font-family:var(--sans);font-weight:800;color:var(--ink)}
#voice .setup .price{font-family:var(--sans);font-weight:900;color:var(--gold-deep)}
#voice .honest{margin:34px 0 0;padding-top:20px;border-top:1px solid var(--rule);
 max-width:72ch;font-size:15px;line-height:1.55;color:var(--body)}
#voice .honest b{color:var(--ink);font-family:var(--sans);font-weight:800}
#voice .crosslink{margin:26px 0 0;max-width:70ch;font-size:16px;line-height:1.55;
 color:var(--body)}
#voice .crosslink a{color:var(--gold-deep);font-family:var(--sans);font-weight:700;
 text-decoration:none;white-space:nowrap}
#voice .crosslink a:hover{text-decoration:underline}
/* .btn-ghost is white by default — invisible on a light section */
#voice .btn-ghost{color:var(--ink)}
@media(max-width:900px){#voice .svcgrid{grid-template-columns:1fr}
 #voice .terms{grid-template-columns:1fr}}
/* ---- end voice ---- */
"""

TIERS = [
 ('Voice', '$1,500', 'Per month',
  'One recorded interview a month, turned into twelve to sixteen posts across two channels, '
  'one long-form piece, and four video clips of you saying it on camera.'),
 ('Authority', '$3,000', 'Per month',
  'Two interviews, three or four channels, twenty or more posts, a monthly newsletter, eight '
  'video clips, and a report on what people actually read.'),
 ('Executive', '$5,500', 'Per month',
  'Weekly publishing everywhere that earns it, a monthly on-camera segment, long-form written '
  'under your name, and the rest of your leadership team brought along.'),
]

TERMS = [
 ('We interview you, we do not invent you',
  'The month starts with a recorded conversation. Everything published comes out of something '
  'you actually said, which is why it sounds like you.'),
 ('Your voice profile is yours',
  'How you phrase things, the positions you hold, the things you will not say. It gets sharper '
  'every month, and it leaves with you if you go.'),
 ('Nothing posts before you read it',
  'You get two days with the month&rsquo;s calendar. After that it publishes as approved, '
  'because a feed that waits on a committee is a feed that dies.'),
 ('Four clients at a time',
  'That is the cap, and it is the point. This runs on real interviews and real attention, so '
  'when the four are full the answer is a waiting list, not a worse version of the work.'),
]


def card(n, p, c, b):
    return (f'<div class="svc"><div class="top"><h3>{n}</h3><span class="price">{p}</span></div>'
            f'<span class="cadence">{c}</span><p>{b}</p></div>')


SEC = f'''<section class="light" id="voice">
  <div class="wrap">
    <hr class="rule-gold">
    <h2>You already know what to say</h2>
    <p style="max-width:64ch">You are the most interesting thing your company has, and nobody
      hears from you, because being visible turned into a second job somewhere around the third
      draft. So we take the hour instead. One conversation a month, recorded, and the month comes
      out of it &mdash; written in your words and filmed in your face.</p>

    <h3 class="grp">What it costs</h3>
    <div class="svcgrid">{''.join(card(*t) for t in TIERS)}</div>

    <p class="setup"><b>First month includes the setup</b> &mdash; a longer opening interview,
      your voice profile, channel setup and the first calendar, at
      <span class="price">$1,500</span> one time.</p>

    <h3 class="grp">How it runs</h3>
    <p class="grpl">This only works if it sounds like you and keeps showing up. Four rules make
      that true, and we agree them before the first interview.</p>
    <div class="terms">
      {''.join(f'<div><b>{a}</b><p>{b}</p></div>' for a, b in TERMS)}
    </div>

    <p class="honest"><b>What we will not do.</b> We will not scrape the people who engage with
      your posts, enrich their profiles and sell them back to you as leads. Most platforms forbid
      it, the data is worse than it looks, and the exposure lands on you rather than on the
      company that sold it. We will tell you what got read and by what kind of reader. Turning
      that into a pipeline is a conversation, not a scraper.</p>

    <div class="cta-row" style="margin-top:26px">
      <a class="btn btn-solid" href="tel:17024006660">Book the first interview</a>
      <a class="btn btn-ghost" href="/BlueBison-StandingInterview-Brochure.pdf">Download the one-pager</a>
    </div>

    <p class="crosslink">If nothing comes up when someone searches your name in the first place,
      start there instead. <a href="/visibility">See Search &amp; AI Visibility &rarr;</a></p>
  </div>
</section>

'''

m = re.search(r'</section>\s*\n\s*<div class="closer">', s)
if not m:
    sys.exit('  !! closer anchor missing')
cut = m.start() + len('</section>')
s = s[:cut] + '\n\n' + SEC + s[cut:]
s = s.replace('</style>', CSS + '</style>', 1)
P.write_text(s)

o, c = len(re.findall(r'<div\b', s)), len(re.findall(r'</div>', s))
so, sc = len(re.findall(r'<section\b', s)), len(re.findall(r'</section>', s))
print(f'  div {o}/{c} {"OK" if o == c else "MISMATCH"} | section {so}/{sc} {"OK" if so == sc else "MISMATCH"}')
print('  sections:', re.findall(r'<section class="\w+" id="(\w+)">', s))
