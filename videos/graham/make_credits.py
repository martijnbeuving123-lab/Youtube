"""Credits for every plate, from the source photograph it was cut from."""
import json,glob,os,re
D=os.path.dirname(os.path.abspath(__file__))
FBI=dict(page='https://www.fbi.gov/history/famous-cases/jack-gilbert-graham',license='Public domain (U.S. government work)',artist='Federal Bureau of Investigation',credit='FBI')
def fill(C):
    src=open(D+'/plates.py').read(); ns={}; exec(src[src.index('P=dict('):src.index('def go(')],ns)
    T={'fbi_graham':'Jack Gilbert Graham','fbi_tail':'Tail of United Air Lines Flight 629, Colorado, November 1955','fbi_field':'The crash area near Longmont, Colorado, November 1955','fbi_warehouse':'The wreckage of Flight 629 in a Denver warehouse'}
    L=json.load(open(D+'/sources/loc.json')) if os.path.exists(D+'/sources/loc.json') else {}
    for n,v in ns['P'].items():
        s=v[0]
        C['c_'+n]=dict(FBI,title=T[s]) if s in T else dict(title=L[s]['title']+(', '+L[s]['date'][:4] if L[s].get('date') else ''),page=L[s]['url'],license='No known restrictions on publication',artist=L[s].get('by',''),credit='Library of Congress') if s in L else dict(title=s,page='',license='?',artist='',credit='')
    for n in ('trial','trial_b'): C['c_'+n]=dict(title='Graham in court, still from "A Welcome Guest in the House", 1957',page='https://archive.org/details/WelcomeG1957',license='Public domain (Prelinger Archives)',artist='National Association of Broadcasters',credit='Internet Archive, via Wikimedia Commons')
    for f in glob.glob(D+'/assets/img/t_*.jpg'):
        n=os.path.basename(f)[:-4]; m=re.search(n+r"=\('([\d-]+)_p(\d+)'",open(D+'/clips.py').read())
        if m: C['c_'+n]=dict(title=f'Evening Star (Washington, D.C.), {m[1]}, page {m[2]}',page=f'https://www.loc.gov/resource/sn83045462/{m[1]}/ed-1/?sp={m[2]}',license='Library of Congress, Chronicling America',artist='',credit='Library of Congress')
