# "New ad concepts" tab for the Meta Media Buyer page (Quan 07/12/2026: "It should just be under a separate page").
# Moved from the claude.ai page "B05 Ad Concepts". Concept data lives in _concepts_b05.js (copied from that page).
# Each concept has 3 buttons (Yes, make it / Yes, with changes / No) and a notes box.
# Saving: always in this browser (localStorage). On Quan's PC the refresh helper (_refresh_server.py, POST /concepts)
# also writes concepts_answers.json, which the 30-minute refresh publishes, so every device and Claude can read it.
# On a tablet or phone the helper is unreachable: answers stay on that device and "Copy my answers" hands them to Claude.
# $0: no API calls.
import os
import _refresh_bar

CSS = """<style>
/* its own page: the ad search bar, number tiles and date range are hidden while this tab is open */
.wrap:has(>.tabpane[data-pane=concepts]:not([hidden]))>.fbar,.wrap:has(>.tabpane[data-pane=concepts]:not([hidden]))>.cards,.wrap:has(>.tabpane[data-pane=concepts]:not([hidden]))>.drbar,.wrap:has(>.tabpane[data-pane=concepts]:not([hidden]))>#ispanel{display:none}
#cx{--cxred:#cf102d;--cxyes:#14804a;--cxyesbg:#e3f4ea;--cxchg:#a35f00;--cxchgbg:#fff1d6;--cxno:#b3261e;--cxnobg:#fbe4e2;max-width:940px;margin:0 auto}
#cx h2{font-size:26px;margin:14px 0 4px;color:var(--brand);letter-spacing:-.3px}
#cx .cx-sub{color:var(--sub);margin:0 0 14px;font-size:15px}
#cx .cx-facts{display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:10px;margin:0 0 14px}
#cx .cx-fact{background:var(--card);border:1px solid var(--line);border-radius:12px;padding:12px 14px}
#cx .cx-fact b{display:block;font-size:20px;color:var(--cxred);font-variant-numeric:tabular-nums}
#cx .cx-fact span{color:var(--sub);font-size:14px}
#cx .cx-bar{position:sticky;top:56px;z-index:5;background:var(--bg);padding:10px 0;display:flex;gap:8px;flex-wrap:wrap;align-items:center;border-bottom:1px solid var(--line);margin-bottom:16px}
#cx .cx-count{font-weight:700;padding:6px 12px;border-radius:999px;font-variant-numeric:tabular-nums;font-size:14px}
#cx .cx-y{background:var(--cxyesbg);color:var(--cxyes)}#cx .cx-c{background:var(--cxchgbg);color:var(--cxchg)}
#cx .cx-n{background:var(--cxnobg);color:var(--cxno)}#cx .cx-o{background:var(--thbg);color:var(--sub)}
#cx .cx-copy{font:700 14px/1 inherit;padding:9px 14px;border-radius:999px;border:1px solid var(--line);background:var(--card);color:var(--ink);cursor:pointer;margin-left:auto}
#cx .cx-status{flex:1 1 100%;font-size:14px;font-weight:600;color:var(--sub)}
#cx .cx-status.ok{color:var(--cxyes)}#cx .cx-status.warn{color:var(--cxchg)}
#cx .cx-list{display:flex;flex-direction:column;gap:16px}
#cx .cx-card{background:var(--card);border:1px solid var(--line);border-radius:16px;padding:18px;display:grid;grid-template-columns:1fr;gap:14px}
#cx .cx-card.has-img{grid-template-columns:240px 1fr}
@media (max-width:640px){#cx .cx-card.has-img{grid-template-columns:1fr}}
#cx .cx-card[data-d=yes]{border-color:var(--cxyes);box-shadow:0 0 0 2px var(--cxyes) inset}
#cx .cx-card[data-d=change]{border-color:var(--cxchg);box-shadow:0 0 0 2px var(--cxchg) inset}
#cx .cx-card[data-d=no]{opacity:.6}
#cx .cx-thumb img{width:100%;border-radius:10px;border:1px solid var(--line);display:block}
#cx .cx-thumb small{display:block;color:var(--sub);font-size:12px;margin-top:4px}
#cx .cx-main{min-width:0;display:flex;flex-direction:column;gap:8px}
#cx .cx-top{display:flex;gap:8px;flex-wrap:wrap;align-items:center}
#cx .cx-rank{font-weight:800;font-size:22px;color:var(--cxred);font-variant-numeric:tabular-nums}
#cx .cx-pill{background:var(--thbg);border-radius:999px;padding:3px 10px;font-size:13px;font-weight:700}
#cx .cx-score{margin-left:auto;font-weight:700;color:var(--cxyes);font-variant-numeric:tabular-nums}
#cx .cx-hook{font-weight:800;font-size:23px;line-height:1.2;color:var(--brand);margin:2px 0}
#cx .cx-why{background:var(--thbg);border-radius:10px;padding:8px 12px;font-size:15px}
#cx .cx-why b{color:var(--cxred)}
#cx dl{display:grid;grid-template-columns:118px 1fr;gap:4px 12px;margin:0;font-size:15px}
#cx dt{color:var(--sub);font-weight:500}
#cx dd{margin:0;min-width:0;overflow-wrap:anywhere}
#cx dd a{color:var(--brand)}
#cx .cx-name{font-family:ui-monospace,Consolas,monospace;font-size:12px;color:var(--sub);overflow-wrap:anywhere}
#cx .cx-btns{display:flex;gap:8px;flex-wrap:wrap}
#cx .cx-btns button{font:700 15px/1.2 inherit;border-radius:10px;padding:10px 16px;border:2px solid var(--line);background:var(--card);color:var(--ink);cursor:pointer;min-height:44px}
#cx .cx-btns button:focus-visible,#cx textarea:focus-visible,#cx .cx-copy:focus-visible{outline:3px solid var(--brand);outline-offset:2px}
#cx .cx-btns [data-v=yes][aria-pressed=true]{background:var(--cxyes);border-color:var(--cxyes);color:#fff}
#cx .cx-btns [data-v=change][aria-pressed=true]{background:var(--cxchg);border-color:var(--cxchg);color:#fff}
#cx .cx-btns [data-v=no][aria-pressed=true]{background:var(--cxno);border-color:var(--cxno);color:#fff}
#cx textarea{width:100%;font:15px/1.4 inherit;border:1px solid var(--line);border-radius:10px;padding:8px 10px;background:var(--bg);color:var(--ink);min-height:44px}
#cx .cx-foot{color:var(--sub);font-size:14px;margin-top:24px}
</style>"""

