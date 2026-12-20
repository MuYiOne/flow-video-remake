import numpy as np,subprocess as sp,wave,sys,os
from PIL import Image,ImageDraw,ImageFont
from math import *
from functools import lru_cache
K='#171039';M='#00edc4';Y='#ffdf28';P='#ff285e';B='#3147ff';V='#9952ff';W='#fffae9';C=[P,Y,B,V,W,M]
def s(x):
 x=max(0,min(1,x));return x*x*(3-2*x)
def pop(t):return s(t/16)+.104*sin(pi*s((t-10)/13))-.025*sin(pi*s((t-20)/11))
@lru_cache(None)
def word(t,size,col):
 font=ImageFont.truetype(CN,size*2,index=IDX)
 a=Image.new('RGBA',(int(font.getlength(t))+100,size*4));d=ImageDraw.Draw(a)
 d.text((30,0),t,font=font,fill=col,stroke_width=max(1,size//21),stroke_fill=col)
 return a.crop(a.getbbox())
def frame(f):
 im=Image.new('RGB',(1920,1080),M);d=ImageDraw.Draw(im)
 def txt(t,x,y,n,c=K,z=1,a=0):
  if z<.03:return
  b=word(t,n,c)
  z*=min(1,(680 if n==48 else 1570 if n==103 else 870)/max(1,b.width))
  if abs(z-1)>.001:b=b.resize((max(1,round(b.width*z)),max(1,round(b.height*z))),Image.Resampling.BICUBIC)
  if a:b=b.rotate(a,Image.Resampling.BICUBIC,expand=True)
  im.paste(b,(round(x*2-b.width/2),round(y*2-b.height/2)),b)
 def disk(x,y,r,c,w=0):
  if r>0:d.ellipse(((x-r)*2,(y-r)*2,(x+r)*2,(y+r)*2),fill=c,outline=K,width=round(w*2))
 def box(x,y,w,h,r,c,b=0):
  if min(w,h)>0:d.rounded_rectangle((2*x-w,2*y-h,2*x+w,2*y+h),2*r,c,K,round(2*b))
 def poly(q,c,b=0):
  p=[(2*x,2*y) for x,y in q];d.polygon(p,c)
  if b:d.line(p+[p[0]],K,round(b*2),joint='curve')
 def star(x,y,r,c,a=0,n=4,k=.29):
  if r>1:poly([(x+cos(a+i*pi/n)*r*(k if i%2 else 1),y+sin(a+i*pi/n)*r*(k if i%2 else 1)) for i in range(2*n)],c,min(3,r*.08))
 def ring(t,x,y,c):
  for j in reversed(range(len(c))):
   r=670*s((t+j*3)/23)
   if r>1:disk(x,y,r,c[j],4)
 def burst(t,x,y):
  for i in range(27):
   a=i*2.4+t*.008;r=(300+76*(i%5))*(1-(1-s(t/44))**3);z=sin(pi*s(t/55))
   star(x+r*cos(a),y+r*sin(a)*.69,z*(13+i%3*8),C[i%6],a)
 def play(x,y,r):
  disk(x,y+5,r,K);disk(x,y,r,W,4)
  poly([(x-.24*r,y-.5*r),(x+.56*r,y),(x-.24*r,y+.5*r)],K)
 def bot(x,y,z):
  if z<.05:return
  def b(i,j,w,h,r,c,l=0):box(x+i*z,y+j*z,w*z,h*z,r*z,c,l*z)
  b(0,-78,9,49,4,K);disk(x,y-103*z,14*z,P,4*z)
  b(0,9,241,77,25,P,6);b(0,6,201,149,51,K);b(0,-2,201,149,51,W,6);b(0,-4,165,97,41,K)
  for j in [-1,1]:b(j*34,-8,18,38-32*sin(pi*s((f-120)/10)),9,M)
  d.arc((2*x-28*z,2*y+10*z,2*x+28*z,2*y+45*z),10,170,M,round(5*z)+1)
 def phone(x,y,z,i=0):
  if z<.03:return
  def b(a,h,w,l,r,c,e=0):box(x+a*z,y+h*z,w*z,l*z,r*z,c,e*z)
  b(5,6,189,320,23,K);b(0,0,189,320,23,W,5)
  color=[P,V,B][i];b(0,-14,168,269,17,color)
  for j in range(6):
   r=76-10*j
   star(x,y-18*z,r*z,[Y,M,W][(i+j)%3],f*.021+j*.12,9,.73)
  play(x,y-18*z,35*z)
  b(0,137,147,7,4,K);b(-26,137,96,7,4,color);disk(x+22*z,y+137*z,8*z,K)
  b(0,-136,46,9,5,K)
 # moving edge accents
 for i in range(20):
  a=i*pi/10+.002*f
  star(480+460*cos(a),270+251*sin(a),11+6*sin(i+f*.11),C[i%5],a)
 if f<88:
  x=263+186*s((f-45)/30);y=267+7*sin(f*.12)
  z=(1+.55*(1-s(f/17)))*(1-s((f-51)/28))
  for i,c in enumerate([K,P,Y,W]):
   box(x-(3-i)*13*z,y+(3-i)*10*z,337*z,372*z,23*z,c,5*z)
  txt(CFG['badge'],x-107*z,y-121*z,62,K,z)
  box(x+35*z,y-121*z,184*z,18*z,9*z,K)
  for i in range(8):
   p=s((f+4-i*3)/12)*(1-s((f-46-i*2)/15));w=(272-i%3*28)*p
   box(x-136*z+w*z/2,y+(-53+i*28)*z,w*z,13*z,6*z,K if i%3 else B)
  for i,(t,n) in enumerate(zip(CFG['intro'],[78,105])):
   txt(t,684+310*(1-s((f-i*6)/17)),207+116*i,n,K,(1-s((f-45)/19)))
  if f>=42:
   for i in range(10):
    u=s((f-42-i*1.4)/24);a=pi*2*u+i*.2
    box(304+176*u+99*sin(a)*sin(pi*u),311+116*cos(a)*sin(pi*u),176-147*u,22,9,C[i%6],3)
 if f>=57:
  ring(f-66,480,270,[Y,P,V,K])
 if 67<=f<183:
  v=s((f-138)/24);x=244+236*v;y=275
  z=pop(f-68)*(1+.6*v)
  disk(x,y,164*z,K);disk(x,y,154*z,W)
  for i in range(12):
   a=i*pi/6+.65*(1-s((f-71)/30));disk(x+139*z*cos(a),y+139*z*sin(a),6*z,K)
  a=-pi/2+tau/3*s((f-80)/42)
  d.arc(((x-153*z)*2,(y-153*z)*2,(x+153*z)*2,(y+153*z)*2),-90,max(-89,a*180/pi),P,round(19*z)+1)
  bot(x,y+13*z,.85*z*(1-s((f-142)/16)))
  for i,(t,n) in enumerate(zip(CFG['chat'],[54,99])):
   txt(t,660+630*v,215+i*108,n,K,pop(f-76-7*i))
  for i in range(3):disk(430+i*23,265-12*sin(f*.16+i),7*pop(f-90-i*3)*(1-v),P)
 if f>=147:ring(f-157,480,270,[B,M,W,P])
 if 153<=f<300:
  t=f-157;v=s((f-211)/29);z=pop(t)*(1-.27*v)
  x=480-227*s(t/28)+227*v
  if t<35:burst(t*1.6,480,270)
  if v:
   for j in range(4):
    pts=[(960+round(k*32*v),round(600+55*sin(k*.45+f*.12)+j*21)) for k in range(-14,15)]
    d.line(pts,K,28);d.line(pts,[P,Y,M,W][j],20)
   for i in [-1,1]:phone(480+222*i*v,306+12*sin(f*.12+i),.73*v,(i+3)%3)
  for i,tit in enumerate(CFG['video']):
   txt(tit,665+630*v,214+i*117,[66,115][i],[W,Y][i],pop(t-9-i*7))
  phone(x,270+36*v+6*sin(f*.12),z)
  txt(CFG['share'],480,91,59,W,pop(f-222))
 if f>=271:
  ring(f-281,480,297,[M,Y,P,K])
 if f>=279:
  for i in range(14):
   a=i*pi/7+.19+.005*f
   star(480+453*cos(a),270+218*sin(a),(15+9*sin(f*.11+i))*pop(f-286),C[i%5],a)
  burst(f-280,480,270)
  z=pop(f-286)
  box(480,180,394*z,85*z,44*z,K)
  txt(CFG['tag'],480,177,48,W,z)
  txt(CFG['end'],480,321,103,K,pop(f-294))
 return im
