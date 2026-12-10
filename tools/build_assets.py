import math, os, shutil, subprocess, random
from PIL import Image, ImageDraw, ImageFont, ImageFilter
F=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','fonts')+'/'
OUT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','assets')+'/'
FF='ffmpeg'
BG=(17,19,17); SURF=(23,26,23); LINE=(42,47,42); LIME=(214,251,38); WARM=(244,245,240); MIST=(154,163,154); DIM=(30,35,30)
UP='/mnt/user-data/uploads/Varino_logo.png'
logo=Image.open(UP).convert('RGBA').crop((80,180,2073,692))
logo.resize((600,int(600*logo.height/logo.width)),Image.LANCZOS).save(OUT+'varnio-logo.png')

def brico(sz,wght=800,opsz=96):
    f=ImageFont.truetype(F+'Bricolage.ttf',int(sz)); f.set_variation_by_axes([opsz,wght,100]); return f
def mono(sz,w='Regular'): return ImageFont.truetype(F+f'DMMono-{w}.ttf',int(sz))
def ease(t): t=max(0,min(1,t)); return t*t*(3-2*t)
def prog(f,a,b): return ease((f-a)/(b-a))
def lin(f,a,b): return max(0,min(1,(f-a)/(b-a)))
def encode(framedir,name,fps,hold=0,loop=0,colors=128,dither='bayer:bayer_scale=4'):
    vf=(f"tpad=stop_mode=clone:stop_duration={hold}," if hold else '')+f"split[a][b];[a]palettegen=max_colors={colors}:stats_mode=diff[p];[b][p]paletteuse=dither={dither}:diff_mode=rectangle"
    subprocess.run([FF,'-y','-loglevel','error','-framerate',str(fps),'-i',framedir+'/f_%03d.png','-vf',vf,'-loop',str(loop),OUT+name],check=True)

# ===================== HERO =====================
W,H=600,650
def poly_len(p): return [math.dist(p[i],p[i+1]) for i in range(len(p)-1)]
def poly_at(p,d):
    ls=poly_len(p)
    for i,l in enumerate(ls):
        if d<=l or i==len(ls)-1:
            t=0 if l==0 else min(1,d/l); return (p[i][0]+(p[i+1][0]-p[i][0])*t,p[i][1]+(p[i+1][1]-p[i][1])*t)
        d-=l
def poly_part(p,frac):
    tot=sum(poly_len(p)); target=tot*frac; out=[p[0]]; d=target
    for i,l in enumerate(poly_len(p)):
        if d>=l: out.append(p[i+1]); d-=l
        else:
            t=d/l if l else 0; out.append((p[i][0]+(p[i+1][0]-p[i][0])*t,p[i][1]+(p[i+1][1]-p[i][1])*t)); break
    return out

names=['Google Cloud','Atlassian','OpenAI','Snowflake','monday.com']
CHIP_Y=[104,154,204,254,304]; TGT=[168,184,200,216,232]; ENGX=220
fchip_cache={}
def geom(S):
    fc=brico(16*S,600,14); chips=[]; traces=[]
    d=ImageDraw.Draw(Image.new('RGB',(4,4)))
    xa=[8,20,12,24,10]; xb=[196,188,200,184,192]; jog=[0,9,-11,-9,0]
    for i,n in enumerate(names):
        w=d.textlength(n,font=fc)/S+36; x0=18; chips.append((n,x0,CHIP_Y[i],w))
        y=CHIP_Y[i]; yt=TGT[i]; xr=x0+w; a=xr+xa[i]; dy=yt-y; d1=0.6*dy+jog[i]
        traces.append([(xr,y),(a,y),(a+12,y+d1),(xb[i],y+d1),(xb[i]+12,yt),(ENGX,yt)])
    return fc,chips,traces
ENG=[(220,135),(356,135),(380,159),(380,241),(356,265),(220,265),(220,135)]
INNER=[(236,150),(350,150),(364,164),(364,236),(350,250),(236,250)]

