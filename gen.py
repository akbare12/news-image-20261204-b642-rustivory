from PIL import Image, ImageDraw, ImageFont
import textwrap, os

W=H=1024
RUST=(122,42,18); RUST2=(154,52,18); IVORY=(255,246,227); PAPER=(250,238,214)
INK=(36,22,16); MUT=(105,78,58); GOLD=(217,119,6); LINE=(196,150,105); WHITE=(255,252,245)
FD="/usr/share/fonts/truetype/dejavu/"
def F(n,s): return ImageFont.truetype(FD+n,s)
FB=lambda s:F("DejaVuSans-Bold.ttf",s); FR=lambda s:F("DejaVuSans.ttf",s)
img=Image.new("RGB",(W,H),IVORY); d=ImageDraw.Draw(img)

def wrap(t,font,width):
    words=t.split(); lines=[]; cur=""
    for w in words:
        x=(cur+" "+w).strip()
        if d.textlength(x,font=font)<=width: cur=x
        else:
            if cur: lines.append(cur)
            cur=w
    if cur: lines.append(cur)
    return lines
def text(x,y,t,font,fill=INK,width=None,lh=None,maxlines=99):
    lines=wrap(t,font,width) if width else [t]
    lh=lh or int(font.size*1.18)
    for ln in lines[:maxlines]:
        d.text((x,y),ln,font=font,fill=fill); y+=lh
    return y
def box(x0,y0,x1,y1,fill,outline=None,w=1):
    d.rounded_rectangle([x0,y0,x1,y1],radius=10,fill=fill,outline=outline,width=w)

# ticker top
d.rectangle([0,0,W,36],fill=RUST)
text(12,9,"FRI 4 DEC 2026  •  PAPUA 62+2  •  SAROV 5  •  HORMUZ CLAIM: 3 TANKERS  •  PAYROLLS -6,000  •  RBI 6.00%",FB(14),WHITE)
# masthead rust right vertical
d.rectangle([956,36,W,H],fill=RUST)
mast=Image.new("RGBA",(964,68),(0,0,0,0)); md=ImageDraw.Draw(mast)
md.text((8,10),"THE WORLD IN 41  •  FRIDAY 4 DECEMBER 2026",font=FB(28),fill=WHITE)
img.paste(mast.rotate(90,expand=True),(956,36),mast.rotate(90,expand=True)); d=ImageDraw.Draw(img)

# hero left-top story 1
box(12,46,640,214,RUST2)
d.text((26,56),"1  INDONESIA · PAPUA — OFFICIAL",font=FB(16),fill=(255,214,170))
text(26,78,"62 dead in Papua, 2 in Kendari",FB(34),WHITE,600,38)
text(26,122,"Police said Friday: 64 dead in the series, 69 injured, 11,111 displaced; 39 deaths in Wamena. Main riots were 1-2 Dec — not all deaths on Friday.",FR(16),WHITE,596,20)
d.text((26,186),"Reuters · AP",font=FB(13),fill=(255,214,170))

