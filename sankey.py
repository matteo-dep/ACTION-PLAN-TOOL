"""Diagramma di Sankey del bilancio energetico comunale, per l'Action Plan.

Il modello dati e' quello del generatore gia' in uso nel progetto
(github.com/matteo-dep/sankey, distribuito come app Streamlit a se' stante):
stesse righe, stesse colonne, stessi alias in italiano e in sloveno, stesso mix
elettrico nazionale, stesso fattore di energia primaria. Un Comune che ha gia'
preparato il file per quel generatore lo carica qui senza modificarlo.

Cambia solo l'uscita. Li' serviva una pagina interattiva e il disegno lo faceva
Plotly; qui serve un'immagine dentro un PDF e dentro un Word, quindi il disegno
e' fatto con matplotlib: una sola implementazione per i due formati, e nessuna
dipendenza da un motore di esportazione grafica esterno, che su Streamlit Cloud
e' la parte che si rompe.
"""

import io
import re
import unicodedata

import pandas as pd

from lingue import tr


# =============================================================================
# RICONOSCIMENTO DI RIGHE E COLONNE (IT / SL)
# =============================================================================

def _norm(s):
    """Minuscolo, senza accenti, senza punteggiatura, spazi normalizzati."""
    s = unicodedata.normalize("NFD", str(s))
    s = "".join(ch for ch in s if unicodedata.category(ch) != "Mn")
    s = re.sub(r"[^a-z0-9]+", " ", s.lower())
    return s.strip()


ROW_ALIASES = {
    "en elettrica": "elettrica", "energia elettrica": "elettrica", "elettricita": "elettrica",
    "elektricna energija": "elettrica", "el energija": "elettrica", "elektrika": "elettrica",
    "metano": "metano", "gas naturale": "metano", "gas": "metano",
    "zemeljski plin": "metano", "plin": "metano",
    "gpl": "gpl", "lpg": "gpl", "unp": "gpl", "utekocinjen naftni plin": "gpl",
    "gasolio": "gasolio", "diesel": "gasolio", "dizel": "gasolio", "elko": "gasolio",
    "elfo": "gasolio", "plinsko olje": "gasolio", "kurilno olje": "gasolio",
    "dizelsko gorivo": "gasolio",
    "benzina": "benzina", "bencin": "benzina",
    "biomasse": "biomasse", "biomassa": "biomasse", "legna": "biomasse",
    "lesna biomasa": "biomasse", "biomasa": "biomasse", "les": "biomasse",
    "rifiuti": "rifiuti", "odpadki": "rifiuti",
    "teleriscaldamento": "teleriscaldamento", "daljinsko ogrevanje": "teleriscaldamento",
    "idro": "idro", "idroelettrico": "idro", "hidro": "idro", "hidroenergija": "idro",
    "pv": "pv", "fotovoltaico": "pv", "solare": "pv", "fv": "pv",
    "fotovoltaika": "pv", "soncna energija": "pv",
    "ove": "ove", "obnovljivi viri energije": "ove",
}

# Ripieghi: l'ORDINE CONTA, vince la prima che corrisponde. "plinsko olje"
# contiene "plin", quindi gli oli vanno cercati prima del gas.
ROW_PATTERNS = [
    (r"\bel\b|elek|elettric", "elettrica"),
    (r"\blpg\b|\bunp\b|\bgpl\b|utekocinjen", "gpl"),
    (r"olje|elko|elfo|dizel|diesel|gasolio|nafta", "gasolio"),
    (r"ben[cz]in", "benzina"),
    (r"plin|metan|\bgas\b|gnl|uzp", "metano"),
    (r"biomas|lesn|drva|peleti|sekanci|legna|\bles\b", "biomasse"),
    (r"odpad|rifiut|smeti", "rifiuti"),
    (r"daljinsk|telerisc|toplot.*omrez", "teleriscaldamento"),
    (r"hidro|idro|vodn", "idro"),
    (r"fotovolt|soncn|\bpv\b|\bfv\b|solar", "pv"),
    (r"\bove\b|obnovljiv|toplotn.*crpalk|geoterm|okoljsk|solare termico|sonc.*kolektor", "ove"),
]

