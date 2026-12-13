# R14–R20 · Ricerche sulle sezioni scoperte

Fase D del piano P01, 13 dicembre 2026, fatta su richiesta del committente per tutte le sezioni che la fase C ha trovato vuote o deboli. Metodo: poche ricerche sul web per trovare fonti e parole chiave, poi una **prova di resa**. `script/prova_fase_d.py` ha lanciato 58 ricerche di Google News e 2 feed sul PC del committente e ha raccolto 800 titoli degli ultimi 30 giorni (`dati/prova-fase-d-2026-12-13.csv`, ricerche in `fonti/prova-fase-d.csv`). I giudizi sono miei, dati leggendo i titoli.

> **Nota del controllo (13 dicembre, sera).** Nove delle ricerche entrate nell'elenco di ogni giorno erano state riscritte unendo più ricerche provate, quindi nella forma finale non erano mai partite. Sono state riprovate sul PC: rispondono tutte. I numeri sono nel paragrafo «Che cosa cambia». Il dettaglio è in `rapporti/2026-12-13-controllo-fasi-A-D.md`.

**Sintesi.** Per nessuna di queste sezioni esiste una testata dedicata. Le notizie stanno nella stampa generale e si pescano con ricerche di Google News scritte bene: nomi propri più parole d'evento. Le ricerche generiche portano rumore. Quelle con i nomi delle aziende o con un tema stretto rendono. Le ricerche utili sono entrate nell'elenco di ogni giorno (`fonti/ricerche-google-news.csv`); le fonti nuove sono in `fonti/fonti-nuove-fase-c-d.csv`.

## R14 · Vita di fabbrica (lavoro, sicurezza, incidenti, pellet)

| Ricerca o fonte | Titoli in 30 giorni | Che cosa porta | Giudizio |
|---|---|---|---|
| sciopero o licenziamenti + «acqua minerale» o «materie plastiche» (it) | 10 | tutta la vertenza San Benedetto a Scorzè, dall'annuncio all'accordo in Regione | **alta**: funziona perché c'è un nome |
| «incendio azienda plastica» (it) | 47 | incendi di impianti di rifiuti (Argeco ad Argenta), più molto rumore da un sito locale | bassa: nessuna fabbrica di preforme |
| «plastics plant» / «plastics factory» fire (en) | 14 | impianti chimici, una fabbrica di plastica in Turchia e una in Kosovo | bassa |
| «bottling plant» fire o explosion (en) | 19 | quasi tutto gas in bombole (Grecia) | da togliere |
| infortunio + pressa o stampaggio (it) | 6 | infortuni generici | bassa |
| «gomma plastica» contratto o sindacati (it) | 5 | contratti, energia e circolarità per i trasformatori | media |
| nurdles o «plastic pellets» spill (en) | 10 | il seguito dello sversamento nel Tyne (Regno Unito) | **media-alta**: è il tema pellet |
| Brand Kunststoffwerk (de) | 7 | incendi generici | bassa |
| OSHA plastics (en) | 3 | Formosa Plastics in Texas | bassa |
| ISHN, due feed | 58 | sicurezza sul lavoro negli Stati Uniti, nessun titolo sulla plastica | bassa |

