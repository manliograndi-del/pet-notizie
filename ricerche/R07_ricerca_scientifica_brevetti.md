# Ricerca scientifica, universitaria e brevetti sul PET: filoni, gruppi, canali per seguirli

Nota di metodo. Prove fatte il 12 dicembre 2026. Le banche dati aperte (OpenAlex, Crossref, Europe PMC, Semantic Scholar, arXiv, ChemRxiv) e i feed RSS delle riviste sono stati interrogati direttamente; i conteggi sono quelli restituiti in quel momento e i link sono le interrogazioni stesse, ripetibili. Le pagine notizie di istituti, uffici stampa, progetti e classi brevettuali sono state aperte una per una. Dove una fonte non è stata aperta, o un dato viene solo dal riassunto di una ricerca web, è scritto «non verificato» o «pagina non aperta». Nessun blocco anti-robot è stato aggirato: le fonti che hanno risposto 403 sono elencate tra le scartate.

## 1. Quali sono i filoni di ricerca attivi sul PET nel 2025-2026

### Takeaway
La ricerca sul PET è molto ampia (circa 370-440 lavori al mese che citano «polyethylene terephthalate» in titolo o riassunto) ma è dominata da tre blocchi lontani dalla fabbrica: riciclo chimico/enzimatico e upcycling, microplastiche e ambiente, riuso del PET di scarto in edilizia. Il nucleo che tocca direttamente chi stampa preforme (stiro-soffiaggio, iniezione, acetaldeide, ingiallimento del riciclato, NIAS, antimonio) è piccolo: da meno di 1 a 5 lavori al mese per tema.

