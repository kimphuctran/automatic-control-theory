"""Generate bilingual vector circuit figures for worked problems 9–15."""
from pathlib import Path
import math

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Polygon

INK = "#263d46"
TEAL = "#006c68"
RUST = "#994424"
OUT = Path(__file__).resolve().parents[1]
plt.rcParams.update({
    "font.family": "Liberation Serif", "font.size": 10.5, "mathtext.fontset": "stix",
    "pdf.fonttype": 42, "svg.fonttype": "path", "text.color": INK,
})
def line(ax, *points, color=INK, width=1.35, style="-"):
    x,y = zip(*points)
    ax.plot(x,y,color=color,lw=width,ls=style,solid_capstyle="butt",zorder=1)

def text(ax,x,y,t,align="center",size=10.4,color=INK):
    ax.text(x,y,t,ha=align,va="center",fontsize=size,color=color,zorder=6)

def dot(ax, x, y):
    ax.add_patch(Circle((x,y),.070,facecolor=INK,edgecolor=INK,zorder=7))

def ground(ax,x,y):
    line(ax,(x,y),(x,y-.15))
    for k,w in enumerate((.33,.22,.11)):
        line(ax,(x-w,y-.15-.095*k),(x+w,y-.15-.095*k))

def arrow(ax,p,q,color=RUST):
    ax.annotate("",xy=q,xytext=p,arrowprops={"arrowstyle":"-|>","color":color,"lw":1.25,"shrinkA":0,"shrinkB":0})

def res(ax,p,q,lab=None,labpos=None,align="center",color=TEAL):
    dx=q[0]-p[0];dy=q[1]-p[1];L=math.hypot(dx,dy);ux,uy=dx/L,dy/L
    cx,cy=(p[0]+q[0])/2,(p[1]+q[1])/2
    body=min(.63,L*.29);half=.13
    a=(cx-ux*body,cy-uy*body);b=(cx+ux*body,cy+uy*body)
    line(ax,p,a);line(ax,b,q)
    nx,ny=-uy*half,ux*half
    poly=[(a[0]+nx,a[1]+ny),(b[0]+nx,b[1]+ny),(b[0]-nx,b[1]-ny),(a[0]-nx,a[1]-ny)]
    ax.add_patch(Polygon(poly,closed=True,facecolor="white",edgecolor=color,lw=1.45,zorder=2))
    if lab: text(ax,*labpos,lab,align=align)

def cap(ax,x,bottom,top):
    c=(top+bottom)/2
    line(ax,(x,top),(x,c+.10));line(ax,(x,c-.1),(x,bottom))
    line(ax,(x-.35,c+.10),(x+.35,c+.10),color=TEAL,width=1.7)
    line(ax,(x-.35,c-.10),(x+.35,c-.10),color=TEAL,width=1.7)

def circle_element(ax,x,bottom,top,kind,label="",labelpos=None):
    c=(bottom+top)/2;r=.44
    line(ax,(x,bottom),(x,c-r));line(ax,(x,c+r),(x,top))
    ax.add_patch(Circle((x,c),r,facecolor="white",edgecolor=INK,lw=1.3,zorder=2))
    if kind=="Vsrc":
        text(ax,x,c+.16,"+",size=10);text(ax,x,c-.16,"−",size=10)
    elif kind=="I":
        arrow(ax,(x,c-.26),(x,c+.26),color=TEAL)
    else:
        text(ax,x,c,"V",size=11,color=TEAL)
    if label: text(ax,*labelpos,label)

def base():
    fig,ax=plt.subplots(figsize=(6,2.52))
    ax.set_aspect("equal");ax.axis("off");ax.set_xlim(0,12.3);ax.set_ylim(-.12,5.05)
    fig.subplots_adjust(0.01,.01,.99,.99)
    return fig,ax