main=[
("2","RUSSIA · NUCLEAR","5 dead at Sarov arms centre","Thu night 3 Dec, disclosed Fri. Gunpowder charge exploded at conventional facility; fire out, radiation normal, no public threat.","Reuters · AP · OFFICIAL"),
("3","UKRAINE · WAR","Kyiv says it hit explosives plant","Sverdlov plant in Dzerzhinsk attacked overnight into Fri; Arsenal No.53 also targeted, governor said 2 industrial sites damaged by drones.","Reuters · Ukraine General Staff"),
("4","GAZA · AID","Displacement sites 'disaster zones'","Winter committee Fri urged move to higher ground. 22,500 flooded/damaged tents announced Thu; 5-year-old drowned Wed in Khan Younis.","Anadolu · ANTARA"),
("5","IRAN · HORMUZ — CLAIM","IRGC claims 3 tankers hit mines","Claimed Fri: 3 tankers burned overnight, 2 north of Khasab, 1 near Musandam. No names/casualties; NOT independently verified.","AP · Arab News · CLAIM"),
("6","RUSSIA · UK/FRANCE","Transcript row escalates","Fri: UK envoy Nigel Casey told Moscow transcript is fake; France summoned senior Russian official. Call allegedly 16 Oct.","Reuters · AP"),
("7","UNITED STATES · JOBS","Payrolls fall 6,000 in November","Released Fri vs +90,000 forecast. Unemployment 4.1% to 4.0% as labour force shrank; October revised to +144,000.","Reuters · BLS · OFFICIAL"),
("8","INDIA · RATES","RBI hikes repo rate to 6.00%","Fri: +50bp from 5.50%, MPC vote 5-1. October retail inflation 6.09%, above 6% cap; stance 'calibrated tightening'.","RBI · Reuters · OFFICIAL"),
("9","MARKETS · CRYPTO","Bitcoin tests $50,000 Friday","Touched about $51,100, lowest since Aug 2024 (CoinDesk). US spot BTC ETFs lost $715.6m Thu. Friday snapshot, not close.","CoinDesk · Reuters"),
("10","TECH · OPENAI","Revenue flat near $50bn a year","WSJ Fri: annualised revenue to end-Nov about $50bn, flat ~2 months, ~20% below Q4 internal target. Nvidia fell ~4% early.","WSJ · Investopedia · REPORTED"),
("11","SOUTH KOREA · COURTS","Yoon sentence cut 30 to 23 years","Seoul appeals court Fri in North Korea drone case tied to 2024 martial-law pretext. Kim Yong-hyun 23 years, Yeo In-hyung 10.","Reuters · Yonhap"),
("12","NORTH KOREA · SUBMARINE","Nuclear sub exterior nearing finish","Seoul military intel disclosed Fri: first nuclear-powered sub, said 8,700 tonnes, in final construction. Reactor/launch unclear.","Reuters · Yonhap"),
("13","SAUDI ARABIA · HOUTHI","Cruise missile intercepted Fri","Air defences stopped Houthi missile toward Riyadh region, 2nd straight night. Debris injuring 4 was Thursday, not Friday.","Al Jazeera · Gulf News/SPA"),
]
main=[
("2","RUSSIA · NUCLEAR","5 dead at Sarov centre","Thu night 3 Dec, disclosed Fri. Powder charge blew up; radiation normal.","Reuters · AP · OFFICIAL"),
("3","UKRAINE · WAR","Kyiv hits explosives plant","Sverdlov, Dzerzhinsk, overnight into Fri; 2 industrial sites damaged.","Reuters · Ukraine Gen. Staff"),
("4","GAZA · AID","Sites are 'disaster zones'","Fri: move to higher ground. 22,500 tents flooded/damaged (Thu figure).","Anadolu · ANTARA"),
("5","IRAN · HORMUZ — CLAIM","Claim: 3 tankers hit mines","IRGC Fri: burned overnight, 2 N of Khasab, 1 near Musandam. Unverified.","AP · Arab News · CLAIM"),
("6","RUSSIA · UK/FRANCE","Transcript row escalates","UK envoy Fri: transcript fake. France summoned Russian official.","Reuters · AP"),
("7","UNITED STATES · JOBS","Payrolls fall 6,000","November, released Fri vs +90,000 forecast. Jobless 4.1% to 4.0%.","Reuters · BLS · OFFICIAL"),
("8","INDIA · RATES","RBI hikes rate to 6.00%","Fri +50bp from 5.50%, vote 5-1. Oct inflation 6.09%, above 6% cap.","RBI · Reuters · OFFICIAL"),
("9","MARKETS · CRYPTO","Bitcoin tests $50,000","Fri about $51,100, lowest since Aug 2024. Spot ETFs lost $715.6m Thu.","CoinDesk · Reuters"),
("10","TECH · OPENAI","Revenue flat near $50bn","WSJ Fri: annualised to end-Nov, ~20% below Q4 target. Nvidia -4% early.","WSJ · Investopedia"),
("11","SOUTH KOREA · COURTS","Yoon: 30 cut to 23 years","Seoul appeal Fri, N. Korea drone case. Kim 23 years, Yeo 10 years.","Reuters · Yonhap"),
("12","NORTH KOREA · SUB","Nuclear sub nearing finish","Seoul intel Fri: 8,700-tonne exterior in final stage. Reactor unclear.","Reuters · Yonhap"),
("13","SAUDI · HOUTHI","Missile intercepted Friday","Toward Riyadh, 2nd straight night. Debris injuring 4 was Thursday.","Al Jazeera · SPA"),
]
# grid 2 cols x 6 rows
for i,(num,kick,head,body,src) in enumerate(main):
    col=i%2; row=i//2; x=12+col*318; y=222+row*80
    box(x,y,x+310,y+74,(238,214,175) if row%2 else WHITE,LINE,1)
    d.ellipse([x+8,y+8,x+34,y+34],fill=RUST)
    d.text((x+21,y+21),num,font=FB(13),fill=WHITE,anchor="mm")
    d.text((x+40,y+7),kick,font=FB(11),fill=RUST2)
    text(x+40,y+21,head,FB(15),INK,262,17,1)
    text(x+40,y+38,body,FR(11),INK,262,12,2)
    d.text((x+40,y+62),src,font=FB(9),fill=MUT)

