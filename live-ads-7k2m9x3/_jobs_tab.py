# Winners by job (Quan 28/11/2026): winners on EVERY job, not only ROAS.
# Data: jobs.json written by pull_jobs() (ad-level insights for last_7d / last_30d / last_90d).
# Boards: cheapest clicks, scroll-stoppers, cheap reach, cheap add to cart, sales. Plus Hall of Fame ($500+, 90 days)
# and a "Star on another job" badge for ads weak on ROAS but strong on hook / CTR / CPC (same lines as the loser robot).
import json, os, html, re, time, urllib.parse

STAR_HOOK, STAR_CTR, STAR_CPC, BE = 35.0, 2.5, 1.50, 2.04


def pull_jobs(GRAPH, ACCT, TOK, get_all, SP, max_age_h=3):
    """Pull ad-level job metrics. 7 days every run; 30 / 90 days at most every max_age_h hours (Meta rate limits)."""
    path = os.path.join(SP, "jobs.json")
    try:
        old = json.load(open(path, encoding="utf-8"))
    except Exception:
        old = {}
    F = ("ad_id,spend,impressions,cpm,inline_link_click_ctr,cost_per_inline_link_click,actions,action_values")

    def act(row, key, types):
        for a in row.get(key) or []:
            if a.get("action_type") in types:
                return float(a.get("value") or 0)
        return 0.0
    for w, preset in (("d7", "last_7d"), ("d30", "last_30d"), ("d90", "last_90d")):
        if w != "d7" and old.get(w) and time.time() - old.get(w + "_t", 0) < max_age_h * 3600:
            continue
        url = (f"{GRAPH}/{ACCT}/insights?level=ad&date_preset={preset}&limit=500&fields={F}"
               f"&filtering={urllib.parse.quote(json.dumps([{'field': 'spend', 'operator': 'GREATER_THAN', 'value': 20}]))}"
               f"&access_token={urllib.parse.quote(TOK)}")
        try:
            rows = get_all(url)
        except Exception as e:
            print(f"  jobs {w} skipped:", e)
            continue
        out = []
        for r in rows:
            sp, imp = float(r.get("spend") or 0), float(r.get("impressions") or 0)
            atc = act(r, "actions", ("omni_add_to_cart",))
            pc = act(r, "actions", ("omni_purchase",))
            val = act(r, "action_values", ("omni_purchase",))
            v3 = act(r, "actions", ("video_view",))
            eng = act(r, "actions", ("post_engagement",))
            out.append({"id": r.get("ad_id"), "sp": round(sp, 2), "cpm": round(float(r.get("cpm") or 0), 2),
                        "ctr": round(float(r.get("inline_link_click_ctr") or 0), 2),
                        "cpc": round(float(r.get("cost_per_inline_link_click") or 0), 2),
                        "cart": round(sp / atc, 2) if atc else None, "pc": int(pc),
                        "roas": round(val / sp, 2) if sp else 0, "hook": round(v3 / imp * 100, 1) if v3 and imp else None,
                        "eng": round(sp / eng, 3) if eng else None})
        old[w], old[w + "_t"] = out, time.time()
        print(f"  jobs {w}: {len(out)} ads")
    json.dump(old, open(path, "w", encoding="utf-8"))


def _formula(n):
    for k, v in (("AKTIV", "AKTIV"), ("HERBAL", "HERBAL"), ("FLORA", "FLORA"), ("SENS", "SENSITIVE"), ("WR_", "W&R"),
                 ("WHITE", "W&R"), ("MULTI", "Multi")):
        if k in n.upper():
            return v
    return "Multi"


