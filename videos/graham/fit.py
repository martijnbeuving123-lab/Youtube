"""No shot may run longer than its card: a card that is too short starts again from the beginning."""
import json,os,subprocess
V=os.path.dirname(os.path.abspath(__file__)); bad=0
SP=[z-a for p in json.load(open(V+'/audio.json'))['parts'] for a,z in zip(p['starts'],p['starts'][1:]+[p['end']])]
E=json.load(open(V+'/edit.json'))['beats']
for b,sp in zip(E,SP):
    end=sp+.45+float(b.get('breathe',0))+(3.55 if b is E[-1] else 0)+.7; a=b['at']+[end]
    for i,s in enumerate(b['shots']):
        if s.endswith('.mp4'):
            d=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',V+'/'+s],capture_output=True,text=True).stdout)
            if a[i+1]-a[i]>d: bad+=1; print('TOO SHORT',b['id'],s,d,round(a[i+1]-a[i],1))
print('cards that are too short:',bad)
