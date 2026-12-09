"""
H2READY Toolkit - base di conoscenza ATECO.

Associa a ogni codice ATECO il processo produttivo, la temperatura di esercizio,
il ruolo che l'idrogeno può avere e il verdetto termodinamico.

Il verdetto segue la gerarchia H2READY:
  FEEDSTOCK   l'idrogeno è materia prima chimica, l'elettricità non lo sostituisce
  ALTA_TEMP   calore di processo oltre gli 800 °C, elettrificazione difficile
  MARGINALE   temperature medie, l'elettrificazione diretta è quasi sempre migliore
  ELETTRIFICA bassa temperatura, l'idrogeno sarebbe uno spreco di energia primaria

Per aggiungere un settore basta inserire una riga in ATECO: la ricerca avviene
per prefisso, quindi "24.10" copre 24.10.00, 24.10.10 e così via.

`peso` è usato solo per ripartire in modo indicativo un fabbisogno aggregato fra
più aziende quando il dato per singola impresa non è disponibile.

La scala è deliberatamente asimmetrica, perché lo è la realtà industriale: fra chi
impiega l'idrogeno come materia prima e chi lo brucia per scaldare un forno corre
un divario di due ordini di grandezza. Un'acciaieria primaria convertita al ciclo
DRI richiede intorno alle 200.000 tonnellate di idrogeno all'anno, una raffineria
o un impianto petrolchimico circa 30.000, mentre una vetreria medio-grande che
converte interamente i propri forni si ferma attorno alle 1.300. Ripartire un
totale con pesi simili fra loro attribuirebbe alla vetreria una quota decine di
volte superiore a quella reale.

`giorni` indica i giorni di esercizio annui del settore: l'industria di processo
lavora in continuo, la manifattura leggera no.
"""

from lingue import tr

FEEDSTOCK = tr("Feedstock chimico")
ALTA_TEMP = tr("Calore ad alta temperatura")
MARGINALE = tr("Marginale")
ELETTRIFICA = tr("Elettrificazione diretta")

# -----------------------------------------------------------------------------
# FAMIGLIE PROVENIENTI DAL TOOL 2.1
# Il Tool 2.1 classifica ogni azienda in una "family" tenendo conto sia del codice
# sia della descrizione del processo (per esempio distingue un'acciaieria DRI da
# un forno elettrico ad arco). Quando il foglio riporta quel dato in
# T21_FAMIGLIE_AZIENDE, l'Action Plan lo usa così com'è invece di riclassificare:
# è il 2.1 la fonte di verità, questo modulo resta la rete di sicurezza.
# -----------------------------------------------------------------------------