def build(SP):
    try:
        J = json.load(open(os.path.join(SP, "jobs.json"), encoding="utf-8"))
        ads = {a["id"]: a for a in json.load(open(os.path.join(SP, "ads_all.json"), encoding="utf-8"))}
    except Exception:
        return ""
    meta = {i: {"n": a.get("name", ""), "c": (a.get("campaign") or "").split(" (")[0], "f": _formula(a.get("name", "")),
                "s": a.get("effective_status", ""), "t": os.path.exists(os.path.join(SP, "thumbs", i + ".jpg"))}
            for i, a in ads.items()}
    data = {w: J.get(w) or [] for w in ("d7", "d30", "d90")}
    return ('<section class="sec" id="jobs"><h2>&#127942; Winners by job</h2>'
            '<p class="note">An ad can be great at one job and weak at another. Sales is only one job. '
            'Add to cart is inflated about 3x by the free-gift auto-add until the fix on Tue 1/12.</p>'
            '<div class="jb-bar"><span>Show:</span><button data-w="d7">7 days</button><button data-w="d30">30 days</button>'
            '<button data-w="d90">90 days</button><button data-w="hof">&#127941; Hall of Fame ($500+, 90 days)</button>'
            '<small id="jb-min"></small></div><div id="jb-boards"></div></section>'
            '<style>#jobs .jb-bar{display:flex;gap:6px;flex-wrap:wrap;align-items:center;margin:6px 0 12px;font-size:13px}'
            '#jobs .jb-bar button{border:1px solid var(--bd);background:var(--s1,#fff);border-radius:999px;padding:5px 13px;font-weight:600;cursor:pointer;color:inherit}'
            '#jobs .jb-bar button.on{background:#4f46e5;color:#fff;border-color:#4f46e5}#jobs .jb-bar small{color:var(--sub);margin-left:6px}'
            '#jobs .jb-grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(310px,1fr));gap:12px}'
            '#jobs .jb-card{background:var(--s1,#fff);border:1px solid var(--bd);border-radius:14px;padding:12px 14px}'
            '#jobs .jb-card h3{margin:0 0 2px;font-size:15px}#jobs .jb-card .why{font-size:12px;color:var(--sub);margin:0 0 8px}'
            '#jobs .jb-row{display:flex;gap:10px;align-items:center;padding:7px 0;border-top:1px solid var(--bd)}'
            '#jobs .jb-row img,#jobs .jb-row .ph{width:46px;height:46px;border-radius:8px;object-fit:cover;flex:none;background:#eee}'
            '#jobs .jb-row .tx{flex:1;min-width:0;font-size:12px;line-height:1.35}#jobs .jb-row .tx b{display:block;font-size:12.5px;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}'
            '#jobs .jb-row .mt{font-weight:800;font-size:14px;white-space:nowrap;color:#2b8a3e}'
            '#jobs .jb-star{display:inline-block;background:#fff3bf;color:#a15c00;border-radius:999px;padding:1px 8px;font-weight:700;font-size:11px;margin-top:2px}'
            '#jobs .jb-off{color:var(--sub);font-weight:600}</style>'
            '<script>(function(){var J=' + json.dumps(data, separators=(",", ":")) + ',M=' + json.dumps(meta, separators=(",", ":")) + ';'
            'var B=' + str(BE) + ',SH=' + str(STAR_HOOK) + ',SC=' + str(STAR_CTR) + ',SP=' + str(STAR_CPC) + ';'
            'function e(s){return String(s).replace(/[&<>"]/g,function(c){return{"&":"&amp;","<":"&lt;",">":"&gt;","\\"":"&quot;"}[c]})}'
            'function m(v){return "$"+(v>=100?Math.round(v).toLocaleString():v.toFixed(2))}'
            'function star(r){var s=[];if(r.hook!=null&&r.hook>=SH)s.push("scroll-stopper");if(r.ctr>=SC||(r.cpc&&r.cpc<=SP))s.push("cheap clicks");return r.roas<B&&s.length?s:null}'
            'var BD=[["&#128433;&#65039; Cheapest clicks","Cost per link click (low). Role: send people to the site, retargeting fuel",function(r){return r.cpc>0}, function(a,b){return a.cpc-b.cpc},function(r){return m(r.cpc)+" / click<br><span class=jb-off>CTR "+r.ctr+"%</span>"}],'
            '["&#128064; Scroll-stoppers","Hook rate = 3-second video views / impressions (high). Role: awareness, cold audiences",function(r){return r.hook!=null},function(a,b){return b.hook-a.hook},function(r){return r.hook+"% hook"}],'
            '["&#128227; Cheap reach","Cost per 1,000 impressions (low). Role: awareness, Hype phases",function(r){return r.cpm>0},function(a,b){return a.cpm-b.cpm},function(r){return m(r.cpm)+" CPM"+(r.eng?"<br><span class=jb-off>"+m(r.eng)+" / engagement</span>":"")}],'
            '["&#128722; Cheap add to cart","Ad spend per add to cart (low). Inflated ~3x by gift auto-add until Tue 1/12",function(r){return r.cart>0},function(a,b){return a.cart-b.cart},function(r){return m(r.cart)+" / cart"}],'
            '["&#128176; Sales","ROAS = sales value / spend (high). Break-even "+B,function(r){return r.pc>0},function(a,b){return b.roas-a.roas},function(r){return r.roas.toFixed(2)+"x<br><span class=jb-off>"+r.pc+" sales</span>"}]];'
            'function draw(w){var src=w==="hof"?J.d90:J[w],min=w==="d7"?30:(w==="hof"?500:100);document.getElementById("jb-min").textContent="Only ads with $"+min+"+ spend in the window";'
            'var rows=(src||[]).filter(function(r){return r.sp>=min&&M[r.id]});'
            'document.getElementById("jb-boards").innerHTML=\'<div class="jb-grid">\'+BD.map(function(b){var L=rows.filter(b[2]).sort(b[3]).slice(0,w==="hof"?5:6);'
            'return \'<div class="jb-card"><h3>\'+b[0]+\'</h3><p class="why">\'+b[1]+\'</p>\'+(L.length?L.map(function(r){var a=M[r.id],s=star(r);'
            'return \'<div class="jb-row">\'+(a.t?\'<img src="thumbs/\'+r.id+\'.jpg" loading="lazy" alt="">\':\'<span class="ph"></span>\')+\'<div class="tx"><b title="\'+e(a.n)+\'">\'+e(a.n.replace(/^BF26_(LIVE|LAST|HYPE|ALL)_NOV_BFCM_/,"").replace(/_/g," "))+\'</b>\'+e(a.f)+" &middot; "+e(a.c)+" &middot; "+m(r.sp)+" spent"+(a.s==="ACTIVE"?"":" &middot; <span class=jb-off>paused</span>")+(s?\'<br><span class="jb-star">&#11088; Star on another job: \'+s.join(" + ")+\' (ROAS \'+r.roas.toFixed(2)+\'). Suggested role: awareness / retargeting</span>\':"")+\'</div><div class="mt">\'+b[4](r)+\'</div></div>\'}).join(""):\'<p class="why">No ads in this window yet.</p>\')+\'</div>\'}).join("")+\'</div>\';'
            '[].forEach.call(document.querySelectorAll("#jobs .jb-bar button"),function(x){x.classList.toggle("on",x.getAttribute("data-w")===w)})}'
            'var w0="d90";try{w0=localStorage.getItem("lacalut_jobs_w")||"d90"}catch(_){}'
            '[].forEach.call(document.querySelectorAll("#jobs .jb-bar button"),function(x){x.addEventListener("click",function(){var w=x.getAttribute("data-w");try{localStorage.setItem("lacalut_jobs_w",w)}catch(_){}draw(w)})});draw(w0)})();</script>')