**Cose da sapere.**
- Il contratto nazionale gomma-plastica è stato rinnovato con l'ipotesi d'accordo del 10 dicembre 2025, per il triennio 2026–2028 ([Assolombarda](https://www.assolombarda.it/servizi/assistenza-sindacale/informazioni/rinnovo-ccnl-per-l2019industria-della-gomma-plastica-e-cavi-elettrici-ed-affini-26-1-2023-2013-ipotesi-di-accordo-10-12-2025)). Va in una pagina fissa.
- Il regolamento europeo sulle perdite di granuli (2025/2365, [EUR-Lex](https://eur-lex.europa.eu/eli/reg/2025/2365/oj)) è **in vigore dal 16 dicembre 2025** ([Commissione europea](https://environment.ec.europa.eu/news/new-law-reducing-microplastic-pollution-enters-force-2025-12-16_en), riletta nel controllo). Vale per chi gestisce impianti con 5 tonnellate di granuli l'anno o più; le imprese medie e grandi sopra le 1.500 tonnellate l'anno devono avere un certificato di conformità o un'autorizzazione; per le piccole le regole sono più semplici ([Pew](https://www.pew.org/de/research-and-analysis/articles/2025/12/09/eu-adopts-first-regional-framework-to-stop-plastic-pellet-pollution)). Le date da cui scattano i singoli obblighi non sono state verificate. Riguarda chi compra granulo di PET, cioè ogni fabbrica di preforme.
- **Regola per ogni giorno:** una ricerca con i nomi delle aziende italiane del registro (San Benedetto, SIPA, Sacmi, Plastipak, Garda Plast…) più sciopero, licenziamenti, incendio, infortunio; più la ricerca sui pellet. Le ricerche generiche sugli incendi vanno tolte.

## R15 · Salute e richiami

| Ricerca o fonte | Titoli | Che cosa porta | Giudizio |
|---|---|---|---|
| «bottled water» recall (en) | 49 | richiamo negli Stati Uniti di acqua frizzante **per un difetto della bottiglia** (rischio di tagli); il caso Bisleri in India (campioni non conformi, test su tutti i marchi); PFAS in un'acqua del Connecticut | **alta** |
| microplastics «bottled water» (en) | 12 | divulgazione; il tribunale di Madras che sollecita le etichette sulle microplastiche in India | media |
| Mineralwasser Rückruf o Test (de) | 37 | i test di Öko-Test sulle acque minerali, ma anche tutti gli altri test della rivista | media: va ristretta a «Mineralwasser» |
| microplastiche / richiamo acqua (it) | 3 / 0 | le classifiche di Altroconsumo | bassa |
| antimonio o acetaldeide (en) | 0 | nulla, come nella fase A | da tenere solo come sentinella |
| EFSA e riciclato (en) | 0 | nulla: i pareri EFSA non fanno notizia | vale la pagina ufficiale |
| «food contact» + «recycled PET» (en) | 18 | rumore e società di ricerche di mercato | da togliere |

**Pagine fisse da aggiungere:** gli avvisi e richiami del Ministero della Salute ([salute.gov.it](https://www.salute.gov.it/new/it/avvisi/avvisi-e-richiami-di-prodotti-alimentari/)) e la pagina EFSA sui processi di riciclo della plastica ([EFSA](https://www.efsa.europa.eu/en/node/877491)), da controllare una volta al mese. Le banche dati dei richiami (RASFF, openFDA, RappelConso) sono già nel registro.

## R16 · Materie prime (paraxilene, PTA, MEG)

| Ricerca o fonte | Titoli | Che cosa porta | Giudizio |
|---|---|---|---|
| paraxylene, PTA, MEG (en) | 22 | quasi tutto **Fibre2Fashion**: prezzi settimanali della filiera del poliestere, chiusure di capacità di PTA in Giappone, il nuovo impianto di PTA di GAIL in India; più ChemAnalyst | **alta** |
| 瓶片 价格 e PTA 期货 (zh) | 32 | chiusure giornaliere dei future cinesi sul PET per bottiglie (codice PR), sul PTA e sul glicole (Stockstar, Sina, Eastmoney) | **media-alta**: un numero al giorno |
| «bottle grade» PET China (en) | 2 | nulla | da togliere |
| Hormuz e petrolchimica (en) | 2 | poco | bassa |

**Fibre2Fashion** era nel registro solo come candidata: la promuovo fra le fonti. Il prezzo dei future cinesi sul PET può diventare un numero fisso del sito, aggiornato ogni giorno.

## R17 · Materiali concorrenti

| Ricerca o fonte | Titoli | Che cosa porta | Giudizio |
|---|---|---|---|
| «aluminium cans» beverage (en) | 20 | quasi tutto **AL Circle**: nuove linee di lattine (Ball in India, Vietnam, Galles), riciclo delle lattine al 76,5% in Europa | **alta** |
| «paper bottle» (en) | 20 | mese ricco: la bottiglia di carta dell'UCL e quella di Life Water con Pulpex. Molti doppioni | **alta** come sentinella |
| Avantium PEF (en) | 9 | la sala stampa di Avantium (raccolta di 55 milioni, estensione del contatto alimentare) | media-alta |
| Mehrweg (de) | 1 | lo studio UBA: il ricaricabile cresce ma anche il monouso | media |
| lattine e vuoto a rendere (it) | 9 | CIAL e alluminio | bassa |
| «glass bottles» returnable (en) | 9 | poco | bassa |

## R18 · Opinione pubblica e cause

| Ricerca o fonte | Titoli | Che cosa porta | Giudizio |
|---|---|---|---|
| «plastics treaty» negotiations (en) | 13 | il nuovo testo del trattato ONU e le critiche (CIEL, Guardian, Ocean Conservancy) | **alta** |
| «Break Free From Plastic» o «brand audit» (en) | 9 | gli audit nei supermercati, il divieto UE di esportare rifiuti di plastica | media-alta |
| «bouteilles en plastique» (fr) | 10 | in Francia gli imballaggi monouso crescono; «la bottiglia d'acqua di plastica resiste» (La Croix) | media |
| «plastic bottles» ban (en) | 22 | divieti locali soprattutto in India; la Turchia vieta alcuni monouso dal 2028 | media-bassa |
| greenwashing e cause sul «100% riciclabile» (en, it) | 0 | nessun caso nel mese | da tenere come sentinella: costa nulla |

Le cause note (Volvic in Francia, Nestlé in Polonia, le cause statunitensi sul «100% riciclabile») escono a ondate. Le fonti da guardare restano BEUC, ClientEarth e Truth in Advertising, già nel registro.

## R19 · Consumi e stagione

| Ricerca o fonte | Titoli | Che cosa porta | Giudizio |
|---|---|---|---|
| «sugar tax» o «soda tax» (en) | 27 | Germania dal 2028, Paesi Bassi dal 2030, Polonia, Nigeria, Berkeley | **alta**: le tasse spostano i volumi delle bibite |
| «bottled water» sales (en) | 60 | mese anomalo: corsa alle scorte d'acqua nel Regno Unito e negli Stati Uniti (campagna «Be Ready», guasti tecnologici); The Grocer sul caldo; i conti di Spritzer in Malesia | media: tanta ripetizione |
| «acqua minerale» consumi o vendite (it) | 20 | Il Sole 24 Ore sulle vendite, l'Annuario Acquitalia (Beverfood) | media-alta |
| «Coca-Cola» volumes (en) | 60 | finanza e consigli di borsa | da togliere |
| NielsenIQ o Circana (en) | 69 | quasi tutto alcol | bassa |
| Mineralwasser Absatz (de) | 15 | acqua del rubinetto | da togliere |

## R20 · Preforme in Cina e Medio Oriente

| Ricerca o fonte | Titoli | Che cosa porta | Giudizio |
|---|---|---|---|
| 珠海中富 o 紫江企业 (zh) | 22 | annunci di borsa dei due maggiori produttori cinesi di preforme e bottiglie: Zhuhai Zhongfu vende il 100% di Hangzhou Zhongfu; risultati di Zijiang. Molti titoli sui flussi di borsa | **media-alta**: è l'unica finestra sulle preforme cinesi |
| 瓶坯 (zh, «preforma») | 7 | rumore | bassa |
| preform + paesi del Golfo o del Nord Africa (en) | 3 | nulla | da togliere |
| مصنع عبوات بلاستيكية (ar, «fabbrica di imballaggi in plastica») | 21 | l'Arabia Saudita aggiunge 150.000 t di capacità; un nuovo impianto di Yas Pack; Tetra Pak in Egitto | media: va letto in arabo |

Il buco resta in parte aperto. Per la Cina valgono gli annunci di Zhuhai Zhongfu e Zijiang, più i prezzi di SunSirs e CCFGroup. Per il Medio Oriente valgono Packaging MEA, Zawya e la ricerca in arabo. Nessuna fonte dà notizie regolari sulle fabbriche di preforme del Golfo.

## Che cosa cambia

1. **Ricerche di ogni giorno.** In `fonti/ricerche-google-news.csv` sono entrate 17 ricerche nuove, una o più per sezione. Dopo il controllo l'elenco conta **60 ricerche**. Riprova del 13 dicembre sera, titoli in 30 giorni nella forma finale: aziende italiane più sciopero, licenziamenti, incendio o infortunio 68 (tutta la vertenza San Benedetto); granuli dispersi 10; Öko-Test e richiami di acqua minerale 21 (un quarto riguarda davvero l'acqua); paraxilene, PTA e MEG 9; future cinesi 7 (una chiusura al giorno, Stockstar); lattine 18; Mehrweg 16; i due gruppi cinesi 22; la ricerca in arabo 20. La ricerca sul greenwashing resta a zero e fa da sentinella. Tolta «plastic bottle factory fire», che in due raccolte ha dato solo cronaca nera. La ricerca nuova in portoghese ha dato zero titoli e quella in spagnolo 6: accanto è tornata «botellas PET».
2. **Fonti nuove** (`fonti/fonti-nuove-fase-c-d.csv`, ora riportate anche nel registro): AL Circle, Stockstar per i future cinesi, The Grocer, CIEL, gli avvisi del Ministero della Salute, il contratto gomma-plastica, più quelle trovate nella fase C e quattro siti di rumore da escludere. Fibre2Fashion e la pagina EFSA erano già nel registro: la prima è promossa, la seconda ha l'indirizzo nella nota.
3. Le sezioni restano tutte coperte, ma vita di fabbrica, salute e Medio Oriente dipenderanno sempre da ricerche per nome. Le notizie arriveranno a ondate, non tutti i giorni.

## Limiti

- Un solo mese di prova.
- I titoli sono stati letti, gli articoli no.
- Google News restituisce al massimo circa 100 risultati per ricerca.
- La prova è stata fatta il 13 dicembre: alcune ricerche (cause, richiami) danno zero in un mese tranquillo e molto in uno caldo.
