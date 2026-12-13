# R13 · Analisi critica delle notizie che arrivano davvero

Fase C del piano P01, 13 dicembre 2026. Dati: `dati/raccolta-2026-12-13.csv`, raccolti con `script/raccolta_titoli.py` dal PC del committente (dal cloud la rete è chiusa). Finestra: gli ultimi 30 giorni, dal 13 novembre al 13 dicembre 2026.

> **Nota del controllo (13 dicembre, sera).** Questa analisi è stata ricontrollata: i conteggi sono stati rifatti e le ricerche riprovate sul PC. Tre numeri erano sbagliati e sono corretti qui sotto; la parte sulle virgolette (punto 2 delle correzioni) è riscritta, perché la prima versione portava a una scelta sbagliata. Il dettaglio è in `rapporti/2026-12-13-controllo-fasi-A-D.md`.

## In breve

- In un mese sono arrivati **2.832 titoli**: 2.055 dai feed vivi di 141 siti e 777 da 39 ricerche di Google News (la quarantesima è stata respinta per troppe richieste). I titoli diversi sono 2.628. Due ricerche su 39 non hanno dato nessun titolo («preforme PET» e «SIPA Vittorio Veneto OR Sacmi PET»).
- Quelli che nominano il PET sono **232, cioè 154 titoli diversi**. Letti uno per uno, ne restano **83 utili per chi fa preforme**, che raccontano **circa 60 storie diverse**: **due notizie vere al giorno**.
- Il filtro sulla parola «PET» sbaglia in tutte e due le direzioni. Fa entrare curiosità e pubblicità, e lascia fuori notizie importanti che non scrivono la sigla: cauzione, plastic tax, Novapet, Logoplaste, PTA e paraxilene, la vertenza di San Benedetto.
- **Google News rende più dei feed.** Dai feed arrivano 40 titoli sul PET su 2.055 (2%); da Google News 192 su 777 (25%). Inoltre Google News porta le fonti senza feed: ICIS ha dato 10 titoli sul PET, Plastics News 10 titoli.

## Che cosa entra, letto a mano (154 titoli diversi con la parola PET)

| Tipo | Titoli | Esempi |
|---|---|---|
| Utili per la fabbrica | 83 | Indorama costruirà un impianto di preforme a Bacolod (Filippine); Sidel e KEO tolgono il 31% di peso a una bottiglia; il Regno Unito propone un dazio di salvaguardia sul PET; la Turchia proroga di tre anni la sua; Polysmart avvia un impianto di rPET alimentare in Nigeria; prezzi delle scaglie in Germania (EUWID) e delle balle in India (BigMint); la quota di bottiglia-a-bottiglia in Giappone sale al 40% |
| Curiosità e iniziative locali | 45 | bottiglie PET in cambio di biglietti dell'autobus a Manaus, l'abito di Miss Brasile, una zattera di bottiglie, orti in bottiglia. Vengono quasi tutte dalle ricerche in portoghese e spagnolo («garrafas PET», «botellas PET») |
| Società di ricerche di mercato | 13 | IndexBox, openPR, Fortune Business Insights, Wisevoter: il rumore già noto. Vanno escluse per dominio |
| Articoli scientifici | 9 | MDPI, SPE, Bioengineer: compositi, microplastiche nei suini, PET stampato in 3D. Pochi riguardano la fabbrica |
| Falsi positivi | 4 | «preform» usato come verbo (una banda musicale), la corsa PET-RRUNA per i cani, una birra spaziale |

**Doppioni.** La stessa storia arriva più volte, in lingue diverse e a giorni di distanza. Il caso KEO e Sidel è uscito 6 volte in 4 lingue in 4 giorni (PETplanet, Packaging MEA, Process and Control Today, Plast, Polimerica, packaging journal). Polysmart in Nigeria è uscita 5 volte, il dazio britannico 4, La Casera 3, UFLEX 3, il rapporto NAPCOR 3. Un confronto fra titoli non basta: i doppioni si riconoscono solo dal significato. È un lavoro adatto a Claude, che deve tenere la versione più vicina alla fonte originale.

## Le notizie che il filtro perde (titoli senza la parola PET)