COL_ALIASES = {
    "edifici comunali": "edifici", "edifici": "edifici", "edifici pubblici": "edifici",
    "obcinske stavbe": "edifici", "javne stavbe": "edifici",
    "ip": "ip", "illuminazione pubblica": "ip", "javna razsvetljava": "ip",
    "residenz": "residenziale", "residenziale": "residenziale", "gospodinjstva": "residenziale",
    "stanovanjski sektor": "residenziale", "stanovanja": "residenziale",
    "terz": "terziario", "terziario": "terziario", "storitvene dejavnosti": "terziario",
    "storitve": "terziario", "terciarni sektor": "terziario",
    "industr": "industria", "industria": "industria", "industrija": "industria",
    "agric": "agricoltura", "agricoltura": "agricoltura", "kmetijstvo": "agricoltura",
    "trasp": "trasporto", "trasporto": "trasporto", "trasporto privato": "trasporto",
    "promet": "trasporto", "zasebni promet": "trasporto", "transport": "trasporto",
    "parco auto": "parco_auto", "parco auto comunale": "parco_auto",
    "obcinski vozni park": "parco_auto",
    "trasporto pubblico": "trasporto_pubblico", "javni promet": "trasporto_pubblico",
    "javni transport": "trasporto_pubblico", "javni prevoz": "trasporto_pubblico",
    "autoprodotto": "autoprodotto", "autoproduzione": "autoprodotto",
    "lastna proizvodnja": "autoprodotto", "samooskrba": "autoprodotto",
    "samoproizvodnja": "autoprodotto", "lastna raba": "autoprodotto",
}

COL_PATTERNS = [
    (r"vozni park|parco auto|obcinsk.*vozil", "parco_auto"),
    (r"javni promet|javni (transport|prevoz)|trasporto pubblico|avtobus|\blpp\b",
     "trasporto_pubblico"),
    (r"razsvetljav|illuminazione|\bip\b", "ip"),
    (r"obcinsk|javne stavbe|edifici", "edifici"),
    (r"stanovanjsk|gospodinjstv|residenz", "residenziale"),
    (r"terciarn|storitv|terziar|\bterz\b", "terziario"),
    (r"industr", "industria"),
    (r"kmetijstv|agric", "agricoltura"),
    (r"promet|trasport|transport|prevoz", "trasporto"),
    (r"samoproizvodnj|samooskrb|lastn|autoprod|proizvodnj", "autoprodotto"),
]


def _risolvi(nome, alias, pattern):
    n = _norm(nome)
    if n in alias:
        return alias[n]
    for espressione, chiave in pattern:
        if re.search(espressione, n):
            return chiave
    return None


def risolvi_riga(nome):
    return _risolvi(nome, ROW_ALIASES, ROW_PATTERNS)


def risolvi_colonna(nome):
    return _risolvi(nome, COL_ALIASES, COL_PATTERNS)


# =============================================================================
# ETICHETTE, MIX, COLORI
# =============================================================================

ETICHETTE_FONTE = {
    "nucleare": "Nucleare", "idro": "Idroelettrico", "eolico": "Eolico",
    "pv": "Solare fotovoltaico", "carbone": "Carbone / lignite",
    "gas": "Gas naturale, GNL, GPL", "petrolio": "Petrolio (benzina, gasolio)",
    "bio": "Biocombustibili", "rifiuti": "Rifiuti", "altro": "Altro",
    "import": "Import", "biomassa": "Biomasse legnose",
    "teleriscaldamento": "Teleriscaldamento",
    "rinnovabili_termiche": "Altre rinnovabili termiche",
}

ETICHETTE_SETTORE = {
    "edifici": "Edifici comunali", "ip": "Illuminazione pubblica",
    "residenziale": "Residenziale", "terziario": "Terziario",
    "industria": "Industria", "agricoltura": "Agricoltura",
    "trasporto": "Trasporto privato e commerciale",
    "parco_auto": "Parco auto comunale", "trasporto_pubblico": "Trasporto pubblico",
}
ORDINE_SETTORI = list(ETICHETTE_SETTORE.keys())

