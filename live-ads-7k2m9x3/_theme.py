# Page look for the Meta Media Buyer page (Quan 07/12/2026: "not enough separation of different sections, needs more
# colour and more sections, the feel of a 7 figure SaaS"). DESIGN ONLY: no number, column, filter or button changes.
# apply(html) wraps the existing blocks in headed, coloured section bands and appends one stylesheet + one tiny script.
# Draft until Quan says yes: used only when _theme_LIVE.txt exists (or THEME_PREVIEW=1 for a local preview build).
# Every wrap is a plain string replace on an exact anchor; a missing anchor is skipped, so the page can never break.
import os


def on(SP):
    return os.path.exists(os.path.join(SP, "_theme_LIVE.txt")) or bool(os.environ.get("THEME_PREVIEW"))


def _open(key, title, sub):
    return (f'<section class="sx sx-{key}"><header class="sx-h"><h3>{title}</h3><p>{sub}</p></header>'
            f'<div class="sx-b">')


CLOSE = '</div></section>'

CSS = """<style id="theme-0712">
:root{--navy:#0a2540;--navy2:#123a63;--h-acct:#475569;--h-health:#0b5fd6;--h-money:#0e8a5f;--h-tools:#7c3aed;--h-ads:#c2410c;--top:112px}
body{background:color-mix(in oklab,var(--brand) 4%,var(--bg))}
::selection{background:color-mix(in oklab,var(--brand) 28%,transparent)}
:focus-visible{outline:3px solid color-mix(in oklab,var(--brand) 60%,transparent);outline-offset:2px}
.wrap{padding-top:0}

/* ── top bar: brand + refresh + tabs, always on screen ── */
.appbar{position:sticky;top:0;z-index:20;background:var(--navy);box-shadow:0 0 0 100vmax var(--navy);clip-path:inset(0 -100vmax 0);padding:14px 0 12px;margin:0 0 18px}
.appbar header{margin:0 0 12px;align-items:center;gap:10px 16px}
.appbar header .hd-l{display:flex;flex-direction:column;gap:2px;min-width:0}
.appbar header #rfbar{margin:0;flex-wrap:wrap;min-width:0}
.appbar #rfage{white-space:normal}
.appbar h1{color:#fff;font-size:21px;letter-spacing:-.02em}
.appbar h1 .sw{color:#8ec5ff}
.appbar .stamp{color:#b9cbe0;font-size:12.5px}
.appbar .stamp b{color:#fff}
.appbar .tabs{position:static;background:none;padding:0;margin:0;overflow:visible;flex-wrap:wrap;gap:8px;align-items:center}
.appbar #rfbar{flex-wrap:wrap;margin-right:10px}
.appbar .tabbtn{background:rgba(255,255,255,.09);border-color:rgba(255,255,255,.16);color:#dbe7f5;font-size:13.5px;padding:8px 13px;transition:background .15s ease-out}
.appbar .tabbtn:hover{background:rgba(255,255,255,.18)}
.appbar .tabbtn[aria-pressed=true]{background:#fff;border-color:#fff;color:var(--navy);box-shadow:0 2px 8px rgba(0,0,0,.25)}
.appbar .tabbtn .tcount{background:rgba(255,255,255,.16);color:#fff}
.appbar .tabbtn[aria-pressed=true] .tcount{background:#e3edf8;color:var(--navy)}
.appbar .tabbtn.tb-bad .tcount{background:#fbd5dc;color:#8f1027}
.appbar .tabbtn.tb-bad[aria-pressed=true] .tcount{background:#fbd5dc;color:#8f1027}

/* ── section bands ── */
.sx{--h:var(--brand);margin:0 0 22px;border:1px solid color-mix(in oklab,var(--h) 26%,var(--line));border-radius:18px;background:color-mix(in oklab,var(--h) 5%,var(--bg));box-shadow:0 1px 2px rgba(16,24,40,.04),0 8px 24px -16px color-mix(in oklab,var(--h) 45%,transparent)}
.sx-h{display:flex;flex-wrap:wrap;align-items:baseline;justify-content:flex-start;margin:0;gap:4px 14px;padding:13px 20px;border-radius:17px 17px 0 0;background:color-mix(in oklab,var(--h) 15%,var(--card));border-bottom:1px solid color-mix(in oklab,var(--h) 26%,var(--line))}
.sx-h h3{margin:0;font-size:18px;font-weight:800;letter-spacing:-.02em;color:color-mix(in oklab,var(--h) 72%,var(--ink))}
.sx-h p{margin:0;font-size:13.5px;color:color-mix(in oklab,var(--h) 38%,var(--ink))}
.sx-b{padding:16px 18px 18px}
.sx-b>*:last-child{margin-bottom:0}
.sx-acct{--h:var(--h-acct)}.sx-health{--h:var(--h-health)}.sx-money{--h:var(--h-money)}.sx-tools{--h:var(--h-tools)}.sx-ads{--h:var(--h-ads)}

/* find bar: one tidy row, no longer stuck over the page */
.fbar{position:static;display:grid;grid-template-columns:auto minmax(180px,1fr) auto auto auto auto;gap:10px;margin:0 0 18px;padding:12px 14px;background:var(--card);border-radius:16px;box-shadow:0 1px 2px rgba(16,24,40,.05)}
.fbar input,.fbar select{min-width:0;max-width:100%;height:40px}
.fbar #fc{max-width:260px}
@media (max-width:900px){.fbar{grid-template-columns:auto 1fr 1fr}.fbar #fq{grid-column:2/-1}.fbar #fc{max-width:none}}
@media (max-width:560px){.fbar{grid-template-columns:1fr 1fr}.fbar #isbtn,.fbar #fq{grid-column:1/-1}}

/* whole-account band: date range first, then the 6 tiles it controls */
.sx-acct .sx-b{display:flex;flex-direction:column}
.sx-acct .drbar{order:-1;margin:0 0 14px;border-radius:12px;padding:10px 14px}
.sx-acct .drbar input[type=date],.sx-acct .drbar button{font-size:13px;padding:6px 10px;border-radius:8px}
.sx-acct .cards{margin:0;gap:10px;grid-template-columns:repeat(6,minmax(0,1fr))}
@media (max-width:1000px){.sx-acct .cards{grid-template-columns:repeat(3,minmax(0,1fr))}}
@media (max-width:520px){.sx-acct .cards{grid-template-columns:repeat(2,minmax(0,1fr))}}
.sx-acct .kpi{padding:12px 14px;border-radius:12px;box-shadow:0 1px 2px rgba(16,24,40,.05)}
.sx-acct .kpi .lbl{font-size:11.5px;letter-spacing:.04em;font-weight:600}
.sx-acct .kpi .val{font-size:24px;font-variant-numeric:tabular-nums}

/* Media Buyer tab */
#mb>h2{position:static;margin:4px 0 2px;padding:0;min-height:0;font-size:22px;background:none}
#mb>.note{margin:2px 0 14px;font-size:13.5px}
#mb .mb-gloss{margin:0 0 20px}
#mb .sx .mb-hero{margin:0}
#mb .mb-hero .mb-h{border-radius:14px;box-shadow:0 1px 2px rgba(16,24,40,.06),0 6px 16px -12px rgba(11,95,214,.45)}
#mb .sx .mb-merrow{margin:0}
#mb .mb-banner{border-width:2px;font-size:19px;font-weight:800;padding:18px 20px 18px 50px}
#mb .mb-banner:before{left:22px;top:26px}
#mb .mb-banner small{font-size:13.5px;color:inherit;opacity:.9}
#mb .mb-banner.down{background:var(--bbg);border-color:color-mix(in oklab,var(--b) 55%,var(--bbg));color:var(--btx)}
#mb .mb-banner.up{background:var(--gbg);border-color:color-mix(in oklab,var(--g) 55%,var(--gbg));color:var(--gtx)}
#mb .mb-banner.hold{background:var(--wbg);border-color:color-mix(in oklab,var(--w) 55%,var(--wbg));color:var(--wtx)}
#mb .sx-tools .sx-b{display:flex;flex-direction:column;gap:10px}
#mb .sx-tools .mb-today,#mb .sx-tools .mb-setup,#mb .sx-tools .mb-chg{margin:0}
#mb .sx-ads .mb-chips{margin:0 0 12px}
#mb .sx-ads .tsearch{margin:0 0 8px}

/* other tabs: section titles become headed bands too */
section.sec:not(#mb)>h2{position:static;top:auto;background:color-mix(in oklab,var(--brand) 12%,var(--card));border:1px solid color-mix(in oklab,var(--brand) 24%,var(--line));border-radius:14px;padding:12px 18px;margin:26px 0 8px;font-size:18px;font-weight:800;letter-spacing:-.02em;color:color-mix(in oklab,var(--brand) 70%,var(--ink))}
thead th{top:var(--top)}
thead tr.colfilters th{top:calc(var(--top) + 40px)}
#mb .mb-table thead th{top:0}

/* concepts tab keeps its own page: hide the account band and the find bar there */
.wrap:has(>.tabpane[data-pane=concepts]:not([hidden]))>.sx-acct,.wrap:has(>.tabpane[data-pane=concepts]:not([hidden]))>.fbar{display:none}
footer{margin-top:44px;padding:18px 0 6px;border-top:1px solid var(--line)}
</style>"""

