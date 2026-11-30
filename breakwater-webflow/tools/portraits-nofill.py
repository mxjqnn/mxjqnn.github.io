# Fellows' and advisors' portraits cut straight from the supplied headshots, with no background added (see BUILD-SHEET.md).
# 1. put the headshots in src/ named <slug>.jpg|png   2. swift face-landmarks.swift src/* > lm.jsonl
# 3. swift person-matte.swift mask src/*             4. python3 portraits-nofill.py ['<json tweaks>']
# ->  out/person-<slug>.png, 1080 px wide and 1080 to 1350 px tall, plus contact sheets of the cards and pop-ups.
# The card shows the top square of each file; the pop-up shows its full height. The head is T of the width wherever the
# photo is wide enough, and as close to that as the photo allows where it is not (the print-out lists each one).
# Tweaks per slug: "T" head size, "E" eye line, "dx" shift right (fraction of the width), "dy" shift down, "tall" max height/width.
import json, math, os, sys, cv2, numpy as np
S=os.getcwd(); T=0.45; E=0.43; OFF=0.04; TALL=1.25
ADJ=json.loads(sys.argv[1]) if len(sys.argv)>1 else {}
ORDER=['asad-ramzanali','sam-manning','ioana-marinescu','brad-littlejohn','will-raderman','sam-hiner','devesh-kodnani','mary-olson','bharat-chandar',
       'michael-toscano','ganesh-sitaraman','oren-cass','roy-bahat','mike-kubzansky','don-gips','elizabeth-wilkins','sam-hammond']
os.makedirs(S+'/out',exist_ok=True); res={}
for line in open(S+'/lm.jsonl'):
    d=json.loads(line); who=os.path.splitext(d['file'])[0]; a=ADJ.get(who,{})
    x,y,w,h=d['box']; lp=d['leftPupil'][0]; rp=d['rightPupil'][0]
    eye=((lp[0]+rp[0])/2,(lp[1]+rp[1])/2); chin=max(d['contour'],key=lambda p:p[1])
    m=(w+(chin[1]-eye[1])/0.708)/2                                  # the same head measure as the team portraits
    im=cv2.imread(S+'/src/'+d['file']); H,W=im.shape[:2]; cx=x+w/2
    mk=cv2.imread(S+'/mask/'+who+'.png',0)
    crown=None
    if mk is not None:                                              # top of the hair, from the person matte
        rows=np.where((mk[:, max(0,int(cx-0.5*m)):int(cx+0.5*m)]>128).any(axis=1))[0]
        crown=float(rows[0]) if len(rows) else None
    lo,hi=min(cx,W-cx),max(cx,W-cx)
    fw=min(m/a.get('T',T), lo/(0.5-OFF), W, H)                      # as wide as the head size asks, the photo allowing
    x0=min(max(cx-fw/2+a.get('dx',0)*fw,0),W-fw)
    y0=eye[1]-a.get('E',E)*fw+a.get('dy',0)*fw
    if crown is not None and crown-y0<0.04*fw: y0=crown-0.04*fw     # keep a little air above the hair when the photo has it
    y0=min(max(y0,0),H-fw)
    fh=min(a.get('tall',TALL)*fw,H-y0)
    xi,yi,wi,hi_=int(round(x0)),int(round(y0)),int(round(fw)),int(round(fh))
    crop=im[yi:yi+hi_, xi:xi+wi]
    oh=int(round(1080*hi_/wi))
    out=cv2.resize(crop,(1080,oh),interpolation=cv2.INTER_AREA if wi>1080 else cv2.INTER_LANCZOS4)
    cv2.imwrite(S+'/out/person-%s.png'%who,out); res[who]=out
    print('%-20s head %.3f of width  file 1080x%d  source px used %dx%d (scale %.2f)  eye line %.2f  off-centre %+.3f  crown %s' % (
        who, m/fw, oh, wi, hi_, 1080/fw, (eye[1]-y0)/fw, (cx-(x0+fw/2))/fw, 'cut by photo' if crown is not None and crown<=1 else '%.2f'%((crown-y0)/fw) if crown is not None else '?'))
def grid(ts,cols,gap=10):
    h,w=ts[0].shape[:2]; r=(len(ts)+cols-1)//cols
    g=np.full((r*h+(r+1)*gap, cols*w+(cols+1)*gap,3),43,np.uint8)
    for i,t in enumerate(ts):
        yy=gap+(i//cols)*(h+gap); xx=gap+(i%cols)*(w+gap); g[yy:yy+h,xx:xx+w]=t
    return g
cards=[]; modals=[]
for k in ORDER:
    if k not in res: continue
    t=res[k]; c=t[:1080].copy(); c[:int(1080*.124), int(1080*.8):]=(40,40,40)   # the card: top square, notch top right
    cards.append(cv2.resize(c,(320,320),interpolation=cv2.INTER_AREA))
    mh=t.shape[0]; mw=int(round(mh*0.715)); modals.append(cv2.resize(t[:, (1080-mw)//2:(1080-mw)//2+mw],(250,350),interpolation=cv2.INTER_AREA))   # the pop-up: full height, middle column
cv2.imwrite(S+'/sheet-cards.jpg',grid(cards,6),[cv2.IMWRITE_JPEG_QUALITY,88])
cv2.imwrite(S+'/sheet-modals.jpg',grid(modals,9),[cv2.IMWRITE_JPEG_QUALITY,88])