FONTE_DEL_VETTORE = {
    "metano": "gas", "gpl": "gas", "gasolio": "petrolio", "benzina": "petrolio",
    "biomasse": "biomassa", "rifiuti": "rifiuti",
    "teleriscaldamento": "teleriscaldamento", "ove": "rinnovabili_termiche",
}

MIX = {
    "IT": {"gas": 38.88, "petrolio": 2.74, "carbone": 1.50, "bio": 4.75,
           "rifiuti": 1.54, "idro": 17.37, "pv": 11.53, "eolico": 7.14,
           "altro": 2.06, "import": 12.49, "nucleare": 0.0},
    "SI": {"nucleare": 36.0, "idro": 30.0, "carbone": 19.0, "pv": 8.0, "gas": 3.0,
           "bio": 2.0, "rifiuti": 0.5, "eolico": 0.1, "altro": 1.4,
           "import": 0.0, "petrolio": 0.0},
}
PEF = {"IT": 2.42, "SI": 2.50}

RINNOVABILI = {"idro", "eolico", "pv", "bio", "biomassa", "rinnovabili_termiche"}

COLORI = {
    "nucleare": "#9370db", "idro": "#0069b4", "eolico": "#78c8dc", "pv": "#ffc800",
    "carbone": "#323232", "gas": "#787878", "petrolio": "#5a3c28", "bio": "#5aaa46",
    "rifiuti": "#96783c", "altro": "#a0a0a0", "import": "#1e90ff",
    "biomassa": "#3c8c3c", "teleriscaldamento": "#c85a28",
    "rinnovabili_termiche": "#78be64", "self_pv": "#ffa500", "self_hydro": "#0096c8",
    "EL": "#ffd700", "LOSS": "#dc3c3c",
}
COLORE_SETTORE = "#b0e0e6"

ORDINE_NODI = (
    ["nucleare", "carbone", "gas", "petrolio", "rifiuti", "altro", "import",
     "bio", "idro", "eolico", "pv", "biomassa", "teleriscaldamento",
     "rinnovabili_termiche", "self_pv", "self_hydro"]
    + ["EL", "LOSS"] + ORDINE_SETTORI
)

# A quale colonna del disegno appartiene ciascun nodo.
COLONNA = {"EL": 1, "LOSS": 2}
for _n in ORDINE_SETTORI:
    COLONNA[_n] = 2


# =============================================================================
# LETTURA DEL FILE
# =============================================================================

TOTALI = r"skupaj|skupno|vsota|total|somma|\bsum\b|check|kontrol"


def _vuota(nome):
    n = _norm(nome)
    return n in ("", "nan", "none") or n.startswith("unnamed")


def _totale(nome):
    return bool(re.search(TOTALI, _norm(nome)))


def leggi(sorgente, divisore=1000.0):
    """Legge il file dei consumi e restituisce (tabella, avvisi).

    La riga di intestazione non e' per forza la prima: viene cercata fra le
    prime quindici come quella che contiene piu' nomi di settore riconosciuti.
    Righe e colonne di totale o di controllo si scartano, altrimenti i consumi
    si contano due volte. La selezione e' posizionale e non per etichetta,
    perche' nei file veri capitano etichette ripetute.

    Restituisce (None, avvisi) se il file non contiene niente di utilizzabile.
    """
    grezzo = pd.read_excel(sorgente, header=None)
    avvisi = []

    migliore, colpi = 0, 0
    for i in range(min(15, len(grezzo))):
        trovati = sum(1 for c in grezzo.iloc[i] if risolvi_colonna(c) is not None)
        if trovati > colpi:
            migliore, colpi = i, trovati
    if colpi < 2:
        return None, ["Nessuna intestazione di settore riconosciuta nel file."]

    intestazione = grezzo.iloc[migliore]
    grezzo = grezzo.iloc[migliore + 1:].copy()
    grezzo.columns = intestazione
    grezzo = grezzo.set_index(grezzo.columns[0])
    numeri = grezzo.apply(pd.to_numeric, errors="coerce").fillna(0)

    pos_righe, chiavi_righe, righe_ignote = [], [], []
    for i, r in enumerate(numeri.index):
        if _vuota(r) or _totale(r):
            continue
        k = risolvi_riga(r)
        if k:
            pos_righe.append(i)
            chiavi_righe.append(k)
        elif float(numeri.iloc[i].abs().sum()) > 0:
            righe_ignote.append(str(r))

    pos_col, chiavi_col, col_ignote = [], [], []
    for j, c in enumerate(numeri.columns):
        if _vuota(c) or _totale(c):
            continue
        k = risolvi_colonna(c)
        if k:
            pos_col.append(j)
            chiavi_col.append(k)
        elif float(numeri.iloc[:, j].abs().sum()) > 0:
            col_ignote.append(str(c))

    if righe_ignote:
        avvisi.append("Righe non riconosciute e ignorate: " + ", ".join(righe_ignote))
    if col_ignote:
        avvisi.append("Colonne non riconosciute e ignorate: " + ", ".join(col_ignote))
    if not pos_righe or not pos_col:
        return None, avvisi + ["Nessun dato utilizzabile."]

    tabella = numeri.iloc[pos_righe, pos_col].copy()
    tabella.index = chiavi_righe
    tabella.columns = chiavi_col
    # etichette doppie (ELKO e Kurilno olje, per dire) si sommano
    tabella = tabella.groupby(level=0).sum()
    tabella = tabella.T.groupby(level=0).sum().T
    return tabella / divisore, avvisi