def fig9(a,vi):
    y0,y1=.75,3.54
    circle_element(a,2.0,y0,y1,"Vsrc")
    circle_element(a,10.05,y0,y1,"Vsrc")
    text(a,1.35,2.11,"6 V",align="right");text(a,10.75,2.11,"3 V",align="left")
    res(a,(2,y1),(6.0,y1),"1 kΩ",(4.0,4.0))
    res(a,(6.0,y1),(10.05,y1),"1 kΩ",(8.,4.0))
    res(a,(6,y1),(6,y0),"R = 1 kΩ",(6.43,2.12),align="left")
    line(a,(2,y0),(10.05,y0));dot(a,6,y1);dot(a,6,y0);ground(a,6,y0)
    text(a,2,4.33,"A");text(a,10.05,4.33,"B");text(a,6.0,4.03,"v",color=RUST)

def fig10(a,vi):
    b,t=.75,3.6
    circle_element(a,1.85,b,t,"Vsrc");text(a,1.2,2.15,"4 V",align="right")
    res(a,(1.85,t),(6.25,t),"2 kΩ",(4.1,4.08))
    cap(a,6.25,b,t);text(a,6.78,2.16,"C = ?",align="left")
    line(a,(6.25,t),(9.0,t));line(a,(1.85,b),(9.0,b))
    res(a,(9.,t),(9.,b),r"$R_x$ = ?",(9.43,2.16),align="left")
    ground(a,6.25,b);dot(a,6.25,b);dot(a,6.25,t)
    text(a,7.53,4.10,"v(t)",color=RUST)
    text(a,1.85,4.45,"Bước lý tưởng" if vi else "Ideal step")

def fig11(a,vi):
    b,t=.72,3.60
    circle_element(a,1.6,b,t,"Vsrc");text(a,.95,2.13,"3 V",align="right")
    res(a,(1.6,t),(5.12,t),r"$R_s$ = 100 Ω",(3.43,4.09))
    res(a,(5.12,t),(9.05,t),"R = ?",(7.05,4.09))
    cap(a,9.05,b,t);text(a,9.66,2.13,"C = ?",align="left")
    line(a,(9.05,b),(1.6,b));ground(a,5.12,b)
    dot(a,1.85,t);dot(a,4.92,t)
    line(a,(1.85,t),(1.85,2.76),(2.93,2.76));line(a,(3.81,2.76),(4.92,2.76),(4.92,t))
    a.add_patch(Circle((3.37,2.76),.44,facecolor="white",edgecolor=INK,lw=1.3,zorder=2));text(a,3.37,2.76,"V",color=TEAL)
    text(a,2.68,2.43,"+",size=10);text(a,4.04,2.43,"−",size=10)
    text(a,3.40,1.83,r"$v_s(0^+)$ = 0,300 V" if vi else r"$v_s(0^+)$ = 0.300 V",size=9.6)
    dot(a,9.05,t);text(a,9.61,3.65,r"$v_C(t)$",align="left",color=RUST)

def fig12(a,vi):
    b,t=.71,3.6
    circle_element(a,2.15,b,t,"Vsrc");text(a,1.55,2.16,"5,000 V" if vi else "5.000 V",align="right")
    res(a,(2.15,t),(6.05,t),"10 kΩ ± 1%",(4.10,4.07))
    res(a,(6.05,t),(6.05,b),r"$R_x$",(5.58,2.14),align="right")
    line(a,(6.05,t),(8.88,t));circle_element(a,8.88,b,t,"meter")
    line(a,(2.15,b),(8.88,b));ground(a,6.05,b);dot(a,6.05,b);dot(a,6.05,t)
    text(a,7.50,4.06,"v",color=RUST)
    text(a,9.47,2.43,"2,500 V" if vi else "2.500 V",align="left")
    text(a,9.47,1.94,"± 10 mV",align="left")

