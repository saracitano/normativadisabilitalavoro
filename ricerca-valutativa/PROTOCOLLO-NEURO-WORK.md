# Protocollo NEURO-WORK — Verifica indipendente delle buone pratiche aziendali
**Versione operativa 1.0 · 30 novembre 2026 · Stato: protocollo predisposto, studio non avviato**

## 1. Ragione scientifica e oggetto
Il registro [AUDIT-11-CASI-2026.json](AUDIT-11-CASI-2026.json) distingue undici programmi aziendali segnalati in fonti pubbliche. Il passaggio dalla **pratica dichiarata** alla **pratica eseguita**, e dalla pratica eseguita alla **prova di impatto**, richiede accesso autorizzato a documenti interni, esiti longitudinali e voce dei lavoratori. Tali materiali non sono disponibili pubblicamente e **non risultano acquisiti**.

**Domanda:** quali pratiche, in quali configurazioni organizzative e per quali destinatari, sono associate a un miglioramento di accesso, stabilità, qualità e progressione del lavoro? Un effetto causale richiede confronto idoneo e controllo dei fattori confondenti.

## 2. Unità di analisi
- **Azienda-sede-programma-coorte**: le persone che iniziano un percorso nello stesso periodo, con criteri di ingresso espliciti.
- **Pratica/episodio di supporto**: intervento documentato (colloquio esteso, tutor, academy, job coaching, adattamento ambientale).
- **Esiti**: assunzione retribuita, permanenza, progressione, benessere, qualità dell'esperienza, costo e fedeltà.
- **Fonte indipendente**: personale, amministrativa, intervista, ente territoriale e dati HR, con tracciabilità e conflitti d'interesse dichiarati.
- Un programma in partnership (per es. Salesforce/Specialisterne) va **riconciliato con identificativi** per non contare due volte la stessa coorte.

## 3. Disegno mixed methods non sequenziale
**Fase 0 preparatoria (obbligatoria):** definire accordi fra università/ente di ricerca e imprese; individuare comitato scientifico e referente privacy; valutare se occorrono parere etico e DPIA; definire teoria del cambiamento; preregistrare risultati primari, comparatori e analisi. Co-progettare strumenti e modalità di partecipazione accessibile.

Dopo la fase 0 operano **tre componenti interdipendenti e parallele**:
- **Quantitativa:** registro di coorte pseudonimizzato nel perimetro sicuro dell'ente autorizzato; misure baseline, 3, 6, 12, 24 mesi (se realisticamente fattibile).
- **Qualitativa:** interviste riservate ai lavoratori, ai manager, coach e servizi; osservazione delle barriere e dei facilitatori; casi discordanti.
- **Organizzativa-documentale:** audit di procedure, training, policy, budget, adattamenti e indicatori di fedeltà.

L'integrazione iterativa avviene mediante joint displays senza rivelare dati individuali identificabili. Non modificare retroattivamente gli outcome primari sulla base dei risultati intermedi senza registrare la modifica.

## 4. Campionamento e comparazione
Invitare i responsabili dei **11 casi** come campione intenzionale iniziale, non rappresentativo; successivamente ampliare per settore, dimensione e territorio. All'interno di ciascuna organizzazione:
1. Ricostruire numero totale eleggibili, candidati, ammessi, completamenti e assunzioni, incluse esclusioni.
2. Ricostruire coorti e finestre di osservazione.
3. Definire un gruppo di confronto **quando eticamente possibile**: rollout graduale, matched cohorts, confronto pre/post con serie temporali o altre strategie esplicitamente giustificate.
4. Registrare confondenti: contratto, dimensione/settore, mansione, seniority, anno, sede, intensità intervento, modifica economica o organizzativa concomitante.
5. Se non esiste un comparatore valido, limitare l'analisi a descrizioni e associazioni; non usare `impatto causale`.

Non è definita una dimensione campionaria numerica arbitraria: effettuare analisi di potenza o precisione sulla base dell'esito primario, dell'effetto minimo rilevante e della struttura di clustering, prima di reclutare.

## 5. Documenti da richiedere (non caricabili in GitHub pubblico)
| Documento | Perché è necessario | Evidenza ammessa |
|---|---|---|
| Protocollo HR del programma, versioni e data | Distingue intenzione e processo attuato | Versione datata, approvazione |
| Job analysis / posti analizzati | Valuta barriere e requisiti | Scheda mansione redatta senza nominativi |
| Flowchart di selezione e formazione | Denominatori e non selezionati | Conteggi aggregati e periodi |
| Registri delle assunzioni | Separa contratto da tirocinio e intenzione | Report HR aggregato con criteri |
| Dati di uscita, follow-up, progressione | Misura permanenza e carriera | Tabella pseudonimizzata in ambiente protetto |
| Protocolli e log di accomodamento | Traccia attuazione, tempo e revisione | Categorie di intervento senza diagnosi |
| Formazione manager / tutor | Fedeltà dell'implementazione | Programma, ore, ruoli e presenze aggregate |
| Convenzioni con servizi, ETS, CPI | Ruoli e collaborazione | Estratto autorizzato, dati riservati omessi |
| Dati di costo | Sostenibilità | Spesa totale per coorte, non stipendi individuali pubblici |
| Audit pregressi e risultati non favorevoli | Riduce reporting selettivo | Rapporto completo, anche esiti nulli |