# =============================================================================
# COSTRUZIONE DEI FLUSSI
# =============================================================================

def flussi(tabella, paese="IT", pef=None):
    """Da tabella a (collegamenti, misure).

    Ogni collegamento e' (origine, destinazione, valore). Le misure sono i
    quattro numeri che accompagnano il diagramma: consumo finale, quota
    elettrica, autoproduzione, energia primaria.
    """
    pef = PEF[paese] if pef is None else pef
    mix = {k: v for k, v in MIX[paese].items() if v > 0}
    somma = sum(mix.values())
    mix = {k: v * 100.0 / somma for k, v in mix.items()}

    settori = [s for s in ORDINE_SETTORI if s in tabella.columns]

    def val(r, c):
        if r in tabella.index and c in tabella.columns:
            return float(tabella.loc[r, c])
        return 0.0

    consumo_el = sum(val("elettrica", s) for s in settori)
    pv_locale = val("pv", "autoprodotto")
    idro_locale = val("idro", "autoprodotto")
    autoprodotto = pv_locale + idro_locale
    da_rete = max(0.0, consumo_el - autoprodotto)

    primaria = {k: da_rete * q / 100.0 * pef for k, q in mix.items()}
    totale_primaria = sum(primaria.values())
    perdite = max(0.0, totale_primaria - da_rete)

    collegamenti = []

    def aggiungi(origine, destinazione, valore):
        if valore and valore > 1e-9:
            collegamenti.append((origine, destinazione, valore))

    for chiave, valore in primaria.items():
        aggiungi(chiave, "EL", valore)
    aggiungi("self_pv", "EL", pv_locale)
    aggiungi("self_hydro", "EL", idro_locale)
    aggiungi("EL", "LOSS", perdite)
    for s in settori:
        aggiungi("EL", s, val("elettrica", s))
    for vettore, fonte in FONTE_DEL_VETTORE.items():
        if vettore not in tabella.index:
            continue
        for s in settori:
            aggiungi(fonte, s, val(vettore, s))

    consumo_finale = sum(v for _, d, v in collegamenti if d in ORDINE_SETTORI)
    per_settore = {}
    for _, destinazione, valore in collegamenti:
        if destinazione in ORDINE_SETTORI:
            per_settore[destinazione] = per_settore.get(destinazione, 0.0) + valore

    misure = {"consumo_finale": consumo_finale, "elettrico": consumo_el,
              "autoprodotto": autoprodotto, "primaria": totale_primaria,
              "perdite": perdite, "settori": settori, "per_settore": per_settore}
    return collegamenti, misure


# =============================================================================
# DISEGNO
# =============================================================================

