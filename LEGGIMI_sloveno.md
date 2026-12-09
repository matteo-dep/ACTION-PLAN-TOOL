# H2READY Toolkit - versione slovena (rev 3)

Sostituisce il pacchetto rev2 del 4 dicembre. Cambiano `contenuti.py`,
`ateco.py` e `testi_sl.py`; gli altri file sono gli stessi e sono inclusi solo
per avere l'insieme completo in un posto solo.

## Che cosa e' cambiato rispetto a rev2

Il conteggio precedente diceva zero stringhe mancanti, ma era il conteggio a
essere sbagliato: contava le chiavi richieste al catalogo e poi ne toglieva a
mano un gruppo dato per "mai stampato in pagina". Quell'elenco a mano era
un'ipotesi, non una verifica, e teneva fuori fra l'altro il testo del
depuratore, quattro paragrafi che uscivano in italiano.

La misura ora si fa sul testo prodotto. Ogni chiave che il catalogo non ha
viene restituita avvolta in un marcatore, si generano i 106 casi e si cercano i
marcatori nel risultato: quello che si trova e' quello che il lettore vede.
Lo strumento e' in `collaudo/mancanti.py`, con il controllo indipendente sul
testo generato in `collaudo/italiano_residuo.py`.

Cosa e' emerso e si e' corretto:

- il testo lungo sul depuratore come sito di produzione, quattro paragrafi;
- i nomi delle fasi del cronoprogramma (Impostazione, Conoscenza,
  Pianificazione, Prefattibilita', Selezione, Fattibilita', Autorizzazioni,
  Finanziamento, Progettazione, Affidamento, Realizzazione);
- i nomi dei segmenti della filiera (Approvvigionamento, Distribuzione,
  Stoccaggio) e la frase sull'orizzonte della stazione;
- le intestazioni delle appendici: "Questionario 2.1" e simili, e la sezione
  "Transito e logistica";
- i nomi di settore di `ateco.py` composti da una parola sola (Fonderie,
  Cemento, Farmaceutica, Ceramica e porcellana, Calce e gesso, Pasta-carta e
  cartiere, Magazzinaggio e logistica, Marginale, Da classificare): la
  migrazione automatica cercava due parole di seguito e queste le saltava;
- le voci "Totale", "non rilevato", "volte", "di cui fonti programmabili",
  "di cui connessioni elettriche", "Fotovoltaico a terra" e una ventina di
  altre etichette di tabella.

Catalogo: 819 voci.

## Verifiche

- Documento italiano identico carattere per carattere prima e dopo, su 106 casi.
- Regressione sui 105 casi: tutte le invarianti rispettate.
- Italiano fermo a 38 + 19 pagine.
- Sul PDF sloveno generato: nessuna riga e nessuna parola italiana, con tre
  controlli indipendenti (per paragrafo, per cella di tabella, per morfologia
  della parola). L'unica stringa italiana che resta e' il valore "Idrogeno"
  letto dal foglio dati: lo fornira' il questionario sloveno.

## Che cosa resta escluso di proposito

- Il capitolo sugli strumenti di finanziamento, in attesa delle schede GOLEA
  per Eko sklad, Borzen, NOO e IPCEI.
- Il capitolo regionale: la Slovenia non ha un livello regionale ne' un
  obiettivo regionale sull'idrogeno. Per la neutralita' climatica il
  riferimento e' ReDPS50 al 2050.
- Le soglie metodologiche, che restano quelle italiane, da confermare.
- Le distanze di sicurezza della stazione: il calcolo dei metri quadri minimi
  viene dalla norma italiana. Nel testo sloveno non si cita il decreto, ma il
  numero va confermato con GOLEA.
