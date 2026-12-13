import csv,json,os,re,sys,collections
base=sys.argv[1]; H=base+'/script/_tmp/'
C=json.load(open(H+'contesto.json')); S=json.load(open(H+'sintesi.json'))
rows=list(csv.DictReader(open(base+'/fonti/registro-fonti-grezzo.csv',encoding='utf-8-sig')))
OV={}
for l in open(base+'/fonti/registro-correzioni.txt',encoding='utf-8'):
    l=l.rstrip('\n')
    if not l or l.startswith('#'): continue
    p=l.split('|'); OV[p[0]]=p[1:]
SEZ={'0':'Strumenti di ricerca','1':'Attualità','2':'Fabbriche nel mondo','3':'Ambiente e riciclo','4':'Tecnologia di produzione','5':'Macchine e sistemi','6':'Ricerca e brevetti','7':'Mercato e prezzi','8':'Materie prime e geopolitica','9':'Frontiera commerciale','10':'Norme e politiche','11':'Clienti a valle','12':'Materiali concorrenti','13':'Altri usi del PET','14':'Opinione pubblica e cause','15':'Salute e richiami','16':'Consumi e stagione','17':'Finanza e proprietà','18':'Standard tecnici','19':'Vita di fabbrica','21':'Fiere, eventi e formati'}
DEF={'resina':'2','mercato':'7','preforme':'2','macchine':'5','riciclo':'3','norme':'10','ricerca':'6','valle':'11','italia':'1','asia':'1','resto-mondo':'1','laterali':'21'}
SL=lambda s:s.split()
SECT={}
for k,v in {
'1':'petpla.net petnology.com plastech.pl packaging-gateway.com kunststoffweb.de plasticker.de packaging-journal.de plasticosemrevista.com.br ambienteplastico.com plastinfo.ru plastik-ambalaj.com packagingmea.com packagingnews.com.au alimarket.es polimerica.it plastmagazine.it plastix.it plastonline.org neue-verpackung.de canplastics.com k-zeitung.de interempresas.net arandanet.com.br mundoplast.com embalagemmarca.com.br packagingmag.co.za plasticsinfo.co.za interplast.pt packnews.se packonline.nl verpakkingsmanagement.nl packagingherald.cz plastics.ru unipack.ru engarrafadormoderno.com.br indianchemicalnews.com thepackman.in adsalecprj.com wkaiglobal.com federazionegommaplastica.it alimentibevande.it italiaimballaggio.it polymeric.polimerica.it plastico.com',
'2':'plastipak.com blog.alpla.com retalgroup.com resilux.com petainer.com valgroupco.com niagarawater.com honchuan.com sgt-pet.com ringcontainer.com pretiumpkg.com visy.com mpact.co.za grahampackaging.com polyoakpackaging.co.za envases.mx pactgroup.com novapet.com equipolymers.com lottechem.com sasa.com.tr ineos.com fenc.com',
'3':'resource-recycling.com petcore-europe.org renewable-carbon.eu euwid-recycling.com euwid-recycling.de reloopplatform.org container-recycling.org napcor.com forum-pet.de buonrendere.it coripet.it corepla.it ippr.it assorimap.it riciclanews.it petrecycling.ch petco.co.za petbottle-rec.gr.jp jcpra.or.jp amut.it starlinger.com',
'4':'pti-usa.com airbestpractices.com bmt-ni.com mjspackaging.com',
'5':'plasticsmachinerymanufacturing.com macplas.it amaplast.org ucima.it piovan.com',
'7':'sunsirs.com polymerupdate.com oilchem.net fiber.oilchem.net plast.sci99.com sci99.com cnc.ccfgroup.com pet.ccfgroup.com ccfgroup.com 100ppi.com chemorbis.com kiweb.de pieweb.plasteurope.com plasteurope.com barchart.com in.tradingview.com english.czce.com.cn news.10jqka.com.cn cls.cn cs.com.cn notice.10jqka.com.cn chemxplore.com woodmac.com fastmarkets.com',
'8':'opis.com hydrocarbonprocessing.com polyestertime.com drewry.co.uk eia.gov chemengonline.com globalenergymonitor.org czapp.com environmentalintegrity.org',
'9':'globaltradealert.org trade.gov gtai.de public-file.trade-remedies.service.gov.uk gov.uk squirepattonboggs.com blogs.duanemorris.com wto.org notifications.wto.org dgtr.gov.in ticaret.gov.tr cbsa-asfc.gc.ca citt-tcce.gc.ca policy.trade.ec.europa.eu usitc.gov govinfo.gov trungtamwto.vn elceo.com mlex.com',
'11':'packagingeurope.com beveragedaily.com bevindustry.com foodbev.com foodnavigator.com coca-colacompany.com just-drinks.com trellis.net packagingstrategies.com',
'12':'metalpackagingeurope.org newsroom.avantium.com avantium.com ball.com cancentral.com canmaker.com glass-international.com feve.org duh.de',
'13':'innovationintextiles.com textileexchange.org packagingnews.co.uk faerch.com syre.com ambercycle.com reju.com fibre2fashion.com',
'14':'beuc.eu breakfreefromplastic.org brandaudit.breakfreefromplastic.org clientearth.org truthinadvertising.org asyousow.org beyondplastics.org plasticpollutioncoalition.org changingmarkets.org greenpeace.org oceana.org upstreamsolutions.org zerowasteeurope.eu plasticslitigationtracker.org ecostandard.org ilfattoalimentare.it ilsalvagente.it news.mongabay.com grist.org',
'15':'foodpackagingforum.org efsa.europa.eu connect.efsa.europa.eu hfpappexternal.fda.gov fda.gov food.ec.europa.eu food-safety.com eurofins.com sgs.com ehn.org news.osu.edu',
'16':'beverfood.com bottledwater.org nielseniq.com euromonitor.com raboresearch-beverages.libsyn.com beveragemarketing.com assobibe.it naturalmineralwaterseurope.org unesda.eu americanbeverage.org australianbeverages.org',
'17':'alpek.com indoramaventures.com beta.indoramaventures.com bebeez.it ilsole24ore.com packagingdive.com quartr.com bmv.com.mx go.plantemoran.com investmentbanking.deloitte.com bain.com esgdive.com',
'18':'cetie.org recyclass.eu plasticsrecycling.org epbp.org isbt.com cencenelec.eu iscc-system.org bsigroup.com dqsglobal.com ecovadis.com brcgs.com corvaglia.com unitedcaps.com bericap.com',
'21':'icisnews-europe.podomatic.com podomatic.com rss.buzzsprout.com buzzsprout.com anchor.fm feed.podbean.com media.rss.com rss.com rss.libsyn.com feeds.soundcloud.com feeds.transistor.fm packaging-people.podigee.io foodbevawards.com pentawards.com worldstar.org verpackung.org prime.packagingmea.com showsbee.com tradefairdates.com neventum.com eventseye.com expomap.ru messen.de',
'6':'eurekalert.org phys.org juve-patent.com ivv.fraunhofer.de iris.cnr.it politesi.polimi.it fedoa.unina.it amslaurea.unibo.it thesis.unipd.it cordis.europa.eu api.nsf.gov bottle.org',
}.items():
    for d in SL(v): SECT[d]=k