def _etichetta(chiave, comune):
    """L'etichetta di un nodo, nella lingua dei contenuti.

    Le chiavi dei due dizionari restano quelle: sono identificatori, e
    ORDINE_SETTORI ci costruisce sopra la selezione delle colonne. Si traduce
    il valore, cioe' quello che finisce stampato sul diagramma.
    """
    if chiave == "EL":
        return tr("Energia elettrica")
    if chiave == "LOSS":
        return tr("Perdite di conversione")
    if chiave == "self_pv":
        return tr("Solare di {a0}").format(a0=comune)
    if chiave == "self_hydro":
        return tr("Idroelettrico di {a0}").format(a0=comune)
    grezza = ETICHETTE_FONTE.get(chiave) or ETICHETTE_SETTORE.get(chiave, chiave)
    return tr(grezza)


def _nodi_e_altezze(collegamenti):
    """Altezza di ogni nodo e sua colonna, in unita' di energia.

    L'altezza e' il massimo fra quanto entra e quanto esce: per i nodi di
    passaggio le due quantita' coincidono, per gli estremi una delle due e'
    zero.
    """
    usati = {o for o, _, _ in collegamenti} | {d for _, d, _ in collegamenti}
    nodi = [n for n in ORDINE_NODI if n in usati]
    entra = {n: 0.0 for n in nodi}
    esce = {n: 0.0 for n in nodi}
    for origine, destinazione, valore in collegamenti:
        esce[origine] = esce.get(origine, 0.0) + valore
        entra[destinazione] = entra.get(destinazione, 0.0) + valore
    altezze = {n: max(entra[n], esce[n]) for n in nodi}
    return nodi, altezze


def _nastro(ax, x0, x1, y0a, y0b, y1a, y1b, colore):
    """Un nastro fra due nodi, con i bordi a S."""
    from matplotlib.path import Path
    from matplotlib.patches import PathPatch

    meta = (x0 + x1) / 2
    verts = [(x0, y0a),
             (meta, y0a), (meta, y1a), (x1, y1a),
             (x1, y1b),
             (meta, y1b), (meta, y0b), (x0, y0b),
             (x0, y0a)]
    codes = [Path.MOVETO,
             Path.CURVE4, Path.CURVE4, Path.CURVE4,
             Path.LINETO,
             Path.CURVE4, Path.CURVE4, Path.CURVE4,
             Path.CLOSEPOLY]
    ax.add_patch(PathPatch(Path(verts, codes), facecolor=colore,
                           edgecolor="none", alpha=0.45))


