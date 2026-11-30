# Valutazione delle evidenze sull'efficacia delle pratiche aziendali

**NeuroLex Lavoro — Rapid Evidence Map v0.1 — 30 novembre 2026**

## Domanda
Quali azioni adottate dalle organizzazioni per l'inclusione professionale delle persone con disabilità o neurodivergenti risultano associate a esiti occupazionali verificati e quali hanno effettiva evidenza causale?

## Metodologia (ricognizione rapida, NON systematic review)
Fonti recuperate tramite ricerca bibliografica web su PubMed, editori scientifici e riferimenti peer-reviewed, privilegiando review, metanalisi e lavori pubblicati fino al 30/11/2026. Non sono state realizzate ricerca esaustiva su ogni banca dati, screening indipendente a doppio valutatore, PRISMA completo, valutazione ROBIS/AMSTAR-2 o GRADE formale.

### Esiti distinti
- **Accesso:** lavoro competitivo retribuito / durata ricerca.
- **Permanenza:** occupazione a 6/12/24 mesi, giorni lavorati.
- **Qualità:** soddisfazione, sicurezza psicologica, benessere, autonomia.
- **Progressione:** crescita di ruolo, responsabilità e retribuzione.
- **Processo:** accomodamenti realizzati, tempi, fedeltà dei programmi.
- **Costi:** spesa per esito rilevante.

### Gerarchia interpretativa, non punteggio automatico
1. RCT/metanalisi RCT con esiti lavorativi, popolazione e contesto pertinenti → potenziale inferenza causale.
2. Quasi-esperimenti/prospettici con controllo adeguato → evidenza osservazionale più informativa.
3. Studi osservazionali, questionari, confronti non controllati → associazione, non causalità.
4. Qualitativi → spiegazione di meccanismi e esperienza vissuta, non effetto medio.
5. Scoping/systematic review descrittive → mappatura delle conoscenze e dei limiti.
6. Report, siti aziendali, comunicazioni → esistenza/descrizione di attività; non prova autonoma di efficacia.

**Attenzione:** la qualità di una revisione non coincide automaticamente con la certezza per un'azione specifica; trasferibilità a destinatari e sistema italiano deve essere motivata.

## Evidenze principali

- **IPS / supported employment**: meta-analisi di RCT con esito occupazionale favorevole nel campione studiato: RR 1,63 (IC95% 1,46–1,82) per conseguire lavoro competitivo. Non automaticamente trasferibile a tutte le neurodivergenze. [PubMed](https://pubmed.ncbi.nlm.nih.gov/30785954/).
- **Accomodamenti per lavoratori autistici**: revisione di 10 studi empirici, eterogenei, con associazioni favorevoli per acquisizione del lavoro, permanenza, soddisfazione e produttività; prova causale ancora limitata. [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC12805453/).
- **Adattamenti fisici per persone neurodivergenti**: revisione segnala l'assenza di robusti disegni di intervento che isolino l'effetto degli aggiustamenti fisici. [DOI](https://doi.org/10.1111/apps.12431).
- **Formazione professionale nell'autismo**: scoping review su 26 studi (2015–2025); interventi promettenti ma molto vari per modelli, dosi e misure. [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC13053649/).
- **Sistemi HRM neuroinclusivi**: revisione del 2026 di 24 studi/128 unità di intervento. Il 73,4% delle unità è associato in mappatura descrittiva a più cluster di esiti: **non** significa che il 73,4% degli interventi sia efficace. [DOI](https://doi.org/10.1108/PR-03-2026-0443).
- **Tecnologie assistive**: scoping review di 30 studi, soprattutto pre-assunzione; prove insufficienti per esiti di lungo periodo nel lavoro. [DOI](https://doi.org/10.1177/10522263241312742).
- **Progressione di carriera**: scoping review di 15 studi evidenzia necessità di progettazione individualizzata e supporto continuativo; limitazioni di causalità. [DOI](https://doi.org/10.1177/10522263261449119).

## Decisione sui quattro casi aziendali
I casi **Alstom, Nokia, Salesforce/Specialisterne e Specialisterne Italia** sono classificati **«pratica documentata; efficacia non dimostrata indipendentemente»** nel dataset. Report aziendale, tirocinio e assunzioni annunciate non possono essere trasformati in una misura controfattuale dell'impatto.

## Disegno valutativo applicabile a NeuroLex
**Approccio mixed methods longitudinale** con componenti parallele e interdipendenti:
- **Fase 0:** consultazione utenti, co-design accessibile, definizione teoria del cambiamento, protezione dati, protocollo, outcome primario e analisi.
- **Quantitativo (parallelo):** dati aggregati HR e questionari volontari al baseline, 3, 6, 12 (e se fattibile 24) mesi; confronto con gruppo equivalente/rollout graduale quando eticamente e tecnicamente possibile; gestione missing data, confondimento e selezione.
- **Qualitativo (parallelo):** interviste e analisi di processi/contesto a lavoratori, manager, coach e servizi; evitare pressioni sui lavoratori.
- **Integrazione iterativa:** joint displays tra indicatori, meccanismi, barriere, qualità dell'implementazione e casi discordanti.
- **Analisi:** descrittiva prima di tutto; differenze aggiustate solo con dati idonei, intervalli di confidenza, trasparenza delle ipotesi e limiti.
- **Etica:** dati personali e diagnostici non nei repository pubblici; aggregazione, controllo accessi, privacy/GDPR, autorizzazioni e consenso dove richiesto.

## Report e Critic
- [Dataset strutturato, studi e indicatori](evidenze.json)
- [Critic metodologico](critic_efficacia.py)
- [Pratiche e casi aziendali](pratiche.json)

Il Critic segnala trasportabilità insufficiente, studi descrittivi e casi senza controfattuale. **Non produce automaticamente la dicitura «efficace» da una corrispondenza tra un articolo scientifico e un'azione aziendale.**
