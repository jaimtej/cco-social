import json, asyncio, sys
sys.path.insert(0, "/home/claude/w1228")
from render import run

O = "/home/claude/w1228/png/"
INK = "#151515"; CREAM = "#F2EEE5"; CHAR = "#20231F"; EVER = "#1F3F38"; SAND = "#CFC8B4"; LINEN = "#E4DFD2"; TAUPE = "#AAA38E"
jobs = []

def J(name, body, w=1080, h=1920, bg="transparent"):
    jobs.append(dict(out=O + name, body=body, w=w, h=h, bg=bg))

# ---------- shared pieces ----------
def footer(color=INK, mono="{MONO}", y=1640):
    return f"""<div class=mono style="position:absolute;left:100px;top:{y}px;width:130px">{mono}</div>
    <div class=caps style="position:absolute;right:100px;top:{y+50}px;font-size:22px;color:{color};opacity:.75">Carrie &amp; Co. &nbsp;|&nbsp; Keller Williams</div>"""

# ---------- MON A: Carrie b-roll overlays ----------
scrim_top = "position:absolute;left:0;top:0;width:1080px;height:760px;background:linear-gradient(rgba(0,0,0,.45),rgba(0,0,0,0))"
J("a-hook.png", f"""<div style="{scrim_top}"></div>
<div class=jost style="position:absolute;left:90px;right:90px;top:300px;font-weight:500;font-size:78px;line-height:1.12;color:#fff;text-shadow:0 2px 18px rgba(0,0,0,.35)">Nobody buys a house<br>in January.</div>""")
scrim_mid = "position:absolute;left:0;top:760px;width:1080px;height:560px;background:radial-gradient(ellipse at center,rgba(0,0,0,.42),rgba(0,0,0,0) 70%)"
J("a-fact.png", f"""<div style="{scrim_mid}"></div>
<div class=jost style="position:absolute;left:90px;right:90px;top:880px;text-align:center;font-weight:500;font-size:74px;line-height:1.15;color:#fff;text-shadow:0 2px 18px rgba(0,0,0,.4)">744 Duval homes<br>sold last January.</div>""")
J("a-tension.png", f"""<div style="position:absolute;inset:0;background:{EVER}"></div>
<div style="position:absolute;left:50%;top:860px;width:150px;margin-left:-75px;border-top:2px solid {SAND}"></div>
<div class=it style="position:absolute;left:0;right:0;top:900px;text-align:center;font-size:92px;color:{CREAM}">So what did they pay?</div>""", bg=EVER)
J("a-payoff.png", f"""<div style="position:absolute;inset:0;background:{CREAM}"></div>
<div class=caps style="position:absolute;left:100px;top:470px;font-size:24px;color:{INK};opacity:.7">Duval &middot; January 2026</div>
<div class=cor style="position:absolute;left:92px;top:520px;font-size:250px;line-height:1;color:{INK}">$293K</div>
<div style="position:absolute;left:100px;top:820px;width:150px;border-top:2px solid {EVER}"></div>
<div class=cor style="position:absolute;left:100px;right:100px;top:860px;font-size:66px;line-height:1.12;color:{INK}">The lowest median price<br>of the whole year.</div>
<div class=it style="position:absolute;left:100px;right:100px;top:1040px;font-size:50px;line-height:1.25;color:#4A4E46">By June it was $326K.<br>Less competition. Better prices.</div>
<div class=it style="position:absolute;left:100px;top:1300px;font-size:46px;color:{EVER}">Follow for the 2027 numbers.</div>
{footer()}""", bg=CREAM)

