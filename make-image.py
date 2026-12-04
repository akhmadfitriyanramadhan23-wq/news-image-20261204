#!/usr/bin/env python3
"""THE WORLD TODAY — one-page newspaper summarising Friday 4 December 2026.
Fresh build, written in session 2026-12-04. All art is vector drawing by this script.
Output: entry.png, 1024x1024, deterministic (no timestamps, no randomness)."""
import hashlib
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = "entry.png"

FDIR = "/usr/share/fonts/truetype/dejavu/"
SERIF = lambda s: ImageFont.truetype(FDIR + "DejaVuSerif-Bold.ttf", s)
SERIF_R = lambda s: ImageFont.truetype(FDIR + "DejaVuSerif.ttf", s)
SANS = lambda s: ImageFont.truetype(FDIR + "DejaVuSans.ttf", s)
SANSB = lambda s: ImageFont.truetype(FDIR + "DejaVuSans-Bold.ttf", s)
MONO = lambda s: ImageFont.truetype(FDIR + "DejaVuSansMono.ttf", s)
MONOB = lambda s: ImageFont.truetype(FDIR + "DejaVuSansMono-Bold.ttf", s)

PAPER = (247, 243, 232)
INK = (22, 22, 22)
RED = (163, 22, 33)
BLUE = (29, 78, 137)
GOLD = (176, 132, 16)
TEAL = (14, 110, 110)
GREY = (90, 88, 80)
LIGHT = (232, 226, 210)
SEA = (196, 216, 228)
LAND = (222, 208, 172)

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)


def text(x, y, s, font, fill=INK, anchor="la"):
    d.text((x, y), s, font=font, fill=fill, anchor=anchor)


def wrap(s, font, maxw):
    words, lines, cur = s.split(), [], ""
    for w_ in words:
        t = (cur + " " + w_).strip()
        if d.textlength(t, font=font) <= maxw:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w_
    if cur:
        lines.append(cur)
    return lines


def rule(y, fill=INK, wdt=2):
    d.line([(12, y), (W - 12, y)], fill=fill, width=wdt)


def box(x0, y0, x1, y1, outline=INK, fill=None, wdt=1):
    d.rectangle([x0, y0, x1, y1], outline=outline, fill=fill, width=wdt)


# ---------------------------------------------------------------- scenes
def scene_cricket(x0, y0, w, h):
    d.rectangle([x0, y0, x0 + w, y0 + h], fill=(34, 110, 52))
    d.rectangle([x0 + w * .42, y0, x0 + w * .58, y0 + h], fill=(196, 164, 110))
    for i, xx in enumerate((.46, .50, .54)):
        d.rectangle([x0 + w * xx, y0 + h * .10, x0 + w * xx + 4, y0 + h * .34], fill=(250, 220, 90))
    d.ellipse([x0 + w * .60, y0 + h * .55, x0 + w * .68, y0 + h * .63], fill=(255, 90, 140))
    d.polygon([(x0 + w * .30, y0 + h * .80), (x0 + w * .38, y0 + h * .55),
               (x0 + w * .44, y0 + h * .58), (x0 + w * .36, y0 + h * .84)], fill=(150, 105, 50))
    d.ellipse([x0 + w * .72, y0 + h * .20, x0 + w * .76, y0 + h * .24], fill=(255, 255, 255))
    d.ellipse([x0 + w * .20, y0 + h * .70, x0 + w * .24, y0 + h * .74], fill=(255, 255, 255))


def scene_tanker(x0, y0, w, h):
    d.rectangle([x0, y0, x0 + w, y0 + h], fill=(168, 200, 220))
    d.polygon([(x0 + w * .05, y0 + h * .55), (x0 + w * .95, y0 + h * .55),
               (x0 + w * .88, y0 + h * .80), (x0 + w * .12, y0 + h * .80)], fill=(40, 40, 48))
    d.rectangle([x0 + w * .30, y0 + h * .35, x0 + w * .42, y0 + h * .55], fill=(220, 220, 220))
    d.rectangle([x0 + w * .44, y0 + h * .42, x0 + w * .50, y0 + h * .55], fill=(200, 60, 60))
    for i in range(3):
        d.arc([x0 + w * (.10 + i * .28), y0 + h * .78, x0 + w * (.30 + i * .28), y0 + h * .95],
              180, 360, fill=(255, 255, 255), width=3)
    d.polygon([(x0 + w * .78, y0 + h * .05), (x0 + w * .86, y0 + h * .50),
               (x0 + w * .70, y0 + h * .50)], fill=(120, 120, 130))
    d.rectangle([x0 + w * .80, y0 + h * .10, x0 + w * .86, y0 + h * .16], fill=(0, 60, 160))