# DATE CHECK rust left-bottom on ivory strip
box(12,710,302,1012,RUST)
d.text((24,720),"DATE CHECK",font=FB(22),fill=WHITE)
d.text((24,748),"NOT FRIDAY NEWS — QUARANTINE",font=FB(11),fill=(255,214,170))
checks=["Hormuz 1-tanker claim = Thu 3 Dec (similar 3-tanker claim 1 Dec)","Houthi debris injuring 4 in Riyadh = Thu 3 Dec","Gaza 22,500 tents announced Thu; child drowned Wed 2 Dec","Sarov blast = Thu night 3 Dec, disclosed Fri","Papua main riots = 1-2 Dec, announced Fri","Ethiopia amendment passed Thu; proclamation Fri","Kyiv mall attack killing 4 = Thu 3 Dec","Kim Jong Un left China = 3 Dec"]
y=772
for c in checks:
    d.text((24,y),"×",font=FB(13),fill=GOLD)
    y=text(40,y,c,FR(12),WHITE,250,15)+4

# map ivory centre-bottom
box(310,710,640,1012,PAPER,LINE,2)
d.text((322,718),"MAP — 13 MAIN STORIES, PINNED",font=FB(13),fill=RUST)
# stylised continents
cont=[[(325,785),(360,755),(415,750),(440,780),(420,820),(390,830),(365,850),(340,825),(325,810)],
[(385,860),(420,855),(438,890),(420,945),(398,968),(382,910)],
[(462,770),(500,752),(535,765),(525,800),(495,805),(470,795)],
[(472,812),(520,805),(542,845),(525,915),(498,940),(475,880)],
[(525,765),(590,752),(632,782),(625,825),(575,845),(540,820),(522,795)],
[(565,905),(618,898),(630,932),(588,955),(562,935)]]
for poly in cont: d.polygon(poly,fill=(232,205,160),outline=LINE)
pins=[(612,922,"1"),(512,778,"2"),(498,792,"3"),(502,818,"4"),(530,828,"5"),(478,778,"6"),(382,798,"7"),(548,848,"8"),(358,822,"9"),(338,795,"10"),(600,815,"11"),(590,798,"12"),(518,840,"13")]
for x,y,n in pins:
    d.ellipse([x-10,y-10,x+10,y+10],fill=RUST,outline=WHITE,width=2)
    d.text((x,y),n,font=FB(10),fill=WHITE,anchor="mm")
