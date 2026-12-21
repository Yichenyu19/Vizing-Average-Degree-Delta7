"""生成支持浅色和深色背景的数学插图，运行时只使用 Python 标准库。"""
from html import escape
from math import cos, sin, tau
from pathlib import Path
import sys

OUT = Path(__file__).resolve().parents[1] / "assets"
SERIF = "Georgia, 'Times New Roman', serif"
SANS = "Arial, Helvetica, sans-serif"
data = {}


def pt(x, y):
    return f"{x:.2f},{y:.2f}"


def polar(cx, cy, radius, t):
    return cx + radius * cos(t), cy + radius * sin(t)


def start(title, height=336):
    global a
    a = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 {height}" role="img">',
         f'<title>{escape(title)}</title>', f'<rect width="1200" height="{height}" rx="14" fill="{bg}"/>']


def finish(name):
    data[name + ("-dark" if dark else "") + ".svg"] = "\n".join(a + ["</svg>"]) + "\n"


def path(d, color, w=1, opacity=1, fill="none", extra=""):
    a.append(f'<path d="{d}" fill="{fill}" stroke="{color}" stroke-width="{w}" '
             f'opacity="{opacity}" stroke-linecap="round" stroke-linejoin="round"{extra}/>')


def line(x, y, u, v, c, w=1, op=1):
    path(f"M{pt(x,y)} L{pt(u,v)}", c, w, op)


def circle(x, y, r, c, edge="none", w=1, op=1):
    a.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{r}" fill="{c}" stroke="{edge}" '
             f'stroke-width="{w}" opacity="{op}"/>')


def label(x, y, s, size, c, family=SANS, anchor="middle", space=0, style="normal", weight=400):
    a.append(f'<text x="{x}" y="{y}" fill="{c}" font-family="{family}" font-size="{size}" '
             f'font-weight="{weight}" font-style="{style}" text-anchor="{anchor}" '
             f'letter-spacing="{space}">{escape(str(s))}</text>')


def cover(title, sub):
    start(title + " · Zhen Wang", 360)
    for i in range(27):
        for j in range(9):
            circle(586 + i*23, 23+j*39, 1.1, ink, op=.14)
    for i in range(4):
        line(62+i*12, 57, 62+i*12, 81-i*4, (teal, teal, gold, ink)[i], 5)
    label(128, 77, "ZHEN WANG", 23, teal, anchor="start", space=5, weight=700)
    label(54, 205, title, 96, ink, SERIF, "start", -3, "italic")
    line(62, 249, 127, 249, gold, 4)
    label(62, 304, sub, 23, ink, anchor="start", space=3)


def theme(night):
    global bg, ink, teal, gold, muted, dark
    dark = night
    bg, ink, teal, gold, muted = (
        ("#0c2035", "#fff6df", "#64dfcf", "#ffc263", "#abbed1") if dark
        else ("#f4f5ef", "#102d49", "#007369", "#ad5807", "#465f75")
    )


def save():
    for key, content in data.items():
        target = OUT / key
        if "--check" in sys.argv:
            if target.read_bytes() != content.encode("utf-8"):
                raise ValueError(f"Stale figure: {key}")
        else:
            target.write_text(content, encoding="utf-8", newline="\n")
    print("Figures:", len(data))

def complete_graph():
    # 左右两部各七点。边 u_i v_j 用 j-i 模七着色，每点的七条边颜色互异。
    cover("Vizing", "EDGE COLOURING   /   Δ = 7")
    cx,cy=887,180
    palette=([teal,gold,"#c89dff","#ff8799","#73b8ff","#c1db72","#f9ede0"] if dark
             else [teal,gold,"#7940a6","#bb3857","#336bd4","#748925","#243f5d"])
    pos=[polar(cx,cy,150,k*tau/14-tau/4) for k in range(14)]
    for r in [69,98,130,150,165,187,211,239,271]:
        circle(cx,cy,r,"none",teal,1,.21)
    for i in range(70):
        t=tau*i/70-tau/4
        line(*polar(cx,cy,167,t),*polar(cx,cy,176 if i%5==0 else 170,t),teal,1.8,.72)
    for i in range(7):
        assert {(j-i)%7 for j in range(7)}==set(range(7))
        for j in range(7):
            color=palette[(j-i)%7]
            x,y=pos[i*2]
            u,v=pos[j*2+1]
            path(f"M{pt(x,y)} Q{pt((x+u)/2+(v-y)*.13,(y+v)/2-(u-x)*.13)} {pt(u,v)}", color, 3,.94)
    for k,(x,y) in enumerate(pos):
        circle(x,y,8,ink if k%2 else bg,ink,2.5)
    for j,c in enumerate(palette):
        circle(452+29*j,181,7,c)
    finish("cover")


def path_swap():
    # 一条孤立路径上的二色互换。
    start("Alternating path on five vertices before and after a colour swap",282)
    for side in [0,1]:
        for i in range(4):
            x=65+side*642+106*i
            y=175-76*(i%2)
            c=[teal,gold][(i+side)%2]
            line(x,y,x+106,274-y,c,9)
            label(x+53,110 if i%2 else 183,["α","β"][(i+side)%2],34,c,SERIF)
        for i in range(5):
            x=65+side*642+106*i
            y=175-76*(i%2)
            circle(x,y,13,bg,ink,4)
            label(x,y+(-35 if i%2 else 53),["v₀","v₁","v₂","v₃","v₄"][i],30,ink,SERIF)
    path("M550,142 H646 l-22,-22 M646,142 l-22,22",ink,4)
    finish("swap")


if __name__ == "__main__":
    for night in (False,True):
        theme(night)
        complete_graph()
        path_swap()
    save()
