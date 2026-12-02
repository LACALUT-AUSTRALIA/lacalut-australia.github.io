"""Meeting brief box for the Overview tab. Text lives in meeting_brief.json (edit that file, the page rebuilds every 30 min)."""
import json, os, html
HERE = os.path.dirname(os.path.abspath(__file__))
CSS = """
.mbrief{background:var(--card);border:2px solid var(--brand);border-radius:14px;padding:6px 18px 14px;margin:18px 0}
.mbrief>summary{cursor:pointer;font-size:19px;font-weight:700;padding:12px 0;color:var(--brand)}
.mbrief>summary small{font-weight:500;color:var(--sub);font-size:13px;margin-left:8px}
.mbgrid{display:grid;grid-template-columns:repeat(auto-fit,minmax(330px,1fr));gap:14px}
.mbsec{border:1px solid var(--line);border-left:5px solid var(--brand);border-radius:10px;padding:12px 14px}
.mbsec.good{border-left-color:var(--good)}.mbsec.bad{border-left-color:var(--bad)}.mbsec.mid{border-left-color:var(--warn)}
.mbsec h3{margin:0 0 8px;font-size:16px}
.mbsec ul{margin:0;padding-left:18px}.mbsec li{font-size:14.5px;line-height:1.45;margin:0 0 7px}
"""
def render():
    try:
        d = json.load(open(os.path.join(HERE, "meeting_brief.json"), encoding="utf-8"))
    except Exception:
        return ""
    secs = "".join(
        f'<div class="mbsec {html.escape(s.get("tone",""))}"><h3>{s.get("icon","")} {html.escape(s["title"])}</h3><ul>'
        + "".join(f"<li>{html.escape(p)}</li>" for p in s["points"]) + "</ul></div>"
        for s in d.get("sections", []))
    return (f'<style>{CSS}</style><details class="mbrief" open><summary>&#128203; Meeting brief: read from this'
            f'<small>written {html.escape(d.get("updated",""))} &middot; click to hide</small></summary>'
            f'<div class="mbgrid">{secs}</div></details>')