TLD={'it':'it','de':'de','at':'de','ch':'de','fr':'fr','es':'es','mx':'es','cl':'es','ar':'es','br':'pt','pt':'pt','pl':'pl','ru':'ru','tr':'tr','nl':'nl','se':'sv','dk':'da','fi':'fi','no':'no','cz':'cs','ro':'ro','gr':'el','cn':'zh','tw':'zh','jp':'ja','kr':'ko','vn':'vi','th':'th','id':'id'}
LANG={}
for k,v in {'zh':'oilchem.net fiber.oilchem.net plast.sci99.com sci99.com cnc.ccfgroup.com 100ppi.com wkaiglobal.com adsalecprj.com nongfuspring.com chinabeverage.org 21cp.com ccfei.com uanalyze.com.tw',
 'ja':'excite.co.jp logi-today.com ssnp.co.jp jcpra.or.jp chemicaldaily.co.jp chemical-news.com env.go.jp jetro.go.jp',
 'ko':'chemlocus.co.kr hkbs.co.kr vegannews.co.kr korea.kr motir.go.kr',
 'th':'thansettakij.com bangkokbiznews.com thaipublica.org','id':'katadata.co.id lestari.kompas.com voi.id',
 'tr':'ekonomim.com ntv.com.tr karekod.org haberturk.com plastik-ambalaj.com turkchem.net pagev.org foreks.com ambalaj.org.tr ticaret.gov.tr',
 'es':'interempresas.net mundoplast.com residuosprofesional.com retema.es ecoembes.com maldita.es ambienteplastico.com elceo.com milenio.com amp.milenio.com infobae.com plastico.com vinetur.com connectamericas.com equiplast.com alimarket.es',
 'pt':'embalagemmarca.com.br arandanet.com.br','ru':'rupec.ru retail.ru kommersant.ru expomap.ru',
 'fr':'recyclage-recuperation.fr lsa-conso.fr usinenouvelle.com plastiques-caoutchoucs.com elipso.org citeo.com quebec.ca lapresse.ca protegez-vous.ca aria.developpement-durable.gouv.fr data.economie.gouv.fr',
 'de':'about-drinks.com gruppe.schwarz schwarz-produktion.com kunststoffverpackungen.de presseportal.de',
 'vi':'nguoiquansat.vn moit.gov.vn trungtamwto.vn antidumping.vn',
 'en':'sunsirs.com plastech.pl petbottle-rec.gr.jp nisseiasb.co.jp aokitech.co.jp vietnamnews.vn en.vneconomy.vn thesaigontimes.vn vietnamplus.vn nationthailand.com bangkokpost.com kaohooninternational.com reccessary.com en.antaranews.com polymeric.polimerica.it frigel.com antaresvisiongroup.com machinesitalia.org renewablematter.eu otto-hofstetter.swiss imdvista.ch plasticsrecyclers.eu euwid-recycling.com interpack.com k-expo.com petnology-conference.com mexicoindustry.com euroweeklynews.com riotimesonline.com english.czce.com.cn eping.wto.org'}.items():
    for d in SL(v): LANG[d]=k