# ---------- TUE G: split-screen overlays ----------
def split_label(top_txt, bot_txt):
    return f"""<div class=caps style="position:absolute;left:70px;top:250px;font-size:26px;color:#fff;text-shadow:0 1px 10px rgba(0,0,0,.6)">{top_txt}</div>
<div class=caps style="position:absolute;left:70px;top:1010px;font-size:26px;color:#fff;text-shadow:0 1px 10px rgba(0,0,0,.6)">{bot_txt}</div>
<div class=jost style="position:absolute;right:40px;top:1868px;font-size:18px;color:#fff;opacity:.85">&copy;2026 NEFMLS, Inc.</div>"""
def center_hook(txt, size=70):
    return f"""<div style="position:absolute;left:0;right:0;top:905px;height:110px;display:flex;justify-content:center;align-items:center">
<div class=jost style="background:{CREAM};color:{INK};font-weight:500;font-size:{size}px;padding:14px 44px;border-radius:2px;box-shadow:0 6px 30px rgba(0,0,0,.25)">{txt}</div></div>"""
J("g-lab1.png", split_label("Mandarin", "Westside") + center_hook("Same 3 bedrooms."))
J("g-lab2.png", split_label("Mandarin", "Westside") + center_hook("$125,900 apart."))
J("g-cover.png", split_label("Mandarin", "Westside"))
J("g-nums.png", f"""<div style="position:absolute;left:0;top:0;width:1080px;height:960px;background:{CREAM}"></div>
<div style="position:absolute;left:0;top:960px;width:1080px;height:960px;background:{CHAR}"></div>
<div class=caps style="position:absolute;left:100px;top:300px;font-size:24px;color:{INK};opacity:.7">Mandarin &middot; 4961 Ferrell Ln</div>
<div class=cor style="position:absolute;left:94px;top:350px;font-size:150px;line-height:1;color:{INK}">$397,900</div>
<div class=it style="position:absolute;left:100px;top:530px;font-size:56px;color:#4A4E46">1,888 sq ft &middot; all-new kitchen</div>
<div class=caps style="position:absolute;left:100px;top:1260px;font-size:24px;color:{SAND}">Westside &middot; 5628 Ashleigh Park Dr</div>
<div class=cor style="position:absolute;left:94px;top:1310px;font-size:150px;line-height:1;color:{CREAM}">$272,000</div>
<div class=it style="position:absolute;left:100px;top:1490px;font-size:56px;color:{LINEN}">1,971 sq ft &middot; corner lot</div>
{center_hook("The cheaper one is bigger.", 60)}""", bg=CREAM)
J("g-end.png", f"""<div style="position:absolute;inset:0;background:{CREAM}"></div>
<div class=cor style="position:absolute;left:100px;right:100px;top:560px;font-size:112px;line-height:1.05;color:{INK}">Which one<br>would you pick?</div>
<div style="position:absolute;left:100px;top:850px;width:150px;border-top:2px solid {EVER}"></div>
<div class=it style="position:absolute;left:100px;right:110px;top:890px;font-size:54px;line-height:1.25;color:#4A4E46">Location and updates set the price, not just the square feet.</div>
<div class=it style="position:absolute;left:100px;top:1300px;font-size:46px;color:{EVER}">Follow for the next match-up.</div>
{footer()}""", bg=CREAM)

# ---------- WED D: Duval 5 numbers (feed 1080x1350 and video 1080x1920) ----------
cards = [
  ("title", None, "Duval's 2026,<br>in 5 numbers.", "And what they mean for 2027.", "Swipe &rarr;"),
  ("num", "11,756", "Homes sold, January through November.", "About 2% fewer than the same stretch of 2025. Busy, not frantic.", "Next: the price &rarr;"),
  ("num", "$315K", "The median sale price this fall.", "Right about where it was a year ago. A steady year, not a swing.", "Next: what is for sale &rarr;"),
  ("num", "8%", "Fewer homes for sale than last November.", "4,628 on the market, down from 5,031. Fewer choices, so the good ones move.", "Next: timing &rarr;"),
  ("num", "76 vs 57", "Days on market: January vs July.", "Winter homes sit longer. That is room to negotiate.", "Next: the gap &rarr;"),
  ("num", "97%", "Of the final list price, what sellers got in November.", "But only 94% of the original price. The gap is price cuts.", "Last: what it means &rarr;"),
  ("end", None, "So, for 2027.", None, None),
]
def dcard(i, c, h):
    k, num, head, sub, nxt = c
    top = 0 if h == 1350 else 285  # vertical offset for 9:16 safe area
    frame = f'<div style="position:absolute;left:40px;top:40px;right:40px;bottom:40px;border:1.5px solid #C9C3B4"></div>'
    hdr = f'''<div class=caps style="position:absolute;left:100px;top:{top+92}px;font-size:24px;color:{INK};opacity:.75">Duval &middot; 2026</div>
<div class=caps style="position:absolute;right:100px;top:{top+92}px;font-size:24px;color:{INK};opacity:.75;letter-spacing:.2em">0{i+1} / 07</div>'''
    if k == "title":
        body = f'''<div class=cor style="position:absolute;left:100px;top:{top+380}px;font-size:118px;line-height:1.02;color:{INK}">{head}</div>
<div class=it style="position:absolute;left:100px;top:{top+660}px;font-size:56px;color:#4A4E46">{sub}</div>
<div class=caps style="position:absolute;left:100px;top:{top+1015}px;font-size:26px;color:{EVER}">{nxt}</div>'''
    elif k == "num":
        body = f'''<div class=cor style="position:absolute;left:94px;top:{top+340}px;font-size:{220 if len(num)<7 else 190}px;line-height:1;color:{INK}">{num}</div>
<div style="position:absolute;left:100px;top:{top+612}px;width:150px;border-top:2px solid {EVER}"></div>
<div class=cor style="position:absolute;left:100px;right:110px;top:{top+660}px;font-size:58px;line-height:1.15;color:{INK}">{head}</div>
<div class=it style="position:absolute;left:100px;right:110px;top:{top+820}px;font-size:44px;line-height:1.3;color:#4A4E46">{sub}</div>
<div class=caps style="position:absolute;left:100px;top:{top+1210}px;font-size:24px;color:{EVER}">{nxt}</div>'''
    else:
        body = f'''<div class=cor style="position:absolute;left:100px;top:{top+300}px;font-size:96px;color:{INK}">{head}</div>
<div style="position:absolute;left:100px;top:{top+436}px;width:150px;border-top:2px solid {EVER}"></div>
<div class=jost style="position:absolute;left:100px;right:120px;top:{top+490}px;font-size:40px;line-height:1.45;color:{INK}"><b style="font-weight:500">Buying?</b> Start in winter, when homes sit longest.<br><br><b style="font-weight:500">Selling?</b> Price it right on day one. Price cuts cost real money.</div>
<div class=it style="position:absolute;left:100px;top:{top+790}px;font-size:46px;color:#4A4E46">Follow for the 2027 game plan.</div>
{footer(INK, "{MONO}", top+1150)}'''
    return frame + hdr + body