def fig13(a,vi):
    p=(4.8,1.05);q=(4.8,3.2);r=(7.1,2.13)
    a.add_patch(Polygon([p,q,r],closed=True,edgecolor=INK,facecolor="white",lw=1.5,zorder=2))
    text(a,5.07,2.71,"−",size=13);text(a,5.07,1.52,"+",size=13)
    circle_element(a,2.2,.65,2.73,"I");ground(a,2.2,.65)
    text(a,1.57,1.62,r"$I_{ph}$",align="right",color=RUST)
    line(a,(2.2,2.73),(4.8,2.73));line(a,(3.90,1.52),(4.8,1.52))
    text(a,3.76,1.52,"2,5 V" if vi else "2.5 V",align="right")
    line(a,(3.56,2.73),(3.56,4.03));res(a,(3.56,4.03),(8.22,4.03),"100 kΩ",(5.89,4.52))
    line(a,(8.22,4.03),(8.22,2.13));line(a,(7.1,2.13),(9.65,2.13));dot(a,8.22,2.13);dot(a,3.56,2.73)
    text(a,9.82,2.13,r"$v_o$",align="left",color=RUST);text(a,7.09,.77,"Khuếch đại thuật toán lý tưởng" if vi else "Ideal op-amp")

def fig14(a,vi):
    nodes=[(4.30,4.13),(7.3,4.13),(4.3,.91),(7.3,.91)]
    for i,(u,v,x,y) in enumerate([(0,1,5.8,4.52),(0,2,3.80,2.51),(1,3,7.75,2.51),(2,3,5.8,.47),(1,2,6.20,2.15)],1):
        res(a,nodes[u],nodes[v],"R"+str(i),(x,y))
    l=2.14;line(a,nodes[0],(l,4.13));circle_element(a,l,.91,4.13,"I")
    line(a,(l,.91),(l,.18),(7.3,.18),nodes[3])
    text(a,l-.52,2.52,"I",align="right");text(a,l-.50,2.02,"1 A",align="right",size=9.4)
    line(a,nodes[1],(9.05,4.13));line(a,nodes[3],(9.05,.91))
    res(a,(9.05,4.13),(9.05,.91),"",(0,0),color=RUST)
    text(a,9.45,2.69,"10 Ω",align="left",color=RUST);text(a,9.45,2.22,"± 20%",align="left",color=RUST)
    for (x,y),lab,delta in zip(nodes,range(4),[(-.21,.34),(.21,.34),(-.21,-.27),(.24,-.27)]):
        dot(a,x,y);text(a,x+delta[0],y+delta[1],str(lab),size=9.3)
    # Node 3 is the electrical reference, the service port is between 0 and 3.
    ground(a,8.62,.91)

def fig15(a,vi):
    b,t=.72,4.00
    circle_element(a,1.8,b,t,"I");text(a,1.24,2.36,"20 mA",align="right",size=9.6)
    res(a,(1.8,t),(6.0,t),"10 mΩ",(3.90,4.48))
    res(a,(1.8,b),(6,b),"10 mΩ",(3.90,.32))
    res(a,(6,t),(6,b),"R",(5.55,2.34),align="right")
    line(a,(6.,t),(9.15,t));circle_element(a,9.15,b,t,"meter");line(a,(6.,b),(9.15,b))
    dot(a,6,t);dot(a,6,b);text(a,9.75,2.37,r"$V_K$",align="left",color=RUST)
    text(a,7.58,4.42,"Dây đo áp" if vi else "Sense lead",size=9.6)
    text(a,7.58,.33,"Dây đo áp" if vi else "Sense lead",size=9.6)

def main():
    for num, draw in enumerate((fig9,fig10,fig11,fig12,fig13,fig14,fig15),9):
        for lang in ("en","vi"):
            fig,ax=base()
            draw(ax,lang=="vi")
            name=f"deep{num:02d}-{lang}"
            for ext in ("svg","pdf"):
                fig.savefig(OUT/(name+"."+ext),transparent=True,metadata={"Creator":"Kim Phuc Tran · Circuit Theory"})
            plt.close(fig)
if __name__=="__main__":
    main()
