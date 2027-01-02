import json,subprocess,sys,urllib.parse,time,re,concurrent.futures as cf
UA="Mozilla/5.0 (documentary research; contact via YouTube channel)"
def get(u,t=50):
    for k in range(3):
        r=subprocess.run(['curl','-s','-m',str(t),'-A',UA,'-w','\n%{http_code}',u],capture_output=True).stdout.decode('utf8','ignore')
        b,_,c=r.rpartition('\n')
        if c=='200': return b
        time.sleep(4+4*k)
    return ''
def page(date,rng=(1,2,3,4)):
    j=get(f'https://www.loc.gov/item/sn83045462/{date}/ed-1/?fo=json')
    if not j: return date,'no item'
    try: json.loads(j)
    except Exception: j=get(f'https://www.loc.gov/item/sn83045462/{date}/ed-1/?fo=json')
    try: json.loads(j)
    except Exception: return date,'bad json'
    fs=json.loads(j)['resources'][0]['files']; out=[]
    for n,f in enumerate(fs,1):
        if rng and n not in rng: continue
        ft=[x['fulltext_service'] for x in f if 'fulltext_service' in x]
        im=[x['info'] for x in f if 'info' in x]
        if not ft: continue
        t=get(ft[0]); 
        try: t=list(json.loads(t).values())[0]; t=t.get('full_text',str(t)) if isinstance(t,dict) else t
        except Exception: pass
        open(f'star/{date}_p{n}.txt','w').write(t); hit=len(re.findall('Graham|airliner|Longmont',t)); out.append((n,hit))
        open(f'star/{date}_p{n}.iiif','w').write(im[0] if im else '')
    return date,out
if __name__=='__main__':
    jobs=[]
    for a in sys.argv[1:]:
        d,_,p=a.partition(':'); jobs.append((d,tuple(map(int,p.split(','))) if p else (1,2,3)))
    with cf.ThreadPoolExecutor(3) as ex:
        for r in ex.map(lambda x:page(*x),jobs): print(r,flush=True)