def base_image(S):
    im=Image.new('RGB',(W*S,H*S),BG); d=ImageDraw.Draw(im)
    gc=(22,26,21)
    for x in range(0,W+1,40): d.line([x*S,0,x*S,H*S],fill=gc,width=S)
    for y in range(0,H+1,40): d.line([0,y*S,W*S,y*S],fill=gc,width=S)
    # loader-style kinked background traces (headline zone)
    bt=[[(0,392),(210,392),(226,400),(430,400),(446,388),(600,388)],
        [(0,404),(120,404),(136,412),(380,412),(396,402),(600,402)],
        [(0,622),(160,622),(176,614),(420,614),(436,624),(600,624)]]
    for t in bt: d.line([(x*S,y*S) for x,y in t],fill=(26,31,26),width=S)
    # vignette
    v=Image.new('L',(W*S,H*S),0); vd=ImageDraw.Draw(v)
    vd.ellipse([-W*S*.25,-H*S*.1,W*S*1.25,H*S*1.1],fill=255); v=v.filter(ImageFilter.GaussianBlur(S*90))
    dark=Image.new('RGB',im.size,(14,16,14)); im=Image.composite(im,dark,v)
    return im.convert('RGBA')

def make_renderer(S):
    base=base_image(S); fc,chips,traces=geom(S)
    fl=mono(10.5*S,'Medium'); fhead=brico(56*S,800,96); fm=mono(11*S,'Medium'); fs=mono(9.5*S)
    lg=logo.resize((int(130*S),int(130*S*logo.height/logo.width)),Image.LANCZOS)
    glow=Image.new('RGBA',base.size,(0,0,0,0)); gd=ImageDraw.Draw(glow)
    gd.ellipse([260*S,150*S,340*S,250*S],fill=LIME+(60,)); glow=glow.filter(ImageFilter.GaussianBlur(S*38))
    out_line=[(380,200),(556,200)]
    sc=lambda p:(p[0]*S,p[1]*S)
    def pl(d,pts,col,w=1): d.line([sc(p) for p in pts],fill=col,width=max(1,int(w*S)),joint='curve')
    def dot(d,p,r,col): d.ellipse([ (p[0]-r)*S,(p[1]-r)*S,(p[0]+r)*S,(p[1]+r)*S],fill=col)
    def render(f):
        img=base.copy(); a_glow=prog(f,36,54)
        g=glow.copy(); g.putalpha(g.getchannel('A').point(lambda v:int(v*a_glow))); img.alpha_composite(g)
        ov=Image.new('RGBA',img.size,(0,0,0,0)); d=ImageDraw.Draw(ov)
        # header
        ha=prog(f,0,8)
        dot(d,(22,31),3,LIME+(int(255*ha),))
        d.text((34*S,31*S),'ECOSYSTEM ANNOUNCEMENT',font=fl,fill=MIST+(int(255*ha),),anchor='lm')
        d.text((582*S,31*S),'2026',font=fl,fill=LIME+(int(255*ha),),anchor='rm')
        # stage labels
        for (t,x,anc,st) in [('01 / INPUT',18,'la',2),('02 / TRANSFORM',220,'la',32),('03 / OUTCOME',400,'la',48)]:
            a=prog(f,st,st+8); d.text((x*S,66*S),t,font=fs,fill=MIST+(int(255*a),),anchor='ls')
        # traces
        for i,tr in enumerate(traces):
            t0=14+4*i; p=lin(f,t0,t0+18)
            if p>0:
                part=poly_part(tr,p); pl(d,part,LIME+(150,),1.2)
                if p<1: dot(d,part[-1],3,LIME+(255,))
            elif False: pass
            if p>=1:
                L=sum(poly_len(tr)); u=((f-t0-18)*0.042+i*0.21)%1.25
                for k in range(4):
                    uu=u-k*0.035
                    if 0<=uu<=1:
                        q=poly_at(tr,uu*L); dot(d,q,max(.8,3.0-k*.7),LIME+(255-k*60,))
        # chips
        for i,(n,x0,y,w) in enumerate(chips):
            st=6+3*i; a=prog(f,st,st+6)
            if a<=0: continue
            off=(1-a)*14; flash=max(0,1-(f-st-6)/10) if f>st+6 else 1
            box=[(x0-off)*S,(y-17)*S,(x0+w-off)*S,(y+17)*S]
            d.rounded_rectangle(box,radius=17*S,fill=SURF+(int(255*a),),outline=(int(42+(214-42)*flash),int(47+(251-47)*flash),int(42+(38-42)*flash),int(255*a)),width=S)
            dot(d,(x0-off+15,y),3,LIME+(int(255*a),))
            d.text(((x0-off+27)*S,y*S),n,font=fc,fill=WARM+(int(255*a),),anchor='lm')
        # engine
        pe=lin(f,34,48)
        if pe>0:
            pl(d,poly_part(ENG,ease(pe)),LIME+(255,),1.6)
        fa=prog(f,40,52)
        if fa>0:
            fill=Image.new('RGBA',img.size,(0,0,0,0)); fd=ImageDraw.Draw(fill)
            fd.polygon([sc(p) for p in ENG[:-1]],fill=(20,24,18,int(210*fa))); img.alpha_composite(fill)
            d=ImageDraw.Draw(ov); 
        da=prog(f,44,54)
        if da>0:
            pl(d,INNER+[INNER[0]],(70,82,52,int(255*da)),1)
            for (x,y) in [(228,143),(372,257)]:
                d.rectangle([(x-2.5)*S,(y-2.5)*S,(x+2.5)*S,(y+2.5)*S],fill=LIME+(int(255*da),))
        # output
        po=lin(f,50,62)
        pl(d,[(380,212),(556,212)],(36,42,36,255),1)
        if po>0:
            part=poly_part(out_line,po); pl(d,part,LIME+(255,),2.2)
            if po<1: dot(d,part[-1],3.5,LIME+(255,))
        ta=prog(f,62,68)
        if ta>0:
            d.rectangle([556*S,191*S,568*S,209*S],fill=LIME+(int(255*ta),))
            dot(d,(406,232),3,LIME+(int(255*ta),)); d.text((416*S,232*S),'ALIGNED',font=fs,fill=LIME+(int(255*ta),),anchor='lm')
        if po>=1:
            u=((f-62)*0.05)%1.3
            for k in range(5):
                uu=u-k*0.03
                if 0<=uu<=1:
                    q=poly_at(out_line,uu*176); dot(d,q,max(1,3.4-k*.6),(255,255,255,255-k*40) if k==0 else LIME+(255-k*40,))
        # rail
        pr=lin(f,14,64); y=352
        d.line([18*S,y*S,582*S,y*S],fill=LINE+(255,),width=S)
        if pr>0:
            d.line([18*S,y*S,(18+564*ease(pr))*S,y*S],fill=LIME+(255,),width=2*S); dot(d,(18+564*ease(pr),y),3.5,LIME+(255,))
        la=prog(f,14,22)
        d.text((18*S,370*S),'COMPLEXITY',font=fs,fill=MIST+(int(255*la),),anchor='ls')
        d.text((582*S,370*S),'CLARITY',font=fs,fill=LIME+(int(255*la),),anchor='rs')
        # headline
        for i,(t,c) in enumerate([('Five Ecosystems.',WARM),('One Vision.',WARM),('A Bigger Future.',LIME)]):
            st=66+6*i; a=prog(f,st,st+8); off=(1-a)*16
            d.text((26*S,(398+i*64+off)*S),t,font=fhead,fill=c+(int(255*a),),anchor='la')
        ta=prog(f,86,92)
        d.rectangle([28*S,620*S,34*S,626*S],fill=LIME+(int(255*ta),))
        d.text((44*S,623*S),'COMPLEXITY, CLARIFIED',font=fm,fill=MIST+(int(255*ta),),anchor='lm')
        img.alpha_composite(ov)
        # logo
        lf=prog(f,42,54)
        if lf>0:
            s=0.9+0.1*lf; l=lg.resize((int(lg.width*s),int(lg.height*s)),Image.LANCZOS)
            l.putalpha(l.getchannel('A').point(lambda v:int(v*lf)))
            img.alpha_composite(l,(int(300*S-l.width/2),int(200*S-l.height/2)))
        return img.convert('RGB')
    return render