## 6. Outcome primario e secondari
**Primario proposto (da concordare prima dell'avvio):** permanenza in occupazione retribuita a 12 mesi dall'assunzione per coorte degli assunti; denominatore e regola di censura documentati. Per programmi pre-assunzione definire anche outcome di accesso separato.

**Secondari:** assunzione a 6 mesi sul totale eleggibili avviati, permanenza 6 e 24 mesi, giorni lavorati, cambi di mansione/retribuzione, misure di autonomia e soddisfazione con strumenti dichiarati, accomodamenti attuati, tempi di risposta, abbandono, costo per esito.

**Non confondere:** permanenza nella stessa azienda vs occupazione in qualsiasi azienda; tirocinio vs lavoro retribuito; posto di lavoro temporaneo vs contratto stabile; numero di partecipanti vs denominatore degli eleggibili.

## 7. Indicatori con formule e denominatori
- `assunzione_6m = assunti_contratto_retribuito_entra_6m / eleggibili_avviati`.
- `permanenza_12m = assunti_ancora_occupati_a_12m / assunti_con_followup_valutabile`, riportando sempre **n assunti complessivi, persi al follow-up e censurati**.
- `realizzazione_adattamenti = richieste_realizzate / richieste_valutate_ammissibili`, con definizione dei casi esclusi e rinunce.
- `giorni_adattamento = data_realizzazione - data_approvazione` (distribuzione mediana/IQR, non sola media).
- `progressione_24m = lavoratori_con_progressione / occupati_eleggibili_al_followup`.
- `costo_per_occupazione_sostenuta = costo_totale_programma / assunzioni_con_permanenza_12m`; se il divisore è zero, **non calcolabile**, non 0.
- Ogni tasso pubblicato deve riportare **numeratore, denominatore, finestra, fonte e definizione**.

## 8. Interviste e analisi qualitativa
Le interviste sono volontarie, con modalità a scelta (scritta, parlata, sincrona o asincrona ove gestibile), possibilità di non rispondere o interrompere, e nessuna comunicazione individuale al datore di lavoro. Si veda [STRUMENTI-CAMPO.md](STRUMENTI-CAMPO.md).

Piano di analisi: codifica documentata (barriere iniziali, facilitatori, autodeterminazione, interazioni, carico sensoriale, accesso alla carriera, criticità), doppia codifica su sottocampione e discussione dei casi discordanti; mantenere audit trail. Non dedurre frequenze della popolazione dalle interviste qualitative.

## 9. Etica e protezione dati
Non pubblicare su GitHub **nomi, diagnosi, certificazioni, ID dipendenti, racconti riconoscibili, registrazioni e dati a livello persona**, anche se pseudonimizzati; il repository è pubblico.

Definire titolari/responsabili del trattamento e basi giuridiche per finalità specifiche con DPO e consulenza legale. Nel rapporto di lavoro il consenso non può essere considerato automaticamente idoneo per trattare dati sanitari, anche per via della disparità fra datore e lavoratore; ricerca e gestione HR hanno finalità distinte. Minimizzare informazioni raccolte; mantenere le risposte degli intervistati **separate da HR**, usare conservazione e cancellazione definite; evitare questionari diagnostici se non strettamente indispensabili. Aggregare prima della pubblicazione e sopprimere celle piccole o riconoscibili (soglia fissata nel protocollo privacy, non imposta arbitrariamente qui).

Riferimenti istituzionali di controllo:
- [Garante Privacy, provvedimento del 10 luglio 2025](https://www.garanteprivacy.it/web/guest/home/docweb/-/docweb-display/docweb/10154148)
- [Garante Privacy, provvedimento del 26 marzo 2026](https://www.garanteprivacy.it/web/guest/home/docweb/-/docweb-display/docweb/10243180)
- [Garante Privacy, regole deontologiche per ricerca e statistica](https://www.garanteprivacy.it/home/docweb/-/docweb-display/docweb/9069637).

## 10. Criteri di validazione scientifica e pubblicazione
- **P0:** pratica descritta da fonte pubblica.
- **P1:** implementazione verificata con documenti interni datati.
- **P2:** esito HR a coorte con numeratori/denominatori, perdite e follow-up.
- **P3:** analisi comparativa con controllo credibile dei confondenti.
- **P4:** replica indipendente e coerenza con altri contesti.

Il Critic non promuove automaticamente P0 a P1 né P2 a P3. La valutazione resta esplicita e motivata. Pubblicare sia esiti favorevoli sia nulli o sfavorevoli.

## 11. Deliverable verificabili
- D1: matrice [AUDIT-11-CASI-2026.json](AUDIT-11-CASI-2026.json) di fonti pubbliche e lacune (completata).
- D2: protocollo, richieste documentali e strumenti di campo (predisposti).
- D3: accordi e autorizzazioni per 11 programmi (NON avviati).
- D4: documenti aziendali primari e coorti HR (NON acquisiti).
- D5: interviste di lavoratori/manager/coach (NON svolte).
- D6: report longitudinale a 6/12/24 mesi (NON esistente).
- D7: confronti e valutazione d'impatto (NON eseguita).

Questa distinzione impedisce di presentare il materiale attuale come uno studio concluso.