MULTI={'youtube.com','youtu.be','news.google.com','google.com','bing.com','petrecycling.ch'}
def area(d,amb,lg):
    t=d.rsplit('.',1)[-1]
    if amb=='italia' or t=='it': return 'Italia'
    if t in('de','at','ch','swiss') or lg=='de': return 'area tedesca'
    if t in('cn','tw','jp','kr','vn','th','id','my','ph','in','au','nz','sg') or lg in('zh','ja','ko','vi','th','id'): return 'Asia-Pacifico'
    if t in('br','mx','cl','ar') or (lg in('pt','es') and t not in('pt','es')): return 'America Latina'
    if t in('es','pt','fr','nl','pl','se','dk','fi','no','cz','ro','gr','be','ie','uk') or lg in('fr','es','nl','pl','sv','da','fi','no','cs','ro') : return 'Europa'
    if t=='eu' or 'europa.eu' in d: return 'Europa'
    if t in('ru',) or lg=='ru': return 'Russia'
    if t=='tr' or lg=='tr': return 'Turchia'
    if t in('za','ng','ke','eg','ae','sa','pk') : return 'Medio Oriente e Africa'
    if t in('gov','us','ca') or d.endswith('.gov'): return 'Nord America'
    return {'asia':'Asia-Pacifico','resto-mondo':'altro'}.get(amb,'mondo')