TOTAL=96
if True:
    r3=make_renderer(3); fin=r3(TOTAL-1); fin.save(OUT+'hero-static.png',optimize=True)
    r2=make_renderer(2); d='/tmp/hf'; shutil.rmtree(d,ignore_errors=True); os.makedirs(d)
    for f in range(TOTAL): r2(f).resize((720,780),Image.LANCZOS).save(f'{d}/f_{f+1:03d}.png')
    encode(d,'hero-animation.gif',12.5,hold=4,loop=2,colors=160)

# ===================== SCROLL CUE =====================
d='/tmp/cf'; shutil.rmtree(d,ignore_errors=True); os.makedirs(d)
for k in range(14):
    s=4; im=Image.new('RGB',(60*s,48*s),BG); dr=ImageDraw.Draw(im)
    for j in range(3):
        ph=(k/14-j*0.16)%1; a=max(0,math.sin(ph*math.pi)); c=tuple(int(BG[i]+(LIME[i]-BG[i])*(0.15+0.85*a)) for i in range(3))
        y=(8+j*11)*s; dr.line([(19*s,y),(30*s,y+8*s),(41*s,y)],fill=c,width=int(2.4*s),joint='curve')
    im.resize((120,96),Image.LANCZOS).save(f'{d}/f_{k+1:03d}.png')
