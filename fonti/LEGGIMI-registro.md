# Registro delle fonti: come si legge

File: `fonti/registro-fonti.csv`. Fatto il 2026-12-13 nella fase A del piano P01, senza nuove ricerche sul web: rilegge le 837 righe di `registro-fonti-grezzo.csv` alla luce delle note R01–R12 e del rapporto del 12 dicembre.

## Colonne

| Colonna | Che cosa dice |
|---|---|
| dominio | il sito |
| ruolo | **fonte-notizie**: da seguire per il flusso quotidiano. **fonte-riferimento**: pagina ufficiale o banca dati per le pagine fisse, da controllare a mano (di solito senza feed). **candidata**: indicata nelle note ma mai aperta o non riuscita alla prova; va provata. **citazione**: compare solo come prova di un fatto, non è una fonte da seguire. **scartata**: morta, ferma, rumore, falso amico o irraggiungibile |
| giudizio | alta, media-alta, media, media-bassa, bassa; **da-misurare** se la fonte è viva ma la sua resa sul PET non è mai stata contata |
| origine_giudizio | da dove viene il giudizio: **rapporto** (prevale su tutto), le note (R01…R12, il giudizio più alto fra quelli dati), **grezzo**, oppure **fase A (Claude)** quando l'ho dato io leggendo le note |
| sezione | uno dei 21 aspetti del rapporto (lo 0 raccoglie gli strumenti di ricerca come Google News). È provvisoria: la mappa vera del sito è la fase E. Vuota per citazioni e scartate |
| area | zona del mondo dedotta dal dominio e dalla lingua; «mondo» per le testate internazionali |
| lingua | lingua del sito, dedotta dal dominio e corretta a mano per i casi noti |
| accesso | libero, parziale (titoli liberi, testo a pagamento), bloccata agli script, verifica anti-robot, non provato… |
| feed | indirizzo del feed, copiato dal grezzo (lo prova la fase B) |
| url_principale, citazioni | dal grezzo |
| ricerche | in quali note compare, e se compare nel rapporto |
| note | i giudizi trovati nelle note e le correzioni fatte a mano |

## Numeri

Dopo il controllo del 13 dicembre: 859 righe, cioè le 837 del grezzo più 22 siti trovati nelle fasi C e D (`fonti/fonti-nuove-fase-c-d.csv`). Sono 394 fonti di notizie, 67 fonti di riferimento, 127 candidate, 181 citazioni, 90 scartate.
Fra le 461 fonti, 132 hanno giudizio alto o medio-alto; 164 hanno un indirizzo di feed e 127 un feed vivo. Recuperati 54 giudizi dalle note R07, R09 e R12, che lo script del grezzo non aveva letto.

Sezioni deboli al momento della fase A (fonti con giudizio alto o medio-alto): vita di fabbrica 0, materie prime 1, materiali concorrenti 1, clienti a valle 2, opinione pubblica 2, altri usi del PET 2, tecnologia di produzione 2. Le macchine hanno 7 fonti buone ma nessuna con feed. Erano le prime cose da guardare nella fase C; il quadro aggiornato è in `piano/P02-mappa-del-sito.md`.

## Cose da sapere

- Lo stato «scartata» del grezzo era sbagliato per alcune fonti vive (Google News, OpenAlex, Kaohoon, Packaging Europe, Indorama): qui prevale il rapporto.
- Le «candidate» sono soprattutto stampa locale vista solo nei risultati di ricerca (Asia, America Latina, Medio Oriente) e sale stampa di aziende non leggibili dal robot.
- Il registro si rifà con tre script (`script/registro_contesto.py`, `registro_sintesi.py`, `registro_costruisci.py`, da lanciare in quest'ordine con `.` come argomento). Le scelte fatte a mano stanno in `fonti/registro-correzioni.txt`, una riga per sito: per cambiare un giudizio si corregge lì e si rilanciano gli script. Per aggiungere un sito nuovo si aggiunge una riga a `fonti/fonti-nuove-fase-c-d.csv`. L'ultimo script rilegge il file appena scritto e si ferma con un errore se righe o colonne non tornano.

## Fase B: prova dei feed

Il 13 dicembre `script/prova_feed.py` ha interrogato 223 indirizzi di feed di 201 siti, dal PC del committente. Colonne aggiunte: feed_esito (vivo, fermo, feed vuoto, non è un feed, errore…; se un sito ha più indirizzi vale il migliore), feed_voci_30g (voci degli ultimi 30 giorni), feed_pet_30g (di queste, quante con parole del PET nel titolo o nel sommario), feed_ultimo (data della voce più recente), feed_provato_il. Il dettaglio per indirizzo è in `fonti/prova-feed.csv`. Risultato della riprova fatta la sera del 13 dicembre, con il lettore corretto: 156 indirizzi vivi (153 alla prima prova: il lettore scartava i feed con piccoli difetti nell'XML, come quello di packaging journal), ma solo 33 hanno pubblicato almeno una notizia sul PET in 30 giorni (52 notizie in tutto). Il conteggio del PET guarda solo titolo e sommario del feed, quindi può sottostimare. Per rifare la prova: `py -3 script/prova_feed.py .`
