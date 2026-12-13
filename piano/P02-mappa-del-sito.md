# P02 · Mappa del sito

Versione 2 del 2026-12-13. È il risultato della fase E del piano P01. Stato: **confermata dal committente il 13 dicembre 2026** («fai le cose come preferisci tu»): valgono le quattro proposte di Claude scritte in fondo. La prima versione del sito è costruita in `docs/` (vedi «Il sito, versione 1»).

## In breve

- Il sito ha tre parti: la **pagina di oggi**, il **flusso di notizie** diviso in 7 temi, e 11 **pagine fisse** con informazioni e link che non scadono.
- I 21 aspetti del rapporto del 12 dicembre non spariscono: sono raggruppati nei 7 temi. Per chi legge, 21 voci di menu sarebbero troppe e molte resterebbero vuote per settimane.
- Dietro ci sono, a oggi, **394 fonti di notizie** (383 siti diversi), **67 fonti di riferimento** per le pagine fisse, **156 feed vivi** e **60 ricerche salvate di Google News**. Tutto è nel registro `fonti/registro-fonti.csv` e in `fonti/ricerche-google-news.csv`.
- Volume atteso: **2 o 3 notizie vere al giorno**, 70–90 al mese. È una stima fatta su un solo mese (13 novembre – 13 dicembre 2026).

## L'albero

```
pet-notizie
├── Oggi                      le notizie del giorno, il numero del giorno, le notizie della settimana
├── Notizie
│   ├── per tema              7 temi (tabella sotto)
│   ├── per area e paese      Europa · Asia e Oceania · Nord America · America Latina · Medio Oriente e Africa · più paesi
│   └── Archivio              le notizie con più di 7 giorni, settimana per settimana
└── Pagine fisse
    ├── Il PET in breve       parole e sigle del mestiere
    ├── Chi è chi             produttori di resina, fabbriche di preforme, costruttori di macchine, riciclatori
    ├── Prezzi                dove si leggono i prezzi e come
    ├── Dazi e commercio      misure in vigore e banche dati
    ├── Norme                 regole europee e italiane che toccano la fabbrica
    ├── Riciclo e cauzione    consorzi, sistemi di deposito, quote di riciclato
    ├── Standard tecnici      colli, tappi, guide di progettazione per il riciclo
    ├── Salute e richiami     banche dati dei richiami, pareri EFSA
    ├── Lavoro e sicurezza    contratto nazionale, banche dati degli incidenti
    ├── Fiere e calendario    fiere, convegni, podcast
    └── Ricerca e brevetti    aggiornata una volta al mese
```

## Il flusso di notizie: 7 temi

Le colonne dei numeri vengono dal registro. «Siti» sono le fonti di notizie del tema; «buone» quelle con giudizio alto o medio-alto; «feed vivi» quelle che uno script può leggere da solo ogni giorno. Le «notizie al mese» sono una stima, fatta sui titoli letti nelle fasi C e D.

| Tema | Che cosa c'è dentro | Aspetti del rapporto | Siti | Buone | Feed vivi | Ricerche Google News | Notizie al mese (stima) |
|---|---|---|---|---|---|---|---|
| 1. Fabbriche e aziende | impianti nuovi e chiusi, acquisizioni, conti, vertenze e incidenti | 2, 17, 19 | 38 | 7 | 12 | 16 | 12–15 |
| 2. Mercato: prezzi, materie prime, dazi | prezzi di PET e riciclato, paraxilene, PTA, MEG, noli, salvaguardie e antidumping | 7, 8, 9 | 39 | 17 | 4 | 5 | 12–15, più un numero al giorno |
| 3. Riciclo e cauzione | riciclo meccanico e chimico, raccolta, deposito cauzionale, vaschette e fibre che usano la stessa scaglia | 3, 13 | 86 | 23 | 36 | 10 | 20–25 |
| 4. Macchine e tecnologia | presse, soffiatrici, stampi, alleggerimento, standard di colli e tappi, ricerca e brevetti | 4, 5, 6, 18 | 52 | 15 | 8 | 5 | 8–10 |
| 5. Norme e leggi | regolamento imballaggi, plastica monouso, contatto con alimenti, plastic tax, granuli | 10 | 13 | 6 | 3 | 1 | 5–8 |
| 6. Clienti, consumi e concorrenti | marchi di acqua e bibite, vendite, tasse sulle bibite, lattina, vetro, carta, PEF | 11, 12, 16 | 33 | 7 | 6 | 7 | 8–12 |
| 7. Salute e opinione pubblica | richiami, microplastiche, cause sulle diciture, ONG, trattato ONU | 14, 15 | 21 | 5 | 6 | 7 | 3–8, a ondate |
| Testate generali | riviste di plastica e imballaggio: alimentano tutti i temi | 1 | 88 | 25 | 42 | 9 | (già contate nei temi) |