encode(d,'scroll-cue.gif',12,colors=32,dither='none')

# ===================== KINKED SIGNAL DIVIDER =====================
d='/tmp/sf'; shutil.rmtree(d,ignore_errors=True); os.makedirs(d)
pts=[(0,20),(150,20),(166,12),(330,12),(346,24),(470,24),(486,16),(544,16)]
for k in range(30):
    s=3; im=Image.new('RGB',(544*s,36*s),BG); dr=ImageDraw.Draw(im)
    dr.line([(x*s,y*s) for x,y in pts],fill=LINE,width=s)
    u=k/30*1.35; L=sum(poly_len(pts))
    for j in range(14):
        uu=u-j*0.012
        if 0<=uu<=1:
            q=poly_at(pts,uu*L); c=tuple(int(BG[i]+(LIME[i]-BG[i])*(1-j/14)) for i in range(3)); r=(3.2-j*.15)*s
            dr.ellipse([q[0]*s-r,q[1]*s-r,q[0]*s+r,q[1]*s+r],fill=c)
    im.resize((1088,72),Image.LANCZOS).save(f'{d}/f_{k+1:03d}.png')
encode(d,'signal-line.gif',15,colors=32,dither='none')

# ===================== V3 PROGRESS =====================
d='/tmp/vf'; shutil.rmtree(d,ignore_errors=True); os.makedirs(d)
def v3(k,n=34,S=2):
    w,h=544,96; im=Image.new('RGB',(w*S,h*S),SURF); dr=ImageDraw.Draw(im)
    p=ease(k/(n-8)) if k<n-8 else 1.0
    fm=mono(11.5*S,'Medium'); fs=mono(10*S)
    dr.ellipse([0,13*S,7*S,20*S],fill=LIME); dr.text((16*S,17*S),'VARNIO V3',font=fm,fill=WARM,anchor='lm')
    dr.text((w*S,17*S),'IN PROGRESS',font=fm,fill=MIST,anchor='rm')
    y=50*S; dr.line([0,y,w*S,y],fill=LINE,width=2*S)
    for t in (0,.5,1): dr.line([t*(w*S-2),y-5*S,t*(w*S-2),y+5*S],fill=LINE,width=2*S)
    if p>0:
        x=int(p*(w*S-2)); dr.line([0,y,x,y],fill=LIME,width=3*S); dr.ellipse([x-5*S,y-5*S,x+5*S,y+5*S],fill=LIME)
    for i,l in enumerate(['ECOSYSTEM SHOWCASE','CAREERS','LAUNCH: END DEC 2026']):
        xx=[0,w/2,w][i]*S; an=['la','ma','ra'][i]; on=p>[0.04,0.5,0.97][i]
        dr.text((xx,72*S),l,font=fs,fill=LIME if on else MIST,anchor=an)
    return im.resize((1088,192),Image.LANCZOS)
for k in range(34): v3(k).save(f'{d}/f_{k+1:03d}.png')
encode(d,'v3-progress.gif',12.5,hold=3,colors=32,dither='none')
v3(33).save(OUT+'v3-progress-static.png')

