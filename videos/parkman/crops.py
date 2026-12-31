"""Crops the plates out of the page scans (fractions of the page). Pages: assets/orig (Wellcome) and /tmp/pg (Internet Archive). Run from repo root."""
import os
from PIL import Image, ImageFilter, ImageOps
O="videos/parkman/assets/img/"; W="videos/parkman/assets/orig/"; P="/tmp/pg/"
C=dict(
 college=(W+"bemcol",.05,.02,.86,.93,-90), cell=(W+"cell",.06,.29,.77,.62,0), colstreet=(W+"col72",.12,.53,.90,.865,0), colyellow=(W+"colawf",.08,.28,.92,.73,0), court=(W+"court",.07,.20,.88,.585,0),
 blocks=(W+"jawawf",.55,.715,.92,.855,0), blocks2=(W+"jawfr",.17,.66,.53,.81,0), jaw_burnt=(W+"jawplate",.05,.12,.97,.345,0), jaw_cast=(W+"jawplate",.16,.375,.92,.625,0), jaw_cast2=(W+"jawplate",.16,.63,.92,.865,0), jaw_all=(W+"jawplate",.03,.07,.97,.87,0),
 labplan=(W+"labplan",.16,.095,.96,.535,0), litt=(W+"litt",.33,.23,.93,.64,0), litt_face=(W+"litt",.44,.25,.80,.47,0), web_c=(W+"litt2",.13,.22,.52,.44,0), chest=(W+"n51",.43,.335,.84,.54,0),
 park=(W+"parkman",.12,.02,.98,.86,0), park_face=(W+"parkman",.34,.02,.78,.30,0), park_top=(W+"parkman",.2,.02,.95,.42,0), plan2=(W+"plan2",.17,.07,.88,.90,0), plan1=(W+"plan1",.14,.14,.88,.84,0), plan3=(W+"plan3",.12,.18,.85,.78,0), sitemap=(W+"sitemap",.06,.33,.96,.83,0),
 skel=(W+"skel",.2,.08,.78,.76,0), skel_top=(W+"skel",.2,.08,.78,.42,0), web_a=(W+"wdag",.16,.14,.92,.72,0), web_a_face=(W+"wdag",.32,.145,.74,.44,0), web_b=(W+"wpt",.10,.26,.80,.71,0), web_b_face=(W+"wpt",.24,.26,.62,.52,0), web_d=(W+"wawf",.25,.28,.82,.70,0),
 title_j=(W+"tpj",.03,.03,.97,.6,0), title_k=(W+"tpk",.05,.08,.95,.6,0), verdict=(W+"verd",.54,.07,.98,.30,0), vault=(W+"vault1",.52,.50,.97,.815,0), lab2=(W+"vault2",.05,.08,.47,.285,0),
 harbour=(P+"bi135",.09,.10,.52,.93,-90), river=(P+"bi147",.08,.11,.92,.94,-90), eastboston=(P+"bi152",.44,.12,.92,.94,90), harvard=(P+"bi155",.07,.09,.84,.93,-90), gore=(P+"bi154",.08,.13,.93,.47,0), elm_c=(P+"bi159",.05,.50,.73,.925,0), cambridge_house=(P+"bi160",.06,.15,.76,.46,0),
 faneuil=(P+"bi24",.05,.22,.93,.64,0), copps=(P+"bi26",.07,.22,.93,.565,0), pond=(P+"bi36",.28,.50,.91,.905,0), statehouse=(P+"bi41",.14,.26,.85,.64,0), mall=(P+"bi42",.27,.50,.93,.905,0), church=(P+"bi49",.07,.10,.74,.47,0), parkst=(P+"bi49",.33,.525,.96,.925,0), tremont=(P+"bi50",.3,.44,.93,.86,0), beacon=(P+"bi54",.33,.10,.93,.55,0), franklin=(P+"bi83",.06,.14,.94,.70,0),
 statehouse2=(P+"kh93",.12,.24,.92,.775,0), hospital=(P+"kh215",.07,.36,.90,.665,0), panorama=(P+"mh11",.14,.085,.82,.945,-90), water=(P+"mh119",.15,.155,.83,.92,-90), courtst=(P+"mh139",.16,.24,.80,.66,0), commonwinter=(P+"mh145",.21,.285,.80,.67,0), oldstate=(P+"mh45",.16,.15,.87,.49,0), statest=(P+"mh45",.16,.535,.87,.92,0), map=(P+"mh75",.05,.1,.88,.97,0),
 mgh=(P+"hm131",.1,.07,.88,.90,-90), ether=(P+"hm161",.0,.065,.87,.92,-90), jackson=(P+"hm176",.12,.145,.86,.75,0), morton=(P+"hm185",.15,.10,.88,.70,0), jbigelow=(P+"hm291",.14,.125,.85,.725,0), holmes=(P+"hm363",.14,.135,.91,.73,0), wyman=(P+"hm413",.14,.12,.89,.72,0), hbigelow=(P+"hm435",.16,.125,.92,.725,0), college2=(P+"hm71",.12,.07,.82,.90,-90),
 masthead=(P+"ga0",.1,.115,.92,.30,0), police=(P+"ga4",.35,.10,.92,.375,0), courthouse=(P+"ga4",.06,.46,.94,.89,0), crowd=(P+"ga3",.08,.46,.92,.83,0), carriage=(P+"ga7",.07,.53,.90,.83,0), faneuil2=(P+"gb11",.05,.53,.92,.90,0), ball=(P+"gb11",.3,.10,.93,.42,0), dusk=(P+"gb3",.08,.11,.92,.47,0), steamer=(P+"ga8",.10,.09,.92,.42,0))
if __name__=="__main__":
    os.makedirs(O,exist_ok=True)
    for n,(f,a,b,c,d,r) in C.items():
        im=Image.open(f+".jpg").convert("RGB"); w,h=im.size; im=im.crop((int(a*w),int(b*h),int(c*w),int(d*h)))
        if r: im=im.rotate(r,expand=True)
        if im.width<1500: s=1500/im.width; im=im.resize((1500,int(im.height*s)),Image.LANCZOS).filter(ImageFilter.UnsharpMask(3,60,2))
        im.save(O+n+".jpg",quality=93)
    print(len(C))