def scene_heat(x0, y0, w, h):
    d.rectangle([x0, y0, x0 + w, y0 + h], fill=(255, 214, 130))
    cx, cy, r = x0 + w * .68, y0 + h * .32, h * .22
    for a in range(0, 360, 30):
        import math
        x1 = cx + (r + 4) * math.cos(math.radians(a)); y1 = cy + (r + 4) * math.sin(math.radians(a))
        x2 = cx + (r + 12) * math.cos(math.radians(a)); y2 = cy + (r + 12) * math.sin(math.radians(a))
        d.line([(x1, y1), (x2, y2)], fill=(220, 120, 0), width=3)
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(255, 170, 0), outline=(200, 100, 0), width=2)
    for i, hh in enumerate((.45, .65, .55, .75)):
        d.rectangle([x0 + w * (.06 + i * .13), y0 + h * (1 - hh), x0 + w * (.15 + i * .13), y0 + h], fill=(90, 70, 60))
    d.rectangle([x0 + w * .86, y0 + h * .15, x0 + w * .92, y0 + h * .75], outline=INK, width=2, fill=(255, 255, 255))
    d.rectangle([x0 + w * .87, y0 + h * .45, x0 + w * .91, y0 + h * .73], fill=(220, 40, 30))
    d.ellipse([x0 + w * .84, y0 + h * .72, x0 + w * .94, y0 + h * .82], fill=(220, 40, 30))


def scene_jobs(x0, y0, w, h):
    d.rectangle([x0, y0, x0 + w, y0 + h], fill=(226, 236, 245))
    base = y0 + h * .85
    for i, bh in enumerate((.30, .48, .66)):
        d.rectangle([x0 + w * (.12 + i * .26), base - h * bh, x0 + w * (.30 + i * .26), base], fill=BLUE)
    d.line([(x0 + w * .06, base), (x0 + w * .94, base)], fill=INK, width=2)
    d.rectangle([x0 + w * .62, y0 + h * .10, x0 + w * .94, y0 + h * .32], outline=INK, width=2, fill=(140, 90, 50))
    d.line([(x0 + w * .70, y0 + h * .10), (x0 + w * .70, y0 + h * .05),
            (x0 + w * .86, y0 + h * .05), (x0 + w * .86, y0 + h * .10)], fill=INK, width=2)


def scene_parliament(x0, y0, w, h):
    d.rectangle([x0, y0, x0 + w, y0 + h], fill=(225, 232, 240))
    d.line([(x0 + w * .50, y0 + h * .12), (x0 + w * .50, y0 + h * .02)], fill=INK, width=2)
    d.polygon([(x0 + w * .50, y0 + h * .02), (x0 + w * .64, y0 + h * .06),
               (x0 + w * .50, y0 + h * .11)], fill=(0, 40, 120))
    d.polygon([(x0 + w * .08, y0 + h * .34), (x0 + w * .50, y0 + h * .12),
               (x0 + w * .92, y0 + h * .34)], fill=(110, 90, 60))
    for i in range(4):
        d.rectangle([x0 + w * (.14 + i * .20), y0 + h * .38, x0 + w * (.24 + i * .20), y0 + h * .80], fill=(200, 185, 150), outline=INK)
    d.rectangle([x0 + w * .05, y0 + h * .80, x0 + w * .95, y0 + h * .88], fill=(110, 90, 60))
    d.ellipse([x0 + w * .46, y0 + h * .55, x0 + w * .54, y0 + h * .63], fill=GOLD)


