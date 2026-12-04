# H2READY Toolkit - versione slovena

Sostituisce il pacchetto del 3 dicembre. Rispetto a quello cambiano
`contenuti.py`, `sankey.py` e `testi_sl.py`; gli altri file sono gli stessi,
e sono inclusi solo per avere l'insieme completo in un posto solo.

## File Python

| File | Che cosa cambia |
| --- | --- |
| `contenuti.py` | Stringhe avvolte nel traduttore; misure di piano slovene al posto di quelle italiane; traduzione delle unita' di misura e della valuta; le percentuali non prendono l'articolo italiano quando la lingua non e' l'italiano; il confronto sui Comuni pilota e sui soggetti dell'investimento resta sui nomi italiani perche' sono chiavi e non testo. |
| `sankey.py` | Le etichette del diagramma passano dal traduttore: titolo, nodo elettrico, perdite, fonti e settori. Le chiavi dei dizionari restano quelle, perche' ORDINE_SETTORI ci costruisce sopra la selezione delle colonne. |
| `testi_sl.py` | Catalogo delle traduzioni slovene, 772 voci. |
| `documenti.py` | Carica il font DejaVu quando la lingua non e' l'italiano, altrimenti i caratteri con caron escono come punti interrogativi. Il font arriva da matplotlib, gia' fra le dipendenze: non ci sono binari da versionare. Copertina, indice, intestazioni e pie' di pagina tradotti. |
| `lingue.py` | Al cambio di lingua ricarica `ateco`, `sankey` e `contenuti`, perche' diverse costanti di testo chiamano il traduttore al momento dell'import e in Streamlit il modulo resta in memoria fra un rerun e l'altro. |
| `ateco.py` | Descrizioni dei processi industriali e verdetti avvolti nel traduttore. |
| `ACTION_PLAN.py` | Il file della parte generale prende il nome `H2READY_Splosni_del` quando la lingua e' lo sloveno. |

## Modelli

28 file `*_sl.md`, uno per ogni `*_it.md` esistente. I segnaposto fra graffe
sono gli stessi dei corrispondenti italiani, verificati uno per uno.

## Verifiche

- Documento italiano identico carattere per carattere prima e dopo la
  migrazione, su 106 casi.
- Regressione sui 105 casi: tutte le invarianti rispettate.
- Italiano fermo a 38 + 19 pagine.
- Nessuna stringa italiana residua fra quelle che arrivano in pagina, nei due
  rami: con e senza bilancio energetico caricato.

## Che cosa resta escluso di proposito

- Il capitolo sugli strumenti di finanziamento: nel documento sloveno non
  compare, in attesa delle schede GOLEA per Eko sklad, Borzen, NOO e IPCEI.
- Il capitolo regionale: la Slovenia non ha un livello regionale ne' un
  obiettivo regionale sull'idrogeno. Per la neutralita' climatica il
  riferimento e' ReDPS50 al 2050.
- Le soglie metodologiche: restano quelle italiane, da confermare.
- Le distanze di sicurezza della stazione: il calcolo dei metri quadri minimi
  viene dalla norma italiana. Nel testo sloveno non si cita il decreto, ma il
  numero va confermato con GOLEA.