d.text((322,982),"Pins approximate · numbers = story numbers",font=FR(11),fill=MUT)

also=[
"OECD lifts world growth to 3.2% in 2026, 3.3% in 2027-28 — OECD·Reuters",
"EU duties: China tyres 23.89-24.01%, thermal paper 28.8-70.5%, 5 yrs — Reuters·MLex",
"Mercosur leaders meet Montevideo amid Milei-Lula tension — Reuters·CNA",
"Abby Choi ex-husband + 2 ex-in-laws jailed for life, Hong Kong — AP·BBC",
"Ethiopia proclamation Fri: amended constitution effective 8 Dec — Abay/Fana·EBC",
"France/UK lead Paris talks, ~40 states, on Russia 'shadow fleet' — Reuters·Le Monde",
"Estonia FM: would close Baltic to Russia if EU/NATO attacked — RND·DW",
"Kyiv mourning Fri; power sometimes 700MW of 1,600MW needed — Reuters·SRN",
"4 Syrian officers' bodies reach Damascus Fri; died Thu in Saudi — SANA·MEE",
"Trump Fri: Putin not expected at Florida G20 14-15 Dec — AP·NY Post",
"John Bolton sentencing Fri 09:30 EST; prosecutors seek 5 yrs, $2.25m — Reuters·AP",
"Japan weighs ¥70tn / $439bn 5-yr defence budget vs ¥43tn plan — Reuters",
"France Fri backs EU Tesla assisted-driving approval, vote 15 Dec — Reuters",
"6 EU public banks plan ≥€500m defence infrastructure funds — Reuters·Euronext",
"Tesla starts assisted-driving upgrade to some China models Fri — Reuters",
"Kioxia files for US listing; buyback up to 25%, ¥2.2tn — Reuters·Morningstar",
"AirAsia carbon surcharge RM2-RM15 intl from 15 Jan — Reuters·AFP",
"Sensex closes Fri +429.57 (+0.52%) at 83,796.94; Nifty 25,698.90 — BL·TradeBrains",
"Europe opens lower Fri: STOXX 600 -0.25% at 654.91, 08:00 GMT — Reuters",
"Brent ~$93, gold ~$3,735/oz in Friday snapshot — Moneycontrol·BL",
"Verstappen fastest Abu Dhabi FP1 Fri 1:26.381; Leclerc +0.254 — BBC·F1i",
"Real Madrid extends captain Fede Valverde to 30 Jun 2031 — RM·Reuters",
"Andhra chase 204/5 beat Punjab 203/8, first SMAT final — IANS",
"KL Rahul replaces Shreyas Iyer as India ODI vice-captain — Reuters·ESPNcricinfo",
"Amarinder Singh quits BJP, returns to Congress after 5 yrs — BL·Devdiscourse",
"Esther Wanja Muthoni back in Kenya Fri after sentence quashed 28 Nov — People Daily",
"M5.3 quake 12:47 UTC Fri, 113km NW of Lata, Solomon Is, 10km — USGS",
"Baroda 167/3 chase 162, beat Vidarbha by 7 wkts; final vs Andhra Sun — Hollywoodbets",
]
box(648,46,948,1012,WHITE,LINE,2)
d.rectangle([648,46,948,82],fill=RUST)
d.text((660,54),"ALSO FRIDAY — 14 TO 41",font=FB(18),fill=WHITE)
y=88
for i,t in enumerate(also,14):
    if i%2==0: d.rectangle([652,y-2,944,y+30],fill=(252,240,218))
    d.text((658,y),str(i),font=FB(13),fill=RUST)
    text(686,y,t,FR(12),INK,256,14,2)
    y+=33

os.makedirs(os.path.dirname(os.path.abspath(__file__)),exist_ok=True)
img.save(os.path.join(os.path.dirname(os.path.abspath(__file__)),"entry.png"))
print("saved entry.png",img.size)
