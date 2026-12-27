"""Generate the eight bilingual circuit schematics used in the worked problems."""
from pathlib import Path
import math
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Polygon
import numpy as np

OUT = Path(__file__).resolve().parents[1]
INK = "#14363e"
TEAL = "#00665e"
RUST = "#994121"
plt.rcParams.update({"font.family":"Liberation Serif", "font.size":12,
                     "svg.fonttype":"path", "pdf.fonttype":42})
H, M, B = 3.08, 1.53, 0.02

def segment(a, points, color=INK, width=1.8):
    x, y = zip(*points)
    a.plot(x, y, color=color, lw=width, solid_capstyle="round", zorder=2)

def label(a, point, value, position="center", color=INK, size=13):
    a.text(*point, value, ha=position, va="center", color=color, fontsize=size, zorder=7)

def node(a, point):
    a.add_patch(Circle(point, .063, ec=INK, fc=INK, zorder=6))

def arrow(a, start, end, color=RUST, width=1.5):
    a.annotate("", xy=end, xytext=start, arrowprops={"arrowstyle":"-|>",
               "color":color, "lw":width, "shrinkA":0, "shrinkB":0, "mutation_scale":12}, zorder=6)

def ground(a,x,y):
    segment(a,[(x,y),(x,y-.13)],width=1.45)
    for k,dx in enumerate([.21,.145,.075]):
        yy=y-.13-k*.07
        segment(a,[(x-dx,yy),(x+dx,yy)],width=1.45)

def axis(a,p,q):
    p,q=np.asarray(p,dtype=float),np.asarray(q,dtype=float)
    u=(q-p)/np.linalg.norm(q-p)
    return p,q,(p+q)/2,u,np.array([-u[1],u[0]])

def resistor(a,p,q):
    p,q,c,u,n=axis(a,p,q)
    e,f=c-.40*u,c+.40*u
    segment(a,[p,e]);segment(a,[f,q])
    a.add_patch(Polygon([e+n*.13,f+n*.13,f-n*.13,e-n*.13],
                closed=True,ec=TEAL,fc="white",lw=1.9,zorder=4))

def capacitor(a,p,q):
    p,q,c,u,n=axis(a,p,q)
    for end,sign in [(p,-1),(q,1)]:
        m=c+sign*.075*u
        segment(a,[end,m]);segment(a,[m-.28*n,m+.28*n],TEAL,2.1)

def inductor(a,p,q):
    p,q,c,u,n=axis(a,p,q);start=c-.64*u;end=c+.64*u
    segment(a,[p,start]);segment(a,[end,q])
    for k in range(4):
        t=np.linspace(0,math.pi,35)
        pts=[start+(k*.32+.16*(1-math.cos(v)))*u+.23*math.sin(v)*n for v in t]
        segment(a,pts,TEAL,1.9)

def source(a,x,kind="dc", y0=B, y1=H):
    y=(y0+y1)/2;r=.355
    segment(a,[(x,y0),(x,y-r)]);segment(a,[(x,y+r),(x,y1)])
    a.add_patch(Circle((x,y),r,facecolor="white",edgecolor=TEAL,lw=1.8,zorder=3))
    if kind=="dc":
        label(a,(x,y+.14),"+",size=14);label(a,(x,y-.14),"−",size=14)
    elif kind=="ac":
        t=np.linspace(0,2*math.pi,65)
        a.plot(x-.22+.44*t/(2*math.pi), y+.105*np.sin(t), color=TEAL, lw=1.6, zorder=4)
    else:
        arrow(a,(x,y-.22),(x,y+.22),color=TEAL)

def horizontal_voltage(a,x,y,lo,hi):
    r=.355;segment(a,[(lo,y),(x-r,y)]);segment(a,[(x+r,y),(hi,y)])
    a.add_patch(Circle((x,y),r,facecolor="white",edgecolor=TEAL,lw=1.8,zorder=3))
    label(a,(x-.14,y),"+",size=14);label(a,(x+.14,y),"−",size=14)

def diamond_down(a,x):
    r=.43; y=(H+B)/2
    segment(a,[(x,H),(x,y+r)]);segment(a,[(x,y-r),(x,B)])
    a.add_patch(Polygon([(x,y+r),(x+r,y),(x,y-r),(x-r,y)],closed=True,
                fc="white",ec=TEAL,lw=1.8,zorder=3))
    arrow(a,(x,y+.22),(x,y-.22),color=TEAL)

