"""MG Pop • 2s title / 6s story"""
import argparse, pathlib, shutil, subprocess, os, sys, json, tempfile, runpy, wave
from PIL import Image
root=pathlib.Path(__file__).resolve().parents[1]
p=argparse.ArgumentParser()
p.add_argument('mode',choices=['title','story'])
p.add_argument('--config',type=pathlib.Path)
p.add_argument('--out',type=pathlib.Path)
p.add_argument('--audio',type=pathlib.Path)
p.add_argument('--preview',action='store_true')
a=p.parse_args()
title=a.mode=='title'
out=(a.out or pathlib.Path(a.mode+('.jpg' if a.preview else '.mp4'))).resolve()
if out.suffix.lower()!=('.jpg' if a.preview else '.mp4'):p.error('Use .jpg for preview, .mp4 for video')
if out.exists():p.error('Output exists. Pick a new --out filename.')
out.parent.mkdir(exist_ok=True,parents=True)
def font(env,paths):
 for f in [os.environ.get(env,'')]+paths:
  if pathlib.Path(f).is_file():return f
 p.error('Set '+env+' to a font file')
cn=font('CJK',['/usr/share/fonts/opentype/noto/NotoSansCJK-Bold.ttc','C:/Windows/Fonts/msyhbd.ttc','/System/Library/Fonts/PingFang.ttc'])
en=font('LATIN',['/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf','C:/Windows/Fonts/arialbd.ttf','/System/Library/Fonts/Supplemental/Arial Bold.ttf',cn])
idx=int(os.getenv('CJK_INDEX','2' if 'NotoSansCJK-Bold.ttc' in cn else '0'))
def read(f):return json.loads(f.read_text(encoding='utf-8-sig'))
default=read(root/'assets'/(a.mode+'.json'))
cfg={**default,**(read(a.config) if a.config else {})}
if cfg.keys()!=default.keys():p.error('Unknown config field')
for k,v in cfg.items():
 pair=isinstance(default[k],list)
 if pair and (not isinstance(v,list) or len(v)!=2):p.error(k+' needs two lines')
 for t in v if pair else [v]:
  if not isinstance(t,str) or not t.strip() or len(t)>(6 if title else 16) or '\n' in t:p.error('Invalid or long text: '+k)
if len(cfg.get('badge',''))>2:p.error('badge: 1–2 characters')
audio=a.audio.resolve() if a.audio else root/'assets/Funk.m4a'
with tempfile.TemporaryDirectory() as td:
 wd=pathlib.Path(td)
 data=runpy.run_path(str(root/'scripts'/(a.mode+'.py')),init_globals=dict(CFG=cfg,CN=cn,EN=en,IDX=idx,WD=wd))
 frame=data['frame']
 if a.preview:
  sheet=Image.new('RGB',(1440,540))
  for j,i in enumerate([4,34,54,66,83,112] if title else [31,103,180,204,251,335]):
   sheet.paste(frame(i).resize((480,270)),(j%3*480,j//3*270))
  sheet.save(out,quality=94)
 else:
  if title and not a.audio:audio=wd/'Loop.wav'
  if not audio.is_file():p.error('Missing audio')
  tmp=wd/'result.mp4'
  proc=subprocess.Popen(['ffmpeg','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s','1920x1080','-r','60','-i','-','-i',str(audio),'-map','0:v','-map','1:a:0','-c:v','libx264','-threads','5','-crf','15','-pix_fmt','yuv420p']+(['-c:a','copy'] if not title and not a.audio else ['-c:a','aac','-b:a','256k'])+['-t','2' if title else '6','-movflags','+faststart',str(tmp)],stdin=subprocess.PIPE)
  try:
   for i in range(120 if title else 360):proc.stdin.write(frame(i).tobytes())
  finally:
   proc.stdin.close()
   if proc.wait():raise RuntimeError('FFmpeg encoding failed')
  shutil.copyfile(tmp,out)
print(out)