SCALE=['bassa','media-bassa','media','media-alta','alta']
def norm(j):
    j=j.lower().replace('*','')
    pres='presunt' in j
    j=re.sub(r'(utilit[àa]|giudizio|presunta|:)','',j).strip()
    m=re.match(r'(media-alta|medio-alta|media-bassa|medio-bassa|bassa-media|alta|alto|media|medio|bassa|basso|scartat\w*)',j)
    if not m: return None,pres
    w=m.group(1)
    w={'medio-alta':'media-alta','medio-bassa':'media-bassa','bassa-media':'media-bassa','alto':'alta','medio':'media','basso':'bassa'}.get(w,w)
    if w.startswith('scartat'): w='scartata'
    return w,pres
GOV=re.compile(r'(\.gov(\.\w\w)?$|\.gc\.ca$|\.go\.(jp|kr)$|\.gouv\.fr$|europa\.eu$|\.gob\.\w\w$|\.gov\.\w\w$|wto\.org$|parliament|\.gv\.at$)')
out=[];stat=collections.Counter()
for r in rows:
    d=r['dominio'];s=S[d];amb=r['ambito_principale'];T=set(s['T'])
    js=[];pres=False;fromf=[]
    for j in s['J']:
        f,txt=j.split(':',1);w,p=norm(txt)
        if w: js.append((f,w)); pres|=p
    rep=[w for f,w in js if f=='RAP']
    cand=[w for f,w in js if w in SCALE]
    origine=''
    if rep: g=max(rep,key=SCALE.index) if all(x in SCALE for x in rep) else rep[0]; origine='rapporto'
    elif cand: g=max(cand,key=SCALE.index); origine='+'.join(sorted({f for f,w in js if w==g}))
    elif r['giudizio']: g=r['giudizio']; origine='grezzo'
    else: g=''
    if pres and not rep: origine+=' (presunto)'
    st=r['stato']; snip=C[d][0]['s'].lower()
    if g and g!='scartata':
        ruolo='fonte'
        if 'scartata' in st and SCALE.index(g)<=1 and not rep: ruolo='scartata'
        if pres and not rep: ruolo='candidata'
    elif g=='scartata' or ('scartata' in st):
        ruolo='scartata'
    elif 'S' in T and not ('P' in T):
        ruolo='candidata' if re.search(r'non apert|non verificat|vista solo|da provare',snip) and not re.search(r'morta|ferm|non è|attenzione|scartat',snip) else 'scartata'
    elif 'P' in T or 'T' in T:
        ruolo='candidata'
    else:
        ruolo='citazione'
    if ruolo=='scartata' and g!='scartata' and not g: pass
    if g=='scartata': g=''
    acc=''
    if 'pagamento' in st: acc='parziale: titoli liberi, testo a pagamento'
    if 'bloccata' in st: acc='bloccata agli script' + ('; a pagamento' if 'pagamento' in st else '')
    sez=SECT.get(d,'10' if 'europa.eu' in d else DEF.get(amb,''))
    nota=[]
    if js:
        u=[];[u.append(f'{f} {w}') for f,w in js if f'{f} {w}' not in u]
        nota.append('giudizi: '+'; '.join(u))
    if d in OV:
        o=OV[d]
        if o[0]: ruolo=o[0]
        if o[1]:
            g=o[1]
            fs=sorted({f for f,w in js if w==g})
            origine='rapporto' if g in rep else ('+'.join(fs) if fs else (re.match(r'(fase [CD]|controllo)',o[4]).group(1) if re.match(r'(fase [CD]|controllo)',o[4]) else 'fase A')+' (Claude)')
        if o[2]: sez=o[2]
        if o[3]: acc=o[3]
        if o[4]: nota.insert(0,o[4])
    if ruolo=='fonte':
        ruolo='fonte-riferimento' if (GOV.search(d) and not r['feed']) else 'fonte-notizie'
    if ruolo in('fonte-notizie','fonte-riferimento') and not acc: acc='libero'
    if ruolo=='candidata' and not acc: acc='non provato'
    if ruolo=='candidata' and not g: g='da-misurare'
    if ruolo=='citazione': g='';origine=''
    if ruolo in('citazione','scartata'): sez=''
    if g=='da-misurare': origine=''
    if ruolo=='scartata' and g not in('bassa',''): pass
    lg='multilingue' if d in MULTI else LANG.get(d) or TLD.get(d.rsplit('.',1)[-1]) or ('it' if amb=='italia' else 'en')
    if d.endswith('.ch') and d not in LANG and d!='petrecycling.ch': lg='de'
    out.append(dict(dominio=d,ruolo=ruolo,giudizio=g,origine_giudizio=origine if g else '',sezione=f'{sez} {SEZ.get(sez,"")}'.strip(),area=area(d,amb,lg),lingua=lg,accesso=acc,feed=r['feed'],url_principale=r['url_principale'],citazioni=r['citazioni'],ricerche='+'.join(x for x in s['files'] if x!='RAP')+('+rapporto' if s['rep'] else ''),note=' | '.join(nota)))
    stat[ruolo]+=1
