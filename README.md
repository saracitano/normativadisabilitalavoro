# Neurodivergenza Diversità al lavoro

> **CONTINUITÀ DEL PROGETTO:** leggi per primo il [MASTERFILE.md](MASTERFILE.md), documento canonico con patrimonio scientifico, decisioni, architettura, audit, attività aperte e istruzioni per una nuova chat. Per la copia sul PC: [Clonazione Windows](docs/CLONARE-SU-WINDOWS.md).

Patrimonio scientifico, pedagogico, normativo e progettuale per promuovere l'accesso equo al mondo del lavoro delle persone neurodivergenti e con disabilità.

Questo repository ospita anche **NeuroLex Lavoro**, il progetto di applicazione web accessibile per ricercare e comprendere le norme italiane ed europee in tema di neurodivergenza, disabilità e lavoro, dal **1994 a oggi**, includendo disposizioni anteriori ancora rilevanti.

## Documentazione
- [Visione scientifica](docs/visione-scientifica.md)
- [Specifiche NeuroLex Lavoro](docs/neurolex-lavoro.md)
- [Indice preliminare delle fonti normative](normativa/indice-fonti.md)
- [Roadmap](docs/roadmap.md)
- [Governance delle conoscenze](docs/governance-conoscenza.md)

## Principi
Accessibilità, autodeterminazione, inclusione lavorativa, fonti verificabili, diritti, co-progettazione e tutela dei dati. Neurodivergenza e riconoscimento giuridico della disabilità non sono sinonimi: l'applicabilità delle misure dipende dai relativi requisiti.

## Stato
Documentazione progettuale iniziale — 8 novembre 2026. Le norme elencate richiedono verifica aggiornata su fonti ufficiali; l'applicazione non è ancora operativa.

## Riservatezza
Questo repository è **pubblico**. Non pubblicare informazioni sanitarie, dati personali, dataset non anonimizzati, bozze scientifiche inedite o documenti riservati senza le necessarie autorizzazioni. Le future integrazioni richiedono accesso GitHub e un'operazione di aggiornamento esplicita.

## Controllo critico delle fonti
- [Critic delle fonti: metodo e audit iniziale](critic/README.md)
- [Archivio strutturato delle schede](critic/fonti.csv)
- [Script di controllo riproducibile](critic/critic.py)

Il critic distingue pertinenza diretta, condizionata, complementare e contesto; la valutazione automatica dei metadati **non equivale** alla validazione giuridica dell'atto.

