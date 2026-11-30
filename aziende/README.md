# Pratiche aziendali per l'inclusione lavorativa — modulo operativo

**Versione 0.1 — 30 novembre 2026.** [Database JSON](pratiche.json) · [Critic delle pratiche](critic_pratiche.py).

Questo modulo collega **16 azioni operative** alle rispettive fonti normative (12 riferimenti selezionati) e raccoglie **4 casi aziendali/documentali**. È una base classificata e verificabile, **non** prova che le azioni siano adottate da tutte le aziende né che abbiano effetti misurati.

## Distingui sempre
- **Obbligo giuridico o condizionato:** prescrizione normativa, con requisiti e ambito da controllare articolo per articolo.
- **Attuazione possibile di obbligo:** una misura praticabile per adempiere, non necessariamente l'unica o obbligatoria in ogni caso.
- **Procedura normata:** passaggi amministrativi pertinenti a specifici destinatari.
- **Buona prassi volontaria:** una modalità organizzativa non prescritta universalmente.
- **Caso documentato:** azione dichiarata o descritta da fonte identificabile; **impatto non dimostrato** salvo valutazione indipendente.

## Percorso operativo
1. Analisi delle caratteristiche del posto di lavoro e delle barriere.
2. Ricerca e selezione accessibili.
3. Raccordo con collocamento mirato, ove applicabile.
4. Onboarding individualizzato, coaching, tutoraggio e formazione dei team.
5. Accomodamenti ragionevoli: interazione con la persona, valutazione delle alternative e proporzionalità.
6. Valutazione delle prestazioni e progressione senza discriminazioni.
7. Reinserimento e adattamento delle mansioni, nei casi disciplinati.
8. Privacy, documentazione, verifica degli esiti e revisione con la persona.

## Casi con fonte documentata
| Organizzazione | Azione documentata | Fonte | Cautela |
|---|---|---|---|
| Alstom | Programma neurodiversità con ruoli, academy e partner Specialisterne | [UNIFE, rapporto 2026](https://www.unife.org/wp-content/uploads/2026/10/UNIFE-Diversity-Inclusion-in-the-Industry-Report.pdf) | Assunzioni pianificate non sono assunzioni realizzate |
| Nokia Italia | Isola Formativa e sensibilizzazione dipendenti | [Provincia MB](https://www.provincia.mb.it/novita/archivio/Nokia-abbraccia-il-progetto-Isola-Formativa/) | Non confondere tirocinio e occupazione |
| Salesforce + Specialisterne | Academy tecnica e socio-lavorativa | [Specialisterne](https://specialisterneitalia.com/academies/) | Esito da verificare separatamente |
| Specialisterne Italia | Analisi mansioni, selezione, coaching, formazione | [Modello dichiarato](https://specialisterneitalia.com/progetti-di-inclusione-della-neurodiversita/) | Autodescrizione non è validazione indipendente |

## Fonti metodologiche per la traduzione della norma in azione
- [Ministero del Lavoro — buone prassi collocamento mirato](https://www.lavoro.gov.it/temi-e-priorita/disabilita-e-non-autosufficienza/focus/pagine/buone-prassi-materia-di-collocamento).
- [DM 43/2022 — Linee guida collocamento](https://www.lavoro.gov.it/documenti-e-norme/normative/pagine/decreto-ministeriale-n.-43-dell11-marzo-2022).
- [Commissione europea — accomodamenti ragionevoli (2024)](https://employment-social-affairs.ec.europa.eu/reasonable-accommodation-work-guidelines-and-good-practices_en).
- [ILO — guida agli adattamenti del luogo di lavoro](https://www.ilo.org/publications/promoting-diversity-and-inclusion-through-workplace-adjustments-practical).
- [ILO/UN Global Compact — imprese e diritti delle persone con disabilità](https://www.ilo.org/publications/guide-business-rights-persons-disabilities).
- [INAIL — interventi reinserimento](https://www.inail.it/portale/assicurazione/it/lassicurazione-inail/quali-sono-le-prestazioni-di-inail/prestazioni-sanitarie-e-socio-sanitarie/interventi-per-il-reinserimento-e-l-integrazione-lavorativa.html).

## Eseguire il Critic
Dalla radice del repository:

```bash
python3 aziende/critic_pratiche.py
```

Il controllo verifica coerenza di ID, relazioni, classi giuridiche dichiarate, presenza delle fonti e segnala che l'efficacia non è confermata. **Non scarica le norme e non valida automaticamente la vigenza.** La revisione specialistica dovrà collegare ogni obbligo a un preciso articolo/comma nella versione temporalmente applicabile e valutare l'evidenza empirica della pratica.

## Estensioni necessarie
- Esame dei singoli articoli normativi e delle relative versioni attuali, non solo il riferimento all'atto.
- Schede aziendali con documenti primari, anno, destinatari, impatto, limiti e verifica esterna.
- Indicatori misurabili di accesso, permanenza, progressione, benessere, accomodamenti e soddisfazione.
- Protocollo per interviste/ricerca empirica e gestione GDPR, senza pubblicare dati personali.