A parte restano 2 strumenti di ricerca (Google News e Bing) e 11 fonti su fiere e podcast, che servono le pagine fisse.

**Da dove arrivano le notizie, tema per tema.**

1. **Fabbriche e aziende.** Sale stampa (Plastipak, ALPLA, Indorama, Alpek), Packaging Dive, BeBeez e Il Sole 24 Ore per la proprietà. La parte più viva sono le 16 ricerche per nome d'azienda. Vertenze e incidenti arrivano solo così: la vertenza San Benedetto ha dato 68 titoli in un mese con la ricerca per nomi.
2. **Mercato.** È il tema con più fonti buone (17) e meno feed (4): ICIS, Argus, S&P, ChemOrbis, CCFGroup pubblicano a pagamento e respingono gli script. Le notizie libere arrivano da Google News (ICIS ha dato 10 titoli in un mese), da Fibre2Fashion per paraxilene, PTA e MEG, da EUWID per le scaglie. Il numero del giorno è la chiusura dei future cinesi sul PET per bottiglie e sul PTA (Stockstar). Per i dazi: Global Trade Alert, GOV.UK e 13 banche dati ufficiali.
3. **Riciclo e cauzione.** È il tema più ricco: Resource Recycling, Petcore Europe, Forum PET, EUWID, Recycling Today, Waste Dive, A Buon Rendere, Corepla, Coripet. Qui il lavoro è togliere i doppioni.
4. **Macchine e tecnologia.** 7 costruttori con giudizio alto (Husky, SIPA, Sidel, Sacmi, KHS…) ma **un solo feed vivo** su 28 siti di macchine. Le notizie arrivano dalle riviste generali (PETplanet, Plastech, Polimerica) e dalle ricerche per nome.
5. **Norme e leggi.** Poche fonti ma buone: Commissione europea, EUROPEN, Packaging Law, Packaging Insights. La plastic tax e la cauzione fanno più titoli delle norme tecniche.
6. **Clienti, consumi e concorrenti.** Packaging Europe, Beverage Daily, Beverfood, Natural Mineral Waters Europe; per i concorrenti AL Circle (lattine), Avantium (PEF) e le ricerche «paper bottle» e «sugar tax».
7. **Salute e opinione pubblica.** Food Packaging Forum, Break Free From Plastic, BEUC, CIEL; i richiami arrivano dalla ricerca «bottled water recall» e dalle banche dati ufficiali. È un tema che tace per settimane e poi si accende.

## Etichette

Ogni notizia ha un solo tema, una sola area e un paese. Le aree sono sei: **Europa**, **Asia e Oceania**, **Nord America**, **America Latina**, **Medio Oriente e Africa** (con la Turchia), **più paesi**. La prima versione aveva Italia, Europa e resto del mondo: il committente l'ha corretta la sera del 13 dicembre, perché il PET è mondiale e l'Italia non va messa al centro. L'aspetto 20 del rapporto (geografie e lingue) resta un filtro, non una sezione. Oggi le fonti di notizie sono 54 italiane, 60 europee (21 di area tedesca) e le altre del resto del mondo o internazionali.

