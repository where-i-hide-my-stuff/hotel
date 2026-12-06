def lum(h):
    h=h.lstrip('#'); r,g,b=[int(h[i:i+2],16)/255 for i in (0,2,4)]
    f=lambda c:c/12.92 if c<=0.03928 else ((c+0.055)/1.055)**2.4
    return 0.2126*f(r)+0.7152*f(g)+0.0722*f(b)
def cr(a,b):
    la,lb=lum(a),lum(b); hi,lo=max(la,lb),min(la,lb); return (hi+0.05)/(lo+0.05)
P={
'A Sunlit Arc':dict(bg='#FBF3E4',surface='#FFFFFF',ink='#1E2A3A',muted='#4A5A6B',primary='#1A6794',cta='#C23F26',ctatext='#FFFFFF',accent='#FFB43B'),
'B Terrace Editorial':dict(bg='#F7EEDF',surface='#FFFAF1',ink='#2B2118',muted='#5C4B3C',primary='#A04526',cta='#A04526',ctatext='#FFFFFF',accent='#8DB255'),
'C Tide Line':dict(bg='#F1FAF9',surface='#FFFFFF',ink='#0F2A3A',muted='#3F5B6B',primary='#0B6E99',cta='#0B6E99',ctatext='#FFFFFF',accent='#FFB43B'),
}
CH=lambda p:[('ink on bg',p['ink'],p['bg'],4.5),('ink on surface',p['ink'],p['surface'],4.5),('muted on bg',p['muted'],p['bg'],4.5),('primary text on bg',p['primary'],p['bg'],4.5),('button text on button',p['ctatext'],p['cta'],4.5),('button vs bg (UI)',p['cta'],p['bg'],3.0),('ink on accent',p['ink'],p['accent'],4.5)]
if __name__=='__main__':
    for n,p in P.items():
        print(n)
        for l,a,b,t in CH(p):
            r=cr(a,b); print(f'  {l:22s} {a} on {b} = {r:.2f} {"PASS" if r>=t else "FAIL"} (need {t})')