def disegna(collegamenti, comune, unita="MWh", larghezza=9.0, altezza=5.6):
    """Il diagramma come PNG, in memoria.

    Tre colonne: le fonti a sinistra, il nodo elettrico al centro, i settori di
    consumo e le perdite a destra. I vettori termici e i carburanti saltano il
    nodo centrale e vanno dalla fonte direttamente al settore, perche' e' quello
    che fanno: non passano da nessuna conversione elettrica.

    Le misure della figura e i corpi del testo sono tarati sui 170 mm a cui il
    PDF la colloca: con una figura piu' larga le etichette, rimpicciolite dalla
    stessa proporzione, diventano illeggibili in stampa.
    """
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    nodi, altezze = _nodi_e_altezze(collegamenti)
    if not nodi:
        return None

    colonne = {n: COLONNA.get(n, 0) for n in nodi}
    per_colonna = {}
    for n in nodi:
        per_colonna.setdefault(colonne[n], []).append(n)

    # scala verticale: la colonna piu' carica riempie l'altezza disponibile
    piu_alta = max(sum(altezze[n] for n in gruppo) for gruppo in per_colonna.values())
    if piu_alta <= 0:
        return None
    # il distacco fra un nodo e il successivo e' tarato sull'altezza di una
    # riga di testo: piu' stretto, e le etichette dei nodi sottili si
    # sovrappongono fra loro
    spazio = 0.03
    utile = 1.0 - spazio * (max(len(g) for g in per_colonna.values()) - 1)
    scala = utile / piu_alta

    cima, fondo = {}, {}
    for colonna, gruppo in per_colonna.items():
        totale = sum(altezze[n] for n in gruppo) * scala + spazio * (len(gruppo) - 1)
        y = 0.5 + totale / 2
        for n in gruppo:
            cima[n] = y
            y -= altezze[n] * scala
            fondo[n] = y
            y -= spazio

    figura, ax = plt.subplots(figsize=(larghezza, altezza), dpi=200)
    ax.set_xlim(-0.06, 1.06)
    ax.set_ylim(-0.04, 1.06)
    ax.axis("off")

    x_di = {0: 0.0, 1: 0.5, 2: 1.0}
    larghezza_nodo = 0.012

    # i nastri si impilano in ordine di nodo, cosi' non si incrociano piu' del
    # necessario e il disegno resta leggibile
    testa_uscita = {n: cima[n] for n in nodi}
    testa_entrata = {n: cima[n] for n in nodi}
    ordine = {n: i for i, n in enumerate(ORDINE_NODI)}
    for origine, destinazione, valore in sorted(
            collegamenti, key=lambda l: (ordine.get(l[0], 99), ordine.get(l[1], 99))):
        spessore = valore * scala
        y0a = testa_uscita[origine]
        y0b = y0a - spessore
        y1a = testa_entrata[destinazione]
        y1b = y1a - spessore
        testa_uscita[origine] = y0b
        testa_entrata[destinazione] = y1b
        colore = ("#dc3c3c" if destinazione == "LOSS"
                  else "#ffd700" if origine == "EL"
                  else COLORI.get(origine, "#808080"))
        _nastro(ax, x_di[colonne[origine]] + larghezza_nodo,
                x_di[colonne[destinazione]] - larghezza_nodo,
                y0a, y0b, y1a, y1b, colore)

    for n in nodi:
        x = x_di[colonne[n]]
        colore = COLORI.get(n, COLORE_SETTORE)
        ax.add_patch(plt.Rectangle((x - larghezza_nodo, fondo[n]),
                                   larghezza_nodo * 2, cima[n] - fondo[n],
                                   facecolor=colore, edgecolor="#333333",
                                   linewidth=0.4))
        # il separatore delle migliaia si sostituisce sul solo numero: farlo
        # sull'intera stringa trasformava "Gas naturale, GNL, GPL" in
        # "Gas naturale. GNL. GPL"
        cifre = f"{altezze[n]:,.0f}".replace(",", ".")
        testo = f"{_etichetta(n, comune)}  {cifre}"
        mezzo = (cima[n] + fondo[n]) / 2
        if colonne[n] == 0:
            ax.text(x - larghezza_nodo - 0.012, mezzo, testo, ha="right",
                    va="center", fontsize=9)
        elif colonne[n] == 2:
            ax.text(x + larghezza_nodo + 0.012, mezzo, testo, ha="left",
                    va="center", fontsize=9)
        else:
            ax.text(x, cima[n] + 0.02, testo, ha="center", va="bottom",
                    fontsize=9.5, fontweight="bold")

    ax.text(0.5, 1.045, tr("Bilancio energetico di {a0} ({a1}/anno)").format(a0=comune, a1=unita),
            ha="center", va="top", fontsize=12, fontweight="bold", color="#003399")

    buffer = io.BytesIO()
    figura.savefig(buffer, format="png", bbox_inches="tight", facecolor="white")
    plt.close(figura)
    return buffer.getvalue()


def prepara(sorgente, comune, paese="IT", pef=None, divisore=1000.0, unita="MWh"):
    """Dal file caricato all'immagine e ai numeri, in un colpo solo.

    Restituisce un dizionario con png, misure e avvisi, oppure None se il file
    non contiene un bilancio leggibile. Chi chiama deve mostrare gli avvisi:
    una riga non riconosciuta e' energia che sparisce dal diagramma senza che
    nessuno se ne accorga.
    """
    tabella, avvisi = leggi(sorgente, divisore)
    if tabella is None or tabella.empty:
        return {"png": None, "misure": None, "avvisi": avvisi}
    collegamenti, misure = flussi(tabella, paese, pef)
    if not collegamenti:
        return {"png": None, "misure": None,
                "avvisi": avvisi + ["Il file non contiene consumi diversi da zero."]}
    misure["unita"] = unita
    misure["paese"] = paese
    misure["pef"] = PEF[paese] if pef is None else pef
    return {"png": disegna(collegamenti, comune, unita),
            "misure": misure, "avvisi": avvisi}