Una ricerca per temi sui 2.600 titoli senza «PET» trova storie utili in quasi ogni sezione:
- **Cauzione** (38 titoli): «Deposit return systems now reach a record 415 million people» (PETplanet), le leggi sulla cauzione del 2027 negli Stati Uniti, il confronto «Verso un DRS nazionale» (A Buon Rendere).
- **Plastic tax** (5): «Berlino congela la plastic tax», «Manovra 2027, bocciati gli emendamenti per rinviare la plastic tax al 2028» (Plastmagazine), «L'Europa studia un rincaro» (E-gazette).
- **Produttori e trasformatori**: Novapet amplia la capacità (Alimarket); KKR compra Logoplaste (KunststoffWeb, Canadian Plastics); Carbios chiude la collaborazione con Wankai; Indorama prima nel ChemScore 2026.
- **Materie prime**: fine del ciclo di espansione del paraxilene (Polyestertime); prezzi del PTA negli Stati Uniti (ChemAnalyst); Hormuz (Splash247, gCaptain).
- **Vita di fabbrica**: la vertenza di San Benedetto a Scorzè, dallo sciopero al ritiro dei licenziamenti (Altreconomia, Beverfood).
- **Salute e acque minerali**: il test di Öko-Test sulle acque minerali; un richiamo negli Stati Uniti di bottiglie d'acqua per rischio di tagli.
- **Concorrenti**: l'estensione del PEF di Avantium; «Mehrweg ist weiter als sein Ruf» (Recycling Magazine).

Serve quindi un **filtro a due livelli**. Il primo cerca parole del PET e del settore: bottiglia, preforma, cauzione, plastic tax, PTA, MEG, paraxilene, più i nomi delle aziende e dei marchi del registro. Il secondo è la lettura di Claude sui soli titoli passati, che sono poche decine al giorno.

## Sezione per sezione

Conteggio sugli 83 titoli utili, più i casi visti sopra.

| Sezione | Copertura in un mese | Giudizio |
|---|---|---|
| Ambiente e riciclo | circa 25 titoli, più la cauzione | piena |
| Fabbriche nel mondo | circa 12 (Indorama, Plastipak, Polysmart, UFLEX, TorrePet, Sources Alma…) | buona, soprattutto Asia, Africa e America Latina |
| Tecnologia e macchine | circa 8 (alleggerimento, soffiaggio, KHS, compressori) | buona, ma quasi tutto da comunicati |
| Mercato e prezzi | circa 7 (EUWID, BigMint, ICIS, Resource Recycling, Messico) | buona per il riciclato, debole per il vergine |
| Frontiera commerciale | circa 6 (Regno Unito, Turchia, inchiesta UE, codici doganali) | buona |
| Clienti a valle | circa 7 (La Casera, Solán de Cabras, Lotte Chilsung, Cargill, Aqua Rossa) | buona |
| Norme | circa 5, più la plastic tax | buona solo con il filtro largo |
| Standard tecnici | 3 (Petcore, LightGuard, la quota svizzera di riciclato) | sufficiente |
| Finanza e proprietà | 3, più Logoplaste | sufficiente con i nomi propri |
| Altri usi del PET | 3 (vaschette, spunbond, tessile) | sufficiente |
| Materie prime | quasi nulla con il filtro PET; qualcosa con PTA e paraxilene | **debole** |
| Vita di fabbrica | 1 (sicurezza nel riciclo in Pakistan), più San Benedetto | **scoperta** |
| Salute e richiami | solo studi di laboratorio; un richiamo e un test fuori filtro | **scoperta** |
| Materiali concorrenti, opinione pubblica, consumi | quasi nulla | **scoperte** |
| Fiere | 1 (ADF Paris) | basta il calendario fisso |

Restano confermati i buchi noti prima della fase C: preforme in Cina e Medio Oriente, quota di preforme autoprodotte, impianti di PET vergine in Italia, quotazione italiana libera. In questo mese l'Africa invece è coperta (Nigeria, Ghana).

## Fonti nuove portate da Google News