BODY = """<section id="cx">
<h2>B05 &middot; 20 New Ad Concepts</h2>
<p class="cx-sub">Approval 1 of 2 (the idea). Ranked by what 90 days of Meta data said sells (data read 23/11/2026). Nothing is built or rendered. Pictures on the top 5 are $0 layout drafts only: the grey box is where the real photo goes.</p>
<div class="cx-facts">
<div class="cx-fact"><b>$184,742</b><span>Meta spend, 90 days to 23/11/2026, 461 ads</span></div>
<div class="cx-fact"><b>172 ads</b><span>tested (spent $150 or more)</span></div>
<div class="cx-fact"><b>2.12&ndash;2.32x</b><span>"Choose Where It Hurts" product finder, $28.3k spend: our #1 earner</span></div>
<div class="cx-fact"><b>3.95x</b><span>Seniors ad set, best cold ROAS in the account</span></div>
</div>
<div class="cx-bar" role="status" aria-live="polite">
<span class="cx-count cx-y" id="cx-n-yes">0 yes</span><span class="cx-count cx-c" id="cx-n-chg">0 change</span>
<span class="cx-count cx-n" id="cx-n-no">0 no</span><span class="cx-count cx-o" id="cx-n-open">20 open</span>
<button class="cx-copy" id="cx-copy" type="button">&#128203; Copy my answers</button>
<span class="cx-status" id="cx-save">Loading saved answers&hellip;</span>
</div>
<div class="cx-list" id="cx-list"></div>
<p class="cx-foot">Every click saves straight away. Next step after a yes: the concept gets its engine card, then the full copy comes to you for approval 2, then it is built PAUSED in #0 Creative Library. Old therapeutic winners (Your Gums Were Bleeding, Week 1 vs Week 2, White Dual Action, Aktiv V4 Model) were left out on purpose.</p>
</section>"""