# keeps table headers parked right under the top bar, whatever its height (tabs wrap on small screens)
JS = """<script>(function(){var b=document.querySelector('.appbar');if(!b)return;
var hd=b.querySelector('header'),nav=b.querySelector('.tabs'),rf=document.getElementById('rfbar');
if(hd&&rf){var l=document.createElement('div');l.className='hd-l';while(hd.firstChild)l.appendChild(hd.firstChild);hd.appendChild(l);hd.appendChild(rf)}
// only the tabs row stays on screen: the brand row scrolls away
function f(){var up=nav?Math.max(0,nav.offsetTop-10):0;b.style.top=(-up)+'px';document.documentElement.style.setProperty('--top',(b.offsetHeight-up)+'px')}
f();if(window.ResizeObserver)new ResizeObserver(f).observe(b);else addEventListener('resize',f)})();</script>"""


def _wrap(html, start, end_before, open_html, close_html=CLOSE, end_after=False):
    """Open a band before `start` and close it before (or after) `end_before`. Skipped if either anchor is missing."""
    i = html.find(start)
    if i < 0:
        return html
    j = html.find(end_before, i + len(start))
    if j < 0:
        return html
    if end_after:
        j += len(end_before)
    return html[:i] + open_html + html[i:j] + close_html + html[j:]


