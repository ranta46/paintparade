import cairocffi as cairo, math
W,H=1600,1000
s=cairo.ImageSurface(cairo.FORMAT_RGB24,W,H);c=cairo.Context(s)
g=cairo.LinearGradient(0,0,0,H);g.add_color_stop_rgb(0,1,.93,.85);g.add_color_stop_rgb(1,1,.78,.62);c.set_source(g);c.paint()
INK=(.227,.137,.251)
def rr(x,y,w,h,r):
    c.new_sub_path();c.arc(x+w-r,y+r,r,-math.pi/2,0);c.arc(x+w-r,y+h-r,r,0,math.pi/2);c.arc(x+r,y+h-r,r,math.pi/2,math.pi);c.arc(x+r,y+r,r,math.pi,1.5*math.pi);c.close_path()
def plink(cx,cy,R,mood='hype'):
    # shadow
    c.save();c.translate(cx,cy+R*1.02);c.scale(1,.18);c.set_source_rgba(0,0,0,.18);c.arc(0,0,R*.95,0,7);c.fill();c.restore()
    # drip body: blob with paint drips at bottom
    c.new_path();c.move_to(cx-R,cy)
    c.curve_to(cx-R,cy-R*1.15,cx+R,cy-R*1.15,cx+R,cy)
    c.curve_to(cx+R,cy+R*.6,cx+R*.75,cy+R*.95,cx+R*.5,cy+R*.95)
    c.curve_to(cx+R*.42,cy+R*1.25,cx+R*.22,cy+R*1.25,cx+R*.18,cy+R*.95)
    c.curve_to(cx,cy+R*1.0,cx-R*.2,cy+R*.98,cx-R*.35,cy+R*.95)
    c.curve_to(cx-R*.42,cy+R*1.12,cx-R*.62,cy+R*1.12,cx-R*.66,cy+R*.9)
    c.curve_to(cx-R*.9,cy+R*.75,cx-R,cy+R*.45,cx-R,cy);c.close_path()
    gr=cairo.LinearGradient(cx-R,cy-R,cx+R,cy+R)  # rainbow paint body
    for i,col in enumerate([(1,.48,.78),(1,.30,.37),(1,.62,.11),(1,.82,.25),(.24,.81,.43),(.23,.53,1)]):gr.add_color_stop_rgb(i/5,*col)
    c.set_source(gr);c.fill_preserve();c.set_source_rgb(*INK);c.set_line_width(R*.06);c.stroke()
    # gloss
    c.set_source_rgba(1,1,1,.45);c.save();c.translate(cx-R*.45,cy-R*.55);c.rotate(-.5);c.scale(1,.55);c.arc(0,0,R*.22,0,7);c.fill();c.restore()
    # eyes
    for dx in (-.33,.33):
        c.set_source_rgb(1,1,1);c.save();c.translate(cx+dx*R,cy-R*.18);c.scale(1,1.15);c.arc(0,0,R*.2,0,7);c.restore();c.fill_preserve();c.set_source_rgb(*INK);c.set_line_width(R*.035);c.stroke()
        c.set_source_rgb(*INK);c.arc(cx+dx*R+R*.04,cy-R*.15,R*.1,0,7);c.fill()
        c.set_source_rgb(1,1,1);c.arc(cx+dx*R+R*.08,cy-R*.2,R*.035,0,7);c.fill()
    # mouth
    c.set_source_rgb(*INK)
    if mood=='hype':
        c.move_to(cx-R*.22,cy+R*.12);c.curve_to(cx-R*.18,cy+R*.5,cx+R*.18,cy+R*.5,cx+R*.22,cy+R*.12);c.close_path();c.fill()
        c.set_source_rgb(1,.45,.5);c.arc(cx,cy+R*.36,R*.09,0,math.pi);c.fill()
    else:
        c.set_line_width(R*.05);c.arc(cx,cy+R*.12,R*.16,.3,math.pi-.3);c.stroke()
    # cheeks
    c.set_source_rgba(1,.4,.5,.45)
    for dx in (-.58,.58): c.save();c.translate(cx+dx*R,cy+R*.1);c.scale(1,.6);c.arc(0,0,R*.11,0,7);c.restore();c.fill()
    # drum-major hat (tall shako) with pixel plume
    hx,hy=cx+R*.12,cy-R*.78
    c.save();c.translate(hx,hy);c.rotate(.18)
    c.set_source_rgb(.29,.27,.38);rr(-R*.32,-R*.55,R*.64,R*.6,R*.08);c.fill_preserve();c.set_source_rgb(*INK);c.set_line_width(R*.04);c.stroke()
    c.set_source_rgb(1,.82,.25);c.rectangle(-R*.32,-R*.05,R*.64,R*.1);c.fill()
    c.set_source_rgb(1,.82,.25);c.arc(0,-R*.28,R*.08,0,7);c.fill()
    cols=[(1,.3,.37),(1,.62,.11),(1,.82,.25),(.24,.81,.43),(.23,.53,1)]
    for i,col in enumerate(cols):
        c.set_source_rgb(*col);q=R*.12;c.rectangle(-q/2+(i-2)*q*.35,-R*.55-q*(i%2+1)-q*.2*i,q,q);c.fill()
    c.restore()
    # arms + paintbrush baton
    c.set_source_rgb(*INK);c.set_line_width(R*.07);c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.move_to(cx+R*.92,cy+R*.1);c.line_to(cx+R*1.25,cy-R*.35);c.stroke()
    c.set_source_rgb(.55,.36,.2);c.set_line_width(R*.08);c.move_to(cx+R*1.25,cy-R*.35);c.line_to(cx+R*1.45,cy-R*.95);c.stroke()
    c.set_source_rgb(1,.3,.37);c.arc(cx+R*1.48,cy-R*1.02,R*.1,0,7);c.fill()
    c.set_source_rgb(*INK);c.set_line_width(R*.07);c.move_to(cx-R*.92,cy+R*.15);c.line_to(cx-R*1.2,cy+R*.45);c.stroke()
