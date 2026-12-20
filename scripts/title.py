from PIL import Image,ImageDraw,ImageFont
import numpy as np, subprocess as sp,wave,sys,os
from math import *
K='#141139';M='#00eccc';P='#ff275b';Y='#ffe036';B='#2849ff';V='#973dff';W='#fffae7'
C=[P,Y,M,B,V,W]
def s(x):
 x=min(1,max(0,x));return x*x*(3-2*x)
def mix(x,y,t):return x+(y-x)*t
def text(t,cn=False):
 font=ImageFont.truetype(CN if cn else EN,400,index=IDX if cn else 0)
 im=Image.new('RGBA',(3100,700));d=ImageDraw.Draw(im)
 for i in range(12,-1,-1):
  x=90
  for char in t:
   d.text((x-2*i,480+i*3),char,font=font,anchor='ls',fill=K if i else (Y if cn else W),stroke_width=20,stroke_fill=K)
   x+=font.getlength(char)-21
 x=90
 for char in t:
  d.text((x,480),char,font=font,anchor='ls',fill=Y if cn else W,stroke_width=3)
  x+=font.getlength(char)-21
 im=im.transform(im.size,Image.Transform.AFFINE,(1,.16,-80,0,1,0),Image.Resampling.BICUBIC)
 return im.crop(im.getbbox())
