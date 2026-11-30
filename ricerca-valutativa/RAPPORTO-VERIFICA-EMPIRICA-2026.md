# Rapporto operativo — Dalle pratiche dichiarate alla verifica empirica

**30 novembre 2026 · Ricognizione pubblica e protocollo predisposto · Nessun dato aziendale riservato acquisito**

## Oggetto
Proseguire il progetto Neurodivergenza Diversità al lavoro con un sistema di verifica empirica sui casi identificati. Al momento sono disponibili solo evidenze pubbliche; la raccolta di documenti primari aziendali, dati HR longitudinali e testimonianze richiede collaborazione e autorizzazione dei soggetti coinvolti.

## Bilancio della verifica
- **11 programmi/casi** identificati, non necessariamente indipendenti fra loro.
- **11 schede** con riferimento a documentazione aziendale, istituzionale o di settore.
- **0 audit interni completati**.
- **0 coorti HR 6/12/24 mesi acquisite**.
- **0 interviste indipendenti svolte**.
- **0 impatti causali certificati**.

### Matrice documentale
| Organizzazione | Elemento supportato dalla documentazione | Fonte | Esiti longitudinali indipendenti |
|---|---|---|---|
| Alstom Italia | Rapporto UNIFE sul settore ferroviario con descrizione del programma Alstom; richiede estrazione e verifica distinta del singolo dato numerico. | [Fonte](https://www.unife.org/wp-content/uploads/2026/10/UNIFE-Diversity-Inclusion-in-the-Industry-Report.pdf) | Non disponibili |
| Nokia Solutions and Networks Italia | La Provincia documenta l'inaugurazione dell'isola formativa per disabilità dello spettro autistico. | [Fonte](https://www.provincia.mb.it/novita/archivio/Nokia-abbraccia-il-progetto-Isola-Formativa/) | Non disponibili |
| STMicroelectronics Italia | La Provincia documenta Isola Formativa, ciclofficina, rinnovo accordo e raddoppio degli spazi; i tirocini non equivalgono a un rapporto di lavoro stabile. | [Fonte](https://www.provincia.mb.it/novita/archivio/Confermata-Isola-Formativa-per-tirocinanti-con-disabilita/) | Non disponibili |
| QVC Italia | La Provincia richiama l'Isola Formativa QVC tra i precedenti programmi territoriali. | [Fonte](https://www.provincia.mb.it/novita/archivio/Nokia-abbraccia-il-progetto-Isola-Formativa/) | Non disponibili |
| SAP | programma dedicato dal 2013; canale di reclutamento neuroinclusivo; supporto ai candidati; accomodamenti di intervista; community e supporto aziendale | [Fonte](https://jobs.sap.com/en/life-at-sap/inclusion/neuroinclusion/) | Non disponibili |
| Microsoft | Il percorso comprende extended interview, preparazione, incontri con recruiter, job coach e lavoratori già inseriti. | [Fonte](https://careers.microsoft.com/v2/global/en/neurodiversity.html) | Non disponibili |
| EY Polonia | EY riferisce adattamenti ai processi e 8 lavoratori nel Centro di eccellenza, con 4 ulteriori ingressi annunciati; assunzioni a una data non equivalgono a coorte longitud | [Fonte](https://www.ey.com/en_pl/about-us/corporate-responsibility/neurodiversity-center-of-excellence-at-ey-poland) | Non disponibili |
| auticon Italia | impiego consulenti IT autistici; job coach dedicati; mediazione con manager e clienti; supporto alla comunicazione e gestione aspettative; assistenza continuativa durante | [Fonte](https://auticon.com/it/servizi-di-neuroinclusione/job-coaching/) | Non disponibili |
| Enel Italia | programma avviato nel 2024 per persone con disabilità e bassa occupabilità; partnership con AIPD, Ability Garden e UILDM; tutor aziendale; referente associazione partner; | [Fonte](https://corporate.enel.it/carriere/valori-aziendali-deib-inclusione-diversita) | Non disponibili |
| Specialisterne Italia | partecipazione azienda partner alla selezione; formazione tecnica specifica per professione; training su competenze socio-lavorative; preparazione del team aziendale; pos | [Fonte](https://specialisterneitalia.com/academies/) | Non disponibili |
| Salesforce Academy in partenariato con Specialisterne | academy gratuita online 16 settimane per persone autistiche; formazione developer/administrator/marketer; certificazione nelle edizioni pertinenti; coaching durante relaz | [Fonte](https://specialisterneitalia.com/in-partenza-una-nuova-salesforce-academy/) | Non disponibili |

### Osservazioni critiche
**EY Polonia:** la documentazione aziendale parla di adattamento di selezione e onboarding; il dato sugli assunti ha natura di dichiarazione dell'organizzazione e non contiene i denominatori di coorte necessari per stimare un effetto comparato.  
**Microsoft:** confermati percorso esteso, preparazione e disponibilità di job coach; mancano confronti pubblici riferibili agli stessi candidati e al medesimo periodo.  
**Nokia, STMicroelectronics, QVC:** le fonti della Provincia Monza Brianza permettono di riscontrare l'esistenza delle Isole Formative, ma i partecipanti ai tirocini non possono essere equiparati ad assunti.  
**Alstom:** il rapporto UNIFE documenta un programma e riporta risultati; annunci di ulteriori posti vanno distinti dalle assunzioni realmente completate.  
**Programmi in partnership:** Salesforce Academy e Specialisterne potrebbero condividere coorti, dunque è vietato sommare partecipanti come se fossero indipendenti.

## Conclusioni scientifiche provvisorie
1. Le pratiche aziendali hanno forme eterogenee: selezione, academy, affiancamento, mediazione, cambiamento delle mansioni e partenariati.
2. La documentazione pubblica è più ricca per la descrizione dell'intervento che per la misura della permanenza e della progressione nel lavoro.
3. Nessuno degli 11 casi può essere definito **efficace causalmente** sulla sola base delle fonti ora presenti in NeuroLex.
4. Le misurazioni dovranno distinguere accesso al contratto, durata/qualità dell'occupazione, esiti formativi, costi e condizioni relazionali.
5. Le interviste dovranno coinvolgere direttamente le persone con modalità accessibili e separazione dalla valutazione datoriale.

## File già pronti per un progetto pilota
- [Audit in JSON, 11 casi](AUDIT-11-CASI-2026.json)
- [Protocollo di ricerca mixed methods longitudinale](PROTOCOLLO-NEURO-WORK.md)
- [Tracce di intervista e checklist aziendale](STRUMENTI-CAMPO.md)
- [Schema dati HR aggregati, senza osservazioni individuali](SCHEMA-INDICATORI-AGGREGATI.json)
- [Critic per validazione e blocco delle inferenze improprie](../ricerca_valutativa/critic_casi.py)
- [Test automatici](../tests/test_critic_casi_aziendali.py)

## Passaggi da realizzare fuori dal repository pubblico
1. Accordi con imprese e servizi, ruoli dei titolari privacy, eventuale valutazione etica e DPIA.
2. Ottenimento autorizzato di versioni datate dei protocolli aziendali e report HR aggregati.
3. Ricostruzione delle coorti con denominatori, persone eleggibili, assunzioni, perdite, censura e follow-up.
4. Reclutamento volontario e indipendente di lavoratori, manager e coach; interviste senza dati sanitari non necessari.
5. Analisi di implementazione, esiti e possibili fattori confondenti; confronti soltanto se idonei.
6. Pubblicazione di risultati aggregati con valutazione della reidentificabilità e descrizione di risultati anche nulli.

**Non confondere il protocollo predisposto con uno studio empirico già svolto.**