### Cited Findings
Volume complessivo (OpenAlex, titolo+riassunto, frase esatta «polyethylene terephthalate»):
- Giugno 2026: 440 lavori; luglio 433; agosto 411; settembre 437; ottobre 399; novembre 373 — [OpenAlex, interrogazione di novembre](https://api.openalex.org/works?filter=title_and_abstract.search:%22polyethylene%20terephthalate%22,from_publication_date:2026-11-01,to_publication_date:2026-11-30&per-page=1)
- Dodici mesi (dicembre 2025 - novembre 2026): 5.086 lavori, di cui 3.909 articoli, 274 atti di convegno, 202 preprint, 190 rassegne, 186 tesi, 63 raccolte di dati — [OpenAlex, raggruppamento per tipo](https://api.openalex.org/works?filter=title_and_abstract.search:%22polyethylene%20terephthalate%22,from_publication_date:2025-12-01,to_publication_date:2026-11-30&group_by=type)
- Paesi degli autori negli stessi dodici mesi: Cina 1.273, India 537, Stati Uniti 407, Indonesia 207, Corea del Sud 207, Regno Unito 162, Italia 159, Germania 153, Turchia 146, Spagna 142, Malesia 126, Giappone 111, Australia 108, Arabia Saudita 107, Canada 105, Nigeria 103, Brasile 98, Francia 94 — [OpenAlex, raggruppamento per paese](https://api.openalex.org/works?filter=title_and_abstract.search:%22polyethylene%20terephthalate%22,from_publication_date:2025-12-01,to_publication_date:2026-11-30&group_by=authorships.countries)

Peso dei singoli filoni: lavori in dodici mesi (dicembre 2025 - novembre 2026), ricerca in titolo+riassunto su OpenAlex. Tutti i conteggi vengono dalla stessa interfaccia, cambiando solo le parole chiave indicate nella seconda colonna — [OpenAlex API, esempio per le PETasi](https://api.openalex.org/works?filter=title_and_abstract.search:PETase%20OR%20%22PET%20hydrolase%22%20OR%20%22PET%20hydrolases%22,from_publication_date:2025-12-01,to_publication_date:2026-11-30&per-page=1)

| Filone | Parole chiave usate | Lavori in 12 mesi | Circa al mese |
|---|---|---|---|
| PET riciclato in genere | rPET OR "recycled PET" OR "recycled polyethylene terephthalate" | 716 | 60 |
| Upcycling | upcycling AND (PET frase OR "PET waste") | 549 | 46 |
| Depolimerizzazione | (depolymerization OR depolymerisation) AND PET frase | 498 | 41 |
| Enzimi (PETasi) | PETase OR "PET hydrolase(s)" | 377 | 31 |
| PET di scarto in calcestruzzo e asfalto | (concrete OR asphalt OR mortar OR bitumen) AND PET | 346 | 29 |
| Apprendimento automatico e PET | ("machine learning" OR "neural network" OR "artificial intelligence") AND PET | 225 | 19 |
| Glicolisi | glycolysis AND PET frase | 192 | 16 |
| Riciclo dei tessili in poliestere | ("textile waste" OR "polyester textile" OR polycotton) AND (recycling OR depolymerization) | 165 | 14 |
| Cristallizzazione | (crystallization OR crystallisation) AND PET frase | 134 | 11 |
| Micro e nanoplastiche nell'acqua in bottiglia | (microplastics OR nanoplastics) AND "bottled water" | 133 | 11 |
| MOF ricavati da PET di scarto | ("metal-organic framework" OR MOF) AND ("waste PET" OR "PET bottles") | 110 | 9 |
| PEF (rivale a base furanica) | "polyethylene furanoate" e varianti | 109 | 9 |
| Cutinasi | cutinase AND (PET OR terephthalate) | 108 | 9 |
| Barriera e nanocompositi | ("oxygen barrier" OR "gas barrier" OR nanocomposite) AND PET frase | 103 | 9 |
| Metanolisi | methanolysis AND terephthalate | 66 | 5-6 |
| Ftalati e bisfenoli nell'acqua in bottiglia | (phthalate(s) OR bisphenol) AND "bottled water" | 57 | 5 |
| Bottiglie PET riutilizzabili/ricaricabili | (refillable OR reusable OR returnable) AND "PET bottle(s)" | 55 | 4-5 |
| Ingiallimento e scolorimento | (yellowing OR discoloration) AND (rPET OR PET) | 52 | 4 |
| NIAS | (NIAS OR "non-intentionally added") AND (PET OR terephthalate) | 48 | 4 |
| Cauzione e raccolta | ("deposit return" OR "deposit-refund") AND (bottle(s) OR PET) | 40 | 3 |
| Estensori di catena | ("chain extender" OR "chain extension") AND (PET OR rPET) | 32 | 2-3 |
| Stiro-soffiaggio | "stretch blow molding/moulding" OR "injection stretch blow" | 27 | 2 |
| Antimonio | antimony AND ("PET bottle(s)" OR PET frase OR "bottled water") | 25 | 2 |
| Ciclo di vita delle bottiglie | ("life cycle assessment" OR LCA) AND "PET bottle(s)" | 25 | 2 |
| Preforme | (preform OR preforms) AND (PET) AND (bottle(s) OR injection OR blow) | 21 | 1-2 |
| PET da fonte biologica | "bio-based PET" e varianti | 21 | 1-2 |
| Decontaminazione/contatto alimentare del riciclato | ("challenge test" OR decontamination OR "food contact") AND rPET | 19 | 1-2 |
| Policondensazione allo stato solido | "solid-state polymerization/polycondensation" AND (terephthalate OR PET) | 17 | 1-2 |
| Acetaldeide | acetaldehyde AND (PET frase OR "PET bottle(s)" OR preform) | 9 | meno di 1 |
| Tappi vincolati | "tethered cap(s)" | 1 | quasi nulla |

Esempi concreti di lavori 2026 che toccano la fabbrica (dall'elenco «preforme» di OpenAlex, 21 risultati in dodici mesi) — [OpenAlex, interrogazione preforme](https://api.openalex.org/works?filter=title_and_abstract.search:(preform%20OR%20preforms)%20AND%20(%22polyethylene%20terephthalate%22%20OR%20PET)%20AND%20(bottle%20OR%20bottles%20OR%20injection%20OR%20blow),from_publication_date:2025-12-01,to_publication_date:2026-11-30&per-page=30&sort=publication_date:desc):
- «A multi-fidelity latent modelling framework for predicting wall thickness distributions in stretch blow moulded PET bottles», 17 novembre 2026, The International Journal of Advanced Manufacturing Technology — [DOI](https://doi.org/10.1007/s00170-026-19430-6)
- «Modeling the Elastic Recovery of PET Bottles via a Free-Blowing of Preforms Campaign», 6 agosto 2026, Polymer Engineering and Science — [DOI](https://doi.org/10.1002/pen.70764)
- «Data driven approach to optimize polyethylene terephthalate water bottle preform injection molding process», 22 luglio 2026, Results in Materials — [DOI](https://doi.org/10.1016/j.rinma.2026.101013)
- «Geometry-Aware Neural Network for Generalized Temperature Prediction in Microwave Heating of PET Preforms», 19 aprile 2026, Journal of Manufacturing and Materials Processing — [DOI](https://doi.org/10.3390/jmmp10040138)
- «Laser-Based Selective Heating of PET and PP Preforms via Spectral Matching and Light-Trapping Surface Microstructures», 28 marzo 2026, Polymer Engineering and Science — [DOI](https://doi.org/10.1002/pen.70487)
- Tre tesi di dottorato della Queen's University Belfast depositate il 1° ottobre 2026 sullo stiro-soffiaggio (modello costitutivo del PET, reti neurali, controllo del processo) — [DOI di una](https://doi.org/10.17034/32631003)
- Dati e codice aperti: «Dataset from Semi-Automatic Dual-Cavity PET Stretch Blow Molding», 30 ottobre 2026, Zenodo — [DOI](https://doi.org/10.5281/zenodo.23798464); «Code and example files for multimodal temperature prediction and GA-based adaptive optimization of injection stretch blow molding», 12 agosto 2026, Zenodo — [DOI](https://doi.org/10.5281/zenodo.21897632)
- «Assessing the Emission Levels of Acetaldehyde in Workplace Air from Domestically Produced Polyethylene Terephthalate…», 1° aprile 2026 — [DOI](https://doi.org/10.48305/jhsr.v22i1.1659)
- «Three-Axis Compensation Framework for Recycled PET Processing on High-Speed Injection and Stretch-Blow Molding Lines», 30 settembre 2026, e «Multimodal deep learning and genetic algorithms for adaptive optimization of injection stretch blow molding…», Scientific Reports, 31 agosto 2026 — [Crossref, interrogazione per rilevanza](https://api.crossref.org/works?query.bibliographic=PET+preform+injection+stretch+blow+molding&filter=from-pub-date:2026-01-01&rows=15&select=title,DOI,container-title,issued,type)

Esempi di novembre 2026 che mostrano i filoni «lontani» ma vivi (dal campione di 30 titoli su 68 con «polyethylene terephthalate» nel titolo) — [OpenAlex, titoli di novembre 2026](https://api.openalex.org/works?filter=title.search:%22polyethylene%20terephthalate%22,from_publication_date:2026-11-01,to_publication_date:2026-11-30&per-page=30&sort=publication_date:desc):
- Elettro-upcycling: «Efficient Electrosynthesis of Glycolic Acid from Polyethylene Terephthalate Upcycling…» (ACS Sustainable Chemistry & Engineering, 24 novembre 2026); «Electro-upcycling of polyethylene terephthalate plastic using NiFe-oxalate derived electrocatalysts» (Fuel, 23 novembre 2026).
- Glicolisi catalitica: «Highly efficient glycolysis of polyethylene terephthalate catalyzed by a Zn-modified 5A zeolite…» (RSC Advances, 18 novembre 2026).
- Oligomeri del PET negli alimenti: «Method development and validation of polyethylene terephthalate oligomers in plant-based meat alternatives using LC-qTOF-MS» (Journal of Food Composition and Analysis, 26 novembre 2026).
- Sostanze cedute da PET vergine e riciclato: correzione a «…unpacking PET: comparative analysis of leachable and extractable contaminants from virgin and recycled…» (Environmental Science: Processes & Impacts, 18 novembre 2026).
- Effetti sulla salute delle micro/nanoplastiche di PET: «Polyethylene terephthalate micro/nanoplastics disturb the intestine-liver axis…» (BMC Microbiology, 24 novembre 2026).
- Bibliometria: «Evolution of research literature on polyethylene terephthalate in circular economy (2014–2025)» (Waste Management & Research, 29 novembre 2026).
- Colore della fibra: «Drawing-induced interfacial voids regulate selective blue-light scattering and blue undertone in in-situ polymerized polyethylene terephthalate…» (Polymer, 18 novembre 2026).
- Enzimi progettati con modelli linguistici delle proteine: «Protein language model-assisted engineering of a high-performance polyethylene terephthalate hydrolase for enhanced biorecycling» (Bioresource Technology, 10 novembre 2026); idrogenolisi: «Constructing Bimetallic Ruthenium-Nickel Alloy Toward High-Efficiency Selective Hydrogenolysis of Polyethylene Terephthalate Plastic…» (ChemSusChem, novembre 2026) — [Europe PMC, titoli di novembre 2026](https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE:%22polyethylene%20terephthalate%22%20AND%20FIRST_PDATE:%5B2026-11-01%20TO%202026-11-30%5D&format=json&pageSize=16&resultType=lite)

Filoni confermati dalle notizie divulgative del 2026:
- Misura del contenuto di riciclato: l'Università di Buffalo ha combinato quattro metodi di misura con l'apprendimento automatico e dichiara un'accuratezza superiore al 97% nello stimare la quota di riciclato in campioni di PET tra 0 e 50% (Communications Engineering, DOI 10.1038/s44172-026-00639-y; comunicato del 23 marzo 2026) — [EurekAlert](https://www.eurekalert.org/news-releases/1121061)
- Enzimi e cristallinità: l'enzima di fusione del Centre for Enzyme Innovation di Portsmouth (con Manchester) lavora meglio alle alte concentrazioni di plastica usate nell'industria, ma il guadagno maggiore viene dal rendere il poliestere meno cristallino e finemente macinato, che raddoppia la resa (Bioresource Technology; notizia del 20 marzo 2026) — [University of Portsmouth](https://www.port.ac.uk/news-events-and-blogs/news/plastic-eating-fusion-enzyme-improves-polyester-textile-recycling)
- Nanoplastiche nell'acqua in bottiglia: uno studio della Ohio State University (Science of The Total Environment; notizia del 2 febbraio 2026) trova nell'acqua in bottiglia tre volte più particelle nanoplastiche che nell'acqua di rubinetto trattata; oltre il 50% delle particelle rilevate è nanoplastica; le plastiche più comuni nell'acqua in bottiglia vengono dall'imballaggio, ma l'origine delle plastiche nell'acqua potabile resta «ancora non chiara» — [Ohio State News](https://news.osu.edu/some-bottled-water-worse-than-tap-for-microplastics-study-shows/)
- Bioconversione del PET in aromatici: la ricerca del consorzio BOTTLE «Thermophilic One-Pot Bioconversion of PET Waste into Value-Added Aromatics» ha vinto un premio R&D 100 del 2026 (6 agosto 2026) — [BOTTLE, pagina notizie](https://www.bottle.org/news.html)
- Estensori di catena ricavati dal riciclo chimico per migliorare il riciclo meccanico: finanziamento NSF n. 2624507 a Troy University, 12 agosto 2026, 284.387 dollari — [NSF Award Search API](https://api.nsf.gov/services/v1/awards.json?keyword=%22polyethylene+terephthalate%22&dateStart=01/01/2026&printFields=id,title,date,startDate,awardeeName,fundsObligatedAmt&rpp=25)

### Inferences
- Sfaccettature NON presenti nell'elenco di partenza e trovate nei dati: (1) elettro-upcycling e fotoreforming del PET verso acido glicolico, formiato, idrogeno; (2) idrogenolisi catalitica; (3) MOF e carboni attivi ricavati da bottiglie; (4) PET di scarto in calcestruzzo, asfalto, mattoni (filone enorme, di qualità disomogenea, molto da India, Indonesia, Nigeria, Iraq); (5) riciclo dei tessili in poliestere e del policotone (in crescita; compete per gli stessi impianti di depolimerizzazione); (6) oligomeri del PET come contaminanti negli alimenti; (7) confronto delle sostanze cedute da PET vergine e riciclato; (8) riscaldamento delle preforme con laser o microonde al posto dei forni a infrarossi; (9) modelli surrogati e reti neurali per lo spessore di parete nello stiro-soffiaggio, con dati e codice aperti; (10) bottiglie PET ricaricabili e reti di cauzione; (11) PETG e stampa 3D (rumore per chi fa preforme, ma voluminoso); (12) bibliometria del PET nell'economia circolare; (13) enzimi progettati con intelligenza artificiale; (14) estensori di catena ricavati dal riciclo chimico; (15) acetaldeide come esposizione professionale nell'aria di fabbrica; (16) misura strumentale della quota di riciclato in un manufatto (utile per gli obblighi di contenuto riciclato); (17) cristallinità come collo di bottiglia del riciclo enzimatico (le bottiglie stirate sono il substrato più difficile); (18) bioconversione del PET in molecole aromatiche o farmaci (molto presente nelle notizie, lontana dall'industria).
- Il rapporto tra volume e utilità è rovesciato: i temi che servono alla fabbrica (preforme, stiro-soffiaggio, acetaldeide, antimonio, SSP, estensori) sommano meno di 10 lavori al mese; quelli lontani (enzimi, upcycling, edilizia, microplastiche) oltre 150 al mese. Un avviso generico su «polyethylene terephthalate» porterebbe oltre il 95% di rumore.
- Il tema «tappi vincolati» è quasi assente dalla letteratura scientifica (1 lavoro in dodici mesi): va seguito su fonti di settore e normative.

### Gaps
- Non ottenuti i conteggi per «vaschette e termoformati» e «fotoreforming/elettrocatalisi»: OpenAlex ha rifiutato le due interrogazioni perché avevano più di 5 operatori booleani.
- I conteggi misurano la presenza delle parole, non la pertinenza: solo per «preforme» e per il titolo esatto ho letto i titoli uno per uno (sezione 4).
- Dei singoli lavori sono riportati titolo, data e rivista come prova che il filone è vivo; i risultati numerici non sono stati verificati sul testo completo, salvo dove è citata la pagina del comunicato.
- Lo studio Ohio State non nomina il PET nel comunicato: che il PET sia il polimero prevalente nell'acqua in bottiglia è riportato solo dal riassunto di una ricerca web (non verificato).

## 2. Quali riviste scientifiche pubblicano più spesso su questi temi e hanno feed o avvisi

### Takeaway
Nessuna rivista è «la rivista del PET»: i lavori sono dispersi su centinaia di testate e anche le più prolifiche pubblicano 2-7 lavori sul PET al mese. I feed RSS di Elsevier, Wiley, MDPI, Springer e Taylor & Francis rispondono, ma tra il 85 e il 100% delle voci non riguarda il PET; quelli di ACS e RSC non sono risultati leggibili in automatico. Conviene un'interrogazione per parola chiave su una banca dati, non l'abbonamento ai feed delle riviste; l'unica eccezione utile è Polymer Engineering & Science.

### Cited Findings
Classifica delle sedi per numero di lavori con «polyethylene terephthalate» in titolo o riassunto, dicembre 2025 - novembre 2026 — [OpenAlex, raggruppamento per sede](https://api.openalex.org/works?filter=title_and_abstract.search:%22polyethylene%20terephthalate%22,from_publication_date:2025-12-01,to_publication_date:2026-11-30&group_by=primary_location.source.id&per-page=60):
- Archivi e preprint: SSRN 106, Zenodo 100, Research Square 41, Figshare 27, ChemRxiv 15, bioRxiv 13.
- Riviste: Chemical Engineering Journal 81; Journal of Hazardous Materials 60; Scientific Reports 60; Journal of Environmental Chemical Engineering 52; Polymers (MDPI) 44; Environmental Pollution 41; Marine Pollution Bulletin 33; Microplastics 31; ACS Sustainable Chemistry & Engineering 30; Separation and Purification Technology 28; Polymer Degradation and Stability 24; Water, Air & Soil Pollution 24; Journal of Hazardous Materials Advances 23; Angewandte Chemie International Edition 23; Applied Catalysis B 22; ChemSusChem 22; ACS Omega 21; Journal of Applied Polymer Science 19; Environmental Research 19; Environmental Science & Technology 18; Materials 18; Polymer Engineering and Science 17; Polymer 17; Journal of Environmental Management 17; ACS Applied Polymer Materials 16; Microplastics and Nanoplastics 16; Nature Communications 15; Construction and Building Materials 14; Science of the Total Environment 14; Waste Management 13; Bioresource Technology 13; Journal of Cleaner Production 13.
- Tra le riviste suggerite nel compito, Resources Conservation and Recycling, Green Chemistry, Packaging Technology and Science e Food Additives & Contaminants NON compaiono tra le prime 60 sedi: secondo questa misura pubblicano sul PET meno di 13 lavori l'anno ciascuna — [stessa interrogazione OpenAlex](https://api.openalex.org/works?filter=title_and_abstract.search:%22polyethylene%20terephthalate%22,from_publication_date:2025-12-01,to_publication_date:2026-11-30&group_by=primary_location.source.id&per-page=60)

Feed RSS provati il 12 dicembre 2026. Per ciascuno: numero di voci nel feed e quante contengono «terephthalate», «PET», «PETase», «rPET», «polyester» o «bottle» (filtro largo: conta anche PBAT e poliesteri in genere). Tutte riviste scientifiche in inglese; l'accesso agli articoli dipende dalla rivista (MDPI è libera; le altre miste), il feed è libero.

| Rivista (editore) | Feed | Stato | Voci | Voci con parole PET/poliestere/bottiglia | Utilità come feed |
|---|---|---|---|---|---|
| Polymer Engineering & Science (Wiley) | [feed](https://onlinelibrary.wiley.com/feed/15482634/most-recent) | attivo, ultima voce 11 dic 2026 | 120 | 15 | ALTA: è la sede dei lavori su preforme e stiro-soffiaggio |
| Packaging Technology and Science (Wiley) | [feed](https://onlinelibrary.wiley.com/feed/10991522/most-recent) | attivo, ultima voce 9 dic 2026 | 26 | 5 | MEDIA: imballaggio, poche voci, poco rumore |
| Polymer Degradation and Stability (Elsevier) | [feed](https://rss.sciencedirect.com/publication/science/01413910) | attivo | 33 | 2 | MEDIA: degradazione, riciclato, ingiallimento |
| Polymer (Elsevier) | [feed](https://rss.sciencedirect.com/publication/science/00323861) | attivo | 100 | 9 | BASSA-MEDIA: scienza dei polimeri di base |
| Polymers (MDPI, accesso libero) | [feed](https://www.mdpi.com/rss/journal/polymers) | attivo, ultima voce 12 dic 2026 | 100 | 8 | BASSA: volume enorme, qualità disomogenea |
| Food Packaging and Shelf Life (Elsevier) | [feed](https://rss.sciencedirect.com/publication/science/22142894) | attivo | 81 | 6 (in parte PBAT) | BASSA: soprattutto film attivi e bioplastiche |
| Waste Management (Elsevier) | [feed](https://rss.sciencedirect.com/publication/science/0956053X) | attivo | 82 | 5 | BASSA: rifiuti in genere |
| Journal of Polymers and the Environment (Springer, feed di ricerca) | [feed](https://link.springer.com/search.rss?facet-journal-id=10924&channel-name=Journal+of+Polymers+and+the+Environment) | attivo, ultima voce 10 dic 2026 | 20 | 1 | BASSA |
| Journal of Hazardous Materials (Elsevier) | [feed](https://rss.sciencedirect.com/publication/science/03043894) | attivo | 100 | 1 | BASSA |
| Resources, Conservation & Recycling (Elsevier) | [feed](https://rss.sciencedirect.com/publication/science/09213449) | attivo | 46 | 0 | BASSA |
| Food Additives & Contaminants: Part A (Taylor & Francis) | [feed](https://www.tandfonline.com/feed/rss/tfac20) | attivo, voce più recente letta 6 ott 2026 | 51 | 0 | BASSA come feed (i lavori su migrazione dal PET sono rari) |
| Nature Communications | [feed](https://www.nature.com/ncomms.rss) | attivo | 8 | 0 | BASSA |

Esempio di voce pertinente letta in un feed: «Multi-Scale Structure and Property Regulation of Large-Diameter PET Monofilaments via Drawing Ratio Distributi…», 11 dicembre 2026 — [feed di Polymer Engineering & Science](https://onlinelibrary.wiley.com/feed/15482634/most-recent)

Feed provati e non leggibili:
- ACS Sustainable Chemistry & Engineering (ACS): HTTP 403 a una richiesta automatica, blocca i robot — [feed](https://pubs.acs.org/action/showFeed?type=axatoc&feed=rss&jc=ascecg)
- Green Chemistry (RSC): nessuna risposta dal server dei feed (connessione fallita) — [feed](https://feeds.rsc.org/rss/gc)

### Inferences
- Le riviste di chimica verde e catalisi (Chemical Engineering Journal, Applied Catalysis B, ChemSusChem, Angewandte) pubblicano molto sul PET ma quasi solo upcycling e depolimerizzazione di laboratorio: utili per chi segue il riciclo chimico, non per il processo.
- Le riviste ambientali (Journal of Hazardous Materials, Environmental Pollution, Marine Pollution Bulletin, Microplastics) trattano il PET quasi solo come microplastica.
- Il modo pratico di seguire «le riviste» è un'interrogazione per parola chiave su OpenAlex o Europe PMC (sezione 4), eventualmente filtrata per sede, non decine di feed. Un feed di rivista ha senso solo per Polymer Engineering & Science e, in subordine, Packaging Technology and Science e Polymer Degradation and Stability.

### Gaps
- Feed ACS (403) e RSC (nessuna risposta): non so quante voci pertinenti portano. Non ho tentato di aggirare il blocco.
- Avvisi per parola chiave degli editori (ScienceDirect, Wiley, ACS, Springer) e di Google Scholar: richiedono in genere un conto; non verificati in questa ricerca.
- Il conteggio delle voci «pertinenti» nei feed usa un filtro di parole largo e non è stato controllato titolo per titolo.
- Non provati i feed di: Journal of Applied Polymer Science, Chemical Engineering Journal, Journal of Cleaner Production, Science of the Total Environment, Environmental Science & Technology.

## 3. Quali università e istituti hanno gruppi dedicati e pagine notizie

### Takeaway
Per volume la ricerca sul PET è cinese (Accademia cinese delle scienze in testa, poi una ventina di università cinesi), ma queste istituzioni non hanno pagine notizie dedicate e arrivano al lettore tramite comunicati su EurekAlert e Phys.org. I gruppi occidentali con pagina notizie propria sono pochi e pubblicano di rado sul PET (da 0 a 2 notizie l'anno): BOTTLE/NLR negli Stati Uniti, il Centre for Enzyme Innovation di Portsmouth, Fraunhofer IVV. Per il processo di fabbrica il gruppo più dedicato emerso dai dati è Queen's University Belfast (stiro-soffiaggio).

### Cited Findings
Istituzioni per numero di lavori con «polyethylene terephthalate» in titolo o riassunto, dicembre 2025 - novembre 2026 — [OpenAlex, raggruppamento per istituzione](https://api.openalex.org/works?filter=title_and_abstract.search:%22polyethylene%20terephthalate%22,from_publication_date:2025-12-01,to_publication_date:2026-11-30&group_by=authorships.institutions.id&per-page=60):
- Chinese Academy of Sciences 129; University of Chinese Academy of Sciences 53; CNRS (Francia) 41; Tianjin University 33; Sichuan University 33; Zhejiang University 32; Tsinghua University 31; CSIC (Spagna) 29; Beijing University of Chemical Technology 28; Korea University 27; East China University of Science and Technology 26; Donghua University 26; Dalian University of Technology 25; «National Research Council» 24; South China University of Technology 24; Jiangnan University 23; University of Science and Technology of China 23; Saveetha University (India) 21; Nanyang Technological University 20; Universidade de São Paulo 20; Chulalongkorn University 19; Vellore Institute of Technology 19; RMIT University 18; King Saud University 17; University of Waterloo 16; RWTH Aachen 15.

Schede delle pagine notizie provate:

**BOTTLE Consortium (Stati Uniti; consorzio di laboratori nazionali e università sul riciclo chimico e biologico delle plastiche)**
- URL: [https://www.bottle.org/news.html](https://www.bottle.org/news.html). Tipo: consorzio di ricerca pubblico. Lingua: inglese. Accesso libero. Nessun feed RSS né iscrizione visibili sulla pagina.
- Frequenza misurata: 7 voci tra febbraio e agosto 2026 (circa una al mese), di cui 2 sul PET; ultima voce 6 agosto 2026.
- Titoli recenti: «BOTTLE's research on 'Thermophilic One-Pot Bioconversion of PET Waste into Value-Added Aromatics' named a 2026 R&D 100 Award Winner» (6 agosto 2026, [R&D World](https://www.rdworldonline.com/presenting-the-2026-rd-100-awards-winners/)); «Chemical Tweaks to PHA Make it More Recyclable and Tunable» (7 maggio 2026, [C&EN](https://cen.acs.org/articles/104/web/2026/05/Chemical-tweaks-PHA-make-recyclable.html)); «Katrina Knauer Presents 'AI Driven Plastic Redesign for Recyclable Materials'…» (20 febbraio 2026).
- Utilità: MEDIA. È un elenco curato di rimandi a notizie altrui; poco rumore, poche voci, taglio da riciclo avanzato e riprogettazione dei polimeri.

**National Laboratory of the Rockies, NLR (Stati Uniti)**
- URL: [https://www.nlr.gov/news](https://www.nlr.gov/news). Tipo: laboratorio nazionale. Lingua: inglese. Accesso libero. Iscrizione alle notizie: [https://www.nlr.gov/news/subscribe](https://www.nlr.gov/news/subscribe); nessun RSS indicato.
- Frequenza misurata: 3 notizie tra il 7 e il 10 dicembre 2026, nessuna su plastiche o PET.
- Titoli recenti: «Pumping Up the Volume on Pumped Storage Hydropower» (10 dicembre 2026, [link](https://www.nlr.gov/news/detail/program/2026/pumping-up-the-volume-on-pumped-storage-hydropower)); «3 NLR Researchers Named American Physical Society Fellows» (7 dicembre 2026).
- La pagina di BOTTLE attribuisce a «National Laboratory of the Rockies» (dominio nlr.gov) una notizia del 16 settembre 2025 — [BOTTLE](https://www.bottle.org/news.html). Una notizia del 2025 sul riciclo enzimatico è ancora sul dominio nrel.gov — [NREL](https://www.nrel.gov/grid/news/program/2025/plastics-recycling-with-enzymes-takes-a-leap-forward) (pagina non aperta).
- Utilità: BASSA come canale generale (energia in genere); le notizie sulle plastiche arrivano meglio dalla pagina BOTTLE.

**University of Portsmouth, Centre for Enzyme Innovation (Regno Unito)**
- URL elenco notizie: [https://www.port.ac.uk/news-events-and-blogs/news](https://www.port.ac.uk/news-events-and-blogs/news). Tipo: ufficio stampa universitario. Lingua: inglese. Accesso libero. Feed: non verificato.
- Frequenza misurata: 1 notizia sul PET nel 2026 (20 marzo); le notizie collegate mostrate sulla stessa pagina sono del 6 febbraio 2023, 23 giugno 2022 e 25 maggio 2022.
- Titolo recente: «"Plastic-eating" fusion enzyme improves polyester textile recycling» (20 marzo 2026, [link](https://www.port.ac.uk/news-events-and-blogs/news/plastic-eating-fusion-enzyme-improves-polyester-textile-recycling)).
- Utilità: BASSA come canale da seguire (una notizia l'anno); le sue notizie sono riprese da Phys.org.

**Fraunhofer IVV, Freising (Germania)**
- URL: [https://www.ivv.fraunhofer.de/en/press.html](https://www.ivv.fraunhofer.de/en/press.html). Tipo: istituto di ricerca applicata. Lingua: inglese e tedesco. Accesso libero. Servizio notizie per iscrizione: /en/news/news-subscription.html; nessun RSS indicato.
- Frequenza misurata: 3 comunicati nel 2026 (22 luglio, 2 marzo, 26 febbraio), nessuno sul PET; nella sezione notizie senza data c'è «Resource-efficient recycling: keeping PET trays in the cycle».
- Titoli recenti: «DIFFA26 Symposium at Fraunhofer IVV: Direct Analysis for Product Development and Process Control» (22 luglio 2026); «Sealing Paper Packaging without Adhesives» (2 marzo 2026); «Fraunhofer IVV at interpack 2026…» (26 febbraio 2026).
- Utilità: BASSA per frequenza, ma pertinente per tema (riciclati, vaschette in PET, contatto alimentare): vale l'iscrizione al servizio notizie, non un controllo frequente.

**Queen's University Belfast, archivio delle tesi (Regno Unito)**
- Tre tesi di dottorato sullo stiro-soffiaggio del PET depositate il 1° ottobre 2026: «Advanced batch process modelling, control and optimization for injection stretch blow moulding», «Modelling the constitutive behaviour of poly(ethylene terephthalate) for the stretch blow moulding process», «Artificial neural network modelling of PET constitutive behavior in stretch blow molding» — [OpenAlex, interrogazione preforme](https://api.openalex.org/works?filter=title_and_abstract.search:(preform%20OR%20preforms)%20AND%20(%22polyethylene%20terephthalate%22%20OR%20PET)%20AND%20(bottle%20OR%20bottles%20OR%20injection%20OR%20blow),from_publication_date:2025-12-01,to_publication_date:2026-11-30&per-page=30&sort=publication_date:desc)
- Utilità: ALTA per il tema, ma senza pagina notizie verificata: si segue tramite l'interrogazione «preforme» su OpenAlex.

Gruppi asiatici ed europei visti solo attraverso i comunicati (date e attribuzioni dal riassunto della ricerca web; pagine non aperte, salvo dove indicato):
- Tokyo University of Science: cutinasi fungina termostabile, 20 aprile 2026 — [EurekAlert](https://www.eurekalert.org/news-releases/1124539)
- Peking University: upcycling del PET ad acido lattico senza idrogeno esterno, rivista Engineering, 27 maggio 2026 — [EurekAlert](https://www.eurekalert.org/news-releases/1129902)
- Nanyang Technological University, Singapore: separazione selettiva del PET dal polipropilene negli imballaggi misti, 3 giugno 2026 — [EurekAlert](https://www.eurekalert.org/news-releases/1130687)
- Shibaura Institute of Technology: progettazione dei contenitori per facilitarne lo smistamento con onde terahertz, 9 settembre 2026 — [EurekAlert](https://www.eurekalert.org/news-releases/1143119)
- UNIST (Corea del Sud): depolimerizzazione del PET a circa 100 °C con produzione di idrogeno, Green Chemistry, marzo 2026 — [Phys.org](https://phys.org/news/2026-03-recycling-method-pet-high-quality.html)
- Kyungpook National University (Corea del Sud): mappatura delle sequenze enzimatiche per il riciclo a bassa temperatura, maggio 2026 — [Times Higher Education, pagina dell'ateneo](https://www.timeshighereducation.com/research/kyungpook-national-university-knu/novel-approach-mapping-and-engineering-enzymes-enhanced-plastic-recycling)
- ICM-CSIC (Barcellona): ostacoli molecolari al riciclo totale delle bottiglie, 26 maggio 2026 — [ICM-CSIC](https://www.icm.csic.es/en/news/molecular-hurdles-hindering-total-recycling-plastic-bottles-unveiled)
- King's College London con Rutgers: cutinasi in liquido ionico, attività aumentata di circa nove volte, novembre 2026 — [Phys.org](https://phys.org/news/2026-11-approach-boosts-plastic-enzyme-tenfold.html)
- University at Buffalo: misura della quota di riciclato nel PET, 23 marzo 2026 (pagina aperta) — [EurekAlert](https://www.eurekalert.org/news-releases/1121061)

Italia:
- L'Italia è il settimo paese per numero di lavori (159 in dodici mesi) — [OpenAlex, raggruppamento per paese](https://api.openalex.org/works?filter=title_and_abstract.search:%22polyethylene%20terephthalate%22,from_publication_date:2025-12-01,to_publication_date:2026-11-30&group_by=authorships.countries)
- Università dell'Insubria: ricerca del gruppo del professor Loredano Pollegioni sulla trasformazione della plastica delle bottigliette (data non verificata) — [Il Giorno](https://www.ilgiorno.it/varese/cronaca/plastica-bottigliette-studio-universita-insubria-ye7z06yc) (pagina non aperta)
- Università di Padova: tesi sulla glicolisi del PET nell'archivio delle tesi — [thesis.unipd.it](https://thesis.unipd.it/handle/20.500.12608/109464) (pagina non aperta)

### Inferences
- La classifica per volume premia istituzioni grandi e generaliste e non dice quali gruppi sono «dedicati». La voce «National Research Council» di OpenAlex (24 lavori) è con ogni probabilità il CNR italiano, ma la denominazione è ambigua e non l'ho verificata.
- NLR è con ogni probabilità il nuovo nome di NREL (stesso tipo di indirizzi, stessa attribuzione nella pagina BOTTLE), ma la pagina notizie di NLR non lo dice: non verificato.
- Le pagine notizie dei singoli istituti rendono poco (0-2 notizie sul PET l'anno ciascuna). È più efficiente seguire gli aggregatori di comunicati (sezione 5), che raccolgono anche i gruppi cinesi, giapponesi, coreani e di Singapore.
- Per l'Asia non esiste un canale in inglese per istituto: i lavori si intercettano con l'interrogazione bibliografica (Cina 1.273 lavori l'anno) e i comunicati su EurekAlert.

### Gaps
- Nessuna pagina notizie di istituti cinesi, indiani, giapponesi, coreani o italiani è stata aperta e verificata: una ricerca mirata su Tianjin Institute of Industrial Biotechnology, Kyoto Institute of Technology e CSIR non ha restituito notizie del 2026.
- Non verificati: Università di Salerno, Bologna, Politecnici, CNR-IPCB come gruppi italiani sul PET (la ricerca web non ha restituito loro studi del 2026 su rPET).
- Non verificati altri gruppi noti sul tema (per esempio Greifswald, Lipsia, Tolosa/Carbios, IFPEN, AIMPLAS, Università di Gand): fuori dal numero di verifiche disponibili.
- Il dato NREL del giugno 2025 su Nature Chemical Engineering (riduzione di oltre il 99% di acidi e basi, del 74% dei costi di esercizio e del 65% dell'energia nel riciclo enzimatico) viene solo dal riassunto di una ricerca web: non verificato sulla pagina.

## 4. Prova pratica sugli strumenti aperti: quanti lavori al mese, quanto pertinenti, parole chiave, ambiguità della sigla PET

### Takeaway
OpenAlex ed Europe PMC funzionano senza registrazione e bastano per un controllo mensile; la sigla «PET» da sola è inutilizzabile (su Europe PMC circa il 90% dei titoli con «PET» è tomografia o altro), mentre la frase «polyethylene terephthalate» è pulita ma larga. La formula che funziona è: frase esatta, oppure sigla accompagnata da un termine di processo, in titolo e riassunto. Per le preforme escono 1-2 lavori al mese, di cui circa due terzi davvero pertinenti.

### Cited Findings
OpenAlex (banca dati bibliografica aperta; inglese; libera, senza chiave):
- Senza chiave tutte le richieste dello stesso indirizzo di rete condividono un bilancio gratuito di 0,10 dollari al giorno; con una chiave gratuita il bilancio è di 1 dollaro al giorno (avviso contenuto nella risposta) — [OpenAlex](https://api.openalex.org/works?filter=title_and_abstract.search:%22polyethylene%20terephthalate%22,from_publication_date:2026-11-01,to_publication_date:2026-11-30&per-page=1); pagina per la chiave: [OpenAlex settings](https://openalex.org/settings/api)
- Una ricerca con 8 operatori booleani è stata rifiutata con il messaggio che le ricerche con più di 5 operatori sono limitate; ripetuta più tardi è passata — [OpenAlex](https://api.openalex.org/works?filter=title_and_abstract.search:PET%20NOT%20(positron%20OR%20tomography%20OR%20imaging%20OR%20radiotracer%20OR%20veterinary%20OR%20dog%20OR%20cat%20OR%20owner),from_publication_date:2026-11-01&per-page=1)
- Ambiguità misurata su novembre 2026: «PET» nudo nel titolo = 1.148 lavori; «PET» nudo in titolo+riassunto = 3.363; frase «positron emission tomography» in titolo+riassunto = 724; frase «polyethylene terephthalate» nel titolo = 68, in titolo+riassunto = 373; «PET AND (plastic OR polyester OR bottle OR terephthalate OR recycling OR polymer)» = 500 — [OpenAlex, PET nudo nel titolo](https://api.openalex.org/works?filter=title.search:PET,from_publication_date:2026-11-01,to_publication_date:2026-11-30&per-page=1)
- La variante «poly(ethylene terephthalate)» aggiunge 577 lavori in dodici mesi: va inclusa nelle interrogazioni di scienza dei polimeri — [OpenAlex](https://api.openalex.org/works?filter=title_and_abstract.search:%22poly(ethylene%20terephthalate)%22,from_publication_date:2025-12-01,to_publication_date:2026-11-30&per-page=1)
- Pertinenza della frase esatta nel titolo: nei 30 titoli più recenti di novembre 2026 tutti riguardano davvero il polimero (nessuna tomografia, nessun animale). Ripartizione: microplastiche 6; edilizia 6; upcycling, catalisi e glicolisi 5; PETG e stampa 3D 4; compositi, tessili e superfici 5; sicurezza alimentare 2 (oligomeri, sostanze cedute); biodegradazione 1; bibliometria 1. Utili a una fabbrica di preforme: 2 su 30 — [OpenAlex, campione di novembre](https://api.openalex.org/works?filter=title.search:%22polyethylene%20terephthalate%22,from_publication_date:2026-11-01,to_publication_date:2026-11-30&per-page=30&sort=publication_date:desc)
- Interrogazione «preforme»: 21 lavori in dodici mesi. Letti i 21 titoli: 13-14 pertinenti alla produzione di preforme e bottiglie (stiro-soffiaggio, iniezione, riscaldamento, acetaldeide, tesi, dati), 3-4 marginali (gesso con PET da preforme, reti di cauzione, manutenzione), 3 fuori tema — [OpenAlex, interrogazione preforme](https://api.openalex.org/works?filter=title_and_abstract.search:(preform%20OR%20preforms)%20AND%20(%22polyethylene%20terephthalate%22%20OR%20PET)%20AND%20(bottle%20OR%20bottles%20OR%20injection%20OR%20blow),from_publication_date:2025-12-01,to_publication_date:2026-11-30&per-page=30&sort=publication_date:desc)
- OpenAlex indicizza anche preprint, tesi, dati e codice (SSRN, Zenodo, Research Square, ChemRxiv, bioRxiv, archivi universitari): copre anche ciò che le interfacce dei singoli archivi non lasciano interrogare — [OpenAlex, raggruppamento per sede](https://api.openalex.org/works?filter=title_and_abstract.search:%22polyethylene%20terephthalate%22,from_publication_date:2025-12-01,to_publication_date:2026-11-30&group_by=primary_location.source.id&per-page=60)
- Giudizio: utilità ALTA. È lo strumento migliore per un controllo mensile automatico.

Europe PMC (banca dati aperta di scienze della vita, copre PubMed, PMC e preprint; inglese; libera, senza chiave):
- Novembre 2026: frase «polyethylene terephthalate» in titolo o riassunto = 98; solo nel titolo = 16 — [Europe PMC](https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE:%22polyethylene%20terephthalate%22%20AND%20FIRST_PDATE:%5B2026-11-01%20TO%202026-11-30%5D&format=json&pageSize=1&resultType=lite)
- Ambiguità su novembre 2026: «PET» nudo nel titolo = 473; tolti i termini di diagnostica e animali (positron, tomography, imaging, tracer, radiotracer, FDG, PSMA, "PET/CT", dog, cat, owner, veterinary) ne restano 50; con il filtro positivo «PET AND (plastic OR plastics OR polyester OR bottle(s) OR terephthalate OR recycling OR microplastics OR depolymerization)» ne escono 48 — [Europe PMC, PET nudo](https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE:PET%20AND%20FIRST_PDATE:%5B2026-11-01%20TO%202026-11-30%5D&format=json&pageSize=1&resultType=lite)
- PETasi: 14 lavori a novembre 2026, 268 in dodici mesi — [Europe PMC](https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=(PETase%20OR%20%22PET%20hydrolase%22)%20AND%20FIRST_PDATE:%5B2025-12-01%20TO%202026-11-30%5D&format=json&pageSize=1&resultType=lite)
- Micro/nanoplastiche e «bottled water»: 16 lavori a novembre 2026 (ricerca anche nel testo completo) — [Europe PMC](https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=(microplastics%20OR%20nanoplastics)%20AND%20%22bottled%20water%22%20AND%20FIRST_PDATE:%5B2026-11-01%20TO%202026-11-30%5D&format=json&pageSize=1&resultType=lite)
- Preforme: 11 lavori in dodici mesi cercando nel testo completo, solo 2 restringendo a titolo e riassunto; antimonio e bottiglie 8; NIAS e PET 4 — [Europe PMC](https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=(preform%20OR%20preforms)%20AND%20%22polyethylene%20terephthalate%22%20AND%20(bottle%20OR%20blow)%20AND%20FIRST_PDATE:%5B2025-12-01%20TO%202026-11-30%5D&format=json&pageSize=1&resultType=lite)
- I 16 titoli di novembre 2026 con la frase nel titolo riguardano tutti il polimero (enzimi, glicolisi, microplastiche, upcycling); nessuno riguarda il processo — [Europe PMC, titoli](https://www.ebi.ac.uk/europepmc/webservices/rest/search?query=TITLE:%22polyethylene%20terephthalate%22%20AND%20FIRST_PDATE:%5B2026-11-01%20TO%202026-11-30%5D&format=json&pageSize=16&resultType=lite)
- Durante la prova diverse richieste ravvicinate sono fallite e sono riuscite ripetendole con una pausa di 1,5-2 secondi.
- Giudizio: utilità ALTA per salute, contaminanti, microplastiche, enzimi; BASSA per l'ingegneria di processo (2 lavori l'anno sulle preforme).

Crossref (registro dei DOI; libero, senza chiave):
- query.title «polyethylene terephthalate»: settembre 2026 = 376, ottobre = 340, novembre = 316 — [Crossref](https://api.crossref.org/works?query.title=%22polyethylene+terephthalate%22&filter=from-pub-date:2026-11-01,until-pub-date:2026-11-30&rows=0)
- query.bibliographic «PET preform injection stretch blow molding» dal 1° gennaio 2026: 27.141 risultati «totali» (la ricerca somma le parole, non le richiede tutte), ma i primi 15 per rilevanza contengono 6-7 lavori pertinenti — [Crossref](https://api.crossref.org/works?query.bibliographic=PET+preform+injection+stretch+blow+molding&filter=from-pub-date:2026-01-01&rows=15&select=title,DOI,container-title,issued,type)
- Giudizio: utilità MEDIA. Buono per avere i primi risultati per rilevanza, inadatto a contare e a filtrare.

Semantic Scholar (libero, con limiti stretti senza chiave):
- Ricerca in blocco, frase «polyethylene terephthalate», novembre 2026: 223 lavori. Su tre richieste, una ha risposto HTTP 429 (troppe richieste) e una ha restituito un risultato vuoto — [Semantic Scholar API](https://api.semanticscholar.org/graph/v1/paper/search/bulk?query=%22polyethylene+terephthalate%22&publicationDateOrYear=2026-11-01:2026-11-30&fields=title)
- Giudizio: utilità BASSA senza chiave (inaffidabile).

arXiv (archivio di preprint; libero):
- «polyethylene terephthalate» in tutti i campi: 59 lavori in tutto l'archivio, 7 nel 2026 (ultimo 8 dicembre 2026); quasi tutti fisica, ottica e riconoscimento di microplastiche. Unico vicino alla fabbrica: «Learning Nonlinear Responses in PET Bottle Buckling with a Hybrid DeepONet-Transolver Framework» (16 settembre 2025) — [arXiv API](https://export.arxiv.org/api/query?search_query=all:%22polyethylene+terephthalate%22&sortBy=submittedDate&sortOrder=descending&max_results=12)
- Giudizio: utilità BASSA.

ChemRxiv (archivio di preprint di chimica):
- L'interfaccia pubblica ha risposto HTTP 403 con pagina di controllo anti-robot: non interrogabile in automatico — [ChemRxiv public API](https://chemrxiv.org/engage/chemrxiv/public-api/v1/items?term=polyethylene%20terephthalate&limit=5&sort=PUBLISHED_DATE_DESC)
- Giudizio: scartata come canale diretto; i suoi preprint (15 in dodici mesi) si vedono tramite OpenAlex.

### Inferences
- Parole chiave consigliate (titolo+riassunto, entro 5 operatori booleani su OpenAlex):
  - nucleo di fabbrica: `(preform OR preforms OR "stretch blow" OR "injection stretch") AND ("polyethylene terephthalate" OR PET)`
  - qualità del riciclato: `(rPET OR "recycled PET") AND (yellowing OR discoloration OR acetaldehyde OR "chain extender")`
  - sicurezza: `(NIAS OR antimony OR oligomers) AND ("PET bottle" OR "PET bottles" OR "polyethylene terephthalate")`
  - acqua in bottiglia: `(microplastics OR nanoplastics) AND "bottled water"`
  - enzimi: `PETase OR "PET hydrolase"`
- Regola per la sigla: mai «PET» da solo. O la frase intera (nelle due grafie), o «PET» insieme a un termine che la disambigua (bottle, preform, rPET, terephthalate, plastic). Su Europe PMC il filtro positivo e quello negativo danno numeri quasi uguali (48 e 50 su 473), ma il positivo è più sicuro perché non dipende da un elenco di esclusioni.
- Secondo rumore, oltre a tomografia e animali: «PETG» (stampa 3D), «PBAT» (contiene «terephthalate»), il filone edilizio. Si tolgono con `NOT (PETG OR concrete OR asphalt)`.
- Stima del carico di lettura: le cinque interrogazioni mirate portano circa 60-70 titoli al mese se si includono enzimi e acqua in bottiglia, circa 15-20 se ci si limita a fabbrica, riciclato e sicurezza; la frase generica ne porta circa 400.
- Il conteggio di Crossref per query.title (316) è molto più alto del titolo esatto di OpenAlex (68): è probabile che Crossref non tratti le virgolette come frase esatta (non verificato sulla documentazione).
- La differenza tra Europe PMC (98 al mese) e OpenAlex (373 al mese) misura quanto della ricerca sul PET sta fuori dalle scienze della vita: circa tre quarti.

### Gaps
- Non misurato il ritardo tra pubblicazione e comparsa in OpenAlex.
- Non ho richiesto una chiave OpenAlex (servirebbe un indirizzo di posta dell'utente): il limite senza chiave non è stato raggiunto in circa 45 richieste, ma non so dopo quante si raggiunge.
- bioRxiv non è stato provato direttamente (i suoi lavori compaiono in OpenAlex ed Europe PMC).
- Avvisi per posta di OpenAlex, Google Scholar, PubMed: non verificati.

## 5. Dove escono le notizie divulgative, i progetti finanziati e come seguire i brevetti

### Takeaway
Per le notizie divulgative bastano due aggregatori, EurekAlert e Phys.org: ciascuno pubblica circa una notizia al mese sul PET, quasi sempre su enzimi e upcycling di laboratorio e quasi mai sul processo. Per i progetti finanziati CORDIS e l'interfaccia NSF sono interrogabili liberamente e danno pochi segnali ma buoni (32 progetti europei in tutto, 3 finanziamenti NSF nel 2026). Per i brevetti le classi da seguire sono state verificate sullo schema ufficiale, ma nessun servizio gratuito di avviso per classe o richiedente è stato verificato come funzionante: è il punto più debole della mappa.

### Cited Findings
Notizie divulgative:

**EurekAlert (AAAS; aggregatore di comunicati di università e riviste; inglese, mondo; accesso libero)**
- URL: [https://www.eurekalert.org](https://www.eurekalert.org). Nella pagina del comunicato non compare un collegamento RSS; le etichette di argomento («Polymer chemistry» e simili) non portano a una pagina sfogliabile.
- Frequenza misurata: almeno 6 comunicati sul PET tra marzo e settembre 2026, circa uno al mese (date dal riassunto della ricerca web, salvo il primo, aperto).
- Titoli recenti: «Study: New system aims to detect percentage of recycled plastic in plastic products» (23 marzo 2026, [link](https://www.eurekalert.org/news-releases/1121061)); «NTU Singapore scientists develop cleaner way to recycle mixed plastic packaging» (3 giugno 2026, [link](https://www.eurekalert.org/news-releases/1130687)); «Designing plastic containers for easier recycling with terahertz technology» (9 settembre 2026, [link](https://www.eurekalert.org/news-releases/1143119)); «PET plastic upcycled into high-value chemicals without external hydrogen» (27 maggio 2026, [link](https://www.eurekalert.org/news-releases/1129902)).
- Utilità: ALTA tra i canali divulgativi. È l'unico che porta in inglese i gruppi cinesi, giapponesi, coreani e di Singapore.

**Phys.org (Science X; sito di notizie scientifiche; inglese, mondo; accesso libero)**
- URL: pagina dell'etichetta [https://phys.org/tags/polyethylene+terephthalate/](https://phys.org/tags/polyethylene+terephthalate/); elenco dei feed [https://phys.org/feeds/](https://phys.org/feeds/).
- La pagina dell'etichetta è ferma: l'articolo più recente è del 3 novembre 2025 e riguarda il poliuretano — [Phys.org, etichetta](https://phys.org/tags/polyethylene+terephthalate/)
- Il sito però pubblica: una ricerca limitata a phys.org ha restituito almeno 9 articoli sul PET tra marzo e novembre 2026 (circa uno al mese). Titoli: «New approach boosts plastic-eating enzyme's activity nearly tenfold» (novembre 2026, [link](https://phys.org/news/2026-11-approach-boosts-plastic-enzyme-tenfold.html)); «Engineered yeasts help turn PET plastic and crop waste into protein-rich cookies» (agosto 2026, [link](https://phys.org/news/2026-08-yeasts-pet-plastic-crop-protein.html)); «Cleaner recycling method unlocks reusable plastics from mixed packaging» (giugno 2026, [link](https://phys.org/news/2026-06-cleaner-recycling-method-reusable-plastics.html)); «Plastic bottles transformed into Parkinson's drug using bacteria» (marzo 2026, [link](https://phys.org/news/2026-03-plastic-bottles-parkinson-drug-bacteria.html)).
- Utilità: MEDIA. Buona copertura, ma l'etichetta tematica non è affidabile: va seguito con una ricerca per parola chiave, non con l'etichetta.

**ScienceDaily (sito di notizie scientifiche; inglese; accesso libero)**
- URL: sezione riciclo e rifiuti [https://www.sciencedaily.com/news/earth_climate/recycling_and_waste/](https://www.sciencedaily.com/news/earth_climate/recycling_and_waste/); feed elencati in /newsfeeds.htm; c'è una newsletter per posta.
- Frequenza misurata: 15 titoli tra il 12 ottobre e il 10 dicembre 2026; 2 sulle plastiche («Scientists Turn One of the World's Hardest-to-recycle Plastics Into High-performance Lubricating Oil», 27 novembre 2026; «Scientists Discover a Plastic-eating "Pac-Man" Enzyme with a Surprising Secret», 16 ottobre 2026), nessuno che nomini il PET; molti titoli della sezione sono fuori tema (grotte, tempeste solari, ozono).
- Utilità: BASSA.

**Uffici stampa singoli**: vedi le schede della sezione 3 (BOTTLE, NLR, Portsmouth, Fraunhofer IVV) e Ohio State News, che ha pubblicato il 2 febbraio 2026 «Some bottled water worse than tap for microplastics, study shows» — [Ohio State News](https://news.osu.edu/some-bottled-water-worse-than-tap-for-microplastics-study-shows/)

Progetti finanziati:

**CORDIS (Commissione europea; banca dati dei progetti di ricerca europei; multilingue; accesso libero)**
- URL di ricerca con risposta in formato JSON: [interrogazione provata](https://cordis.europa.eu/search?q=contenttype%3D%27project%27%20AND%20%27polyethylene%20terephthalate%27&p=1&num=10&srt=/project/contentUpdateDate:decreasing&format=json). Newsletter per iscrizione; nessun RSS sulla pagina del progetto.
- Risultato: 32 progetti in tutto per la frase «polyethylene terephthalate». Tra i primi: R-PURE (1° giugno 2026 - 31 maggio 2028), WHITECYCLE (1° luglio 2022 - 30 giugno 2027, riciclo del PET da rifiuti complessi: pneumatici, tessili, tubi), CHiC2PRINT (dal 1° marzo 2027, stampa volumetrica), EcoForm (2015, vaschette in CPET), PairElOx (2018, FDCA per bioplastiche) — [CORDIS, stessa interrogazione](https://cordis.europa.eu/search?q=contenttype%3D%27project%27%20AND%20%27polyethylene%20terephthalate%27&p=1&num=10&srt=/project/contentUpdateDate:decreasing&format=json)
- R-PURE, «Recycling and PURification of Ethylene and Terephthalic Derivative»: coordinatore DePoly (Sion, Svizzera), contributo europeo 2.499.642,88 euro, programma EIC di Horizon Europe; obiettivo: purificazione e cristallizzazione dei monomeri (acido tereftalico e glicole) recuperati da PET contaminato, per riusarli negli impianti di PET esistenti — [CORDIS, R-PURE](https://cordis.europa.eu/project/id/101298031)
- Utilità: MEDIA. Poche novità l'anno, ma ogni progetto indica aziende, tecnologie e scadenze; interrogabile in automatico.

**NSF Award Search (Stati Uniti; banca dati dei finanziamenti; inglese; interfaccia libera)**
- URL: [interrogazione provata](https://api.nsf.gov/services/v1/awards.json?keyword=%22polyethylene+terephthalate%22&dateStart=01/01/2026&printFields=id,title,date,startDate,awardeeName,fundsObligatedAmt&rpp=25)
- Risultato: 3 finanziamenti dal 1° gennaio 2026: n. 2624507, Troy University, «…Development of Multifunctional Chain Extenders from Chemical Upcycling of Polyethylene Terephthalate (PET) to Enhance Mechanical Recycling», 12 agosto 2026, 284.387 dollari; n. 2602788, Northwestern University, conversione microbica di aromatici da lignina e plastiche, 16 luglio 2026, 495.000 dollari; n. 2603834, George Washington University, meccanismi di fotodegradazione delle plastiche, 30 giugno 2026, 550.000 dollari.
- Utilità: BASSA-MEDIA. Tre segnali l'anno; costa poco tenerla in un controllo trimestrale.

Brevetti:

Classi della classificazione cooperativa (CPC) verificate sullo schema ufficiale:
- B29B 11/00 «Making preforms»; 11/06 «by moulding the material»; 11/08 «Injection moulding»; 11/10 «Extrusion moulding»; 11/12 «Compression moulding»; 11/14 «characterised by structure or composition»; 11/16 «comprising fillers or reinforcement»; B29B 17/00 «Recovery of plastics or other constituents of waste material containing plastics»; 17/02 «Separating plastics from other materials»; 17/04 «Disintegrating plastics» — [USPTO, schema CPC B29B](https://www.uspto.gov/web/patents/classification/cpc/html/cpc-B29B.html)
- C08J 11/00 «Recovery or working-up of waste materials»; 11/04 «of polymers»; 11/06 «without chemical reactions»; 11/08 «using selective solvents for polymer components»; 11/10 «by chemically breaking down the molecular chains of polymers…»; 11/105 «by treatment with enzymes»; 11/14 «by treatment with steam or water»; 11/16 «by treatment with inorganic material»; 11/18 «by treatment with organic material»; 11/22 «by treatment with organic oxygen-containing compounds»; 11/24 «containing hydroxyl groups»; 11/26 «containing carboxylic acid groups, their anhydrides or esters»; 11/28 «…containing nitrogen, sulfur or phosphorus» — [USPTO, schema CPC C08J](https://www.uspto.gov/web/patents/classification/cpc/html/cpc-C08J.html)
- B29C 49/06 «injection blow-moulding», B29C 49/02 soffiaggio combinato con la produzione della preforma, e il codice di indicizzazione B29C 2949/07 «preforms or parisons characterised by their configuration» (con sottogruppi per dimensioni e spessore di parete) compaiono negli elenchi di classificazione dei brevetti su Google Patents (dal riassunto della ricerca web) — [Google Patents, esempio](https://patents.google.com/patent/GB1536466A/enExample)

Servizi di sorveglianza provati:
- Registro europeo dei brevetti (EPO): due servizi gratuiti, «Register Alert» (avvisa per posta sugli eventi di singole domande EP ed Euro-PCT; richiede un conto) ed «Email Alert» del Global Dossier (singoli fascicoli, anche di uffici partner). Sorvegliano singoli fascicoli; la pagina non parla di sorveglianza per classe o per richiedente. Articolo del 26 agosto 2024 — [EPO](https://epo.org/en/searching-for-patents/helpful-resources/patent-knowledge-news/monitoring-services-european-patent)
- WIPO Patentscope: l'indirizzo RSS di una ricerca («preform AND "polyethylene terephthalate"» in prima pagina) ha risposto HTTP 403 a una richiesta automatica — [Patentscope, RSS provato](https://patentscope.wipo.int/search/rss.jsf?query=FP%3A%28preform+AND+%22polyethylene+terephthalate%22%29&office=&rss=true&sortOption=Pub+Date+Desc)

Fonti provate e scartate (tutte le sezioni):
- ChemRxiv, interfaccia pubblica: 403, blocca i robot — [link](https://chemrxiv.org/engage/chemrxiv/public-api/v1/items?term=polyethylene%20terephthalate&limit=5&sort=PUBLISHED_DATE_DESC)
- Feed ACS (ACS Sustainable Chemistry & Engineering): 403, blocca i robot — [link](https://pubs.acs.org/action/showFeed?type=axatoc&feed=rss&jc=ascecg)
- Feed RSC (Green Chemistry): nessuna risposta — [link](https://feeds.rsc.org/rss/gc)
- WIPO Patentscope RSS: 403 — [link](https://patentscope.wipo.int/search/rss.jsf?query=FP%3A%28preform+AND+%22polyethylene+terephthalate%22%29&office=&rss=true&sortOption=Pub+Date+Desc)
- Phys.org, etichetta «polyethylene terephthalate»: ferma al 3 novembre 2025 (il sito è vivo, l'etichetta no) — [link](https://phys.org/tags/polyethylene+terephthalate/)
- ScienceDaily, sezione riciclo: viva ma fuori tema per il PET (0 titoli su 15) — [link](https://www.sciencedaily.com/news/earth_climate/recycling_and_waste/)
- arXiv: vivo ma quasi vuoto sul tema (7 lavori nel 2026, nessuno di processo) — [link](https://export.arxiv.org/api/query?search_query=all:%22polyethylene+terephthalate%22&sortBy=submittedDate&sortOrder=descending&max_results=12)
- Semantic Scholar senza chiave: risposte incostanti (429 e risultati vuoti) — [link](https://api.semanticscholar.org/graph/v1/paper/search/bulk?query=%22polyethylene+terephthalate%22&publicationDateOrYear=2026-11-01:2026-11-30&fields=title)
- NLR, notizie generali: vive ma fuori tema (0 su 3) — [link](https://www.nlr.gov/news)
- Registro EPO, avvisi: funzionano solo su singoli fascicoli, non per classe — [link](https://epo.org/en/searching-for-patents/helpful-resources/patent-knowledge-news/monitoring-services-european-patent)

### Inferences
- Le notizie divulgative sul PET sono sbilanciate: nel 2026 riguardano quasi solo enzimi, batteri e upcycling verso farmaci, coloranti, alimenti. Servono a capire il clima e ciò che arriverà sui giornali, non a migliorare il processo. Fanno eccezione le notizie su misura del riciclato, smistamento e separazione degli imballaggi misti.
- Combinazione minima consigliata: (a) cinque interrogazioni mensili su OpenAlex; (b) una su Europe PMC per salute e contaminanti; (c) feed di Polymer Engineering & Science; (d) ricerca mensile su EurekAlert e Phys.org con «PET» + plastic/bottle; (e) controllo trimestrale di CORDIS e NSF; (f) pagina notizie BOTTLE e servizio notizie Fraunhofer IVV.
- Classi brevettuali da tenere d'occhio per una fabbrica di preforme, in ordine: B29B 11/08 e 11/14 (preforme a iniezione e loro struttura), B29C 49/06 e B29C 2949/07 (soffiaggio e configurazione delle preforme), C08J 11/10-11/28 (riciclo chimico: 11/105 enzimi, 11/14 idrolisi, 11/24 glicolisi e metanolisi), B29B 17/00-17/04 (riciclo meccanico).
- Altre classi utili che conosco ma NON ho verificato sullo schema in questa ricerca: C08G 63/183 (poliesteri da acido tereftalico), C08G 63/80 (policondensazione allo stato solido), C12N 9/18 (esterasi), B65D 1/02 (bottiglie), B29K 2067/003 (PET come materiale), B29L 2031/7158 (bottiglie come prodotto), Y02W 30/62 (riciclo delle plastiche). Da controllare prima dell'uso.
- Richiedenti: l'unico emerso e verificato in questa ricerca è DePoly (progetto R-PURE). Un elenco indicativo di richiedenti da sorvegliare, da conoscenza generale e NON verificato qui: costruttori (Husky, Sidel, KHS, Krones, SIPA, Nissei ASB, Netstal, Sacmi), trasformatori (Alpla, Plastipak, Amcor, Resilux, Retal), produttori di resina (Indorama, Far Eastern New Century, Eastman), riciclo chimico (Carbios, Loop Industries, Ioniqa, Gr3n, Garbo, Jeplan, revalyu, Axens/IFPEN), rivali (Avantium per il PEF), riciclo meccanico (Erema, Starlinger).
- Per i brevetti la via pratica senza abbonamenti resta la ricerca manuale periodica per classe e richiedente su Espacenet o Google Patents; nessun avviso automatico gratuito è risultato verificabile.
- Segnalazioni per gli altri ricercatori. Riciclo industriale: progetto R-PURE/DePoly (purificazione dei monomeri, 2026-2028), WHITECYCLE, finanziamento NSF sugli estensori di catena, vaschette in PET di Fraunhofer IVV. Macchine: riscaldamento delle preforme a laser e microonde, modelli di spessore di parete, tesi di Queen's University Belfast, un'analisi dei guasti di una soffiatrice Sidel SBO18. Normativa: metodo di Buffalo per misurare la quota di riciclato; oligomeri e sostanze cedute da PET vergine e riciclato. Mercati a valle: studio Ohio State sulle nanoplastiche nell'acqua in bottiglia (febbraio 2026). Fonti non convenzionali: raccolte di dati e codice su Zenodo, archivi di tesi, premi R&D 100. Italia: settimo paese per lavori sul PET; Insubria e Padova da verificare.

### Gaps
- Espacenet e Google Patents non sono stati provati: le loro pagine di ricerca non sono leggibili con gli strumenti usati. Non so dire se offrono feed o avvisi per classe.
- Lens.org: la ricerca web ha restituito informazioni contrastanti da guide commerciali (una sostiene che nel 2026 l'accesso gratuito sia stato ristretto agli utenti accademici). Non verificato su fonte ufficiale.
- WIPO Patentscope: secondo il riassunto di una ricerca web, un avviso WIPO dice che il pulsante RSS nell'elenco dei risultati non funziona più; pagina non aperta, non verificato.
- Nessun conteggio di brevetti al mese per classe o richiedente è stato ottenuto: la «prova di rumore» sui brevetti manca.
- Non provati: UKRI Gateway to Research, KAKEN (Giappone), bandi nazionali italiani (PRIN, PNRR), NSFC cinese.
- Feed RSS di EurekAlert, Phys.org e ScienceDaily: gli indirizzi esistono secondo le pagine, ma non li ho letti (un blocco di prove automatiche su questi feed è stato negato dal sistema di permessi; le fonti sono state verificate aprendo le pagine).
- Date e attribuzioni dei comunicati EurekAlert diversi da quello di Buffalo, e degli articoli Phys.org, vengono dai riassunti della ricerca web: pagine non aperte.
