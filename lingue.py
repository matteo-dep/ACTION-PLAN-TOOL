"""Lingua dei contenuti dell'Action Plan.

La chiave di traduzione e' il testo italiano stesso: niente sigle da inventare
e da tenere allineate, e il sorgente resta leggibile a chi lo mantiene, che
legge italiano. Una voce mancante ricade sull'italiano, perche' un Action Plan
con una frase non tradotta si legge, uno che va in errore no.

Le traduzioni stanno in testi_<lingua>.py come un unico dizionario TESTI.
"""

import importlib

LINGUA = "it"
_DIZIONARIO = {}


def imposta_lingua(codice):
    """Fissa la lingua dei contenuti. Codici ammessi: it, sl."""
    global LINGUA, _DIZIONARIO
    codice = (codice or "it").lower()
    if codice == LINGUA and (_DIZIONARIO or codice == "it"):
        return LINGUA
    if codice == "it":
        LINGUA, _DIZIONARIO = "it", {}
        return LINGUA
    try:
        modulo = importlib.import_module(f"testi_{codice}")
        _DIZIONARIO = getattr(modulo, "TESTI", {})
    except ImportError:
        # Nessun catalogo per quella lingua: la lingua si imposta lo stesso,
        # con il dizionario vuoto. Serve alla traduzione incrementale: i
        # modelli .md gia' tradotti vengono usati anche prima che esista il
        # catalogo delle stringhe, e ogni voce mancante ricade sull'italiano.
        _DIZIONARIO = {}
    LINGUA = codice
    return LINGUA


def tr(testo):
    """Il testo nella lingua corrente; la chiave e' l'originale italiano."""
    if LINGUA == "it":
        return testo
    return _DIZIONARIO.get(testo, testo)


def mancanti(chiavi):
    """Le chiavi senza traduzione nella lingua corrente, per il collaudo."""
    if LINGUA == "it":
        return []
    return [k for k in chiavi if k not in _DIZIONARIO]


def copertura():
    """Quante voci ha il catalogo della lingua corrente, per la diagnostica."""
    return len(_DIZIONARIO)