Su 443 siti arrivati da Google News, 379 non sono nel registro. Quelli con più titoli utili:
- **Mexico Business News** (mexicobusiness.news): 8 titoli sul PET, tra cui il riciclato vicino al prezzo del vergine in Messico.
- **BusinessMirror** (Filippine): 6 versioni della notizia dell'impianto di preforme di Indorama.
- **BigMint** (bigmint.co): prezzi indiani di balle, scaglie e granulo di rPET.
- **CE Hub** (cehub.jp): politica giapponese sul riciclato, in inglese.
- **American Recycler**, **Process and Control Today**, **Asia Food Beverages**, **Business Matters** (Regno Unito), **foodaktuell.ch** (Svizzera).
- Per la Nigeria: **ThisDay**, **The Nation**, **Vanguard**; per il Ghana: **Modern Ghana**.
- **Recycling Product News** era scartata nella fase A perché il suo feed non parlava di PET. Da Google News ha dato invece 4 titoli sul rapporto NAPCOR: la rimetto fra le fonti.
- **Multibagg AI** ha dato 13 titoli (UFLEX) ma è un sito di riassunti automatici di bilanci: serve come segnale e va linkata la fonte originale.

## Il rumore dei feed

Dodici feed producono il 41% dei titoli e quasi nessuna notizia sul PET: BeBeez (200), MDPI (100), Wiley (78), K-Zeitung (60), Packaging Insights, Indian Chemical News, PlasticsToday, MundoPlast, Antara, Hwankyung, Waste360 (50 ciascuno), Beverfood (48). Non sono da togliere: passano dal filtro e costano solo tempo di macchina. Ma la scelta delle fonti va fatta sul rendimento in notizie utili, non sul numero di articoli.

## Correzioni per la raccolta di ogni giorno

1. **Ricerche di Google News.** Tenere quelle in inglese, italiano e tedesco e quelle per nome d'azienda. In portoghese e spagnolo cambiare le parole: invece di «garrafas PET» e «botellas PET», che portano curiosità, usare «preformas», «resina PET», «reciclaje de PET planta» o i nomi delle aziende. Aggiungere ricerche per le sezioni scoperte (vita di fabbrica, richiami, materie prime) con i nomi propri.
2. **Le virgolette nelle ricerche.** Per un difetto del file, in questa raccolta la prima frase di ogni ricerca è partita senza virgolette: per esempio `PET bottle recycling` invece di `"PET bottle" recycling`. Le ricerche erano quindi **più larghe** di come erano scritte, e i numeri di questa nota (777 titoli, 192 con il PET) misurano quelle forme larghe. Il file è stato corretto, ma la riprova del 13 dicembre sera ha mostrato che le frasi esatte rendono molto meno: 709 titoli da 58 ricerche, 92 con il PET; «bottle-to-bottle» scende da 73 titoli a 9, «PET bottle recycling» da 48 a 10. Con le frasi esatte si perdevano notizie vere: il riciclato vicino al prezzo del vergine in Messico, La Casera, i prezzi delle scaglie di EUWID e di BigMint. **Regola:** per i temi centrali si tengono tutte e due le forme, la frase esatta e la forma larga; il rumore in più lo toglie la lettura. In spagnolo è tornata anche «botellas PET», che fra le curiosità portava le notizie spagnole e messicane.
3. **Una pausa fra le richieste** a Google News, che dopo 39 ricerche di fila ha risposto «troppe richieste».
4. **Elenco nero dei domini**: IndexBox, openPR, Fortune Business Insights, Wisevoter, Causeartist e le altre società di ricerche di mercato già scartate nel registro.
5. **Doppioni e scelta della versione** fatti da Claude per significato, preferendo la fonte originale.
6. **Volume previsto**: dopo i filtri, qualche decina di titoli al giorno da leggere e due o tre notizie da pubblicare. È un lavoro piccolo per la routine giornaliera.

## Che cosa serve dalla fase D

Le ricerche mirate del piano vanno fatte solo dove questo mese non è arrivato quasi nulla: vita di fabbrica; salute e richiami; materie prime; concorrenti, opinione pubblica e consumi; preforme in Cina e Medio Oriente. Per alcune potrebbero bastare ricerche di Google News scritte meglio, senza una nuova ricerca larga.

## Limiti

- Un solo mese, scelto senza fiere importanti.
- La lettura «utile o no» è mia, fatta sui titoli e non sugli articoli.
- I numeri per sezione sono approssimati, come i conteggi per tema dei titoli senza «PET» (cauzione, plastic tax): dipendono dalle parole cercate.
- Google News restituisce al massimo circa 100 risultati per ricerca e non dice quanti ne scarta.