def scene_bank(x0, y0, w, h):
    d.rectangle([x0, y0, x0 + w, y0 + h], fill=(238, 230, 210))
    d.polygon([(x0 + w * .08, y0 + h * .30), (x0 + w * .50, y0 + h * .08), (x0 + w * .92, y0 + h * .30)], fill=(120, 100, 70))
    for i in range(4):
        d.rectangle([x0 + w * (.14 + i * .20), y0 + h * .34, x0 + w * (.24 + i * .20), y0 + h * .82], fill=(200, 185, 150), outline=INK)
    d.rectangle([x0 + w * .05, y0 + h * .82, x0 + w * .95, y0 + h * .90], fill=(120, 100, 70))
    text(x0 + w * .50, y0 + h * .42, "\u20b9", SANSB(int(h * .42)), fill=RED, anchor="mm")


def scene_chip(x0, y0, w, h):
    d.rectangle([x0, y0, x0 + w, y0 + h], fill=(30, 34, 44))
    s = h * .55
    cx, cy = x0 + w * .50, y0 + h * .50
    for i in range(4):
        xx = cx - s / 2 + i * s / 3
        d.line([(xx, cy - s / 2 - 6), (xx, cy - s / 2)], fill=(180, 180, 190), width=2)
        d.line([(xx, cy + s / 2), (xx, cy + s / 2 + 6)], fill=(180, 180, 190), width=2)
    d.rectangle([cx - s / 2, cy - s / 2, cx + s / 2, cy + s / 2], fill=(70, 130, 200), outline=(200, 220, 255), width=2)
    d.rectangle([cx - s / 4, cy - s / 4, cx + s / 4, cy + s / 4], fill=(20, 60, 110))
    d.rectangle([x0 + w * .06, y0 + h * .80, x0 + w * .94, y0 + h * .92], fill=(90, 90, 100))


def scene_solar(x0, y0, w, h):
    d.rectangle([x0, y0, x0 + w, y0 + h], fill=(200, 220, 235))
    d.polygon([(x0 + w * .08, y0 + h * .18), (x0 + w * .92, y0 + h * .18),
               (x0 + w * .80, y0 + h * .62), (x0 + w * .20, y0 + h * .62)], fill=(25, 60, 140))
    for i in range(1, 4):
        d.line([(x0 + w * (.08 + i * .21), y0 + h * .18), (x0 + w * (.20 + i * .15), y0 + h * .62)], fill=(150, 190, 255), width=2)
    d.line([(x0 + w * .10, y0 + h * .40), (x0 + w * .90, y0 + h * .40)], fill=(150, 190, 255), width=2)
    d.polygon([(x0 + w * .10, y0 + h * .78), (x0 + w * .90, y0 + h * .78),
               (x0 + w * .84, y0 + h * .92), (x0 + w * .16, y0 + h * .92)], fill=(60, 60, 70))
    d.rectangle([x0 + w * .42, y0 + h * .66, x0 + w * .58, y0 + h * .78], fill=(200, 60, 60))


def scene_pipe(x0, y0, w, h):
    d.rectangle([x0, y0, x0 + w, y0 + h], fill=(235, 228, 210))
    d.rectangle([x0 + w * .08, y0 + h * .30, x0 + w * .92, y0 + h * .48], fill=(150, 150, 160), outline=INK)
    d.rectangle([x0 + w * .70, y0 + h * .48, x0 + w * .86, y0 + h * .85], fill=(150, 150, 160), outline=INK)
    for xx in (.18, .38, .58):
        d.line([(x0 + w * xx, y0 + h * .30), (x0 + w * xx, y0 + h * .48)], fill=INK, width=2)
    d.ellipse([x0 + w * .10, y0 + h * .55, x0 + w * .34, y0 + h * .79], fill=GOLD, outline=INK, width=2)
    text(x0 + w * .22, y0 + h * .67, "$", SANSB(int(h * .20)), fill=INK, anchor="mm")


def scene_fda(x0, y0, w, h):
    d.rectangle([x0, y0, x0 + w, y0 + h], fill=(230, 240, 235))
    d.rectangle([x0 + w * .10, y0 + h * .55, x0 + w * .90, y0 + h * .92], fill=(200, 210, 220), outline=INK)
    for i in range(3):
        d.rectangle([x0 + w * (.20 + i * .24), y0 + h * .62, x0 + w * (.32 + i * .24), y0 + h * .85], fill=(255, 255, 255), outline=INK)
    d.polygon([(x0 + w * .28, y0 + h * .62), (x0 + w * .72, y0 + h * .40),
               (x0 + w * .76, y0 + h * .44), (x0 + w * .32, y0 + h * .66)], fill=(220, 60, 60))
    d.polygon([(x0 + w * .32, y0 + h * .66), (x0 + w * .76, y0 + h * .44),
               (x0 + w * .72, y0 + h * .48), (x0 + w * .28, y0 + h * .70)], fill=(255, 255, 255))
    d.ellipse([x0 + w * .80, y0 + h * .12, x0 + w * .94, y0 + h * .26], fill=RED)