FAMIGLIE = {
    "feedstock": (FEEDSTOCK,
                  tr("L'idrogeno entra come materia prima chimica, nella sintesi "
                  "dell'ammoniaca o nell'idrotrattamento di raffineria: serve alla "
                  "reazione, non al calore, e nessuna alternativa elettrica può "
                  "sostituirlo.")),
    "dri": (FEEDSTOCK,
            tr("Nella riduzione diretta del minerale di ferro l'idrogeno sostituisce il "
            "carbonio come agente riducente, lasciando acqua al posto della CO2: è la "
            "via principale per l'acciaio primario a zero emissioni.")),
    "glass": (ALTA_TEMP,
              tr("I forni fusori del vetro lavorano in continuo attorno ai 1.500 °C: oltre "
              "una certa taglia l'elettrificazione totale è limitata dalla durata degli "
              "elettrodi e dalla densità di potenza.")),
    "calcination": (MARGINALE,
                    tr("La calcinazione di cemento, calce e refrattari può usare idrogeno, "
                    "ma compete con biometano e combustibili solidi secondari; inoltre "
                    "gran parte delle emissioni è di processo e non si elimina cambiando "
                    "il solo combustibile.")),
    "heattreat": (MARGINALE,
                  tr("Trattamenti termici e rivestimenti metallici stanno fra i 500 e i "
                  "1.200 °C: forni a induzione o a resistenza sono spesso più efficienti, "
                  "e l'idrogeno si giustifica dove serve un'atmosfera chimica specifica.")),
    "borderline": (MARGINALE,
                   tr("Processo termico a media temperatura in un settore non prioritario: "
                   "va verificato caso per caso, ma di norma l'elettrificazione diretta "
                   "resta preferibile.")),
    "cracking": (ELETTRIFICA,
                 tr("Lo steam cracking genera idrogeno come sottoprodotto: non è un "
                 "fabbisogno da pianificare ed è escluso dalle quote RED III.")),
    "smr": (ELETTRIFICA,
            tr("Lo steam methane reforming produce idrogeno grigio: non è un consumatore da "
            "convertire, ma un impianto da sostituire con l'elettrolisi.")),
    "byproduct": (ELETTRIFICA,
                  tr("Qui l'idrogeno è un sottoprodotto industriale, spesso già recuperato "
                  "in loco e non computabile ai fini delle quote RED III.")),
    "energy_waste": (ELETTRIFICA,
                     tr("Vapore, generazione elettrica, edilizia e data center richiedono "
                     "calore a bassa temperatura o sola elettricità: bruciare idrogeno "
                     "qui è uno spreco termodinamico.")),
    "none": (ELETTRIFICA,
             tr("Codice non prioritario o processo a bassa temperatura facilmente "
             "elettrificabile.")),
}


def da_famiglia(famiglia):
    """Traduce la family del Tool 2.1 in (verdetto, descrizione). None se ignota."""
    if not famiglia:
        return None
    return FAMIGLIE.get(str(famiglia).strip().lower())


VERDETTI = {
    FEEDSTOCK: tr("**Idoneo** - l'idrogeno entra nella reazione chimica: nessuna "
               "alternativa elettrica è possibile."),
    ALTA_TEMP: tr("**Idoneo** - il calore richiesto supera i limiti pratici "
               "dell'elettrificazione diretta."),
    MARGINALE: tr("**Da verificare** - le temperature in gioco sono aggredibili anche "
               "per via elettrica: l'idrogeno va giustificato caso per caso."),
    ELETTRIFICA: tr("**Non prioritario** - il fabbisogno termico è a bassa temperatura, "
                 "dove pompe di calore e resistenze sono nettamente più efficienti."),
}