def switch(a,xleft,xright,y):
    for x in [xleft,xright]:
        a.add_patch(Circle((x,y),.060,fc="white",ec=TEAL,lw=1.5,zorder=5))
    segment(a,[(xleft+.04,y+.03),(xright-.07,y+.40)],TEAL,1.8)

def figure(n,lang):
    def tr(en,vi):return en if lang=="en" else vi
    f,a=plt.subplots(figsize=(7.1,2.87))
    f.subplots_adjust(left=.01,right=.99,top=.985,bottom=.02)
    a.set_aspect("equal");a.set_xlim(0,10.15);a.set_ylim(-.48,3.98);a.axis("off")
    if n==1:
        source(a,1.55);source(a,8.35)
        resistor(a,(1.55,H),(8.35,H));segment(a,[(1.55,B),(8.35,B)])
        label(a,(4.95,3.53),"R = 150 Ω");label(a,(1.03,M),"9 V","right");label(a,(8.92,M),"6 V","left")
        arrow(a,(2.25,2.77),(3.25,2.77));label(a,(2.77,2.47),"i",color=RUST)
        label(a,(8.35,3.62),tr("Receiver","Phần tử nhận điện"),size=11)
        ground(a,4.95,B);node(a,(4.95,B))
    elif n==2:
        source(a,1.18,"current");label(a,(1.77,M),"3 mA","left")
        wireA=(3.63,H);wireB=(7.68,H)
        segment(a,[(1.18,H),wireA]);horizontal_voltage(a,5.63,H,3.63,7.68)
        resistor(a,wireA,(3.63,B));resistor(a,wireB,(7.68,B));segment(a,[(1.18,B),(7.68,B)])
        label(a,(4.1,M),"2 kΩ","left");label(a,(8.15,M),"1 kΩ","left");label(a,(5.63,3.69),"3 V")
        label(a,(3.63,3.52),"A");label(a,(7.68,3.52),"B");node(a,wireA);node(a,wireB);node(a,(3.63,B));ground(a,3.63,B)
        arrow(a,(4.45,2.58),(5.15,2.58));label(a,(4.80,2.25),tr("source current","dòng qua nguồn"),size=11,color=RUST)
    elif n==3:
        source(a,1.12,"current");resistor(a,(3.62,H),(3.62,B));diamond_down(a,5.96);resistor(a,(8.44,H),(8.44,B))
        segment(a,[(1.12,H),(8.44,H)]);segment(a,[(1.12,B),(8.44,B)])
        for x in [3.62,5.96]:node(a,(x,H));node(a,(x,B))
        ground(a,5.96,B)
        label(a,(1.62,M),"3 mA","left");label(a,(4.0,M),"2 kΩ","left");label(a,(6.54,M),"gv","left")
        label(a,(8.83,M),"4 kΩ","left");label(a,(8.44,3.55),tr("Load","Tải"),size=12)
        label(a,(3.62,3.55),"a, v");label(a,(5.94,3.55),tr("g = 0.25 mS","g = 0,25 mS"),size=12)
    elif n==4:
        capacitor(a,(2.1,H),(2.1,B));capacitor(a,(8.23,H),(8.23,B))
        segment(a,[(2.1,B),(8.23,B)]);segment(a,[(2.1,H),(3.3,H)])
        switch(a,3.3,4.25,H);resistor(a,(4.25,H),(8.23,H))
        label(a,(3.78,3.80),"t = 0",size=11);label(a,(6.24,3.52),"300 Ω")
        label(a,(1.50,M),"200 µF","right");label(a,(8.76,M),"100 µF","left");ground(a,5.05,B);node(a,(5.05,B))
        for x,v in [(2.1,"A, 6 V"),(8.23,"B, 0 V")]:
            node(a,(x,H));label(a,(x,3.52),v,size=12)
        arrow(a,(5.13,2.66),(6.1,2.66));label(a,(5.61,2.33),"i",color=RUST)
        label(a,(5.10,1.02),tr("Initial node voltages","Điện áp nút ban đầu"),size=12)
    elif n==5:
        resistor(a,(2.5,H),(2.5,B));inductor(a,(5.30,H),(5.30,B));capacitor(a,(8.17,H),(8.17,B))
        segment(a,[(2.5,H),(8.17,H)]);segment(a,[(2.5,B),(8.17,B)])
        label(a,(2.07,M),"10 Ω","right");label(a,(5.70,M),"100 mH","left");label(a,(8.64,M),"100 µF","left")
        for y in [B,H]:node(a,(5.30,y))
        ground(a,5.3,B);label(a,(5.3,3.56),tr("v(0) = +1 V,  iL(0) = 0","v(0) = +1 V,  iL(0) = 0"),size=12)
        label(a,(7.78,M+.40),"+",size=13,color=RUST);label(a,(7.78,M-.42),"−",size=14,color=RUST)
        arrow(a,(4.84,2.37),(4.84,1.83));label(a,(4.39,2.16),"iL",size=12,color=RUST)
    elif n==6:
        source(a,1.26,"ac");label(a,(1.80,M+.12),"13 V","left");label(a,(1.80,M-.23),tr("RMS","hiệu dụng"),"left",size=10)
        resistor(a,(1.26,H),(3.9,H));inductor(a,(3.9,H),(6.34,H));resistor(a,(6.34,H),(8.8,H))
        inductor(a,(8.8,H),(8.8,B));segment(a,[(1.26,B),(8.8,B)])
        label(a,(2.58,3.62),"1 Ω");label(a,(5.12,3.65),"2 mH");label(a,(7.57,3.62),"4 Ω");label(a,(9.19,M),"10 mH","left",size=12)
        node(a,(6.34,H));label(a,(6.34,2.74),"A",size=12)
        node(a,(6.34,B));ground(a,6.34,B)
        label(a,(4.55,1.81),tr("Feeder","Đường dây"),size=12)
        label(a,(7.42,1.81),tr("Load","Tải"),size=12)
        arrow(a,(2.40,2.64),(3.25,2.64));label(a,(2.80,2.32),"I",color=RUST)
    elif n==7:
        source(a,1.25,"ac");label(a,(.74,M),tr("Input","Ngõ vào"),"right",size=12)
        resistor(a,(1.25,H),(4.70,H));resistor(a,(4.70,H),(8.30,H))
        capacitor(a,(4.7,H),(4.7,B));capacitor(a,(8.3,H),(8.3,B));segment(a,[(1.25,B),(8.30,B)])
        for x in [4.70,8.30]:node(a,(x,H))
        node(a,(4.70,B));ground(a,4.70,B)
        label(a,(2.98,3.53),"10 kΩ");label(a,(6.50,3.53),"10 kΩ")
        label(a,(5.15,M),"10 nF","left");label(a,(8.76,M),"10 nF","left")
        label(a,(4.70,3.52),"A");label(a,(8.3,3.60),tr("B, output","B, ngõ ra"),size=12)
    elif n==8:
        source(a,1.0);label(a,(1.50,M),"4 V","left")
        segment(a,[(1,H),(8,H)]);segment(a,[(1,B),(8,B)])
        for x in [3.6,8.0]:
            resistor(a,(x,H),(x,M));resistor(a,(x,M),(x,B));node(a,(x,M))
        node(a,(3.6,H));node(a,(3.6,B));ground(a,3.6,B)
        for x,s,s2 in [(3.6,"R1","R2"),(8.0,"R3","R4")]:
            pos="left" if x==8 else "right";xx=x+.32 if x==8 else x-.32
            label(a,(xx,2.32),s+"  1 kΩ",pos,size=11);label(a,(xx,.76),s2+"  1 kΩ",pos,size=11)
        cx=5.8;r=.34
        segment(a,[(3.6,M),(cx-r,M)]);segment(a,[(cx+r,M),(8,M)])
        a.add_patch(Circle((cx,M),r,fc="white",ec=TEAL,lw=1.8,zorder=3));label(a,(cx,M),"V")
        label(a,(cx-.57,M+.27),"+",color=RUST);label(a,(cx+.57,M+.27),"−",color=RUST)
        label(a,(3.96,M+.26),"A",size=12);label(a,(7.66,M+.26),"B",size=12)
        label(a,(5.80,3.55),tr("Nominal bridge","Mạch cầu danh định"),size=12)
    for ext in ["pdf","svg"]:
        f.savefig(OUT/f"deep{n:02d}-{lang}.{ext}",transparent=True,
                  metadata={"Creator":"Circuit Theory · Kim Phuc Tran"})
    plt.close(f)

if __name__=="__main__":
    for number in range(1,9):
        for language in ["en","vi"]:
            figure(number,language)