for i, c in enumerate(cards):
    J(f"duval26-{i+1}.png", f'<div style="position:absolute;inset:0;background:{CREAM}"></div>' + dcard(i, c, 1350), 1080, 1350, CREAM)
    J(f"duval26v-{i+1}.png", f'<div style="position:absolute;inset:0;background:{CREAM}"></div>' + dcard(i, c, 1920), 1080, 1920, CREAM)

# ---------- SAT C/F: slide 4 photo dump (Falconer + Oak Water) ----------
J("year-sold.png", f"""<div style="position:absolute;inset:0;background:#ECE7DC"></div>
<div style="position:absolute;left:70px;top:110px;width:720px;padding:18px 18px 70px;background:#fff;transform:rotate(-3deg);box-shadow:0 10px 30px rgba(0,0,0,.18)">
<img src="file:///home/claude/w1228/src/falconer.jpg" style="width:100%;display:block">
<div class=jost style="position:absolute;left:24px;bottom:18px;font-size:34px;color:{INK}">sold over asking, in december</div></div>
<div style="position:absolute;right:60px;top:690px;width:640px;padding:16px 16px 66px;background:#fff;transform:rotate(4deg);box-shadow:0 10px 30px rgba(0,0,0,.18)">
<img src="file:///home/claude/w1228/src/2051-oak-water-drive_02.jpg" style="width:100%;display:block">
<div class=jost style="position:absolute;left:22px;bottom:16px;font-size:32px;color:{INK}">lakefront, sold this month</div></div>
<div class=jost style="position:absolute;right:60px;bottom:40px;font-size:18px;color:{INK};opacity:.7">&copy;2026 NEFMLS, Inc.</div>""", 1080, 1350, "#ECE7DC")

# ---------- GBP images (1200x900) ----------
J("gbp-duval.png", f"""<div style="position:absolute;inset:0;background:{CREAM}"></div>
<div style="position:absolute;left:30px;top:30px;right:30px;bottom:30px;border:1.5px solid #C9C3B4"></div>
<div class=cor style="position:absolute;left:90px;top:230px;font-size:110px;line-height:1.02;color:{INK}">Duval's 2026,<br>in 5 numbers.</div>
<div class=it style="position:absolute;left:90px;top:490px;font-size:50px;color:#4A4E46">And what they mean for 2027.</div>
<div class=mono style="position:absolute;right:90px;bottom:80px;width:130px">{{MONO}}</div>""", 1200, 900, CREAM)
J("blog-cover.png", f"""<div style="position:absolute;inset:0;background:{CREAM}"></div>
<div style="position:absolute;left:28px;top:28px;right:28px;bottom:28px;border:1.5px solid #C9C3B4"></div>
<div class=cor style="position:absolute;left:84px;top:130px;font-size:92px;line-height:1.04;color:{INK}">Duval's 2026,<br>in 5 numbers.</div>
<div class=it style="position:absolute;left:84px;top:350px;font-size:42px;color:#4A4E46">And what they mean for 2027.</div>
<div style="position:absolute;left:84px;top:430px;width:130px;border-top:2px solid {EVER}"></div>
<div class=mono style="position:absolute;right:80px;bottom:60px;width:120px">{{MONO}}</div>""", 1200, 630, CREAM)

if __name__ == "__main__":
    import os; os.makedirs(O, exist_ok=True)
    asyncio.run(run(jobs))
    print(len(jobs), "rendered")
