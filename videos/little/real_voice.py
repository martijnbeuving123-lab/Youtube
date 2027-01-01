"""Puts his own recorded words (FBI film) in place of the narrator for the "real" beats, before tools/voiceover.py runs: same cache name, so it is picked up."""
import json,hashlib,os,subprocess,numpy as np,soundfile as sf
V=os.path.dirname(os.path.abspath(__file__)); Q=V+"/assets/audio/qwen/"; os.makedirs(Q,exist_ok=True); voice=open(V+"/../../channel/voice/narrator.wav","rb").read()
CUT={"15r":(0.55,6.1),"67r":(44.75,59.35)}; json.dump(CUT,open(V+"/real_cuts.json","w"))
for b in json.load(open(V+"/beats.json")):
    if b["id"] in CUT:
        a,z=CUT[b["id"]]; f=Q+hashlib.sha1(voice+b["text"].strip().encode()).hexdigest()[:16]+".wav"
        subprocess.run(["ffmpeg","-v","error","-y","-ss",str(a),"-to",str(z),"-i",V+"/assets/real/neworleans.mp4","-ac","1","-ar","24000","-af","highpass=f=85,afftdn=nr=10:nf=-38",f],check=True)
        x,r=sf.read(f); m=np.abs(x)>.02; x=x*(0.075/np.sqrt((x[m]**2).mean())); x=np.tanh(x*1.4)/1.4; n=int(.03*r); x[:n]*=np.linspace(0,1,n); x[-n:]*=np.linspace(1,0,n); sf.write(f,x.astype("float32"),r); print(b["id"],len(x)/r,np.abs(x).max())
