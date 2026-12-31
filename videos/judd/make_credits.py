"""credits.json and credits.md: where every picture comes from and why we may use it."""
import glob,json,os,re,sys
D=os.path.dirname(os.path.abspath(__file__)); I=D+'/assets/img/'; sys.path.insert(0,D); sys.argv=['x','x']
import press,clips,look
PG={k:v for k,v in json.load(open(D+'/sources/pics.json')).items()}
NAMES={'sn84026749':'Washington Times','sn83045462':'Evening Star (Washington, D.C.)','sn82016181':'Washington Daily News','sn86063730':'Brownsville Herald','sn86076141':'Las Vegas Age','sn83045499':'Daily Alaska Empire','sn86089568':'Laredo Times','sn88077225':'Ohio Daily Express','sn89060136':'Midland Journal'}
LIC='Library of Congress, Chronicling America: the Library believes these newspapers to be in the public domain or to have no known copyright restrictions'
def paper(key,date): sn=re.search(r'sn\d+',key)[0]; return NAMES.get(sn,sn),f'https://www.loc.gov/item/{sn}/{date}/ed-1/'
OW=('Our own drawing','','Own work','Precinct Archive',''); SE=('Object from the Sears, Roebuck catalogue No. 157, Fall 1928 (illustrative)','https://archive.org/details/sears-roebuck-catalog-157-fall-1928','Public domain: published in the United States before 1931','Sears, Roebuck and Co.','Internet Archive')
SP={'bnf':('Winnie Ruth Judd leaves court, 1932','https://commons.wikimedia.org/wiki/Category:Winnie_Ruth_Judd','Public domain','Agence Mondial','Bibliotheque nationale de France, btv1b9050830k, via Wikimedia Commons'),'station':('Phoenix Union Station (detail, darkened)','https://commons.wikimedia.org/wiki/File:Phoenix-Phoenix_Union_Station-1923-2.JPG','CC BY-SA 3.0','Tony the Marine (Marine 69-71)','Wikimedia Commons'),'hospital':('Arizona State Hospital building, Phoenix, 1900 (detail, toned)','https://commons.wikimedia.org/wiki/File:Phoenix-Arizona_State_Hospital_Building-1900.JPG','CC BY-SA 3.0','Tony the Marine (Marine 69-71)','Wikimedia Commons'),'duplex':('The Judd house in Phoenix, 2025 (also darkened, with lit windows)','https://commons.wikimedia.org/wiki/File:Winnie_Ruth_Judd_Duplex_in_2025.jpg','CC BY 4.0','Truecrimenoirwithalyssa','Wikimedia Commons')}
P=json.load(open('/tmp/w/judd/pages2.json')) if os.path.exists('/tmp/w/judd/pages2.json') else {}
def src(n):
    if n.startswith('dup'): return SP['duplex']
    if n.startswith(('o_','s_o_')): return SE
    if n[:2]=='t_':
        k=clips.C.get(n) or clips.C.get({'t_here':'t_hereiam'}.get(n,n)); 
        if not k: return None
        full=[x for x in P if x.endswith(k[0])]; d=k[0][:8]; d=f'{d[:4]}-{d[4:6]}-{d[6:]}'; a,u=paper(full[0],d) if full else ('Newspaper',''); return (f'Cutting with our highlight, {a}, {d}',u,LIC,'','Library of Congress')
    if n in press.C:
        s=press.C[n][0]
        if s in SP: return SP[s]
        v=PG[s]; a,u=paper(v['page'],v['date']); return (f'Press photograph, {a}, {v["date"]}',u,LIC,'International News Photos, Associated Press, NEA, United Press','Library of Congress')
J={}; bad=[]
al={'here':'hereiam_face','door':'hereiam','face':'closeup','trunkpic':'police_trunk','tag':'tag1','ruth':'after','annesammy':'anne_sammy','oval':'judd_oval','cell':'deathcell_ruth','stand':'stand_face','hands':'closeup_hands','moodc':'mood_c','smile':'mood_smile','yard':'yard_face','t_back':'t_imback'}
for f in sorted(glob.glob(I+'*.jpg')):
    n=os.path.basename(f)[:-4]
    if '.bg' in n or re.search(r'_r[23]$',n): continue
    b=n
    if n[:2]=='c_':
        b=n[2:]
        if b in look.N: b=look.N[b][1][1]
        b=b[2:] if b[:2]=='p_' else b
    elif n[:7]=='asis_s_': b=al.get(n[7:],n[7:]); 
    elif n[:2]=='p_': b=n[2:]
    c=OW if b in ('knock','d2','d3','d4','d5','d6','box','key','door7','dooropen','doorshut') else src(b)
    if c: J[n]=dict(zip(('title','page','license','artist','credit'),c))
    else: bad.append(n)
J['mail']=dict(title='Train taking up mail bag, U.S.P.O. (1903), film, 45-54 s',page='https://www.loc.gov/item/00564551/',license='No known restrictions on publication (Library of Congress)',artist='American Mutoscope & Biograph',credit='Library of Congress',kind='footage')
json.dump(J,open(D+'/credits.json','w'),indent=1); g={}; [g.setdefault(tuple(c.get(k,'') for k in ('title','page','license','artist','credit')),[]).append(n) for n,c in J.items()]
o=['# Credits','']+[f"- **{k[0]}**. {k[3]+'. ' if k[3] else ''}{k[4]}. {k[2]}. {k[1]} ({', '.join(v)})" for k,v in sorted(g.items())]+['','Doors, key, maps, calendars, rope, screen, letter and bank boxes: our own drawings (drawn.py). Coastlines: GSHHS through basemap. Press photographs were cropped, cleaned of newsprint grain, toned and, where they stand for night scenes, darkened. Sound is recreated. The narration is AI-generated. No AI pictures.']
open(D+'/credits.md','w').write('\n'.join(o)+'\n'); print(len(J),'credited; without',bad)
