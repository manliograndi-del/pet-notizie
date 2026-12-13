# P01 · Chiudere le fonti

Versione 1 del 2026-12-13. Stato: fase A fatta il 2026-12-13 (`fonti/registro-fonti.csv`); fase B fatta il 2026-12-13 (`fonti/prova-feed.csv`); fase C fatta il 2026-12-13 (`ricerche/R13-analisi-critica.md`); fase D fatta il 2026-12-13 per tutte le sezioni scoperte (`ricerche/R14-R20-sezioni-scoperte.md`); controllo di tutte le fasi fatto il 2026-12-13 (`rapporti/2026-12-13-controllo-fasi-A-D.md`); fase E fatta il 2026-12-13 (`piano/P02-mappa-del-sito.md`) e confermata dal committente lo stesso giorno. Il piano P01 è chiuso; il lavoro continua con il sito (vedi P02, «Il sito, versione 1»).

Scopo: arrivare a un registro delle fonti completo e provato, e a una mappa del sito, senza nuove ricerche larghe. Ogni fase si ferma per l'ok.

| Fase | Che cosa si fa | Risultato | Costo stimato |
|---|---|---|---|
| A. Registro pulito | Rileggere le 837 righe del registro grezzo: fonte vera o semplice citazione, giudizio, sezione del sito, lingua, accesso. Recuperare i giudizi di R07, R09, R12 | `fonti/registro-fonti.csv` | 150–200 mila token, niente web |
| B. Prova dei feed | Uno script interroga i 201 indirizzi di feed e conta gli articoli degli ultimi 30 giorni, in tutto e con parole del PET | colonne nuove nel registro; `script/prova_feed.py` | quasi zero |
| C. Analisi critica delle notizie | Lo script raccoglie i titoli di un mese da feed e ricerche Google News. Si guarda che cosa arriva: sezioni vuote, doppioni, rumore, fonti nuove | `ricerche/R13-analisi-critica.md` | 100–150 mila token |
| D. Ricerche sui buchi | Solo per le sezioni che C mostra scoperte, una alla volta, con tetto di chiamate | R14 e seguenti | circa 100 mila token l'una |
| E. Mappa del sito | Albero con pagine fisse e flusso di notizie (6–8 temi), con il numero di fonti per voce | `piano/P02-mappa-del-sito.md` | circa 50 mila token |

Dopo E vengono, secondo il manuale Fabbrica: schede e dati, voce e stile, bozza, pubblicazione, routine giornaliera.

## Buchi già noti prima della fase C

Vita di fabbrica, incidenti, brevetti, preforme in Cina, Medio Oriente e Africa, quota di preforme autoprodotte, impianti di PET vergine in Italia, quotazione italiana libera.

## Tre canali per le novità di ogni giorno

1. Feed delle fonti, letti da uno script.
2. Ricerche salvate su Google News (hanno un feed), per parole chiave e nomi propri in più lingue: pescano le notizie sparse e fanno scoprire fonti nuove.
3. Pagine senza feed: lo script scarica l'elenco dei titoli e segnala i nuovi.

Claude interviene solo sui titoli già filtrati: toglie i doppioni, assegna la sezione, scrive due righe in italiano con il link.