def apply(html):
    # top bar: brand line + refresh + tabs
    html = _wrap(html, '<header>', '<div class="fbar">', '<div class="appbar">', '</div>\n')
    # whole-account band (6 tiles + date range), closed just before the first tab pane
    html = _wrap(html, '<div class="cards">', '<div class="tabpane"',
                 _open('acct', '&#127758; Whole account',
                       'Every ad in the account, live and paused. The date range changes these 6 numbers.'))
    # Media Buyer tab bands
    html = _wrap(html, '<div class="mb-hero" id="mb-hero">', '<div class="mb-merrow">',
                 _open('health', '&#129658; Health today', 'Live ads only: new customers, MER, spend, sales and ROAS.'))
    html = _wrap(html, '<div class="mb-merrow">', '<div class="mb-today" id="mb-today">',
                 _open('money', '&#128176; Money: is ad spend too high?',
                       'MER = ad spend as a share of all sales. Lower is better.'))
    lab = '<div class="mb-lab" style="margin-top:22px">Every live ad, by ad set</div>'
    html = _wrap(html, '<div class="mb-today" id="mb-today">', lab,
                 _open('tools', '&#128221; Changes and settings', 'What changed in the last 24 hours, targets, and all campaigns side by side.'))
    if lab in html:
        html = html.replace(lab, '<!--ads-band-->', 1)
        html = _wrap(html, '<!--ads-band-->', '<tbody id="mb-body"></tbody></table></div>',
                     _open('ads', '&#128227; Every live ad, by ad set', 'Grouped by campaign, then ad set. Scroll inside the table.'),
                     end_after=True)
    return html.replace('</style>', '</style>', 1) + CSS + JS