## Le pagine fisse

| Pagina | Che cosa contiene | Fonti di riferimento nel registro | Ogni quanto si ricontrolla |
|---|---|---|---|
| Il PET in breve | PET, PTA, MEG, preforma, rPET, scaglia e granulo, le sigle delle norme | il rapporto del 12 dicembre | quando serve |
| Chi è chi | schede di produttori di resina, fabbriche di preforme, costruttori, riciclatori | 23 siti aziendali e 28 di macchine, più 17 candidati non ancora provati | una volta al mese |
| Prezzi | dove si leggono i prezzi di PET, riciclato e materie prime, quali sono liberi e quali a pagamento | 20 siti di prezzi (11 buoni) e 10 di materie prime | una volta al mese |
| Dazi e commercio | salvaguardie e antidumping in vigore (Unione europea, Regno Unito, Turchia…), codici doganali | 13 banche dati ufficiali, più Global Trade Alert | a ogni notizia del tema 2 |
| Norme | regolamento imballaggi, plastica monouso, riciclato a contatto con alimenti, plastic tax, regolamento sui granuli 2025/2365 | 5 pagine ufficiali dell'Unione europea | a ogni notizia del tema 5 |
| Riciclo e cauzione | consorzi italiani, sistemi di deposito paese per paese, quote di riciclato | nessuna di solo riferimento: si usano le fonti del tema 3 | una volta al mese |
| Standard tecnici | colli e tappi (Cetie, ISBT), guide di progettazione per il riciclo (RecyClass, EPBP, APR) | 9 siti, 1 banca dati | due volte l'anno |
| Salute e richiami | banche dati dei richiami (RASFF, openFDA, RappelConso, Ministero della Salute…), pagina EFSA sui processi di riciclo | 11 indirizzi ufficiali | una volta al mese |
| Lavoro e sicurezza | contratto nazionale gomma-plastica 2026–2028, banche dati degli incidenti industriali | 2, più 2 candidate non ancora provate | due volte l'anno |
| Fiere e calendario | fiere e convegni dell'anno, podcast | 24 siti di fiere | una volta al mese |
| Ricerca e brevetti | articoli e brevetti nuovi su preforme, soffiaggio e riciclo | 7 banche dati (OpenAlex, EPO, USPTO…) | una volta al mese |

## Che cosa succede a una notizia

1. Esce in **Oggi** e nel suo tema, con titolo, due righe in italiano e link alla fonte originale.
2. Resta in vista per **7 giorni**.
3. Poi va in **Archivio**. L'indirizzo della notizia non cambia: cambia solo dove compare.
4. Se la notizia cambia un fatto stabile (un dazio nuovo, una norma, un impianto), si aggiorna anche la pagina fissa.

I punti 3 e 4 sono confermati (13 dicembre). Nel sito ogni notizia ha il suo indirizzo, `#n-` seguito dalla data e da poche parole, che resta lo stesso quando passa in archivio.

## Punti deboli che la mappa eredita

- **Prezzi.** Nessuna fonte libera dà la quotazione italiana del PET. Il tema 2 vive di titoli e di numeri esteri.
- **Macchine.** Un solo feed: il tema 4 dipende dalle riviste generali e dalle ricerche per nome.
- **Preforme in Cina e Medio Oriente.** Solo gli annunci di borsa di due gruppi cinesi e una ricerca in arabo.
- **Portoghese.** La ricerca nuova non ha dato titoli; restano i feed di due riviste brasiliane.
- **Temi a ondate.** Vertenze, richiami e cause possono non dare niente per un mese.
- I fatti delle note R01–R12 letti solo negli estratti dei motori di ricerca vanno ricontrollati prima di finire in una pagina fissa.

## Decisioni prese (13 dicembre 2026)

Il committente ha lasciato la scelta a Claude. Valgono le proposte:

