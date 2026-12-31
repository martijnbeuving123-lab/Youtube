"""Clean press photographs out of the newspaper scans: descreen, true greys, no invented detail. name: (source, box in fractions, width/height wanted or None)"""
import os, sys, cv2, numpy as np
from concurrent.futures import ProcessPoolExecutor
D=os.path.dirname(os.path.abspath(__file__))
C=dict(
 rails=('station',(0,.52,.8,1)), station=('station',(.0,.40,1,.985)), hospital=('hospital',(0,0,1,1)),
 bnf=('bnf',(.118,.058,.85,.8)), bnf_face=('bnf',(.49,.135,.86,.33)), bnf_h=('bnf',(.14,.11,.5,.33)), bnf_two=('bnf',(.14,.1,.86,.42)),
 closeup=('closeup',(.05,.03,.95,.955)), closeup_face=('closeup',(.2,.05,.83,.46)), closeup_hands=('closeup',(.05,.55,.8,.955)),
 surrender=('surrender',(.02,.02,.98,.98)), surrender_face=('surrender',(.2,.05,.85,.42)), surrender_wide=('surrender_group',(.03,.03,.97,.95)),
 tags=('tags',(.02,.02,.98,.94)), tag1=('tags',(.05,.05,.97,.5)), tag2=('tags',(.02,.49,.95,.93)),
 police_trunk=('police_trunk',(.02,.02,.98,.98)), police_trunk2=('police_trunk',(.25,.18,.95,.85)),
 house=('house',(.02,.02,.98,.94)), house_door=('house',(.05,.2,.5,.8)), house_crowd=('house',(.55,.35,.98,.9)), garage=('garage',(.02,.03,.98,.95)),
 anne_sammy=('anne_sammy',(.03,.02,.97,.94)), anne=('anne_sammy',(.03,.02,.62,.6)), sammy=('anne_sammy',(.55,.06,.97,.6)), sammy_sport=('sammy',(.03,.03,.97,.98)),
 trio=('trio',(.02,.07,.98,.95)), ruth_white=('trio',(.27,.07,.66,.95)),
 kin=('kin',(.01,.02,.98,.95)), brother=('kin',(.7,.05,.98,.75)), husband=('husb_brother',(.0,.0,.63,.93)), husb_kin=('kin',(.01,.05,.4,.8)),
 stretcher=('stretcher',(.03,.03,.97,.96)), booking=('booking',(.3,.03,.71,.93)), booking3=('booking',(.7,.03,.99,.93)), arraign=('arraign',(.03,.03,.97,.96)), arraign_face=('arraign',(.05,.4,.75,.9)),
 face=('face',(.04,.03,.96,.95)), eyes=('face',(.08,.25,.92,.62)), facemap=('facemap',(.03,.03,.97,.96)), prints=('prints',(.03,.03,.97,.96)), after=('after_arrest',(.03,.02,.97,.94)),
 arrival=('phoenix_arrival',(.02,.03,.98,.97)), arrival_mid=('phoenix_arrival',(.2,.08,.85,.55)), eating=('eating',(.02,.02,.97,.97)), cell_nov=('cell_nov',(.03,.02,.97,.93)), cell_nov2=('cell_nov',(.2,.08,.95,.5)),
 arraign2=('arraign2',(.02,.05,.98,.92)), table=('table',(.02,.02,.62,.97)), trial_husband=('trial_husband',(.03,.07,.76,.95)), counsel=('counsel',(.02,.03,.98,.95)), counsel_ruth=('counsel',(.6,.2,.98,.85)),
 lawyers=('lawyers',(.03,.03,.97,.95)), court_calm=('court_calm',(.02,.03,.5,.9)), court_calm2=('court_calm',(.52,.03,.98,.9)), jury=('jury',(.02,.02,.98,.42)), brother2=('jury',(.0,.48,.35,.97)), catton=('jury',(.63,.48,.99,.97)), judd_oval=('jury',(.32,.4,.68,.97)),
 alienists=('alienists',(.02,.04,.98,.9)), witness=('witness',(.05,.03,.95,.95)), gallows=('gallows',(.52,.05,.98,.93)), gallows_trap=('gallows',(.52,.5,.98,.93)), gallows_ruth=('gallows',(.02,.05,.5,.93)),
 hand_exam=('hand_exam',(.03,.07,.97,.93)), plea=('plea',(.05,.03,.95,.97)), cell_dec=('cell_dec',(.03,.04,.84,.93)), halloran=('halloran',(.31,.03,.97,.96)), halloran_face=('halloran',(.4,.03,.92,.45)), halloran2=('two_heads',(.05,.03,.95,.5)), judd33=('two_heads',(.05,.5,.95,.95)),
 yard=('yard',(.05,.02,.95,.96)), yard_face=('yard',(.2,.02,.9,.4)), rocker=('rocker',(.02,.03,.6,.92)), stand=('stand',(.03,.03,.97,.97)), stand_face=('stand',(.2,.2,.8,.65)), stand2=('stand2',(.03,.03,.97,.94)),
 deathcell=('deathcell',(.02,.05,.98,.88)), deathcell_ruth=('deathcell',(.3,.2,.72,.6)), standing=('yard2',(.1,.02,.95,.97)),
 deathdoor=('hearing',(.01,.05,.32,.92)), hearing=('hearing',(.33,.03,.64,.95)), hearing3=('hearing',(.64,.03,.99,.95)), moods=('moods',(.02,.03,.98,.93)), mood_c=('moods',(.27,.04,.75,.93)), mood_smile=('moods',(.75,.45,.99,.93)),
 ruth39=('ruth39',(.03,.03,.97,.96)), ruth39b=('ruth39b',(.02,.02,.98,.97)), hereiam=('hereiam',(.04,.03,.96,.94)), hereiam_face=('hereiam',(.15,.03,.8,.5)), rope=('rope',(.17,.03,.83,.95)), rope_hand=('rope',(.17,.1,.6,.6)), clues=('clues',(.27,.09,.75,.95)))
def job(kv):
    n,(src,(a,b,c,d))=kv; g=cv2.imread(f'{D}/sources/pics/{src}.jpg',0); h,w=g.shape; g=g[int(b*h):int(d*h),int(a*w):int(c*w)].astype(np.float32)
    k=max(1.0,1500/max(g.shape)); g=cv2.resize(g,None,fx=k,fy=k,interpolation=cv2.INTER_CUBIC)
    sig=1.15*k*(w/ (1200 if w>900 else 700))**.35; f=cv2.GaussianBlur(g,(0,0),min(sig,3.4))
    f=cv2.bilateralFilter(f,9,26,7); lo,hi=np.percentile(f,(1.0,99.2)); f=np.clip((f-lo)/(hi-lo),0,1); m=np.median(f)
    gam=np.clip(np.log(.40)/np.log(max(m,.05)),.45,1.25) if m<.40 else 1.0; f=f**gam
    f=f*.95+.035; b2=cv2.GaussianBlur(f,(0,0),4); f=np.clip(f+.75*(f-b2),0,1); cv2.imwrite(f'{D}/assets/img/p_{n}.jpg',(f*255).astype(np.uint8),[1,94]); return n
if __name__=='__main__':
    t={k:v for k,v in C.items() if len(sys.argv)<2 or k in sys.argv[1:]}
    with ProcessPoolExecutor(4) as e: print(len(list(e.map(job,t.items()))))
