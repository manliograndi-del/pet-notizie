# Controllo delle fasi A–D

13 dicembre 2026, sera. Chiesto dal committente prima della fase E: ricontrollare tutto quello che è stato fatto finora nel piano P01.

## In breve

- Ho trovato **un errore serio** (il registro delle fonti era rovinato in 56 righe) e **una scelta sbagliata** (le ricerche di Google News «corrette» nella fase C rendevano la metà). Tutti e due sono riparati e riprovati.
- Nessuna fonte vera è andata persa e le conclusioni delle fasi C e D restano valide: circa due o tre notizie utili al giorno, Google News rende più dei feed, le sezioni scoperte si coprono con ricerche per nome.
- Il registro ora ha **859 siti** (erano 837): dentro ci sono anche le fonti trovate nelle fasi C e D, che prima stavano in un file a parte.
- Le ricerche di ogni giorno sono **60**, tutte provate nella forma in cui sono scritte. I feed vivi sono **156**.
- Non ho ricontrollato i fatti delle dodici note R01–R12 e del rapporto del 12 dicembre: sono 800 mila caratteri e rileggerli sul web è un lavoro a parte.

## Che cosa ho controllato e come

| Che cosa | Come |
|---|---|
| I 6 script (`script/`) | riletti riga per riga |
| Registro delle fonti (fase A) | ricontato; letti tutti i 461 siti classificati come fonti e tutti i 90 scartati con il motivo |
| Prova dei feed (fase B) | ricontata; guardati uno per uno i 70 indirizzi non vivi; poi **rifatta sul PC** con il lettore corretto |
| Raccolta di un mese e R13 (fase C) | tutti i numeri di R13 rifatti dai dati |
| Ricerche e R14–R20 (fase D) | i conteggi delle tabelle confrontati con i dati; le ricerche di ogni giorno **rilanciate sul PC** nella forma finale (2.763 titoli) |
| Due fatti destinati alle pagine fisse | riletti sul web: contratto gomma-plastica e regolamento europeo sui granuli |

## Errori trovati e corretti

**1. Il registro era rovinato.** Dalla fase C in poi, ogni volta che il registro veniva rifatto, un pezzo del file veniva scritto due volte in mezzo alle altre righe. Risultato: 56 righe su 837 mancavano o erano illeggibili (43 siti scartati e 13 semplici citazioni). Nessuna fonte da seguire era fra queste, e le analisi delle fasi C e D non leggevano quelle righe, quindi i risultati non cambiano. La causa era uno script che non chiudeva il file prima di farlo rileggere a un altro. Ora lo chiude, e alla fine rilegge il registro e si ferma se righe e colonne non tornano. I numeri che avevo dato a fine fase erano giusti perché venivano dal calcolo, non dal file.

**2. Le fonti nuove non erano nel registro.** Le 19 fonti trovate nelle fasi C e D (AL Circle, Mexico Business News, Stockstar, CIEL, Ministero della Salute…) stavano solo in un file a parte, e i siti di rumore da escludere (IndexBox, openPR, Wisevoter, Causeartist) solo nel testo di R13. Ora lo script li aggiunge al registro: 859 righe.

**3. Le ricerche di Google News.** Tre problemi legati fra loro.
- Nella fase C, per un difetto del file, le ricerche erano partite **più larghe** di come erano scritte (la prima frase senza virgolette). R13 ha misurato quelle. Poi avevo «corretto» il file rimettendo le virgolette, senza riprovare.
- La riprova di stasera dice che le frasi esatte rendono molto meno: 92 titoli con il PET invece di 192. Si perdevano notizie vere, per esempio i prezzi delle scaglie in Germania, il riciclato al prezzo del vergine in Messico, la proroga della salvaguardia turca. **Correzione:** per i temi centrali restano tutte e due le forme, larga ed esatta.
- Nove ricerche della fase D erano entrate nell'elenco riscritte, in una forma mai provata. Provate stasera: rispondono tutte. La ricerca con i nomi delle aziende italiane ha dato 68 titoli (la vertenza San Benedetto). Una vecchia ricerca sugli incendi dava solo cronaca nera ed è stata tolta. Quattro ricerche danno zero titoli: tre restano come sentinelle, quella nuova in portoghese è un buco vero.

**4. Il lettore dei feed era troppo severo.** Scartava come «non è un feed» i feed veri con piccoli difetti. Corretto e riprovato: i feed vivi salgono da 153 a 156, fra cui packaging journal, che è una fonte con giudizio alto. Dal PC ho anche trovato i feed veri di Alimarket (imballaggio e acque) e quello della rivista giapponese Chemical News: sono annotati nel registro per la prossima raccolta.

**5. Giudizi sbagliati nel registro.** Excite (un portale giapponese) aveva giudizio «alta» per errore: il giudizio era dell'associazione citata sulla stessa riga. Novapet e Siapi erano scartate come morte, ma sono aziende del settore con una sala stampa lenta: ora sono fonti a bassa resa. Tre fonti erano nella sezione sbagliata (KHS, Sustainable Plastics, il feed di Packaging Insights). Cinque siti «non raggiungibili dal cloud» sono stati riprovati dal PC: non rispondono nemmeno da lì e restano scartati.

**6. Tre numeri sbagliati in R13.** I titoli diversi erano 2.628 e non 2.567. «Dieci feed fanno metà dei titoli» era esagerato: sono dodici feed e il 41%. Due ricerche su 39 non avevano dato niente e non era scritto. Le conclusioni non cambiano.

**7. Il regolamento sui granuli in R14.** Avevo scritto «adottato nell'ottobre 2025». Riletto sulla pagina della Commissione: è in vigore dal 16 dicembre 2025 e vale da 5 tonnellate l'anno; sopra le 1.500 serve un certificato per le imprese medie e grandi. Il contratto gomma-plastica 2026–2028 è confermato.

**8. Cose piccole.** La sigla «RPET» tutta maiuscola non veniva contata; le colonne che dicono da dove viene un giudizio scrivevano sempre «fase A»; i numeri di `fonti/LEGGIMI-registro.md` erano fermi alla fase A; `CLAUDE.md` diceva ancora che lo script di raccolta non esiste.

## Che cosa resta aperto

Non sono errori, sono cose da sapere per le prossime fasi.

- **I link di Google News** passano da Google. Prima di pubblicare, lo script della routine dovrà ricavare l'indirizzo della fonte originale (regola 2 di `CLAUDE.md`).
- **I fatti di R01–R12** non sono stati riverificati. Quelli letti solo negli estratti dei motori di ricerca sono già segnalati nel rapporto e vanno ricontrollati quando entrano in una pagina.
- **Portoghese**: nessuna ricerca buona. **Prezzi**: nessuna fonte libera con feed.
- I giudizi «utile o no» sui titoli restano miei e fatti su un solo mese.
- Nella cartella non è stato fatto nessun commit: tutto il lavoro è nei file del PC.

## File cambiati dal controllo

`script/registro_costruisci.py`, `registro_contesto.py`, `registro_sintesi.py`, `prova_feed.py`, `raccolta_titoli.py`; `fonti/registro-fonti.csv`, `registro-correzioni.txt` (14 righe nuove), `fonti-nuove-fase-c-d.csv` (rifatto), `ricerche-google-news.csv` (60 ricerche), `prova-feed.csv` (riprova), `LEGGIMI-registro.md`; `ricerche/R13-analisi-critica.md`, `R14-R20-sezioni-scoperte.md`, `00-indice.md`; `CLAUDE.md`; `piano/P01-chiudere-le-fonti.md`. File nuovi: `dati/raccolta-2026-12-13-verifica.csv` e questo rapporto.