def scene_tv(x0, y0, w, h):
    d.rectangle([x0, y0, x0 + w, y0 + h], fill=(40, 40, 50))
    d.rectangle([x0 + w * .10, y0 + h * .12, x0 + w * .90, y0 + h * .68], fill=(15, 15, 20), outline=(200, 200, 210), width=2)
    d.polygon([(x0 + w * .20, y0 + h * .20), (x0 + w * .34, y0 + h * .20),
               (x0 + w * .28, y0 + h * .60), (x0 + w * .14, y0 + h * .60)], fill=(200, 40, 50))
    d.polygon([(x0 + w * .40, y0 + h * .20), (x0 + w * .80, y0 + h * .20),
               (x0 + w * .80, y0 + h * .60), (x0 + w * .34, y0 + h * .60)], fill=(60, 90, 160))
    d.rectangle([x0 + w * .38, y0 + h * .74, x0 + w * .62, y0 + h * .80], fill=(120, 120, 130))
    d.rectangle([x0 + w * .30, y0 + h * .80, x0 + w * .70, y0 + h * .86], fill=(120, 120, 130))


def scene_ev(x0, y0, w, h, accent=TEAL):
    d.rectangle([x0, y0, x0 + w, y0 + h], fill=(225, 240, 238))
    d.polygon([(x0 + w * .12, y0 + h * .62), (x0 + w * .22, y0 + h * .38),
               (x0 + w * .55, y0 + h * .34), (x0 + w * .72, y0 + h * .48),
               (x0 + w * .88, y0 + h * .52), (x0 + w * .88, y0 + h * .66),
               (x0 + w * .12, y0 + h * .66)], fill=accent)
    d.polygon([(x0 + w * .28, y0 + h * .40), (x0 + w * .52, y0 + h * .38),
               (x0 + w * .62, y0 + h * .48), (x0 + w * .28, y0 + h * .48)], fill=(200, 230, 240))
    for xx in (.26, .74):
        d.ellipse([x0 + w * xx, y0 + h * .62, x0 + w * (xx + .12), y0 + h * .74], fill=INK)
    d.polygon([(x0 + w * .86, y0 + h * .10), (x0 + w * .78, y0 + h * .26),
               (x0 + w * .84, y0 + h * .26), (x0 + w * .74, y0 + h * .44),
               (x0 + w * .84, y0 + h * .44), (x0 + w * .92, y0 + h * .26),
               (x0 + w * .86, y0 + h * .26)], fill=(240, 200, 0))


def scene_coins(x0, y0, w, h):
    d.rectangle([x0, y0, x0 + w, y0 + h], fill=(245, 235, 200))
    for i, hh in enumerate((.35, .55, .75)):
        d.rectangle([x0 + w * (.12 + i * .28), y0 + h * (1 - hh), x0 + w * (.34 + i * .28), y0 + h * .92], fill=GOLD, outline=(140, 100, 0), width=2)
        d.line([(x0 + w * (.12 + i * .28), y0 + h * (1 - hh) + 6), (x0 + w * (.34 + i * .28), y0 + h * (1 - hh) + 6)], fill=(140, 100, 0), width=1)
    text(x0 + w * .50, y0 + h * .30, "$", SANSB(int(h * .34)), fill=RED, anchor="mm")


SCENES = {1: scene_jobs, 2: scene_tanker, 3: scene_heat, 4: scene_parliament, 5: scene_bank,
          6: scene_chip, 7: scene_solar, 8: scene_pipe, 9: scene_fda, 10: scene_tv,
          11: lambda x0, y0, w, h: scene_ev(x0, y0, w, h, TEAL),
          12: lambda x0, y0, w, h: scene_ev(x0, y0, w, h, (30, 30, 40)),
          13: scene_coins}