# ===================== CTA RINGS =====================
d='/tmp/rf'; shutil.rmtree(d,ignore_errors=True); os.makedirs(d)
for k in range(36):
    s=2; w,h=544,150; im=Image.new('RGB',(w*s,h*s),BG); dr=ImageDraw.Draw(im)
    cx,cy=444,75
    for j in range(4):
        ph=(k/36+j/4)%1; r=20+ph*190; a=(1-ph)**1.4*(min(1,ph*6))
        c=tuple(int(BG[i]+(LIME[i]-BG[i])*a*0.9) for i in range(3))
        dr.ellipse([(cx-r)*s,(cy-r)*s,(cx+r)*s,(cy+r)*s],outline=c,width=s)
    dr.ellipse([(cx-4)*s,(cy-4)*s,(cx+4)*s,(cy+4)*s],fill=LIME)
    for x in range(0,w+1,34): dr.line([x*s,0,x*s,h*s],fill=(21,25,20),width=s)
    dr.rectangle([0,0,w*s,h*s],outline=None)
    dr.text((0,16*s),'04 / 04',font=mono(11*s,'Medium'),fill=LIME)
    dr.text((0,h*s-14*s),'THE NEXT CLEAR MOVE',font=mono(11*s,'Medium'),fill=MIST,anchor='ls')
    im.resize((1088,300),Image.LANCZOS).save(f'{d}/f_{k+1:03d}.png')
encode(d,'cta-rings.gif',15,colors=64,dither='bayer:bayer_scale=5')
shutil.copy('/tmp/rf/f_001.png',OUT+'cta-rings-static.png')

# ===================== CAPABILITY ART (site-style line art) =====================
def art(name):
    s=6; w,h=140,100; im=Image.new('RGBA',(w*s,h*s),(0,0,0,0)); dr=ImageDraw.Draw(im)
    dr.rounded_rectangle([0,0,w*s-1,h*s-1],radius=10*s,fill=BG+(255,),outline=LINE+(255,),width=s)
    L=(110,126,72); lw=int(1.4*s); Lm=LIME
    P=lambda pts:[(x*s,y*s) for x,y in pts]
    def dt(x,y,r=3,c=Lm): dr.ellipse([(x-r)*s,(y-r)*s,(x+r)*s,(y+r)*s],fill=c)
    if name=='strategy':
        dr.line(P([(15,50),(51,50)]),fill=L,width=lw); dr.line(P([(51,50),(60,50),(75,22),(125,22)]),fill=L,width=lw); dr.line(P([(51,50),(60,50),(75,78),(125,78)]),fill=L,width=lw)
        dr.line(P([(15,50),(51,50),(60,50),(75,22),(125,22)]),fill=Lm,width=int(2*s)); dt(51,50); dt(125,22,4)
    elif name=='ai':
        for r in (34,22): dr.ellipse([(70-r)*s,(50-r)*s,(70+r)*s,(50+r)*s],outline=L,width=lw)
        dt(70,16); dt(100,67); dt(40,67); dt(70,50,5)
        dr.line(P([(24,50),(59,50)]),fill=L,width=lw); dr.line(P([(81,50),(116,50)]),fill=L,width=lw)
    elif name=='cloud':
        for y in (25,45,65): dr.rectangle([25*s,y*s,115*s,(y+14)*s],outline=L,width=lw)
        dr.line(P([(49,32),(83,32)]),fill=Lm,width=int(2*s)); dr.line(P([(64,52),(98,52)]),fill=Lm,width=int(2*s)); dr.line(P([(39,72),(73,72)]),fill=Lm,width=int(2*s)); dt(101,32); dt(48,72)
    elif name=='workflow':
        for x in (27,60,93):
            for y in (19,57): dr.rounded_rectangle([x*s,y*s,(x+26)*s,(y+24)*s],radius=2*s,outline=L,width=lw)
        dt(73,31); dt(106,69); dr.line(P([(86,31),(93,31)]),fill=Lm,width=int(2*s))
    elif name=='data':
        pts=[(15,50),(49,50),(61,26),(78,74),(92,44),(101,50),(125,50)]
        dr.line(P(pts),fill=L,width=lw); dr.line(P(pts[:5]),fill=Lm,width=int(2*s)); dt(78,74)
    elif name=='software':
        dr.arc([41*s,21*s,99*s,79*s],0,360,fill=L,width=lw)
        dr.arc([41*s,21*s,99*s,79*s],200,330,fill=Lm,width=int(2*s)); dt(70,21); dt(70,50,5)
    return im.resize((w*2,h*2),Image.LANCZOS)
for n in ['strategy','ai','cloud','workflow','data','software']: art(n).save(OUT+f'icon-{n}.png')
print('ok')
