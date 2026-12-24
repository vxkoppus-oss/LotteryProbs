import sys
p=sys.argv[1];s=open(p).read()
def sub(a,b):
    global s
    assert s.count(a)==1,a
    s=s.replace(a,b)
sub("tl:{n:'10eLotto',N:90,k:10,d:20}});","tl:{n:'10eLotto',N:90,k:10,d:20},sv:{n:'SiVinceTutto',N:90,k:12,d:6,w:1,r:['6','5','4','3','2']},sw:{n:'Super Win for Life',N:90,k:6,d:8,w:7,r:['6','5','4','3','2']}});")
sub("'wl','lo','tl'],","'wl','lo','tl','sv','sw'],")
sub("Object.assign(M,{","Object.assign(M,{sv:['Not fixed (2 numbers)','Depends on the draw’s prize pool'],sw:['5 €','10,000 € a month for 20 years'],")
sub("+{loto:'2.20 € per grid',","+{sv:'5 €',sw:'2 €',loto:'2.20 € per grid',")
sub("top=pm(g.k)","top=pm(Math.min(g.k,g.d))")
sub("tl:'#9a3412',","tl:'#9a3412',sv:'#065f46',sw:'#1e40af',")
if 'async function load(x)' in s:
    sub("ed:'ed'}[x]","ed:'ed',se:'se',md:'md',ej:'ej',lo:'lo',tl:'tl'}[x]")
    for a,b in [('Loto, EuroMillions and EuroDreams load automatically.','Some games load automatically.'),('Loto, EuroMillions et EuroDreams se chargent seuls.','Certains jeux se chargent seuls.'),('Loto, EuroMillions y EuroDreams se cargan solos.','Algunos juegos se cargan solos.'),('Loto, EuroMillions ed EuroDreams si caricano da soli.','Alcuni giochi si caricano da soli.'),('Loto, EuroMillions und EuroDreams laden automatisch.','Einige Spiele laden automatisch.')]:
        s=s.replace(a,b)
open(p,'w').write(s)
