# -*- coding: utf-8 -*-
"""Le chiavi non tradotte che finiscono davvero in pagina.

Il metodo precedente contava le chiavi richieste al catalogo e poi toglieva a
mano quelle che "non dovrebbero arrivare in pagina". Quella lista a mano era
sbagliata, e il testo del depuratore -- quattro paragrafi -- e' rimasto in
italiano per giorni senza comparire in nessun conteggio.

Qui non si esclude niente per ipotesi. Ogni chiave che il catalogo non ha
viene restituita avvolta in un marcatore; poi si genera e si cerca il
marcatore nel testo. Quello che si trova e' quello che il lettore vede, e
nient'altro. Il marcatore sopravvive anche alla traduzione delle unita' di
misura, che altrimenti renderebbe irriconoscibile la frase.
"""
import collections
import os
import re
import sys

LAVORO = "/home/claude/lavoro"
APRI, CHIUDI = "«MANCA:", "»"


class Marcatore(dict):
    """Un dizionario che, quando non trova, restituisce la chiave marcata."""

    def __init__(self, *a, **k):
        super().__init__(*a, **k)
        self.chieste = collections.OrderedDict()

    def get(self, chiave, predefinito=None):
        # L'indice si fissa alla prima richiesta e non cambia piu'. Usando
        # len(self.chieste) al momento della risposta, una chiave richiesta
        # due volte si prendeva il numero di un'altra, e l'elenco finale
        # indicava stringhe gia' tradotte al posto di quelle mancanti.
        if chiave not in self.chieste:
            self.chieste[chiave] = len(self.chieste) + 1
        if chiave in self:
            return self[chiave]
        return APRI + str(self.chieste[chiave]) + CHIUDI + chiave


def raccogli():
    os.chdir(LAVORO)
    for cartella in (LAVORO, os.path.join(LAVORO, "collaudo"),
                     os.path.join(LAVORO, "collaudo", "modello")):
        if cartella not in sys.path:
            sys.path.insert(0, cartella)
    import pandas as pd
    import lingue
    lingue.imposta_lingua("sl")
    lingue._DIZIONARIO = Marcatore(lingue._DIZIONARIO)
    import contenuti as C
    import documenti as D
    import sankey
    from dati_casi import casi
    from comuni_modello import ZELENA_DOLINA
    import bilanci

    fuori = os.path.join(LAVORO, "out")
    os.makedirs(fuori, exist_ok=True)
    bil = bilanci.scrivi(os.path.join(fuori, "bilancio_SL.xlsx"),
                         bilanci.RIGHE_SL, bilanci.COLONNE_SL, bilanci.DATI_SL)

    testi = []

    def aggiungi(contenuto):
        for occhiello, titolo, _, pezzi in contenuto["capitoli"]:
            testi.append(occhiello + "\n" + titolo + "\n" + "\n".join(pezzi))

    tutti = [("modello", ZELENA_DOLINA)] + list(casi())
    for nome, d in tutti:
        riga = pd.Series(d)
        chiave = C._chiave_comune(str(riga.get("NOME_COMUNE", "")))
        C._CHIAVI_PILOTA |= {chiave, chiave.replace(" ", "")}
        livello = C.livello_maturita(int(C.numero(riga[C.COL_MATURITA]) or 0))
        profilo, punteggi = C.calcola_profilo(riga)
        # il primo caso porta anche il bilancio energetico, cosi' il capitolo
        # con il diagramma di Sankey viene attraversato
        extra = {"bilancio": sankey.prepara(bil, nome, paese="SI")} if nome == "modello" else {}
        aggiungi(C.costruisci_contenuti(riga, livello, profilo, punteggi, **extra))
    aggiungi(C.costruisci_parte_generale())

    # anche la copertina, l'indice e le intestazioni passano da tr()
    D.genera_pdf(C.costruisci_contenuti(
        pd.Series(ZELENA_DOLINA), "L3", "ABC",
        C.calcola_profilo(pd.Series(ZELENA_DOLINA))[1]))

    return lingue._DIZIONARIO, "\n".join(testi)


def main():
    diz, testo = raccogli()
    numerate = {n: k for k, n in diz.chieste.items()}
    visti = {int(n) for n in re.findall(re.escape(APRI) + r"(\d+)" + re.escape(CHIUDI), testo)}
    manca = [numerate[n] for n in sorted(visti) if n in numerate]
    for i, k in enumerate(manca, 1):
        print(f"### {i} ({len(k)})")
        print(k)
    print(f"TOTALE {len(manca)} {sum(len(k) for k in manca)}", file=sys.stderr)


if __name__ == "__main__":
    main()