plink(600,560,250,'hype')
# right: phone frame mock (gameplay + Plink commentating in corner + in-game)
fx,fy,fw,fh=1080,90,400,800
c.set_source_rgb(*INK);rr(fx-14,fy-14,fw+28,fh+28,40);c.fill()
c.set_source_rgb(1,.89,.78);rr(fx,fy,fw,fh,28);c.fill()
c.set_source_rgb(.29,.27,.38);rr(fx+20,fy+110,fw-40,fw-40,18);c.fill()
import random;random.seed(2)
cell=(fw-80)/12
for r in range(12):
    for k in range(12):
        if random.random()<.55:
            col=[(1,.3,.37),(1,.62,.11),(1,.82,.25),(.24,.81,.43),(.23,.53,1),(1,.48,.78)][(r//2)%6]
            c.set_source_rgb(*col);c.rectangle(fx+40+k*cell,fy+130+r*cell,cell*.86,cell*.86);c.fill()
plink(fx+fw-95,fy+fh-130,62,'hype')   # commentator corner
c.set_source_rgb(1,1,1);rr(fx+28,fy+fh-215,230,64,18);c.fill()
c.select_font_face('Fredoka',0,1);c.set_font_size(30);c.set_source_rgb(*INK);c.move_to(fx+46,fy+fh-172);c.show_text('POP IT!!')
c.set_font_size(88);c.move_to(60,120);c.text_path('Plink');c.set_source_rgb(*INK);c.set_line_width(14);c.set_line_join(1);c.stroke_preserve();c.set_source_rgb(1,.82,.3);c.fill()
c.set_font_size(30);c.set_source_rgb(*INK);c.move_to(66,165);c.show_text('Paint Parade leader')
s.write_to_png('plink_v1.png')