JS = r"""
var KEY='lacalut_b05_concepts',HELPER='http://127.0.0.1:8765',TOKEN='__TOKEN__';
var list=document.getElementById('cx-list'),saveEl=document.getElementById('cx-save'),state={};
try{state=JSON.parse(localStorage.getItem(KEY)||'{}')||{}}catch(e){}
function esc(s){var d=document.createElement('div');d.textContent=s;return d.innerHTML}
function say(t,c){saveEl.textContent=t;saveEl.className='cx-status'+(c?' '+c:'')}
C.forEach(function(c,i){
  var el=document.createElement('article');el.className='cx-card'+(c.img?' has-img':'');el.id='cx-'+c.id;el.setAttribute('data-id',c.id);
  el.innerHTML=(c.img?'<div class="cx-thumb"><img src="'+c.img+'" alt="Layout draft for '+esc(c.hook)+'" loading="lazy"><small>$0 layout draft &middot; grey box = real photo later</small></div>':'')+
  '<div class="cx-main"><div class="cx-top"><span class="cx-rank">#'+(i+1)+'</span><span class="cx-pill">'+esc(c.sku)+'</span><span class="cx-pill">'+c.f+'</span><span class="cx-pill">'+esc(c.style)+'</span><span class="cx-score">'+c.score+'/10</span></div>'+
  '<div class="cx-hook">'+esc(c.hook)+'</div><div class="cx-why"><b>Data:</b> '+esc(c.why)+'</div><dl>'+
  '<dt>Picture</dt><dd>'+esc(c.visual)+'</dd><dt>Angle</dt><dd>'+esc(c.angle)+'</dd><dt>Headline</dt><dd>'+esc(c.head)+'</dd>'+
  '<dt>Description</dt><dd>'+esc(c.desc)+'</dd><dt>Product</dt><dd>'+esc(c.product)+'</dd>'+
  '<dt>Landing page</dt><dd><a href="'+c.lp+'" target="_blank" rel="noopener">'+esc(c.lpn)+'</a></dd>'+
  (c.note?'<dt>Note</dt><dd>'+esc(c.note)+'</dd>':'')+'</dl>'+
  '<div class="cx-name">B05_'+c.f+'_NOV_BAU_'+c.sku.replace(/[^A-Z&+]/g,'')+'_'+c.style.replace(/[^A-Za-z0-9]/g,'')+'</div>'+
  '<div class="cx-btns" role="group" aria-label="Decision for concept '+(i+1)+'">'+
  '<button type="button" data-v="yes" aria-pressed="false">&#9989; Yes, make it</button>'+
  '<button type="button" data-v="change" aria-pressed="false">&#9999;&#65039; Yes, with changes</button>'+
  '<button type="button" data-v="no" aria-pressed="false">&#10060; No</button></div>'+
  '<textarea id="cx-note-'+c.id+'" placeholder="Optional note for Claude (what to change)" rows="1"></textarea></div>';
  list.appendChild(el);
});
function paint(){var y=0,ch=0,n=0;
  C.forEach(function(c){var s=state[c.id]||{},el=document.getElementById('cx-'+c.id);el.setAttribute('data-d',s.decision||'');
    [].forEach.call(el.querySelectorAll('.cx-btns button'),function(b){b.setAttribute('aria-pressed',String(b.getAttribute('data-v')===s.decision))});
    var ta=document.getElementById('cx-note-'+c.id);if(document.activeElement!==ta&&s.note!==undefined)ta.value=s.note||'';
    if(s.decision==='yes')y++;else if(s.decision==='change')ch++;else if(s.decision==='no')n++});
  document.getElementById('cx-n-yes').textContent=y+' yes';document.getElementById('cx-n-chg').textContent=ch+' change';
  document.getElementById('cx-n-no').textContent=n+' no';document.getElementById('cx-n-open').textContent=(C.length-y-ch-n)+' open';
  var tc=document.querySelector('.tabbtn[data-tab=concepts] .tcount');if(tc)tc.textContent=(C.length-y-ch-n)+' open'}
function keep(){try{localStorage.setItem(KEY,JSON.stringify(state))}catch(e){}}
function push(items){var c=new AbortController();setTimeout(function(){c.abort()},6000);
  return fetch(HELPER+'/concepts',{method:'POST',signal:c.signal,headers:{'X-Refresh-Token':TOKEN},body:JSON.stringify(items)}).then(function(r){if(!r.ok)throw 0;return r.json()})}
function entry(id){var s=state[id]||{};return {id:id,decision:s.decision||'',note:s.note||'',ts:s.ts||0}}
function write(id){state[id].ts=Date.now();keep();say('Saving…');
  push([entry(id)]).then(function(){say('Saved ✓ Claude can read your answers.','ok')})
  .catch(function(){say('Saved on this device only. When you finish, tap "Copy my answers" and paste them to Claude.','warn')})}
paint();
fetch('concepts_answers.json?t='+Date.now(),{cache:'no-store'}).then(function(r){return r.ok?r.json():{}}).catch(function(){return {}}).then(function(srv){
  var mine=[];Object.keys(srv||{}).forEach(function(id){var v=srv[id]||{};if(!state[id]||(v.ts||0)>(state[id].ts||0))state[id]=v});
  Object.keys(state).forEach(function(id){if((state[id].ts||0)>(((srv||{})[id]||{}).ts||0))mine.push(entry(id))});
  keep();paint();say('Saved answers loaded.');
  if(mine.length)push(mine).then(function(){say('Saved answers loaded ✓ Claude can read them.','ok')}).catch(function(){})});
list.addEventListener('click',function(e){var b=e.target.closest('.cx-btns button');if(!b)return;var id=b.closest('.cx-card').getAttribute('data-id');
  state[id]=state[id]||{};state[id].decision=state[id].decision===b.getAttribute('data-v')?'':b.getAttribute('data-v');paint();write(id)});
var timers={};
list.addEventListener('input',function(e){if(e.target.tagName!=='TEXTAREA')return;var id=e.target.closest('.cx-card').getAttribute('data-id');
  state[id]=state[id]||{};state[id].note=e.target.value;clearTimeout(timers[id]);timers[id]=setTimeout(function(){write(id)},900)});
document.getElementById('cx-copy').addEventListener('click',function(){
  var L={yes:'YES, make it',change:'YES, with changes',no:'NO'},out=['B05 concept answers:'];
  C.forEach(function(c,i){var s=state[c.id]||{};if(!s.decision&&!s.note)return;out.push('#'+(i+1)+' '+c.hook+' = '+(L[s.decision]||'no answer yet')+(s.note?' | Note: '+s.note:''))});
  if(out.length===1){say('No answers yet: tap a button on a concept first.','warn');return}
  var t=out.join('\n');
  function done(){say('Copied ✓ Now paste into your chat with Claude.','ok')}
  function old(){var a=document.createElement('textarea');a.value=t;document.body.appendChild(a);a.select();try{document.execCommand('copy');done()}catch(x){say('Could not copy on this device.','warn')}a.remove()}
  if(navigator.clipboard&&navigator.clipboard.writeText)navigator.clipboard.writeText(t).then(done,old);else old()});
"""


def build(SP):
    """Returns (number of concepts, tab html). Empty if the concept file is missing."""
    p = os.path.join(SP, "_concepts_b05.js")
    if not os.path.exists(p):
        return 0, ""
    src = open(p, encoding="utf-8").read().replace("img:'img/", "img:'big/concepts/")
    n = src.count("{id:'b05-")
    return n, (CSS + BODY + "<script>(function(){" + src + JS.replace("__TOKEN__", _refresh_bar.token(SP))
               + "})();</script>")