words=[text(CFG['left'],True if not CFG['left'].isascii() else False),text(CFG['right'],True)]
def frame(f):
 im=Image.new('RGB',(2880,1620),M);d=ImageDraw.Draw(im)
 def poly(q,c,w=0,edge=K):
  q=[(round(x*3),round(y*3)) for x,y in q];d.polygon(q,c)
  if w:d.line(q+q[:1],edge,round(w*3),joint='curve')
 def disk(x,y,r,c,w=0):
  if r<=0:return
  d.ellipse(((x-r)*3,(y-r)*3,(x+r)*3,(y+r)*3),c,outline=K if w else None,width=int(w*3))
 def spark(x,y,r,a,c,n=4):
  if r<1:return
  poly([(x+r*cos(a+i*pi/n)*(1 if i%2==0 else .32),y+r*sin(a+i*pi/n)*(1 if i%2==0 else .32))for i in range(n*2)],c,min(2,r*.07))
 A=s((f-10)/23);T=s((f-42)/23);E=s((f-70)/23)
 # travelling scalloped tunnel
 for k in range(12):
  r=48*1.46**(8-k+f/8)
  if r>1020:continue
  a=f*.029+k*.114
  poly([(480+r*cos(a+i*pi/72)*(1+.074*sin(i*pi/6)),270+r*sin(a+i*pi/72)*(1+.074*sin(i*pi/6))) for i in range(144)], [K,V,P,Y,B,M][k%6],2)
 if f>12:disk(480,270,690*s((f-12)/20),M,3)
 # edge speed marks
 for i in range(26):
  a=i*2.4+.003*f;rad=580-138*sin(i*15)**2+28*cos(.08*f+i)
  v=complex(cos(a),sin(a)*.62)
  p=480+270j+rad*v
  q=[p+v*k for k in [0,170+17j,170-17j]]
  poly([(u.real,u.imag) for u in q],['#09d5cb','#49ffcd'][i%2])
 # title emerging from split track
 if f>=69:
  for i,(x,w) in enumerate([(270,400),(713,298)]):
   h=round(w*(.397 if not i else .59));y=265+(1-s((f-70-i*3)/19))*(136 if i else -136)+8*sin((f-89)*.27)*exp(-abs(f-89)*.094)
   b=words[i].resize((3*w,h*3),Image.Resampling.BICUBIC).rotate(5,Image.Resampling.BICUBIC,expand=True)
   im.paste(b,(round(x*3-b.width/2),round((y+(16 if not i else -15))*3-b.height/2)),b)
  a=-.08-1.57*(1-s((f-76)/14))
  z=s((f-75)/16)*1.04
  for off,c,b in [(8,K,0),(0,K,0),(0,P,6)]:
   p=[]
   for j in range(4):
    for xx,yy in [(49-b,17-b),(17-b,17-b),(17-b,49-b)]:
     v=complex(xx,yy)*z*complex(cos(a+j*pi/2),sin(a+j*pi/2));p.append((515+v.real,266+off+v.imag))
   poly(p,c)
 if f<101:
  # continuous strand changing from a spinning ring to a lemniscate to a cut timeline
  def path(u):
   a=tau*u
   r=142+94*cos(a*3+f*.21)+160*(1-A)
   x=mix(r*cos(a+f*.093),-272*sin(a),A)
   y=mix(r*sin(a+f*.093),-121*sin(2*a),A)
   return complex(480+mix(x,1080*(u-.5),T),270+mix(y,72*sin(a*2+f*.092)*(1-s((f-54)/10)),T))
  for i in range(12):
   side=(-1 if i%2 else 1)
   e=s((f-69-i%3*1.7)/23)
   a=side*e*(.48+.33*sin(i*16));z=complex(cos(a),sin(a))
   base=path((i+.5)/12)
   offset=complex(135*cos(i*3)*e,side*e*(384+45*cos(i*3)))
   l=[];r=[];mid=[]
   for j in range(31):
    u=(i+(j/30-.5)*(.98-.04*T)+.5)/12
    p=path(u);v=path(u+.0001)-path(u-.0001)
    n=v/max(.00001,abs(v))*1j
    h=mix(32+7*cos(tau*u*2),84,T)*(1+.2*sin(pi*s((f-30)/13)))
    p=base+(p-base)*z+offset
    n*=h*z
    l.append(p+n);r.append(p-n);mid.append(p+n*.72)
   def draw(q,c,w=0):poly([(p.real,p.imag) for p in q],c,w)
   q=l+r[::-1]
   draw([p+8j-4 for p in q],K,4)
   draw(q,[B,V,P,Y,W,B,P,V,B,W,Y,P][i],3.3)
   draw(l+mid[::-1],'#ffffff' if i%3 else '#80bbff')
   if T>.92:
    for j in [4,10,16,22,28]:
     p=mix(l[j],r[j],.82);disk(p.real,p.imag,4*s((T-.92)/.08),K)
  if 60<f<79:
   x=480;h=135*s((f-60)/6)*(1-s((f-71)/8))
   poly([(x-3,270-h),(x+3,270-h),(x+3,270+h),(x-3,270+h)],K)
   poly([(x-18,270-h),(x+18,270-h),(x,290-h)],W,3)
   spark(480,270,105*sin(pi*s((f-65)/14)),.16,W)
 # travelling chips
 for i in range(32):
  a=i*2.4+.018*min(f,38)+.002*f
  t=(f+i%5*3)/36
  r=75+610*s(t) if f<50 else 100+591*s((f-67+i%3*2)/30)
  if 44<f<65:continue
  x=480+r*cos(a);y=270+.69*r*sin(a)
  size=(9+i%5*6)*s(r/300)*(s((f-69)/6) if f>50 else 1)
  if i%2:spark(x,y,size,a,C[i%6])
  else:
   disk(x,y,size,C[i%6],2);disk(x-size*.29,y-size*.41,size*.185,W)
 for i in range(10):
  a=i*pi/5+.25; x=480+464*cos(a);y=270+224*sin(a)
  spark(x,y,(14+10*cos(f*.15+i))*s((f-16)/12),a+f*.013,[W,K,Y][i%3])
 return im.resize((1920,1080),Image.Resampling.LANCZOS)
A=np.zeros(96000)
for f,h,d,l in [(0,147,.33,.24),(9,220,.24,.14),(16,294,.23,.14),(24,370,.26,.15),(32,440,.41,.2),(32,147,.42,.25),(44,330,.35,.15),(53,293,.3,.16),(61,220,.22,.16),(70,98,.42,.31),(76,293,.31,.14),(81,370,.43,.15),(85,440,.52,.14),(90,587,.49,.13)]:
 i=f*800;t=np.arange(round(d*48000))/48000
 p=tau*(t*h-.68*np.exp(-t*60))
 A[i:i+len(t)]+=l*(np.sin(p)+.12*np.sin(2*p))*np.exp(-5*t/d)*(1-np.exp(-t*310))
for f,n in [(2,15500),(43,16100),(68,2800),(72,9500)]:
 i=f*800;t=np.arange(n)/n
 A[i:i+n]+=.14*np.convolve(np.random.default_rng(i).normal(size=n),np.ones(36)/18,'same')*np.sin(pi*t)**2
with wave.open(str(WD/'Loop.wav'),'wb') as w:
 w.setparams((1,2,48000,0,'NONE','NONE'));w.writeframes((A*30000).astype('<i2').tobytes())