## Implementazione normativa sperimentale
- [Archivio articoli, ricerca SQLite e importazione versioni testuali](app/README.md)
- [Schede normative per articolo](app/seed.json)
- [Codice Python dell'archivio](app/legislation.py)

La prima release indicizza **33 schede di articoli** per L. 68/1999 e D.Lgs. 216/2003. Le sintesi non sostituiscono il testo integrale: il caricamento delle versioni ufficiali avviene mediante importazione tracciata e richiede revisione.

## Archivio ampliato e controllo delle fonti — novembre 2026
- [63 atti indicizzati con copertura documentata](app/seed.json) — 33 schede per articolo, altre fonti a livello di atto, da completare.
- [Ricerca nel database SQLite](app/README.md)
- [Monitoraggio tecnico delle fonti ufficiali](monitor/README.md)
- [GitHub Actions: controllo settimanale](.github/workflows/check-normativa.yml)

**Il monitor non certifica la vigenza**: identifica possibili modifiche tecniche delle pagine, indisponibilità e collegamenti generici. La validazione dell'efficacia normativa richiede controllo umano sul testo e sul regime temporale.

## Acquisizione integrale e audit (aggiornamento 8 novembre 2026)
- [Importazione XML ufficiali da URL istituzionali](app/ACQUISIZIONE-ONLINE.md)
- [Importazione documenti, versioni e revisione](app/INGESTIONE-UFFICIALE.md)
- [Critic delle evidenze da articoli importati](app/legal_critic.py)
- [Audit dello stato di copertura](app/audit.py)
- [Verifica automatica del codice](.github/workflows/ci.yml)

**Copertura reale:** 63 atti censiti; 33 schede per articolo; testi integrali delle 63 fonti non ancora caricati e validati. Il monitor tecnico e i controlli CI non certificano vigenza giuridica. Le versioni ufficiali richiedono reperimento e verifica dei metadati con revisione umana prima di poter indicare diritti applicabili.

## Stato tecnico verificabile e acquisizione dei testi
- [Stato reale della copertura e dei test](docs/STATO-IMPLEMENTAZIONE.md)
- [Importazione XML ufficiali e versionamento](app/INGESTIONE-UFFICIALE.md)
- [Critic documentale per articoli importati](app/legal_critic.py)
- [Acquisizione da URL puntuali ufficiali](app/fetch_official.py)

**Attenzione:** 63 atti censiti non equivalgono a 63 testi integrali importati. Le versioni non verificate non devono essere presentate come vigenti. I risultati dei test automatizzati sono controllabili nella scheda GitHub Actions.

## Audit documentato di vigenza (8 novembre 2026)
- [Relazione audit su tutte le 63 fonti censite](critic/AUDIT-VIGENZA-2026-11-08.md)
- [Risultati strutturati e fonti di verifica](critic/audit-vigenza-2026-11-08.json)
- [Critic: lettura degli stati con divieto di certificazione implicita](critic/vigenza_status.py)

**Stato:** per 45 atti è presente una traccia istituzionale nell'audit (con stati diversi: vigente, originario, circolare, ecc.); 18 attendono ancora verifica individuale. Nessun articolo è stato attestato vigente senza analisi della specifica versione. Questo non equivale alla revisione integrale del corpus.

## Azioni aziendali basate sulla normativa (30 novembre 2026)
- [Catalogo delle azioni aziendali e 4 casi documentati](aziende/README.md)
- [Banca dati delle 16 pratiche e collegamento a 12 riferimenti normativi](aziende/pratiche.json)
- [Critic di coerenza tra obblighi e buone pratiche](aziende/critic_pratiche.py)
- [Ricerca delle azioni operative](aziende/search.py)

Esempio: `python3 -m aziende.search "accomodamenti"`; esito informativo e non certificazione giuridica. La fonte normativa, la prova della pratica aziendale e il suo impatto sono verifiche distinte. Aggiornamento di continuità in [MASTERFILE.md](MASTERFILE.md).

## Evidenze di efficacia delle pratiche aziendali (30 novembre 2026)
- [Rapporto scientifico e disegno valutativo](aziende/VALUTAZIONE-EFFICACIA.md)
- [Matrice strutturata di 9 contributi e 12 indicatori](aziende/evidenze.json)
- [Critic della robustezza metodologica](aziende/critic_efficacia.py)

Le revisioni e i dati aziendali non costituiscono automaticamente prova causale. Il modulo non attribuisce a nessuna delle quattro imprese un'efficacia indipendente non documentata. [Continuità del progetto](MASTERFILE.md).

## Repertorio ampliato delle buone pratiche aziendali (30 novembre 2026)
- [Relazione dettagliata con 24 pratiche e sette casi complessivi](aziende/RELAZIONE-BUONE-PRATICHE-2026.md)
- [Dataset strutturato e fonti delle pratiche](aziende/buone_pratiche.json)
- [Critic delle buone pratiche](aziende/critic_buone_pratiche.py)

Tre nuovi casi (SAP, auticon Italia, Enel Italia) integrano i quattro già censiti. La verifica di esiti e la vigenza delle singole disposizioni sono ancora attività distinte da completare. [MASTERFILE](MASTERFILE.md).

## Censimento di pratiche effettivamente documentate (30 novembre 2026)
- [Registro di 11 programmi/casi con azioni specifiche, fonti ed esiti](aziende/PRATICHE-EFFETTIVAMENTE-DOCUMENTATE-2026.json)
- [Repertorio delle 24 buone pratiche proposte](aziende/buone_pratiche.json)

**Distinzione:** pratica dichiarata ≠ pratica indipendentemente verificata ≠ efficacia dimostrata; un caso in partnership può sovrapporsi a un altro. [Quadro di continuità](MASTERFILE.md).

## Protocollo di verifica empirica dei casi aziendali (30 novembre 2026)
- [Rapporto delle evidenze pubbliche e limiti per 11 programmi](ricerca-valutativa/RAPPORTO-VERIFICA-EMPIRICA-2026.md)
- [Audit in JSON per 11 programmi](ricerca-valutativa/AUDIT-11-CASI-2026.json)
- [Disegno mixed methods longitudinale e procedure di ricerca](ricerca-valutativa/PROTOCOLLO-NEURO-WORK.md)
- [Tracce di intervista e checklist documentale](ricerca-valutativa/STRUMENTI-CAMPO.md)
- [Schema per indicatori aggregati, ancora vuoto](ricerca-valutativa/SCHEMA-INDICATORI-AGGREGATI.json)
- [Critic dei casi aziendali](ricerca_valutativa/critic_casi.py)

Il protocollo è stato predisposto, **non** eseguito: nessuna intervista o dato HR interno è stato acquisito e non sono disponibili valutazioni causali complete. Le autorizzazioni e la raccolta avverranno solo con la collaborazione dei soggetti coinvolti e le garanzie etiche/privacy richieste. [MASTERFILE](MASTERFILE.md).

## Contatti alle imprese per la verifica empirica (30 novembre 2026)
- [Registro di 11 canali aziendali e istituzionali, senza invii dichiarati](ricerca-valutativa/CONTATTI-AZIENDE.json)
- [Piano contatti e modelli di lettere IT/EN](ricerca-valutativa/PIANO-CONTATTI-E-LETTERE.md)

Nessuna email risulta inviata e nessuna autorizzazione o dato interno acquisito. I contatti saranno attivati tramite account istituzionale e accordi di ricerca verificati. [MASTERFILE](MASTERFILE.md).