# Fonti trovate nelle fasi C e D: non stanno nel registro grezzo, si aggiungono qui.
_fn=base+'/fonti/fonti-nuove-fase-c-d.csv'
if os.path.exists(_fn):
    _gia={x['dominio'] for x in out}
    with open(_fn,encoding='utf-8-sig',newline='') as _f:
        for n in csv.DictReader(_f):
            d=n['dominio']
            if d in _gia: continue
            ruolo=n['ruolo']; g=n['giudizio']; lg=n['lingua'] or 'en'; fase=n['trovata_in']
            sez='' if ruolo in('citazione','scartata') else n['sezione']
            out.append(dict(dominio=d,ruolo=ruolo,giudizio=g,origine_giudizio=fase+' (Claude)' if g and g!='da-misurare' else '',sezione=f'{sez} {SEZ.get(sez,"")}'.strip(),area=n['area'] or area(d,'',lg),lingua=lg,accesso=n['accesso'],feed='',url_principale=n['url_principale'],citazioni='0',ricerche={'fase C':'R13','fase D':'R14-R20'}.get(fase,fase),note=n['nota']))
            stat[ruolo]+=1
ORD=['fonte-notizie','fonte-riferimento','candidata','citazione','scartata']
GO=['alta','media-alta','media','media-bassa','bassa','da-misurare','']
out.sort(key=lambda x:(ORD.index(x['ruolo']),GO.index(x['giudizio']) if x['giudizio'] in GO else 9,x['sezione'].split()[0].zfill(2) if x['sezione'] else '99',-int(x['citazioni'])))
# Il file va chiuso prima che prova_feed.unisci lo rilegga: lasciato aperto, la coda
# restava in memoria e finiva scritta in mezzo al file definitivo (errore trovato il 2026-12-13).
with open(base+'/fonti/registro-fonti.csv','w',encoding='utf-8-sig',newline='') as _f:
    w=csv.DictWriter(_f,fieldnames=list(out[0].keys()))
    w.writeheader();w.writerows(out)
print(stat)
print(collections.Counter((x['ruolo'],x['giudizio']) for x in out if x['ruolo'].startswith('fonte')))
print(collections.Counter(x['lingua'] for x in out).most_common())
print(collections.Counter(x['sezione'] for x in out if x['ruolo'].startswith('fonte')).most_common())
# Se la fase B ha già provato i feed, riporta i risultati nelle colonne feed_*.
_pf=os.path.join(base,'script','prova_feed.py')
if os.path.exists(_pf):
    import importlib.util
    _sp=importlib.util.spec_from_file_location('prova_feed',_pf); _m=importlib.util.module_from_spec(_sp); _sp.loader.exec_module(_m)
    _m.unisci(base)
# Controllo finale: il file riletto deve avere tutte le righe e lo stesso numero di colonne.
_chk=list(csv.reader(open(base+'/fonti/registro-fonti.csv',encoding='utf-8-sig',newline='')))
assert len(_chk)==len(out)+1 and len({len(x) for x in _chk})==1, 'registro scritto male: %d righe, colonne %s'%(len(_chk),{len(x) for x in _chk})
print('registro scritto e riletto:',len(_chk)-1,'righe,',len(_chk[0]),'colonne')
