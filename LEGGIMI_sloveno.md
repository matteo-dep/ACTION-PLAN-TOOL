# H2READY Toolkit - versione slovena

Elenco dei file di questa consegna e di che cosa cambia in ciascuno.

## File Python modificati

| File | Che cosa cambia |
| --- | --- |
| `contenuti.py` | Stringhe avvolte nel traduttore; misure di piano slovene al posto di quelle italiane; traduzione delle unita' di misura; il confronto sui Comuni pilota e sui soggetti dell'investimento resta sui nomi italiani perche' sono chiavi e non testo. |
| `documenti.py` | Carica il font DejaVu quando la lingua non e' l'italiano, altrimenti i caratteri s, c, z con caron escono come punti interrogativi. Il font arriva da matplotlib, gia' fra le dipendenze: non ci sono binari da versionare. Copertina, indice, intestazioni e pie' di pagina tradotti. |
| `lingue.py` | Al cambio di lingua ricarica `ateco` e `contenuti`, perche' diverse costanti di testo chiamano il traduttore al momento dell'import e in Streamlit il modulo resta in memoria fra un rerun e l'altro. |
| `testi_sl.py` | Catalogo delle traduzioni slovene, 715 voci. |
| `ateco.py` | Descrizioni dei processi industriali e verdetti avvolti nel traduttore. |
| `ACTION_PLAN.py` | Il file della parte generale prende il nome `H2READY_Splosni_del` quando la lingua e' lo sloveno. |

## Modelli nuovi

28 file `*_sl.md`, uno per ogni `*_it.md` esistente. I segnaposto fra graffe
sono gli stessi dei corrispondenti italiani, verificati uno per uno.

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