# (prefisso, settore, processo, temperatura, categoria, peso, giorni di esercizio)
ATECO = [
    # --- Siderurgia e metallurgia
    ("24.10", tr("Siderurgia primaria"),
     tr("riduzione del minerale di ferro; l'idrogeno sostituisce il carbone come agente "
     "riducente nel processo DRI"),
     "1.100-1.500 °C", FEEDSTOCK, 150.0, 350),
    ("24.20", tr("Tubi e profilati in acciaio"),
     tr("riscaldo dei semilavorati e trattamenti termici in forno"),
     "900-1.250 °C", ALTA_TEMP, 4.0, 330),
    ("24.3", tr("Prima trasformazione dell'acciaio"),
     tr("ricottura e zincatura a caldo, con forni a fiamma diretta"),
     "700-1.100 °C", ALTA_TEMP, 3.0, 330),
    ("24.42", tr("Produzione di alluminio"),
     tr("fusione e mantenimento del bagno metallico"),
     "700-960 °C", ALTA_TEMP, 4.0, 340),
    ("24.4", tr("Metallurgia dei metalli non ferrosi"),
     tr("fusione e affinazione di rame, piombo, zinco e leghe"),
     "700-1.200 °C", ALTA_TEMP, 4.0, 340),
    ("24.5", tr("Fonderie"),
     tr("fusione di ghisa, acciaio o leghe leggere in forno"),
     "700-1.500 °C", ALTA_TEMP, 4.0, 300),

    # --- Chimica e raffinazione
    ("19.20", tr("Raffinazione del petrolio"),
     tr("idrotrattamento e desolforazione, dove l'idrogeno è reagente di processo"),
     "300-400 °C", FEEDSTOCK, 100.0, 350),
    ("20.11", tr("Gas industriali"),
     tr("produzione e liquefazione di gas tecnici, fra cui l'idrogeno stesso"),
     "processo", FEEDSTOCK, 60.0, 350),
    ("20.15", tr("Fertilizzanti e composti azotati"),
     tr("sintesi dell'ammoniaca: l'idrogeno è il reagente principale del processo "
     "Haber-Bosch"),
     "400-500 °C", FEEDSTOCK, 100.0, 350),
    ("20.14", tr("Chimica organica di base"),
     tr("sintesi di metanolo e intermedi organici a partire da gas di sintesi"),
     "200-400 °C", FEEDSTOCK, 80.0, 350),
    ("20.1", tr("Chimica di base"),
     tr("processi di sintesi che impiegano idrogeno come reagente o come vettore termico"),
     "200-500 °C", FEEDSTOCK, 50.0, 350),
    ("20.5", tr("Altri prodotti chimici"),
     tr("idrogenazione di oli e grassi e sintesi di specialità chimiche"),
     "150-250 °C", MARGINALE, 6.0, 330),
    ("21.", tr("Farmaceutica"),
     tr("idrogenazione catalitica nella sintesi di principi attivi"),
     "100-250 °C", MARGINALE, 4.0, 330),

    # --- Minerali non metalliferi
    ("23.11", tr("Vetro piano"),
     tr("forno fusorio a bacino in esercizio continuo"),
     "1.500-1.600 °C", ALTA_TEMP, 5.0, 350),
    ("23.13", tr("Vetro cavo"),
     tr("fusione della miscela vetrificabile e condizionamento del vetro fuso"),
     "1.400-1.550 °C", ALTA_TEMP, 5.0, 350),
    ("23.1", tr("Industria del vetro"),
     tr("fusione in forno con fiamma diretta sul bagno di vetro"),
     "1.400-1.600 °C", ALTA_TEMP, 5.0, 350),
    ("23.20", tr("Materiali refrattari"),
     tr("cottura di prodotti refrattari in forno a tunnel"),
     "1.300-1.700 °C", ALTA_TEMP, 3.0, 340),
    ("23.3", tr("Laterizi e materiali per l'edilizia"),
     tr("essiccazione e cottura di laterizi in forno continuo"),
     "900-1.100 °C", ALTA_TEMP, 3.0, 330),
    ("23.4", tr("Ceramica e porcellana"),
     tr("cottura di prodotti ceramici e smaltatura"),
     "1.000-1.250 °C", ALTA_TEMP, 3.0, 330),
    ("23.51", tr("Cemento"),
     tr("calcinazione del clinker in forno rotativo; resta la quota di CO2 di processo, "
     "che l'idrogeno non elimina"),
     "1.400-1.500 °C", ALTA_TEMP, 3.0, 340),
    ("23.52", tr("Calce e gesso"),
     tr("calcinazione del carbonato di calcio in forno verticale o rotativo"),
     "900-1.100 °C", ALTA_TEMP, 3.0, 340),

    # --- Carta, legno, tessile, alimentare
    ("17.1", tr("Pasta-carta e cartiere"),
     tr("produzione di vapore di processo e essiccazione del foglio"),
     "150-250 °C", MARGINALE, 4.0, 340),
    ("17.2", tr("Articoli di carta e cartone"),
     tr("essiccazione e trasformazione, con calore a media temperatura"),
     "100-200 °C", ELETTRIFICA, 1.0, 300),
    ("13.", tr("Industria tessile"),
     tr("tintura, finissaggio e essiccazione con vapore"),
     "100-200 °C", ELETTRIFICA, 1.0, 300),
    ("16.", tr("Industria del legno"),
     tr("essiccazione del legname in cella"),
     "60-120 °C", ELETTRIFICA, 0.6, 250),
    ("10.", tr("Industria alimentare"),
     tr("cottura, pastorizzazione ed essiccazione"),
     "80-180 °C", ELETTRIFICA, 0.8, 300),
    ("11.", tr("Industria delle bevande"),
     tr("processi di cottura e sterilizzazione"),
     "80-150 °C", ELETTRIFICA, 0.8, 300),

    # --- Meccanica e trasformazione
    ("25.6", tr("Trattamento e rivestimento dei metalli"),
     tr("trattamenti termici in atmosfera controllata, dove l'idrogeno è già impiegato "
     "come gas di processo"),
     "700-1.100 °C", FEEDSTOCK, 8.0, 330),
    ("25.", tr("Prodotti in metallo"),
     tr("lavorazioni meccaniche con fabbisogno termico limitato"),
     "variabile", MARGINALE, 1.5, 250),
    ("28.", tr("Fabbricazione di macchinari"),
     tr("assemblaggio e lavorazioni a freddo"),
     "ambiente", ELETTRIFICA, 0.5, 250),
    ("22.", tr("Gomma e materie plastiche"),
     tr("estrusione e stampaggio con riscaldamento elettrico prevalente"),
     "150-300 °C", ELETTRIFICA, 0.8, 300),

    # --- Servizi e logistica
    ("49.4", tr("Trasporto merci su strada"),
     tr("trazione di mezzi pesanti su lunga percorrenza"),
     "n.a.", ALTA_TEMP, 5.0, 300),
    ("52.", tr("Magazzinaggio e logistica"),
     tr("movimentazione con carrelli elevatori a ciclo continuo"),
     "n.a.", MARGINALE, 1.5, 300),
    ("35.", tr("Fornitura di energia"),
     tr("generazione elettrica di bilanciamento e accumulo stagionale"),
     "n.a.", MARGINALE, 2.0, 340),
    ("38.", tr("Trattamento dei rifiuti"),
     tr("termovalorizzazione e trattamento con recupero energetico"),
     "800-1.100 °C", MARGINALE, 2.0, 340),
]


