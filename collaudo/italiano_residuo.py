# -*- coding: utf-8 -*-
"""Quanto italiano resta nel documento sloveno, misurato sul testo prodotto.

La misura precedente contava le chiavi che passavano da tr(), e per questo non
vedeva niente: una costante esclusa a mano dal conteggio, o un blocco che non
passa dal catalogo, non compare fra le chiavi mancanti anche se finisce
stampato in pagina. Qui si guarda il risultato, che e' l'unica cosa che il
lettore vede.

Il riconoscimento e' su parole funzionali che nelle due lingue non si
sovrappongono. Si ragiona per paragrafo e non per riga, perche' una riga di
tabella ha poche parole e non basta a decidere.
"""
import os
import re
import sys

LAVORO = "/home/claude/lavoro"

IT = set("""della delle degli dello che non per con una uno sono questo questa
più già perché nella nelle dei dal dalla alla come anche essere viene hanno
deve può sul sulla sullo nel nei negli agli ogni quando dove senza tra fra
oppure quindi infatti inoltre cioè ovvero circa presso verso dopo prima solo
molto meno ancora sempre mai poi quello quella quelli serve servono resta
restano rende rendono il lo la le gli un dell all nell sull coll volte
totale""".split())

SL = set("""je so se za na in ki ne kot pri od do bo ali tudi lahko ter pa že
samo vendar zato ker če ob po iz pred med nad pod brez vseh tega tem tej teh
to ta ti kar naj bi jih jo ga mu jim ni bil bila bilo sta sem jih kjer ko
njihov svoj vsak nekaj več manj zelo prav tako torej hkrati poleg""".split())


def lingua(testo):
    """IT, SL o None per un pezzo di testo."""
    parole = re.findall(r"[a-zà-ùA-ZÀ-Ùčšžćđ']+", testo.lower())
    if len(parole) < 4:
        return None
    it = sum(1 for p in parole if p in IT)
    sl = sum(1 for p in parole if p in SL)
    if it >= 2 and it > sl * 2:
        return "IT"
    if sl >= 2 and sl > it * 2:
        return "SL"
    return None


def pezzi_italiani(testo):
    """I paragrafi italiani di un testo, uno per voce."""
    fuori = []
    for blocco in re.split(r"\n\s*\n", testo):
        blocco = blocco.strip()
        if not blocco:
            continue
        # una tabella si valuta riga per riga, il resto in blocco
        if blocco.lstrip().startswith("|"):
            for riga in blocco.split("\n"):
                for cella in riga.split("|"):
                    if lingua(cella) == "IT":
                        fuori.append(cella.strip())
        elif lingua(blocco) == "IT":
            fuori.append(blocco)
    return fuori


def main():
    os.chdir(LAVORO)
    sys.path.insert(0, LAVORO)
    sys.path.insert(0, os.path.join(LAVORO, "collaudo"))
    import pandas as pd
    import lingue
    lingue.imposta_lingua("sl")
    import contenuti as C
    from dati_casi import casi

    casi_tutti = list(casi())
    try:
        sys.path.insert(0, os.path.join(LAVORO, "collaudo", "modello"))
        from comuni_modello import ZELENA_DOLINA
        casi_tutti.insert(0, ("modello", ZELENA_DOLINA))
    except ImportError:
        pass

    trovati = {}
    for nome, d in casi_tutti:
        riga = pd.Series(d)
        chiave = C._chiave_comune(str(riga.get("NOME_COMUNE", "")))
        C._CHIAVI_PILOTA |= {chiave, chiave.replace(" ", "")}
        livello = C.livello_maturita(int(C.numero(riga[C.COL_MATURITA]) or 0))
        profilo, punteggi = C.calcola_profilo(riga)
        contenuto = C.costruisci_contenuti(riga, livello, profilo, punteggi)
        for occhiello, titolo, _, pezzi in contenuto["capitoli"]:
            for pezzo in pezzi_italiani("\n".join(pezzi)):
                trovati.setdefault(pezzo, set()).add(titolo)
    g = C.costruisci_parte_generale()
    for occhiello, titolo, _, pezzi in g["capitoli"]:
        for pezzo in pezzi_italiani("\n".join(pezzi)):
            trovati.setdefault(pezzo, set()).add("[parte generale] " + titolo)

    print(f"casi esaminati: {len(casi_tutti)} piu' la parte generale")
    print(f"pezzi italiani distinti: {len(trovati)}")
    print(f"caratteri: {sum(len(k) for k in trovati)}\n")
    for pezzo in sorted(trovati, key=lambda k: -len(k)):
        dove = ", ".join(sorted(trovati[pezzo]))[:60]
        print(f"[{len(pezzo):>5}] ({dove})")
        print("   " + pezzo[:300].replace("\n", "\n   "))
        print()


if __name__ == "__main__":
    main()


# ---------------------------------------------------------------------------
# Frammenti corti: etichette di tabella, voci, suffissi di frase. Il
# riconoscimento per paragrafo non li vede, perche' hanno meno di quattro
# parole. Qui si usano segnali ortografici: lo sloveno non ha le vocali
# accentate italiane, l'italiano non ha i caroni.

ACCENTI_IT = re.compile(r"[àòùéèìÀÒÙÉÈÌ]")
CARONI_SL = re.compile(r"[čšžćđČŠŽĆĐ]")
PAROLE_IT = re.compile(
    r"\b(di|del|della|delle|dei|degli|dal|alla|al|il|lo|la|le|gli|un|una|"
    r"con|per|che|non|cui|sul|sui|come|anche|solo|volte|totale|terra|"
    r"fonti|programmabili|superfici|coperture|impianto|idrogeno|comune|"
    r"annuale|mensile|biennale|numero|valore|voce|quota|media|costo|"
    r"questionario|strumento|scheda|allegato|capitolo|sezione|tabella|"
    r"orizzonte|fase|traguardo|segmento|distribuzione|stoccaggio|"
    r"approvvigionamento|dimensionamento|azione|totale)\b",
    re.I)
CODA_IT = re.compile(r"\w+(zione|zioni|ità|mento|menti|aggio|anza|enza)\b", re.I)


def frammento_italiano(testo):
    t = testo.strip()
    if len(t) < 3 or CARONI_SL.search(t):
        return False
    parole = re.findall(r"[a-zà-ùA-ZÀ-Ù']{2,}", t)
    if not parole:
        return False
    if ACCENTI_IT.search(t):
        return True
    colpi = len(PAROLE_IT.findall(t)) + len(CODA_IT.findall(t))
    # In una cella corta -- "Questionario 2.1", "Totale" -- una sola parola
    # italiana e' gia' tutto il contenuto: la soglia proporzionale la
    # lasciava passare, ed e' cosi' che le intestazioni delle appendici sono
    # rimaste in italiano senza comparire in nessun elenco.
    if len(parole) <= 2 and colpi >= 1:
        return True
    return colpi >= 1 and colpi / len(parole) >= 0.34