# ---------------------------------------------------------------- data
LEADS = [
    (1, "US JOBS REPORT DUE TODAY",
     "November payrolls out 08:30 ET; +90,000 jobs expected, jobless 4.1%. Markets watch it ahead of the Fed's Dec 9 decision.",
     "REUTERS / WASHINGTON"),
    (2, "PARIS TAKES ON THE SHADOW FLEET",
     "France and Britain host ministers today to step up boardings of Russia's sanctions-busting oil tankers.",
     "REUTERS / PARIS"),
    (3, "SYDNEY SWELTERS AT 37\u00b0C",
     "Early-summer heatwave puts 40\u00b0C+ in every mainland state; extreme fire danger for Greater Sydney.",
     "BoM / SYDNEY"),
]
SECONDARY = [
    (4, "VICTORIA MINISTRY SWORN IN", "Wilson's 21-member ministry takes office; Greens now official opposition.", "ABC / MELBOURNE"),
    (5, "RBI DECIDES TODAY", "India's central bank ends Dec 2-4 meeting; rise to 5.75% expected.", "REUTERS"),
    (6, "TRUMP AT TSMC GROUND-BREAKING", "President to attend phase-5 start of TSMC's $265bn US chip push.", "AP"),
    (7, "POLYSILICON CURBS TAKE EFFECT", "US Section 232 curbs - minimum prices plus tariffs - bite from today.", "FED. REGISTER"),
    (8, "RELIANCE VOTE TODAY", "Shareholders decide Brookfield's $2.53bn takeover; AustralianSuper backs.", "REUTERS"),
    (9, "FDA HANDOVER TODAY", "Sara Brenner returns as acting chief as Diamantas exit takes effect.", "HHS / STAT"),
    (10, "NETFLIX ROW ON RELEASE DAY", "Pakistani series premieres worldwide; India asks Netflix to block it.", "REUTERS"),
    (11, "KOREA'S EV PUSH", "Seoul plan: 2m EVs a year by 2030, tax credits, battery subscriptions.", "KOREA NEWS"),
    (12, "GERMAN EV BOOM", "Pure EVs outsold hybrids in Germany in November as petrol cars fell back.", "GERMANY ISSUE"),
    (13, "3,300 BILLIONAIRES", "UBS counts 3,300 billionaires holding $19.7 trillion of wealth in 2026.", "NEWS AMERICA"),
]
ALSO = [
    ("eSAFETY", "1 in 3 Australian workers faced online workplace abuse in 3 years."),
    ("NSW TIMBER", "Union fights native-timber shutdown as wood supply deals end."),
    ("KAI TRAINS", "Four extra Bogor Line trips and more Cikarang capacity from today."),
    ("BOLOGNA v ROMA", "Serie A: Bologna host Roma tonight as the standings tighten."),
    ("TORINO 120", "Torino FC mark 120 years with a video linking Italy and S. America."),
    ("KPK", "Indonesia's anti-graft body marks Anti-Corruption Day in 5 provinces."),
    ("BULLYING", "Psychologists: bullying is systemic, not just individual misconduct."),
    ("KOREA FINES", "Seoul fines 15 foreign airlines over hidden ticket prices."),
    ("SEMES CASE", "Seoul hearing for lawyer accused of stealing Samsung-unit chip tech."),
    ("RMT STRIKES", "Eight London walkouts planned in Tube four-day-week row."),
    ("BERLINALE", "AI courtroom thriller 'Zoma' to open the 77th Berlin Film Festival."),
    ("NAVY DAY", "India marks Navy Day; 20 warships guard trade in the Arabian Sea."),
    ("KATHMANDU", "Nepal launches Kathmandu Valley Vision 2040."),
    ("INDIA-US", "Trade-agreement talks continue in New Delhi."),
    ("DRDO", "Dr Jagannath Nayak takes charge as chairman."),
    ("CAT 2026", "IIM Indore releases provisional answer key; objections open Dec 8."),
    ("EXPORT RULES", "India-Malaysia hold first peer review on export controls."),
    ("BORDER", "India-Bangladesh sixth Joint Boundary Conference opens."),
    ("US SENATE", "Schumer beats Van Hollen 38-12 in Democratic leadership vote."),
    ("SWEDEN", "PM Kristersson signals continued partnership with India."),
]
DATECHECK = [
    "Buffett dies, 96 (Dec 1)  \u2022  Kim visit ends (Dec 3)  \u2022  Epstein bill (Dec 1-2)  \u2022  Alaska quake M7.5 (Nov 29)  \u2022  Mexico quake M6.8 (Nov 30)",
    "Turkey quake M5.5 (Dec 3)  \u2022  Myanmar bus, 24 dead (Nov 29)  \u2022  Mauritania boat, 224 dead (Dec 1)  \u2022  UAE quits Sudan Quad (Dec 2)",
    "India quota bills (Dec 3)  \u2022  Chess Game 7 (Dec 2)  \u2022  El Nino warning (Dec 3)  \u2022  Nepal toll 5,366 (Dec 3)  \u2022  Nvidia hearing (Dec 3)",
    "Ashes, Gabba day one (Dec 4, 2025)  \u2022  ADB $350m Bangladesh schools (Dec 2)",
]
PINS = [(1, -77, 39), (2, 2.3, 48.9), (3, 151, -34), (4, 140, -36), (5, 72, 19),
        (6, -112, 33), (7, -100, 34), (8, 148, -39), (9, -84, 42), (10, 77, 29),
        (11, 127, 37.5), (12, 13.4, 52.5), (13, 8.5, 47.4)]

