"""Contact sheets of every shot in the loose clips (before the join), two thirds into each shot, with beat id and spoken words. python3 sheet.py <outdir>"""
import json,os,sys,subprocess
from concurrent.futures import ThreadPoolExecutor
from PIL import Image,ImageDraw,ImageFont
V=os.path.dirname(os.path.abspath(__file__));O=sys.argv[1];os.makedirs(O,exist_ok=True)
E=json.load(open(V+'/edit.json'))['beats'];T={str(b['id']):b['text'] for b in json.load(open(V+'/beats.json'))}
only=sys.argv[2].split(',') if len(sys.argv)>2 else None
J=[]
for b in E:
    if only and b['id'] not in only: continue
    c=f"{V}/assets/build/clip_{b['id']}.mp4";d=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',c],capture_output=True,text=True).stdout)
    a=b.get('at') or [d*i/len(b['shots']) for i in range(len(b['shots']))]
    for i,s in enumerate(b['shots']):
        z=a[i+1] if i+1<len(a) else d-.7; J.append((c,a[i]+(z-a[i])*(.8 if s.endswith('mp4') else .5),f"{b['id']}.{i+1} {os.path.basename(s)} {z-a[i]:.1f}s",T[b['id']] if i==0 else ''))
def g(j):
    r=subprocess.run(['ffmpeg','-v','error','-ss',f'{j[1]:.2f}','-i',j[0],'-frames:v','1','-vf','scale=400:-1','-f','image2pipe','-c:v','png','-'],capture_output=True).stdout
    import io;return Image.open(io.BytesIO(r)).convert('RGB')
with ThreadPoolExecutor(4) as x: F=list(x.map(g,J))
f=ImageFont.truetype('/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf',14);C,R=5,8
for p in range(0,len(J),C*R):
    S=Image.new('RGB',(C*404,R*268),'white');D=ImageDraw.Draw(S)
    for k in range(p,min(p+C*R,len(J))):
        x,y=(k-p)%C*404,(k-p)//C*268;S.paste(F[k],(x,y));D.text((x+3,y+226),J[k][2],fill='red',font=f);D.text((x+3,y+244),J[k][3][:58],fill='black',font=f)
    S.save(f'{O}/sheet{p//(C*R)+1}.jpg',quality=88)
print(len(J))
