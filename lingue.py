"""Lingua dei contenuti dell'Action Plan.

La chiave di traduzione e' il testo italiano stesso: niente sigle da inventare
e da tenere allineate, e il sorgente resta leggibile a chi lo mantiene, che
legge italiano. Una voce mancante ricade sull'italiano, perche' un Action Plan
con una frase non tradotta si legge, uno che va in errore no.

Le traduzioni stanno in testi_<lingua>.py come un unico dizionario TESTI.
"""

import importlib
import sys

LINGUA = "it"
_DIZIONARIO = {}

# I moduli che costruiscono costanti di testo al momento dell'import: tabelle,
# elenchi di obiettivi, testi predefiniti. Quelle costanti chiamano tr() una
# volta sola, quando il modulo viene caricato, e da li' in poi restano nella
# lingua di quel momento. In uno script monouso non si nota; nell'app, dove il
# modulo resta in memoria fra un rerun e l'altro, significa che cambiare lingua
# nella barra laterale non cambierebbe quelle righe. Al cambio di lingua i
# moduli registrati vengono quindi ricaricati. La ricerca passa da sys.modules e
# non da un import diretto, altrimenti si creerebbe una dipendenza circolare.
_DA_RICARICARE = ("ateco", "sankey", "contenuti")


def _ricarica():
    for nome in _DA_RICARICARE:
        modulo = sys.modules.get(nome)
        if modulo is not None:
            importlib.reload(modulo)


def imposta_lingua(codice):
    """Fissa la lingua dei contenuti. Codici ammessi: it, sl."""
    global LINGUA, _DIZIONARIO
    codice = (codice or "it").lower()
    if codice == LINGUA and (_DIZIONARIO or codice == "it"):
        return LINGUA
    if codice == "it":
        LINGUA, _DIZIONARIO = "it", {}
        _ricarica()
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
    _ricarica()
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