def normalizza(codice) -> str:
    """'24.10.00' / '241000' / '24,10' -> '24.10.00' con separatori uniformi."""
    if codice is None:
        return ""
    testo = str(codice).strip().replace(",", ".").replace(" ", "")
    if not testo:
        return ""
    if "." not in testo and testo.isdigit() and len(testo) > 2:
        testo = testo[:2] + "." + testo[2:]
    return testo


def cerca(codice):
    """Restituisce (settore, processo, temperatura, categoria, peso, giorni) o None."""
    testo = normalizza(codice)
    if not testo:
        return None
    migliore = None
    for voce in ATECO:
        prefisso = voce[0]
        if testo.startswith(prefisso):
            if migliore is None or len(prefisso) > len(migliore[0]):
                migliore = voce
    if migliore is None:
        return None
    return migliore[1:]


def descrizione(codice) -> str:
    """Frase pronta da mettere in tabella."""
    trovato = cerca(codice)
    if not trovato:
        return tr("Processo non classificato: verificare il codice ATECO.")
    settore, processo, temperatura = trovato[0], trovato[1], trovato[2]
    if temperatura in ("n.a.", "processo", "ambiente", "variabile"):
        return f"{settore}: {processo}."
    return f"{settore}: {processo} ({temperatura})."


def verdetto(codice) -> str:
    trovato = cerca(codice)
    if not trovato:
        return tr("Da classificare")
    return trovato[3]


def peso(codice) -> float:
    trovato = cerca(codice)
    return trovato[4] if trovato else 1.0


def giorni_esercizio(codice) -> int:
    """Giorni di lavoro annui del settore: l'industria di processo non si ferma."""
    trovato = cerca(codice)
    return trovato[5] if trovato and len(trovato) > 5 else 300