1. **7 temi** così raggruppati. I dazi restano dentro «Mercato»; hanno comunque la loro pagina fissa.
2. ~~L'Italia è un filtro (voce «Italia» nel menu e blocco «In Italia» nella pagina di oggi).~~ **Corretta dal committente la sera del 13 dicembre:** il PET è mondiale. Al posto della voce «Italia» c'è la pagina «Paesi», con le aree del mondo e i paesi; nella pagina di oggi c'è «Il giro del mondo». L'Italia resta coperta al massimo, come un paese fra gli altri.
3. Il **numero del giorno** c'è: ultime chiusure trovate dei future cinesi su PET per bottiglie e PTA, con l'avviso che non sono la quotazione italiana.
4. **Archivio dopo 7 giorni**, con indirizzo della notizia che non cambia.
5. **Tre mesi di notizie** (chiesto la sera del 13 dicembre), con tasti per passare da questa settimana alle settimane prima.
6. **Novità dei produttori** (chiesto la sera del 13 dicembre): blog e pagine novità dei produttori più importanti, nell'edizione mondiale del sito. Elenco in `fonti/aziende-novita.csv` (42 aziende), lettura con `script/novita_aziende.py`.

Il committente ha chiesto anche di fare il sito **sul modello del suo progetto «Cose di Claude»** (repository `manliograndi-del/claude`) o di AIgregatore.

## Il sito, versione 1

- Una sola pagina, `docs/index.html`, con i dati dentro: si apre da GitHub Pages, da file e come anteprima privata. La costruisce `script/costruisci_sito.py` da `dati/notizie.json`, `dati/numeri.json`, `fonti/registro-fonti.csv`, `sito/pagine-fisse.json` e dalla grafica `sito/modello.html`.
- Aspetto ripreso da «Cose di Claude»: barra fissa, titolo grande in corsivo, riquadro scuro con la notizia della settimana, tessere dei temi, schede colorate della settimana, filtri a gettone, elenco delle fonti con il giudizio. Colore d'accento blu al posto del rosso.
- Voci del menu: Oggi, Notizie, Paesi, Archivio, Pagine fisse, Fonti, più la ricerca. In «Notizie» i tasti avanti e indietro cambiano settimana; «Archivio» ha una tessera per settimana; ogni settimana, area e paese ha il suo indirizzo.
- Contenuto alla prima uscita (mattina del 13 dicembre): 93 notizie da 234 articoli. Dopo la correzione della sera: 242 notizie scritte a mano da 673 articoli, dal 13 settembre al 13 dicembre (65 della settimana, 177 in archivio), 40 paesi, 11 pagine fisse, 458 fonti. Per area: Europa 101, Asia e Oceania 66, più paesi 24, Nord America 21, Medio Oriente e Africa 18, America Latina 12.
- Da dove vengono le notizie dei tre mesi: le 60 ricerche per tema (`fonti/ricerche-google-news.csv`), 56 ricerche paese per paese (`fonti/ricerche-mondo.csv`), i feed del registro e le novità di 16 produttori. Punti deboli: America Latina, paesi del Golfo, Cina in lingua cinese.
- Le pagine fisse per ora sono scaffali: una riga di presentazione, i fatti già riverificati sulla pagina ufficiale (5 regole: plastica monouso, imballaggi, riciclato a contatto con alimenti, granuli, contratto nazionale), le notizie collegate e i siti del registro. «Il PET in breve» è un glossario di 21 voci.
- Che cosa manca: la routine giornaliera (raccolta, scelta, scrittura), le schede azienda per azienda, il calendario delle fiere, la tabella dei dazi in vigore, la pubblicazione.

## Come sono stati contati i numeri

Dal registro del 13 dicembre 2026 dopo il controllo (859 righe). I «siti» uniscono gli indirizzi dello stesso sito (per esempio `avantium.com` e `newsroom.avantium.com`). Le ricerche sono contate per la colonna «tema» di `fonti/ricerche-google-news.csv`. Le sezioni del registro restano i 21 aspetti: il tema si ricava dall'aspetto con la tabella qui sopra, quindi il registro non va rifatto.