# ---------------------------------------------------------------- masthead
d.rectangle([0, 0, W, 7], fill=INK)
text(W // 2, 10, "THE WORLD TODAY", SERIF(46), anchor="ma")
text(12, 58, "FRIDAY 4 DECEMBER 2026", SANSB(15))
text(W - 12, 58, "ONE DAY  \u2022  33 STORIES  \u2022  EVERY TIMEZONE", SANSB(13), anchor="ra")
rule(78)
d.rectangle([12, 82, W - 12, 102], fill=INK)
text(W // 2, 87, "33 STORIES FROM FRIDAY 4 DECEMBER 2026  \u2014  EACH ONE CHECKED FOR ITS DATE",
     SANSB(12), fill=(255, 255, 255), anchor="ma")
stats = [("33", "STORIES"), ("13", "PICTURED"), ("6", "REGIONS"), ("37\u00b0C", "SYDNEY HIGH"),
         ("+90,000", "US JOBS EXPECTED"), ("$19.7T", "BILLIONAIRE WEALTH")]
sx = 12
for val, lab in stats:
    text(sx, 108, val, SANSB(13), fill=RED)
    text(sx + d.textlength(val, font=SANSB(13)) + 5, 110, lab, SANS(10), fill=GREY)
    sx += d.textlength(val + " " + lab, font=SANSB(13)) + 26
rule(126)
text(12, 130, "THE DAY IN UTC:  00:00 Dec 4 opens in London  \u2022  04:30 RBI decision, Mumbai  \u2022  "
               "13:30 US jobs report  \u2022  EVENING Bologna v Roma  \u2022  Paris shadow-fleet talks in session",
     SANS(10))
# region bar
regions = [("ASIA-PACIFIC", 20, BLUE), ("EUROPE", 7, TEAL), ("AMERICAS", 5, RED),
           ("GLOBAL", 1, GOLD)]
rx, ry, rh = 12, 148, 14
for name, n, col in regions:
    segw = int((W - 24) * n / 33)
    d.rectangle([rx, ry, rx + segw - 2, ry + rh], fill=col)
    lab = f"{name} {n}"
    lw = d.textlength(lab, font=SANSB(9))
    # Narrow final segment: right-align the label so it stays inside the bar.
    lx = rx + 4 if lw <= segw - 8 else rx + segw - 2 - lw
    text(lx, ry + 2, lab, SANSB(9), fill=(255, 255, 255))
    rx += segw

# ---------------------------------------------------------------- leads
text(12, 166, "TOP OF THE DAY", SANSB(12), fill=RED)
rule(180)
colw = (W - 24 - 2 * 12) // 3
for i, (num, head, body, src) in enumerate(LEADS):
    x0 = 12 + i * (colw + 12)
    y0 = 186
    box(x0, y0, x0 + colw, y0 + 96, outline=GREY)
    SCENES[num](x0 + 1, y0 + 1, colw - 2, 94)
    text(x0, y0 + 100, f"{num}. {head}", SANSB(14))
    for j, ln in enumerate(wrap(body, SANS(11), colw)):
        text(x0, y0 + 120 + j * 14, ln, SANS(11))
    text(x0, y0 + 164, src, MONO(9), fill=GREY)

# ---------------------------------------------------------------- secondary
text(12, 366, "THE REST OF THE DAY", SANSB(12), fill=RED)
rule(380)
cellw = (W - 24 - 12) // 2
for i, (num, head, body, src) in enumerate(SECONDARY):
    col, row = i % 2, i // 2
    x0 = 12 + col * (cellw + 12)
    y0 = 386 + row * 54
    box(x0, y0, x0 + 52, y0 + 50, outline=GREY)
    SCENES[num](x0 + 1, y0 + 1, 50, 48)
    text(x0 + 60, y0 + 1, f"{num}. {head}", SANSB(12))
    for j, ln in enumerate(wrap(body, SANS(10), cellw - 62)):
        text(x0 + 60, y0 + 17 + j * 13, ln, SANS(10))
    text(x0 + 60, y0 + 42, src, MONO(8), fill=GREY)

# ---------------------------------------------------------------- map + numbers
text(12, 662, "THE WORLD AT A GLANCE \u2014 WHERE IT HAPPENED", SANSB(12), fill=RED)
rule(676)
mx0, my0, mx1, my1 = 12, 682, 660, 812
d.rectangle([mx0, my0, mx1, my1], fill=SEA, outline=GREY)
NA = [(-168, 66), (-140, 70), (-120, 72), (-95, 80), (-80, 73), (-60, 60), (-55, 47),
      (-70, 42), (-75, 35), (-80, 32), (-90, 21), (-97, 16), (-105, 20), (-115, 28),
      (-125, 40), (-125, 49), (-145, 60), (-165, 60)]
SA = [(-80, 10), (-75, 5), (-60, 0), (-50, -5), (-35, -8), (-40, -20), (-50, -30),
      (-60, -35), (-70, -45), (-73, -55), (-75, -40), (-80, -20), (-80, -5)]
EU = [(-10, 36), (-9, 43), (0, 44), (-2, 48), (2, 51), (8, 55), (10, 58), (18, 56),
      (21, 55), (24, 60), (30, 62), (32, 68), (40, 68), (45, 60), (40, 52), (35, 46),
      (30, 42), (28, 40), (22, 38), (18, 40), (12, 44), (8, 44), (3, 42), (0, 38)]
AF = [(-6, 35), (10, 37), (20, 32), (32, 31), (35, 28), (40, 20), (43, 12), (48, 11),
      (51, 10), (44, 0), (40, -10), (36, -18), (32, -28), (26, -34), (18, -35),
      (15, -27), (12, -18), (9, -2), (9, 4), (-8, 5), (-15, 11), (-17, 15), (-16, 20), (-15, 28)]
AS = [(32, 36), (36, 36), (42, 40), (48, 38), (52, 37), (54, 27), (58, 25), (62, 25),
      (66, 25), (70, 23), (72, 20), (77, 8), (80, 13), (85, 19), (89, 22), (92, 21),
      (95, 16), (98, 10), (100, 8), (103, 2), (104, 9), (108, 11), (109, 15), (106, 20),
      (108, 21), (110, 20), (114, 22), (118, 25), (120, 28), (122, 32), (127, 35),
      (129, 35), (130, 38), (135, 43), (140, 45), (142, 50), (140, 55), (138, 60),
      (142, 62), (150, 60), (158, 62), (162, 66), (170, 66), (178, 65), (178, 62),
      (170, 60), (162, 55), (158, 52), (150, 45), (142, 40), (140, 35), (135, 33),
      (130, 31), (127, 30), (122, 28), (120, 22), (115, 20), (110, 18), (105, 10),
      (100, 5), (95, 5), (90, 22), (85, 20), (80, 15), (75, 10), (70, 20), (65, 25),
      (60, 25), (55, 26), (52, 28), (50, 30), (48, 30), (44, 29), (40, 30), (36, 36)]
AU = [(113, -22), (114, -30), (115, -35), (120, -34), (125, -32), (129, -32), (132, -32),
      (135, -35), (138, -35), (140, -38), (145, -38), (150, -37), (153, -32), (153, -27),
      (150, -22), (146, -19), (142, -15), (142, -11), (137, -12), (135, -15), (132, -12),
      (130, -13), (126, -14), (122, -17), (118, -20), (114, -22)]


def proj(lon, lat):
    return (mx0 + (lon + 180) / 360 * (mx1 - mx0),
            my0 + (75 - lat) / 135 * (my1 - my0))


for cont in (NA, SA, EU, AF, AS, AU):
    d.polygon([proj(lo, la) for lo, la in cont], fill=LAND, outline=(120, 105, 70))
for num, lon, lat in PINS:
    px, py = proj(lon, lat)
    d.ellipse([px - 7, py - 7, px + 7, py + 7], fill=RED, outline=(255, 255, 255), width=2)
    text(px, py - 5, str(num), SANSB(8), fill=(255, 255, 255), anchor="mm")
text(mx0 + 6, my1 - 14, "PINS 1-13 = PICTURED STORIES  \u2022  MAP SCHEMATIC", MONO(8), fill=GREY)

# by the numbers box
bx0, bx1 = 672, W - 12
d.rectangle([bx0, 682, bx1, 812], fill=LIGHT, outline=INK)
text(bx0 + 10, 688, "BY THE NUMBERS", SANSB(12), fill=RED)
bynum = [
    ("+90,000", "US jobs expected in November"),
    ("4.1%", "US jobless rate, seen steady"),
    ("12+", "shadow-fleet tankers seized in 2026"),
    ("37\u00b0C", "Sydney's Friday high"),
    ("$265bn", "TSMC's total US chip investment"),
    ("$2.53bn", "Brookfield's Reliance offer"),
    ("2m", "Korean EVs a year by 2030"),
    ("21,000", "jobs from TSMC's Arizona buildout"),
]
yy = 706
for val, lab in bynum:
    text(bx0 + 10, yy, val, SANSB(12), fill=BLUE)
    text(bx0 + 92, yy + 1, lab, SANS(10))
    yy += 13

# ---------------------------------------------------------------- also on
text(12, 818, "ALSO ON FRIDAY 4 DECEMBER", SANSB(12), fill=RED)
rule(832)
acolw = (W - 24 - 12) // 2
for i, (tag, line) in enumerate(ALSO):
    col, row = i % 2, i // 2
    x0 = 12 + col * (acolw + 12)
    y0 = 838 + row * 11.5
    text(x0, y0, f"\u2022 {tag}: ", SANSB(9), fill=RED)
    tw = d.textlength(f"\u2022 {tag}: ", font=SANSB(9))
    text(x0 + tw, y0, line, SANS(9))

# ---------------------------------------------------------------- date check
dy0 = 958
d.rectangle([12, dy0, W - 12, 1012], fill=(250, 235, 235), outline=RED)
text(20, dy0 + 4, "DATE CHECK \u2014 BIG STORIES THAT ARE NOT 4 DECEMBER (EXCLUDED):", SANSB(10), fill=RED)
for j, ln in enumerate(DATECHECK):
    text(20, dy0 + 16 + j * 9, ln, SANS(9))
text(12, 1015, "Sources: Reuters, AP, AFP, UN, Bureau of Meteorology, Korea News, Jagran Josh, News America, Germany / Australia / Italy / Indonesia Issue. "
                "Drawn by code; no photos.", SANS(8), fill=GREY)

img.save(OUT, optimize=True)
print("saved", OUT)
data = open(OUT, "rb").read()
print("sha256", hashlib.sha256(data).hexdigest())
import os
print("bytes", os.path.getsize(OUT))

# Self-check: enforce the bounty limits instead of assuming they hold.
from PIL import Image as _Image
chk = _Image.open(OUT)
assert chk.size == (1024, 1024), f"unexpected size {chk.size}"
assert chk.mode == "RGB", f"unexpected mode {chk.mode}"
assert len(data) <= 1_048_576, f"entry.png over the 1 MiB limit: {len(data)} bytes"
print("self-check OK: 1024x1024 RGB, within 1 MiB")
