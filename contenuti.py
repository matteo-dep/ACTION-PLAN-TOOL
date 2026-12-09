"""
H2READY Toolkit - configurazione dei dati e generazione dei testi.

Questo è il file da modificare per lavorare sui CONTENUTI:
mappatura delle colonne, etichette, testi dei percorsi e dell'analisi incrociata.
"""

import math
import os
import re
import unicodedata

import pandas as pd

import lingue
from lingue import tr

import ateco as AT

# =============================================================================
# COLONNE CHIAVE
# =============================================================================

COL_ID = "ID_ISTAT"
COL_NOME = "NOME_COMUNE"
COL_MATURITA = "T11_LIVELLO_MATURITA"
COL_SCORE = {"A": "T12_SCORE_A", "B": "T12_SCORE_B", "C": "T12_SCORE_C"}

SOGLIE_MATURITA = [(5, 8, "L1"), (9, 14, "L2"), (15, 999, "L3")]
SOGLIA_MINIMA = 5

# La lettera dominante entra sempre; le altre entrano se raggiungono almeno
# QUOTA_SECONDARIA del punteggio massimo.
QUOTA_SECONDARIA = 0.80
PUNTEGGIO_MINIMO = 0.0

NOMI_PROFILO = {
    "A": tr("Consumo - la domanda locale traina la transizione"),
    "B": tr("Produzione - il territorio può generare idrogeno rinnovabile"),
    "C": tr("Transito - il Comune si colloca su direttrici logistiche rilevanti"),
}

# -----------------------------------------------------------------------------
# PARAMETRI DI RIFERIMENTO DEL PERCORSO A
# Fonte: "Modelli di Business per l'utilizzo dell'H2 e lo sviluppo della Filiera
# in Italia" (2024) e "Camion a idrogeno" (Roland Berger, 2021).
# Sono i valori su cui si tarano i giudizi qualitativi: modificarli qui.
# -----------------------------------------------------------------------------

# --- Soglie sulla domanda complessiva (processo + mobilità) ------------------
# Flotta minima ritenuta sostenibile: 10 mezzi pesanti x 26 kg/giorno x 300
# giorni, cioè circa 78 t/anno. È il riferimento per un progetto autonomo.
SOGLIA_MASSA_CRITICA_TON = 78.0
# Sotto questa soglia la domanda è troppo frammentata per un progetto autonomo
SOGLIA_DOMANDA_MINIMA_TON = 25.0

# --- Soglie sulla sola mobilità ---------------------------------------------
# Una flotta comunale non si misura con il metro del trasporto pesante: uno
# scuolabus percorre 80-100 km al giorno per circa 190 giorni di servizio, un
# camion a lungo raggio molti di più per 300 giorni. Le soglie qui sotto non
# derivano dal numero di mezzi ma dal minimo tecnico di erogazione, che è ciò
# che davvero determina la fattibilità del rifornimento.
#   30 t/anno = 100 kg/giorno: minimo per una stazione dedicata, anche piccola
#    8 t/anno =  27 kg/giorno: un solo mezzo pesante in servizio continuo
SOGLIA_MOBILITA_AUTONOMA_TON = 30.0
SOGLIA_MOBILITA_MINIMA_TON = 8.0

CONSUMO_BUS_KG_GIORNO = 26.0        # bus urbano da 12 m, 250 km/giorno

# I giorni di esercizio cambiano radicalmente da un'utenza all'altra: usarne uno
# solo sovrastima le scuole del 60% e sottostima l'industria continua del 15%.
GIORNI_OPERATIVI = 300              # trasporto pubblico e flotte comunali
GIORNI_INDUSTRIA_CONTINUA = 340     # vetro, acciaio, raffinazione: ciclo continuo
GIORNI_SCUOLE = 190                 # riscaldamento scolastico in zona climatica E/F
GIORNI_LOGISTICA = 250              # magazzini e movimentazione
EFFICIENZA_H2_KM_KG = 11.4          # mezzo pesante stradale
EFFICIENZA_DIESEL_KM_LITRO = 3.5    # mezzo pesante stradale
EMISSIONI_DIESEL_KG_LITRO = 2.7     # kgCO2 per litro di gasolio

# 1 kg di H2 sostituisce EFFICIENZA_H2_KM_KG / EFFICIENZA_DIESEL_KM_LITRO litri
LITRI_DIESEL_PER_KG_H2 = EFFICIENZA_H2_KM_KG / EFFICIENZA_DIESEL_KM_LITRO
CO2_DIESEL_SOSTITUITO_KG_KG_H2 = LITRI_DIESEL_PER_KG_H2 * EMISSIONI_DIESEL_KG_LITRO

# --- Riferimenti per la domanda di PROCESSO ---------------------------------
# L'idrogeno impiegato in un forno fusorio o come materia prima non sostituisce
# gasolio e non alimenta autobus: tradurlo in litri di gasolio e in mezzi era
# aritmeticamente coerente ma concettualmente sbagliato, e in sala lo si nota.
# Il termine di confronto corretto e' il metano per il calore di processo e
# l'idrogeno grigio da reforming per gli usi come materia prima.
PCI_METANO_KWH_SM3 = 9.59            # potere calorifico inferiore del gas naturale
EMISSIONI_METANO_KG_CO2_SM3 = 1.98   # combustione, fattore ISPRA
# Idrogeno grigio da steam methane reforming: e' cio' che un'industria usa oggi
# quando le serve la molecola, ed e' la baseline degli obblighi RED III.
EMISSIONI_H2_GRIGIO_KG_CO2_KG = 9.5

# A pari energia utile, 1 kg di H2 (33,3 kWh) sostituisce questi Sm3 di metano
SM3_METANO_PER_KG_H2 = 33.3 / PCI_METANO_KWH_SM3
CO2_METANO_SOSTITUITO_KG_KG_H2 = SM3_METANO_PER_KG_H2 * EMISSIONI_METANO_KG_CO2_SM3

# --- Emissioni dell'idrogeno prodotto ---------------------------------------
# Un chilogrammo di idrogeno non è mai a zero emissioni: dipende da come viene
# prodotto. Con elettricità di rete non certificata servono circa 55 kWh, che
# alle emissioni medie del sistema elettrico italiano valgono più di 14 kg di
# CO2 — peggio dell'idrogeno grigio da metano. Solo la quota certificata RFNBO
# rientra nella soglia europea.
FATTORE_RETE_KG_CO2_KWH = 0.26        # mix elettrico nazionale
SOGLIA_RFNBO_KG_CO2_KG_H2 = 3.38      # limite RED III per l'idrogeno rinnovabile


def emissioni_h2(quota_rfnbo_perc=None) -> float:
    """kg di CO2 per kg di idrogeno prodotto, secondo la quota certificata.

    Se la quota non è nota si assume il caso peggiore, cioè produzione da rete
    non certificata: è la sola ipotesi prudente quando manca il dato.
    """
    quota = (quota_rfnbo_perc or 0.0) / 100.0
    quota = min(max(quota, 0.0), 1.0)
    da_rete = FATTORE_RETE_KG_CO2_KWH * CONSUMO_ELETTROLISI_KWH_KG
    return quota * SOGLIA_RFNBO_KG_CO2_KG_H2 + (1 - quota) * da_rete


def co2_evitata_kg_per_kg_h2(riga=None) -> float:
    """Emissioni realmente evitate sostituendo gasolio con idrogeno.

    È la differenza fra ciò che si smette di emettere e ciò che si emette per
    produrre l'idrogeno: può essere negativa, e in quel caso la sostituzione
    peggiora il bilancio invece di migliorarlo.
    """
    quota = numero(riga.get("T26_QUOTA_RFNBO_PERC")) if riga is not None else None
    return CO2_DIESEL_SOSTITUITO_KG_KG_H2 - emissioni_h2(quota)

# Reality check: quanta energia e quanto suolo serve per produrre l'idrogeno
CONSUMO_ELETTROLISI_KWH_KG = 55.0   # consumo specifico di sistema,
                                    # elettrolisi piu' ausiliari e compressione
RESA_PV_KWH_KWP = 1200.0            # producibilità media in Friuli Venezia Giulia
                                    # valore unico condiviso con i tool 2.4 e 2.6
SUPERFICIE_PV_HA_MWP = 1.3          # fotovoltaico a terra
SUPERFICIE_CAMPO_CALCIO_MQ = 7140.0



# --- Parametri del confronto termico (Tool 2.4) -----------------------------
# Servono a mettere a confronto, sulla stessa unità di energia utile, la caldaia
# a idrogeno e la pompa di calore. Sono valori d'uso corrente, dichiarati nel
# documento perché il risultato dipende quasi solo da questi tre numeri.
PCI_H2_KWH_KG = 33.3             # potere calorifico inferiore dell'idrogeno
RENDIMENTO_CALDAIA_H2 = 0.90     # caldaia a condensazione alimentata a idrogeno
# Il coefficiente di prestazione di una pompa di calore ad aria dipende dal clima:
# in pianura la media stagionale si attesta attorno a 3,5, ma in zona climatica F
# con temperature di progetto sotto i -5 °C scende a 2,0-2,2. La differenza non
# cambia il confronto con l'idrogeno, ma cambia molto il picco di carico che la
# rete elettrica locale deve reggere nelle giornate più fredde.
COP_POMPA_CALORE = 3.5           # media stagionale in pianura
COP_POMPA_CALORE_MONTAGNA = 2.2  # zona climatica F, giornate di progetto

# =============================================================================
# STRUTTURA DEL PASSO 2
# =============================================================================

PERCORSI = [
    {
        "codice": "A",
        "titolo": tr("Percorso A - Domanda di idrogeno"),
        "blocchi": [
        ],
    },
    {
        "codice": "B",
        "titolo": tr("Percorso B - Offerta e produzione"),
        "blocchi": [
            (tr("Altri parametri di produzione"), [
                "T26_ZONA", "T26_TARGET_H2_TON", "T26_CO2_EVITATA_TON_ANNO",
                "T26B_SUP_TETTI_M2", "T26B_SUP_CAPANNONI_M2"]),
        ],
    },
    {
        "codice": "C",
        "titolo": tr("Percorso C - Transito e rifornimento"),
        "blocchi": [
        ],
    },
]

ESCLUSE = {"T11_MAIL", COL_ID, COL_NOME, COL_MATURITA,
           "T12_SCORE_A", "T12_SCORE_B", "T12_SCORE_C",
           "T21_N_AZIENDE_IDONEE", "T21_NOMI_AZIENDE", "T21_FABBISOGNO_H2_TON_ANNO",
           "T21_ATECO_AZIENDE", "T21_FABBISOGNI_AZIENDE", "T21_FAMIGLIE_AZIENDE",
           "T22_N_VEICOLI_ANALIZZATI", "T22_ESITO_PREVALENTE", "T22_BEV_FATTIBILE",
           "T22_FABBISOGNO_H2_TON_ANNO", "T22_FABBISOGNO_ELETTRICO_MWH_ANNO",
           "T22_ENERGIA_ELETTROLISI_MWH_ANNO", "T22_DELTA_TCO_EURO",
           "T22_EMISSIONI_EVITATE_TCO2",
           "T12_FLAG_DEPURATORI", "T25_AERAZIONE_KWH_ANNO",
           "T25_POD_TERRA", "T25_POD_TETTI_CIV", "T25_POD_TETTI_IND",
           "T24_FABBISOGNO_TERMICO_KWH_ANNO", "T24_SOLUZIONE_OTTIMALE",
           "T24_SOLUZIONE_PIU_PULITA", "T24_EMISSIONI_EVITATE_KGCO2_ANNO",
           "T25_FER_INSTALLATA_MW", "T25_SAU_OCCUPATA_PERC", "T25_PIPELINE_ISTANZE",
           "T25_PROGETTI_AUTORIZZATI", "T25_FLAG_CONTESTAZIONI",
           "T25_SUP_BROWNFIELD_MQ", "T25_SUP_TETTI_IND_MQ", "T25_SUP_TETTI_CIV_MQ",
           "T25_SUP_INCOLTE_MQ", "T25_SUP_SAU_MQ", "T25_SUP_SERVITU_MQ",
           "T25_DISTANZA_CABINA_PRIMARIA_KM", "T25_CAPACITA_RESIDUA_MW",
           "T25_ENTRO_5KM_DORSALE", "T25_SUP_PUBBLICA_MQ", "T25_PROGRAMMABILI_MW",
           "T26_MODALITA", "T26_PV_TERRA_MW", "T26_PV_TETTI_MW", "T26_PV_CAPANNONI_MW",
           "T26_EOLICO_MW", "T26_TAGLIA_FER_INSTALLATA_MW",
           "T26_TAGLIA_ELETTROLIZZATORE_MW", "T26_CAPACITA_BESS_MWH",
           "T26_PRODUZIONE_H2_TON_ANNO", "T26_QUOTA_RFNBO_PERC", "T26_CURTAILMENT_PERC",
           "T26_COPERTURA_PERC", "T26_CAPEX_CONNESSIONI_EURO", "T26_CAPEX_TOTALE_MLN",
           "T26_LCOH_EURO_KG", "T26_PAYBACK_ANNI", "T26B_SUP_TERRA_HA",
           "T27_TGM_CAMION", "T27_DISTANZA_SNAM_KM", "T27_SCORE_C1", "T27_SCORE_C2",
           "T27_SCORE_C3", "T27_SCORE_GOV", "T27_FLAG_AREE_700BAR",
           "T27_FLAG_AFIR_GAP", "T27_FLAG_HUB_MERCI", "T27_FLAG_SINERGIA_HTA",
           "T27_FLAG_ACCORDI_FILIERA", "T27_FLAG_PUMS",
           "T28_CAPACITA_KG_GIORNO", "T28_TAGLIA_HRS", "T28_STRATEGIA_SUPPLY",
           "T28_POTENZA_COMPRESSORE_KW", "T28_AREA_MINIMA_MQ",
           "T28_CAPEX_COMPLESSIVO_EURO", "T28_BREAK_EVEN_EURO_KG",
           "T28_CONFIGURAZIONE", "T28_N_DISPENSER", "T28_ORIZZONTE",
           "T28_QUOTA_FCEV_PERC",
           # Colonne già discusse per esteso in altre sezioni: comparivano una
           # seconda volta in "Altri dati disponibili", a volte in un'altra unità
           # di misura, e il lettore trovava due numeri diversi per la stessa cosa
           # (7,25 ha nella tabella delle superfici e 72.500 m² qui sotto).
           "T25_AREE_IDONEE_MQ", "T25_FLAG_EOLICO_IDONEO",
           "T25_PV_TERRA_INSTALLATO_MW", "T25_FLAG_DISPACCIAMENTO"}

# Colonne di servizio del foglio: codici POD, identificativi, timestamp. Non
# sono dati di piano e non vanno stampate: comparivano come "Pod terra 45.0".
PREFISSI_TECNICI = ("_POD", "POD_", "_UUID", "_TIMESTAMP", "_SUBMISSION",
                    "_RESPONSE", "_ROW", "_NOTE_INTERNE")


def colonna_di_servizio(colonna: str) -> bool:
    """Vero per le colonne che il foglio usa per sé e che non vanno in tabella."""
    up = str(colonna).upper()
    return any(p in up for p in PREFISSI_TECNICI)


# Colonne di governance: escluse dalla tabella "Altri dati disponibili" perche'
# entrano gia' nel testo, o perche' non le legge piu' nessuno e non devono
# ricomparire da una porta di servizio.
#   T12_FLAG_HYDROGEN_VALLEY arrivava dal 2.3, chiuso: la domanda 17 del 1.2
#     sulla NAHV copre lo stesso ruolo con copertura migliore.
#   T12_FLAG_PIANIFICAZIONE arrivava dalla domanda sul PAESC, tolta dal 1.2 il
#     4 agosto 2026 in entrambe le lingue. Le due colonne conservano i dati
#     storici dei Comuni che avevano risposto prima.
FLAG_GOVERNANCE = ["T12_FLAG_PIANIFICAZIONE", "T12_FLAG_NAHV",
                   "T12_FLAG_JOINT_PROCUREMENT", "T12_FLAG_HYDROGEN_VALLEY"]

# =============================================================================
# FORMATTAZIONE AUTOMATICA
# =============================================================================

SUFFISSI = [
    ("_KGCO2_ANNO", ("num", "kgCO2/anno")),
    ("_TON_ANNO", ("num", "t/anno")),
    ("_LITRI_ANNO", ("num", "litri/anno")),
    ("_MWH_ANNO", ("num", "MWh/anno")),
    ("_KWH_ANNO", ("num", "kWh/anno")),
    ("_EURO_KG", ("num", "Euro/kg")),
    ("_KG_GIORNO", ("num", "kg/giorno")),
    ("_CABINA_PRIMARIA_KM", ("num", "km")),
    ("_TCO2", ("num", "tCO2")),
    ("_EURO", ("eur", "")),
    ("_MLN", ("num", tr("mln Euro"))),
    ("_PERC", ("pct", "")),
    ("_ANNI", ("num", "anni")),
    ("_MWH", ("num", "MWh")),
    ("_MW", ("num", "MW")),
    ("_KWH", ("num", "kWh")),
    ("_KW", ("num", "kW")),
    ("_KM", ("num", "km")),
    ("_MQ", ("num", "m\u00b2")),
    ("_M2", ("num", "m\u00b2")),
    ("_HA", ("num", "ha")),
    ("_TON", ("num", "t")),
]

ETICHETTE = {
    "T21_N_AZIENDE_IDONEE": tr("Aziende idonee individuate"),
    "T21_NOMI_AZIENDE": tr("Aziende individuate"),
    "T21_FABBISOGNO_H2_TON_ANNO": tr("Fabbisogno H2 del comparto produttivo"),
    "T22_N_VEICOLI_ANALIZZATI": tr("Veicoli analizzati"),
    "T22_ESITO_PREVALENTE": tr("Esito prevalente dell'analisi"),
    "T22_BEV_FATTIBILE": tr("Alternativa elettrica a batteria praticabile"),
    "T22_FABBISOGNO_H2_TON_ANNO": tr("Fabbisogno H2 della flotta"),
    "T22_FABBISOGNO_ELETTRICO_MWH_ANNO": tr("Fabbisogno elettrico equivalente"),
    "T22_ENERGIA_ELETTROLISI_MWH_ANNO": tr("Energia richiesta dall'elettrolisi"),
    "T22_DELTA_TCO_EURO": tr("Differenziale di costo totale di possesso"),
    "T22_EMISSIONI_EVITATE_TCO2": tr("Emissioni evitate"),
    "T12_FLAG_DEPURATORI": tr("Depuratori o impianti di trattamento rifiuti"),
    "T25_AERAZIONE_KWH_ANNO": tr("Consumo per aerazione depuratori"),
    "T25_POD_TERRA": tr("Punti di immissione sulle aree a terra"),
    "T25_POD_TETTI_CIV": tr("Punti di immissione sulle coperture civili"),
    "T25_POD_TETTI_IND": tr("Punti di immissione sulle coperture industriali"),
    "T24_FABBISOGNO_TERMICO_KWH_ANNO": tr("Fabbisogno termico degli edifici"),
    "T24_SOLUZIONE_OTTIMALE": tr("Soluzione ottimale individuata"),
    "T24_SOLUZIONE_PIU_PULITA": tr("Soluzione a minori emissioni"),
    "T25_FER_INSTALLATA_MW": tr("Rinnovabili già installate"),
    "T25_SAU_OCCUPATA_PERC": tr("Superficie agricola già occupata da impianti"),
    "T25_PIPELINE_ISTANZE": tr("Istanze in corso di istruttoria"),
    "T25_PROGETTI_AUTORIZZATI": tr("Progetti già autorizzati"),
    "T25_FLAG_CONTESTAZIONI": tr("Contenziosi o opposizioni in corso"),
    "T25_AREE_IDONEE_MQ": tr("Aree idonee complessive"),
    "T25_SUP_BROWNFIELD_MQ": tr("Aree dismesse"),
    "T25_SUP_TETTI_IND_MQ": tr("Coperture industriali"),
    "T25_SUP_TETTI_CIV_MQ": tr("Coperture civili"),
    "T25_SUP_INCOLTE_MQ": tr("Superfici incolte"),
    "T25_SUP_SAU_MQ": tr("Superficie agricola utilizzata"),
    "T25_SUP_SERVITU_MQ": tr("Aree gravate da servitù"),
    "T25_DISTANZA_CABINA_PRIMARIA_KM": tr("Distanza dalla cabina primaria"),
    "T25_CAPACITA_RESIDUA_MW": tr("Capacità residua di rete"),
    "T25_ENTRO_5KM_DORSALE": tr("Entro 5 km dalla dorsale"),
    "T26_MODALITA": tr("Modalità di simulazione"),
    "T26_ZONA": tr("Zona di riferimento"),
    "T26_TARGET_H2_TON": tr("Obiettivo di produzione"),
    "T26_PV_TERRA_MW": tr("Fotovoltaico a terra"),
    "T26_PV_TETTI_MW": tr("Fotovoltaico su coperture"),
    "T26_PV_CAPANNONI_MW": tr("Fotovoltaico su capannoni"),
    "T26_EOLICO_MW": tr("Eolico"),
    "T26_TAGLIA_FER_INSTALLATA_MW": tr("Potenza rinnovabile complessiva"),
    "T26_TAGLIA_ELETTROLIZZATORE_MW": tr("Taglia dell'elettrolizzatore"),
    "T26_CAPACITA_BESS_MWH": tr("Accumulo elettrochimico"),
    "T26_PRODUZIONE_H2_TON_ANNO": tr("Produzione di idrogeno"),
    "T26_QUOTA_RFNBO_PERC": tr("Quota conforme RFNBO"),
    "T26_CURTAILMENT_PERC": tr("Energia non utilizzabile"),
    "T26_COPERTURA_PERC": tr("Copertura del fabbisogno"),
    "T26_CAPEX_CONNESSIONI_EURO": tr("Costo delle connessioni"),
    "T26_CAPEX_TOTALE_MLN": tr("Investimento complessivo"),
    "T26_LCOH_EURO_KG": tr("Costo livellato dell'idrogeno (LCOH)"),
    "T26_PAYBACK_ANNI": tr("Tempo di ritorno"),
    "T26_CO2_EVITATA_TON_ANNO": tr("CO2 evitata"),
    "T26B_SUP_TERRA_HA": tr("Suolo agricolo impegnato"),
    "T26B_SUP_TETTI_M2": tr("Coperture impegnate"),
    "T26B_SUP_CAPANNONI_M2": tr("Capannoni impegnati"),
    "T27_TGM_CAMION": tr("Traffico giornaliero medio di mezzi pesanti"),
    "T27_DISTANZA_SNAM_KM": tr("Distanza dalla rete di trasporto gas"),
    "T27_SCORE_C1": tr("Punteggio flussi di traffico"),
    "T27_SCORE_C2": tr("Punteggio infrastrutture"),
    "T27_SCORE_C3": tr("Punteggio contesto"),
    "T27_SCORE_GOV": tr("Punteggio di governance"),
    "T27_FLAG_AREE_700BAR": tr("Aree compatibili con rifornimento a 700 bar"),
    "T28_TAGLIA_HRS": tr("Taglia della stazione"),
    "T28_CONFIGURAZIONE": tr("Configurazione impiantistica"),
    "T28_CAPACITA_KG_GIORNO": tr("Capacità di erogazione"),
    "T28_N_DISPENSER": tr("Erogatori previsti"),
    "T28_STRATEGIA_SUPPLY": tr("Strategia di approvvigionamento"),
    "T28_POTENZA_COMPRESSORE_KW": tr("Potenza di compressione"),
    "T28_AREA_MINIMA_MQ": tr("Area minima richiesta"),
    "T28_CAPEX_COMPLESSIVO_EURO": tr("Investimento complessivo"),
    "T28_BREAK_EVEN_EURO_KG": tr("Prezzo di pareggio alla pompa"),
    "T28_ORIZZONTE": tr("Orizzonte temporale"),
    "T28_QUOTA_FCEV_PERC": tr("Quota di veicoli a celle a combustibile"),
    "T12_FLAG_HYDROGEN_VALLEY": tr("Hydrogen Valley già finanziata nell'area"),
    "T25_SUP_PUBBLICA_MQ": tr("Superfici di proprietà pubblica"),
    "T25_PV_TERRA_INSTALLATO_MW": tr("Fotovoltaico a terra già installato"),
    "T25_PROGRAMMABILI_MW": tr("Fonti programmabili in esercizio"),
    "T25_FLAG_EOLICO_IDONEO": tr("Aree con ventosità adeguata"),
    "T25_FLAG_DISPACCIAMENTO": tr("Interesse ai mercati di dispacciamento"),
    "T27_FLAG_AFIR_GAP": tr("Colma un vuoto della rete AFIR"),
    "T27_FLAG_HUB_MERCI": tr("Hub merci o interporti entro 5 km"),
    "T27_FLAG_SINERGIA_HTA": tr("Sinergia con distretti Hard-to-Abate"),
    "T27_FLAG_ACCORDI_FILIERA": tr("Accordi di filiera già attivi"),
    "T27_FLAG_PUMS": tr("Idrogeno nella pianificazione della mobilità"),
    "T12_FLAG_PIANIFICAZIONE": tr("Idrogeno negli strumenti di pianificazione"),
    "T12_FLAG_NAHV": tr("Adesione alla North Adriatic Hydrogen Valley"),
    "T12_FLAG_JOINT_PROCUREMENT": tr("Disponibilità ad appalti congiunti"),
}



# =============================================================================
# PARAMETRI DEL PERCORSO C
# =============================================================================

# Traffico pesante giornaliero sul nodo. Le soglie servono a distinguere una
# direttrice di attraversamento da una viabilità locale.
TGM_DIRETTRICE = 1000.0       # oltre: nodo di transito vero e proprio
TGM_MINIMO = 200.0            # sotto: il traffico non regge da solo una stazione

# Taglia minima prevista dal regolamento AFIR per le stazioni della rete TEN-T.
CAPACITA_AFIR_KG_GIORNO = 1000.0
DISTANZA_AFIR_KM = 200.0

# Prezzo alla pompa. Il riferimento non è il gasolio ma ciò che un operatore di
# trasporto accetta di pagare a parità di costo chilometrico: con un mezzo a
# celle a combustibile che percorre circa 11,4 km/kg contro 3,5 km/litro del
# diesel, un chilogrammo di idrogeno vale poco più di tre litri di gasolio.
PREZZO_POMPA_SOSTENIBILE = 9.0    # sotto: competitivo con il diesel odierno
PREZZO_POMPA_CRITICO = 14.0       # sopra: fuori mercato senza obblighi normativi


# Punteggi massimi delle quattro dimensioni del questionario 2.7. Servono a
# leggere ogni punteggio come quota del proprio massimo: i valori assoluti non
# sono confrontabili fra loro, perché le scale hanno ampiezze diverse.
SCORE_MAX_C = {"T27_SCORE_C1": 17.0,    # flussi di traffico
               "T27_SCORE_C2": 18.0,    # infrastrutture di supporto
               "T27_SCORE_C3": 11.0,    # contesto territoriale
               "T27_SCORE_GOV": 20.0}   # governance e pianificazione

# Soglie di lettura, espresse in quota del massimo.
QUOTA_SCORE_FORTE = 0.65
QUOTA_SCORE_DEBOLE = 0.35

# Area minima di un lotto per una stazione, dal DM 23/10/2018.
AREA_HRS_ATTENZIONE_MQ = 5000.0

# =============================================================================
# PARAMETRI DEL PERCORSO B
# Soglie di giudizio sulla produzione. Sono valori di riferimento dichiarati:
# cambiarli qui cambia i commenti in tutti i documenti.
# =============================================================================

# Costo livellato dell'idrogeno. Il riferimento non è il costo dell'idrogeno
# grigio da metano (2-3 Euro/kg) ma il prezzo che un utilizzatore accetta di
# pagare per un prodotto conforme RFNBO, oggi fra 6 e 9 Euro/kg in Europa.
LCOH_COMPETITIVO = 6.0        # sotto questa soglia il progetto regge senza aiuti
LCOH_CRITICO = 9.0            # sopra, serve un contributo strutturale

PAYBACK_ACCETTABILE_ANNI = 12.0   # orizzonte compatibile con la finanza pubblica
CURTAILMENT_ACCETTABILE_PERC = 10.0   # energia rinnovabile non utilizzabile
QUOTA_RFNBO_MINIMA_PERC = 90.0        # sotto, l'accesso agli incentivi è a rischio

# Quota delle aree idonee oltre la quale il consumo di suolo diventa un tema
# politico prima che tecnico.
QUOTA_SUOLO_ATTENZIONE_PERC = 30.0

# =============================================================================
# UTILITY
# =============================================================================

def is_vuoto(v) -> bool:
    if v is None:
        return True
    try:
        if pd.isna(v):
            return True
    except (TypeError, ValueError):
        pass
    return str(v).strip().lower() in ("", "nan", "none", "n/a", "-", "na", "null")


def numero(v):
    if is_vuoto(v):
        return None
    if isinstance(v, (int, float)):
        return float(v)
    s = str(v).strip().replace(" ", "").replace("\u00a0", "")
    s = re.sub(r"[^\d,.\-]", "", s)
    if not s:
        return None
    if "," in s and "." in s:
        s = s.replace(".", "").replace(",", ".")
    elif "," in s:
        s = s.replace(",", ".")
    try:
        return float(s)
    except ValueError:
        return None


def formatta_numero(n: float) -> str:
    if abs(n - round(n)) < 1e-9 and abs(n) < 1e15:
        return f"{int(round(n)):,}".replace(",", ".")
    testo = f"{n:,.2f}".replace(",", "@").replace(".", ",").replace("@", ".")
    # Lo zero finale e' rumore e finisce ovunque: "59,50%", "3,50 km/litro",
    # "2,50 MW". Non aggiunge informazione e suggerisce una precisione al
    # centesimo che il dato non ha. Si toglie qui, una volta per tutte.
    return testo[:-1] if testo.endswith("0") else testo


def _forma_articolo(testo: str) -> str:
    """'il' / 'lo' / 'l'' secondo come si legge il numero in italiano."""
    prima = testo[0]
    if prima == "0":                                   # zero
        return "lo"
    if prima == "8" or testo == "1" or testo.startswith("11") \
            or testo.startswith("1,") or testo.startswith("8"):
        return "l'"                                    # otto, uno, undici
    return "il"


def arrotonda(n, cifre=2):
    """Arrotonda a un numero dato di cifre significative."""
    if not n:
        return n
    esponente = math.floor(math.log10(abs(n)))
    passo = 10 ** (esponente - cifre + 1)
    return round(n / passo) * passo


def circa(n, cifre=None) -> str:
    """Il numero come ordine di grandezza, per la prosa.

    I Comuni pilota hanno chiesto all'unanimita' «stime e ordini di grandezza
    idonei a orientare le decisioni strategiche». Il documento rispondeva con
    due decimali su tutto: un LCOH di 11,82 €/kg e' l'uscita di una simulazione
    con un'incertezza larga, e scriverlo cosi' e' una promessa di precisione che
    il modello non puo' mantenere.

    Senza `cifre`, la regola e' calibrata per non contraddire le tabelle, che
    restano a precisione piena: sotto cento si arrotonda a due cifre
    significative (11,82 -> 12), da cento in su all'intero (175 resta 175,
    113,81 diventa 114). Arrotondare 175 a 180 sarebbe peggio del problema di
    partenza, perche' il lettore trova due numeri diversi nella stessa pagina.
    """
    if not n:
        return formatta_numero(n or 0)
    if cifre is not None:
        return formatta_numero(arrotonda(n, cifre))
    if abs(n) < 100:
        return formatta_numero(arrotonda(n, 2))
    return formatta_numero(round(n))


def decimale(n, cifre=1) -> str:
    """Un decimale senza lo zero di troppo: 7,2 e non 7,20."""
    testo = f"{round(float(n), cifre):.{cifre}f}".replace(".", ",")
    return testo.rstrip("0").rstrip(",") if "," in testo else testo


def anno(valore) -> str:
    """Un anno come anno: '2030', non '2030.0'.

    Il foglio restituisce le colonne numeriche come float, e str() di un float
    si porta dietro il decimale. Un anno non ha decimali in nessun caso, quindi
    la conversione va fatta qui e non ricordata a ogni chiamata.
    """
    testo = str(valore).strip()
    try:
        return str(int(float(testo.replace(",", "."))))
    except (TypeError, ValueError):
        return testo


def giornate(mezze: int) -> str:
    """Mezze giornate in parole: '1 giornata e mezza', non '1,50 giornate'."""
    intere, resto = divmod(int(mezze), 2)
    if intere == 0:
        return tr("mezza giornata")
    testo = "1 giornata" if intere == 1 else f"{intere} giornate"
    return testo + (" e mezza" if resto else "")


def percentuale(n: float) -> str:
    """Percentuale con l'articolo corretto: 'il 25%', 'lo 0%', 'l'80%'.

    Serve perche' il valore e' calcolato ma l'articolo che lo precede era fisso:
    uscivano 'pari al 0%' e 'raggiunge il 80%'.

    Il valore passa da decimale() e non da formatta_numero(): una percentuale al
    centesimo non aggiunge informazione, e soprattutto le tabelle usavano gia'
    decimale(). Lo stesso numero usciva "8,76%" nel testo e "8,8%" nella tabella
    sopra, nella stessa pagina.
    """
    testo = decimale(n)
    if lingue.LINGUA != "it":
        return f"{testo}%"
    art = _forma_articolo(testo)
    return f"{art}{testo}%" if art == "l'" else f"{art} {testo}%"


def percentuale_a(n: float) -> str:
    """Forma con preposizione A: 'al 25%', 'allo 0%', 'all'80%'."""
    testo = decimale(n)
    if lingue.LINGUA != "it":
        return f"{testo}%"
    art = _forma_articolo(testo)
    return {"il": f"al {testo}%", "lo": f"allo {testo}%"}.get(art, f"all'{testo}%")


def percentuale_di(n: float) -> str:
    """Forma con preposizione DI: 'del 25%', 'dello 0%', 'dell'80%'."""
    testo = decimale(n)
    if lingue.LINGUA != "it":
        return f"{testo}%"
    art = _forma_articolo(testo)
    return {"il": f"del {testo}%", "lo": f"dello {testo}%"}.get(art, f"dell'{testo}%")


def tipo_e_unita(colonna: str):
    up = colonna.upper()
    if "FLAG" in up or up.endswith("_FATTIBILE") or up.startswith("T25_ENTRO"):
        return "si_no", ""
    for suf, (tipo, unita) in SUFFISSI:
        if up.endswith(suf):
            return tipo, unita
    if up.startswith(("T27_SCORE", "T12_SCORE")) or "_N_" in up:
        return "num", ""
    return "testo", ""


def etichetta(colonna: str) -> str:
    if colonna in ETICHETTE:
        return ETICHETTE[colonna]
    testo = re.sub(r"^T\d+[A-Z]?_", "", colonna)
    for suf, _ in SUFFISSI:
        if testo.upper().endswith(suf):
            testo = testo[: -len(suf)]
            break
    testo = testo.replace("_", " ").strip().lower()
    return testo[:1].upper() + testo[1:]


def formatta(valore, colonna: str):
    tipo, unita = tipo_e_unita(colonna)
    if is_vuoto(valore):
        return None
    if tipo == "si_no":
        s = str(valore).strip().lower()
        if s in VERI or s == "y":
            return si_no(True)
        if s in FALSI:
            return si_no(False)
        return str(valore).strip()
    if tipo in ("num", "eur", "pct"):
        n = numero(valore)
        if n is None:
            return str(valore).strip()
        testo = formatta_numero(n)
        if tipo == "eur":
            return f"Euro {testo}"
        if tipo == "pct":
            return f"{testo}%"
        return f"{testo} {unita}".strip()
    return str(valore).strip()


def contestazioni(riga) -> str:
    """Il questionario 2.5 non chiede 'ci sono contestazioni?' ma QUALI tecnologie
    le hanno generate: il campo contiene 'Eolico', 'Reti Elettriche', 'BESS /
    Accumuli', 'Idroelettrico'... Trattarlo come un sì/no lo rende sempre falso.
    Restituisce il testo se indica una contestazione reale, stringa vuota altrimenti.
    """
    valore = riga.get("T25_FLAG_CONTESTAZIONI")
    if is_vuoto(valore):
        return ""
    testo = str(valore).strip()
    if testo.lower() in FALSI + ("nessuna", "none"):
        return ""
    return testo


# I questionari sloveni rispondono Da/Ne. Senza "da" fra i valori veri, ogni
# flag di un Comune sloveno veniva letto come un no: adesione alla NAHV,
# appalti congiunti, depuratori, vocazione al transito. Il piano usciva
# completo e sbagliato, che e' il modo peggiore di sbagliare.
VERI = ("si", "sì", "yes", "true", "vero", "1", "1.0", "x", "da")
FALSI = ("no", "n", "false", "falso", "0", "0.0", "ne")


def vero(valore) -> bool:
    return str(valore).strip().lower() in VERI


def si_no(acceso: bool, maiuscola=True) -> str:
    """Il sì/no nella lingua dei contenuti: Sì/No in italiano, Da/Ne in sloveno."""
    coppia = {"sl": ("Da", "Ne")}.get(lingue.LINGUA, ("Sì", "No"))
    testo = coppia[0] if acceso else coppia[1]
    return testo if maiuscola else testo.lower()


def livello_maturita(score: int) -> str:
    """Livello di maturita' dal punteggio del questionario 1.1.

    Il ripiego e' L0, non L1: un punteggio sotto SOGLIA_MINIMA non e' un
    livello basso, e' assenza di livello. Con il ripiego a L1 la pagina si
    contraddiceva da sola, scrivendo "Maturita' 2 (L1)" e subito sotto
    "Comune in Livello 0", e lo stesso Comune risultava L1 nel toolkit e L0
    nell'Action Plan. Le soglie qui sopra sono le stesse di h2ready.py.
    """
    for lo, hi, lab in SOGLIE_MATURITA:
        if lo <= score <= hi:
            return lab
    return "L0"


def calcola_profilo(riga):
    punteggi = {}
    for lettera, col in COL_SCORE.items():
        if col in riga.index:
            n = numero(riga[col])
            if n is not None:
                punteggi[lettera] = n
    if not punteggi:
        return "", {}
    massimo = max(punteggi.values())
    if massimo <= PUNTEGGIO_MINIMO:
        return "", punteggi
    lettere = [l for l in ("A", "B", "C")
               if punteggi.get(l, 0) >= massimo * QUOTA_SECONDARIA
               and punteggi.get(l, 0) > PUNTEGGIO_MINIMO]
    return "".join(lettere), punteggi


def slug(testo: str) -> str:
    s = unicodedata.normalize("NFKD", str(testo)).encode("ascii", "ignore").decode()
    return re.sub(r"[^A-Za-z0-9]+", "_", s).strip("_")


def nomi_md(filename: str) -> list:
    """Il modello nella lingua corrente, e dietro di lui quello italiano.

    I file si chiamano tutti <nome>_it.md. Per un'altra lingua si cerca prima
    <nome>_sl.md: se non c'e' ancora si usa l'italiano, perche' un capitolo in
    italiano dentro un documento sloveno e' un problema di traduzione, un
    capitolo assente e' un problema di documento.
    """
    if lingue.LINGUA != "it" and filename.endswith("_it.md"):
        return [filename[:-6] + f"_{lingue.LINGUA}.md", filename]
    return [filename]


def leggi_md(filename: str) -> str:
    for nome in nomi_md(filename):
        if os.path.exists(nome):
            with open(nome, "r", encoding="utf-8") as f:
                return ripulisci_md(f.read())
    return tr("> *[Contenuto non disponibile: manca il file `{a0}`]*").format(a0=filename)


def ripulisci_md(testo: str) -> str:
    """Toglie dai .md i residui di esportazione: marcatori di citazione e LaTeX.

    Normalizza anche due notazioni che il renderer non interpreta e che quindi
    finirebbero stampate letteralmente nel documento consegnato al Comune:
      *corsivo*            -> **grassetto**  (il renderer gestisce solo il doppio
                              asterisco; il singolo arrivava a video cosi' com'era)
      `T11_LIVELLO_MATURITA` -> T11_LIVELLO_MATURITA  (i backtick non vengono
                              resi, e un nome di colonna del foglio non va in un
                              documento destinato agli amministratori)
    La sostituzione e' qui e non solo nei .md perche' copre anche i file di testo
    aggiunti in seguito, che nessuno ricontrollera'.
    """
    testo = re.sub(r"\[cite_start\]", "", testo)
    testo = re.sub(r"\[cite:[^\]]*\]", "", testo)
    testo = re.sub(r"\$+\\?text\{([^}]*)\}\$*", r"\1", testo)
    testo = re.sub(r"\$([^$]*)\$", r"\1", testo)
    testo = re.sub(r"`([^`\n]+)`", r"\1", testo)
    testo = re.sub(r"(?<![\*\w])\*(?!\*)([^\*\n]{1,160}?)(?<![\*\s])\*(?!\*)",
                   r"**\1**", testo)
    testo = re.sub(r"^(#{1,6})(?=[^#\s])", r"\1 ", testo, flags=re.M)
    testo = re.sub(r"[ \t]+([.,;:\)])", r"\1", testo)
    return testo.strip()


def applica_valori(testo: str, valori: dict) -> str:
    """Sostituisce i segnaposto {nome} con i valori calcolati.

    I segnaposto non previsti restano nel testo, così un refuso in un .md si vede
    subito nel documento invece di far fallire la generazione.
    """
    def sostituisci(match):
        chiave = match.group(1).strip()
        if chiave in valori:
            return str(valori[chiave])
        return match.group(0)
    return re.sub(r"\{([A-Za-z0-9_]+)\}", sostituisci, testo)


def testo_da_template(filename: str, valori: dict, predefinito: str = "") -> str:
    """Carica un .md e ne compila i segnaposto; se manca usa il testo predefinito."""
    if os.path.exists(filename):
        return applica_valori(leggi_md(filename), valori)
    return applica_valori(predefinito, valori)


def totale(riga, colonne):
    valori = [numero(riga[c]) for c in colonne if c in riga.index]
    valori = [v for v in valori if v is not None]
    return sum(valori) if valori else None

# =============================================================================
# TESTI
# =============================================================================

def testo_profilo(profilo: str, punteggi: dict) -> str:
    out = [tr("## Profilo strategico identificato")]
    if punteggi:
        out += ["| Dimensione | Punteggio |", "| --- | --- |"]
        nomi = {"A": tr("A - Consumo"), "B": tr("B - Produzione"),
                "C": tr("C - Transito")}
        for l in ("A", "B", "C"):
            if l in punteggi:
                out.append(f"| {nomi[l]} | {formatta_numero(punteggi[l])} |")
        out.append("")
    if not profilo:
        out.append(tr("> Punteggi non disponibili: il profilo non è stato determinato."))
        return "\n".join(out)
    out.append(tr("Il Comune ricade nel **profilo {a0}**, con le seguenti vocazioni:").format(a0=profilo))
    out += [f"- **{l}** - {NOMI_PROFILO[l]}" for l in profilo]
    if len(profilo) > 1:
        out += ["", tr("La compresenza di più vocazioni indica un territorio in cui le azioni vanno coordinate fra loro: la scala e la sequenza degli interventi contano quanto la loro natura.")]
    return "\n".join(out)


QUESTIONARI_PERCORSO = {
    "A": [tr("il 2.1 (industria Hard-to-Abate)"), "il 2.2 (flotte e TCO)",
          tr("il 2.4 (fabbisogno termico)")],
    "B": [tr("il 2.5 (aree e potenziale rinnovabile)"),
          tr("il 2.6 (dimensionamento della produzione)")],
    "C": [tr("il 2.7 (vocazione al transito)"), tr("il 2.8 (progetto della stazione)")],
}


def sostanziale(testo: str) -> bool:
    """Vero se un testo di sezione contiene qualcosa oltre al titolo."""
    if not testo:
        return False
    return bool([r for r in testo.splitlines()
                 if r.strip() and not r.lstrip().startswith("#")])


def elenco_percorsi(codici) -> str:
    voci = [tr("il percorso {a0}").format(a0=c) for c in codici]
    if len(voci) == 1:
        return voci[0]
    return ", ".join(voci[:-1]) + tr(" e ") + voci[-1]


def intro_percorsi() -> str:
    """Inquadramento dei percorsi strategici e degli strumenti del Toolkit.

    Non sta più in apertura del Passo 2 ma subito dopo l'analisi di maturità:
    spiega come è fatto il metodo, e quella spiegazione serve prima che il
    lettore incontri il profilo assegnato al Comune, non dopo.
    """
    for nome in ("5-percorsi_intro_it.md", "Intro Percorsi.md"):
        if os.path.exists(nome):
            return leggi_md(nome)
    return ""


def testo_passo2(riga, profilo: str = "") -> str:
    out = [tr("# Sintesi dei risultati tecnici"),
            tr("I valori derivano dai questionari e dagli strumenti di calcolo del Toolkit H2READY. I campi non compilati non compaiono nelle tabelle."), ""]
    conteggio = 0
    emessi = 0
    vuoti = []

    for percorso in PERCORSI:
        blocchi_pieni = []
        for titolo_blocco, colonne in percorso["blocchi"]:
            righe = []
            for col in colonne:
                if col not in riga.index or col in ESCLUSE:
                    continue
                valore = formatta(riga[col], col)
                if valore is None:
                    continue
                righe.append(f"| {etichetta(col)} | {valore} |")
            if righe:
                blocchi_pieni.append((titolo_blocco, righe))
        # un percorso puo' non avere blocchi tabellari e avere comunque molto da
        # dire: e' il caso del percorso A, i cui dati sono discussi per esteso
        commento = commento_percorso(riga, percorso["codice"])

        # Un percorso senza dati non deve aprire il capitolo: prima il documento
        # stampava titolo e premessa e poi taceva, e il lettore vedeva una
        # sezione promessa e vuota. Meglio una riga che dice cosa manca.
        if not blocchi_pieni and not sostanziale(commento):
            if percorso["codice"] in (profilo or ""):
                vuoti.append(percorso["codice"])
            continue

        # Ogni percorso comincia su pagina nuova, tranne il primo: la pagina e'
        # gia' aperta dalla divisoria del capitolo, e l'intestazione di due
        # righe che la precede lasciava un foglio quasi bianco.
        if emessi:
            out.append("<<<PAGINA>>>")
        emessi += 1
        if commento:
            out += [commento, ""]
            # il commento È contenuto tecnico: conteggiarlo evita che il
            # documento si chiuda dicendo che non ci sono dati dopo averne
            # discusso per pagine
            conteggio += 1
        for titolo_blocco, righe in blocchi_pieni:
            conteggio += len(righe)
            out.append(f"### {titolo_blocco}")
            out += [tr("| Parametro | Valore |"), "| --- | --- |"] + righe + [""]

    # --- percorsi aperti dal profilo ma privi di dati
    if vuoti:
        out.append("<<<PAGINA>>>")
        out.append(tr("## Percorsi aperti dal profilo ma non ancora documentati"))
        out.append(tr("Il profilo strategico assegnato al Comune apre ")
                   + elenco_percorsi(vuoti) +
                   tr(", ma i questionari che li alimentano non risultano compilati. Le sezioni corrispondenti non sono state generate: un capitolo con il titolo e senza numeri non aiuterebbe a decidere."))
        out.append("")
        out += [f"- **{tr('Percorso')} {c}** - {NOMI_PROFILO[c]}: {tr('da compilare')} "
                f"{', '.join(QUESTIONARI_PERCORSO.get(c, []))}" for c in vuoti]
        out.append("")
        out.append(tr("È il primo adempimento del cronoprogramma: senza questi dati il piano d'azione resta dimensionato su una parte sola del territorio."))
        out.append("")

    previste = {c for p in PERCORSI for _, cols in p["blocchi"] for c in cols}
    altre = [c for c in riga.index
             if c not in ESCLUSE and c not in FLAG_GOVERNANCE and c not in previste
             and not colonna_di_servizio(c) and c in ETICHETTE
             and not is_vuoto(riga[c])]
    if altre:
        out.append(tr("## Altri dati disponibili"))
        out += [tr("| Parametro | Valore |"), "| --- | --- |"]
        out += [f"| {etichetta(c)} | {formatta(riga[c], c)} |" for c in altre]
        out.append("")

    if conteggio == 0:
        out.append(tr("> Nessun dato tecnico disponibile: verificare la compilazione dei questionari per questo Comune."))
    return "\n".join(out)


def costruisci_aziende(riga) -> list:
    """Ricava l'elenco delle aziende dal foglio, in qualunque forma sia scritto.

    Formati riconosciuti in T21_NOMI_AZIENDE (separatore ';' oppure a capo):
        Ferriere Isontine S.p.A.
        Ferriere Isontine S.p.A. (24.10)
        Ferriere Isontine S.p.A. | 24.10 | 3200
    In alternativa, se il foglio contiene le colonne parallele
    T21_ATECO_AZIENDE e T21_FABBISOGNI_AZIENDE (liste separate da ';'),
    queste hanno la precedenza.

    Restituisce una lista di dizionari con nome, ateco, fabbisogno (t/anno o None).
    """
    grezzo = riga.get("T21_NOMI_AZIENDE")
    if is_vuoto(grezzo):
        return []

    voci = [v.strip() for v in re.split(r"[;\n]+", str(grezzo)) if v.strip()]
    ateco_paralleli = []
    fabb_paralleli = []
    if not is_vuoto(riga.get("T21_ATECO_AZIENDE")):
        ateco_paralleli = [v.strip() for v in
                           re.split(r"[;\n]+", str(riga["T21_ATECO_AZIENDE"]))]
    if not is_vuoto(riga.get("T21_FABBISOGNI_AZIENDE")):
        fabb_paralleli = [v.strip() for v in
                          re.split(r"[;\n]+", str(riga["T21_FABBISOGNI_AZIENDE"]))]
    fam_parallele = []
    if not is_vuoto(riga.get("T21_FAMIGLIE_AZIENDE")):
        fam_parallele = [v.strip() for v in
                         re.split(r"[;\n]+", str(riga["T21_FAMIGLIE_AZIENDE"]))]

    aziende = []
    for i, voce in enumerate(voci):
        nome, codice, fabbisogno = voce, "", None

        if "|" in voce:
            pezzi = [p.strip() for p in voce.split("|")]
            nome = pezzi[0]
            if len(pezzi) > 1:
                codice = pezzi[1]
            if len(pezzi) > 2:
                fabbisogno = numero(pezzi[2])
        else:
            trovato = re.search(r"[\(\[]\s*([0-9]{2}[.,]?[0-9.,]*)\s*[\)\]]", voce)
            if trovato:
                codice = trovato.group(1)
                nome = voce[: trovato.start()].strip()

        if i < len(ateco_paralleli) and ateco_paralleli[i]:
            codice = ateco_paralleli[i]
        if i < len(fabb_paralleli):
            valore = numero(fabb_paralleli[i])
            if valore is not None:
                fabbisogno = valore

        famiglia = fam_parallele[i] if i < len(fam_parallele) else ""
        aziende.append({"nome": nome.strip(" -"), "ateco": codice,
                        "fabbisogno": fabbisogno, "famiglia": famiglia})
    return aziende


def ripartisci_fabbisogno(aziende: list, totale_ton):
    """Se manca il fabbisogno per singola azienda lo stima pro quota.

    La ripartizione è pesata sull'intensità di idrogeno tipica del settore ATECO.
    Restituisce True se almeno un valore è stato stimato anziché rilevato.
    """
    if not aziende or not totale_ton:
        return False
    noti = sum(a["fabbisogno"] for a in aziende if a["fabbisogno"] is not None)
    mancanti = [a for a in aziende if a["fabbisogno"] is None]
    if not mancanti:
        return False

    residuo = max(totale_ton - noti, 0.0)
    pesi = [AT.peso(a["ateco"]) for a in mancanti]
    somma = sum(pesi) or len(mancanti)
    for azienda, p in zip(mancanti, pesi):
        azienda["fabbisogno"] = residuo * p / somma
        azienda["stimato"] = True
    return True


TESTO_HTA_PREDEFINITO = tr("### Domanda industriale Hard-to-Abate (Tool 2.1)\n\nLa transizione impone una gerarchia di intervento fondata sulla termodinamica: dove\nl'elettrificazione diretta è possibile, tramite pompe di calore, resistenze o\ninduzione, essa resta sempre la strada più efficiente. Esistono però comparti\ndefiniti **Hard-to-Abate** nei quali l'elettrificazione incontra limiti fisici o\nchimici insuperabili: settori in cui la molecola di idrogeno partecipa direttamente\nalla reazione, come la sintesi dell'ammoniaca o la riduzione diretta del minerale di\nferro, e processi che richiedono calore oltre gli 800 °C, come i forni fusori del\nvetro o la calcinazione del clinker.\n\nA questi limiti tecnici si somma un vincolo normativo. La direttiva **RED III**\nimpone che entro il 2030 almeno il 42% dell'idrogeno impiegato nell'industria\nprovenga da fonti rinnovabili di origine non biologica, quota che sale al 60% entro\nil 2035, e il meccanismo CBAM ne rafforza l'urgenza sul piano della competitività.\n")

TESTO_OFFTAKE_PREDEFINITO = tr("#### Perché la domanda industriale conta più di ogni altra\n\nLa ragione per cui questa rilevazione apre il percorso non è il volume in sé, ma la\nsua natura. Un impianto di produzione di idrogeno ha costi quasi interamente fissi:\nuna volta costruito, produrre poco o produrre molto cambia poco la spesa, mentre\ncambia moltissimo il costo di ogni singolo chilogrammo. Ne consegue che la variabile\ndecisiva non è la capacità installata ma **la continuità della domanda**.\n\nUn'utenza industriale offre esattamente ciò che manca a tutte le altre: un consumo\nprevedibile, distribuito su tutto l'anno, indipendente dalla stagione e dalle\nvacanze scolastiche. È per questo che i modelli di business dell'idrogeno ruotano\nattorno al contratto di acquisto pluriennale, il cosiddetto **off-take**: senza un\nvolume impegnato per almeno dieci anni nessun istituto finanzia un elettrolizzatore,\ne la Strategia Nazionale individua proprio nella creazione di una domanda vincolata\nla prima delle azioni necessarie a far partire la filiera.\n\nPer l'amministrazione questo si traduce in un compito preciso e diverso da quello\nche ci si aspetterebbe: non costruire un impianto, ma **mettere attorno a un tavolo\ngli utilizzatori prima che l'impianto esista**, e far sì che l'impegno reciproco\npreceda l'investimento.\n\n#### Il costo che non compete al Comune\n\nConvertire un processo industriale all'idrogeno non significa cambiare fornitore di\ncombustibile: significa sostituire bruciatori, tubazioni, valvole, sistemi di\nregolazione e talvolta l'intero forno, con investimenti che nei comparti energivori\nsi misurano in milioni di euro e con fermi impianto che valgono quanto i lavori.\n\n**Questo costo è dell'impresa, non del Comune**, e nessuna amministrazione può né\ndeve accollarselo. Ma va conosciuto, per tre ragioni. La prima è che determina i\ntempi reali: un'azienda cambia il forno quando il forno arriva a fine vita, non\nquando arriva l'idrogeno, e le finestre di sostituzione si aprono ogni dieci o\nquindici anni. La seconda è che spiega perché un'impresa possa dichiararsi\ninteressata e poi non firmare: l'interesse è sul vettore, l'ostacolo è sulla\nmacchina. La terza è che indica dove il sostegno pubblico serve davvero — non tanto\nsul capitale dell'elettrolizzatore quanto sulla conversione degli impianti\nutilizzatori e sul differenziale di costo del combustibile, che sono le due voci su\ncui la Strategia Nazionale chiede misure dedicate.\n\nIl compito del Comune resta quindi quello di conoscere il ciclo di vita degli\nimpianti delle aziende del proprio territorio, e di far coincidere la disponibilità\ndi idrogeno con le finestre in cui quegli impianti vanno comunque rinnovati.\n")

TESTO_REALITY_CHECK_PREDEFINITO = tr("#### Che cosa significa produrre questa quantità\n\nTradurre le tonnellate di idrogeno in energia elettrica e in suolo serve a fissare\nl'ordine di grandezza dell'impegno richiesto al territorio, prima ancora di\ndiscutere di tecnologie e di costi.\n\n| Grandezza | Valore |\n| --- | --- |\n| Idrogeno richiesto dall'industria | {h2_ton} t/anno |\n| Energia elettrica necessaria | {mwh} MWh/anno ({gwh} GWh/anno) |\n| Potenza fotovoltaica equivalente | {mwp} MWp |\n| Superficie a terra occupata | {ettari} ettari, pari a circa {campi} campi da calcio |\n\n> Calcolo condotto con un consumo specifico di elettrolisi di {kwh_kg} kWh per kg di\n> idrogeno, una producibilità fotovoltaica di {resa} kWh per kWp installato e\n> un'occupazione di {ha_mwp} ettari per MWp a terra.\n\n> **Il confronto è su base annua, non oraria.** La potenza fotovoltaica indicata è\n> quella che in un anno produce l'energia richiesta dall'elettrolizzatore, ma le due\n> curve non coincidono nel tempo: il sole produce di giorno e d'estate, l'impianto\n> consuma secondo il profilo dell'utenza. Per trasformare questo ordine di grandezza\n> in un impianto reale servono accumulo, prelievo dalla rete o una taglia maggiore —\n> ed è precisamente ciò che il tool 2.6 calcola ora per ora. Il numero qui sopra\n> dice quanto territorio serve, non come si fa funzionare l'impianto.\n\n{giudizio_suolo}\n")


def aziende_da_classificare(aziende: list) -> list:
    """Aziende il cui codice ATECO non permette di stabilire il processo.

    Senza codice il tool non sa se l'idrogeno serva o no, ma il fabbisogno viene
    comunque ripartito e da li' discendono energia, suolo, investimento e giudizio
    di massa critica. Vanno isolate per poter marcare come provvisoria tutta la
    catena che ne dipende, invece di presentarla come un dato accertato.
    """
    fuori = []
    for a in aziende:
        codice = AT.normalizza(a.get("ateco")) or ""
        dal_tool = AT.da_famiglia(a.get("famiglia"))
        verdetto = dal_tool[0] if dal_tool else AT.verdetto(a.get("ateco"))
        if not codice or str(verdetto).strip().lower().startswith("da classificare"):
            fuori.append(a)
    return fuori


def domanda_provvisoria(riga) -> bool:
    """Vero se la domanda industriale poggia su aziende non classificate."""
    aziende = costruisci_aziende(riga)
    if not aziende:
        return False
    return len(aziende_da_classificare(aziende)) == len(aziende)


def sezione_hta(riga) -> str:
    """Sezione 2.1: mappatura delle utenze industriali Hard-to-Abate."""
    ind = numero(riga.get("T21_FABBISOGNO_H2_TON_ANNO"))
    aziende = costruisci_aziende(riga)

    testo = testo_da_template("A21-hta_intro_it.md", {}, TESTO_HTA_PREDEFINITO)
    out = [testo, ""]

    if not aziende and not ind:
        # "Non ha rilevato" e "non e' stato compilato" sono due affermazioni
        # diverse, e la prima detta al posto della seconda e' un errore: il
        # conteggio delle aziende idonee vale 0 se lo screening e' stato fatto e
        # resta vuoto se il questionario non e' mai arrivato.
        svolto = not is_vuoto(riga.get("T21_N_AZIENDE_IDONEE"))
        if svolto:
            out.append(tr("Lo screening del tessuto industriale locale non ha rilevato impianti classificabili nei settori prioritari Hard-to-Abate. Sul territorio comunale non sussiste quindi una domanda industriale diretta capace di giustificare da sola un'infrastruttura dedicata: la strategia va orientata all'elettrificazione delle utenze termiche a bassa e media temperatura e all'efficienza energetica, riservando l'idrogeno agli altri percorsi."))
        else:
            out.append(tr("Il questionario 2.1 non risulta compilato per questo Comune: lo screening del tessuto industriale non è stato svolto. **Non si può quindi affermare né che esista né che manchi** una domanda industriale sul territorio. È la prima verifica da fare, perché la domanda di processo è l'unica componente continua su tutto l'anno e quindi quella che determina la sostenibilità di qualunque impianto."))
        return "\n".join(out)

    stimato = ripartisci_fabbisogno(aziende, ind)

    if aziende:
        out.append(tr("Lo screening ha individuato {a0} sul territorio comunale. Per ciascuna, il codice ATECO determina il processo produttivo e quindi se l'impiego di idrogeno sia tecnicamente fondato o meno.").format(a0=tr('una sola azienda idonea') if len(aziende) == 1 else str(len(aziende)) + tr(' aziende idonee')))
        out.append("")
        out += [tr("| Azienda | SKD 2008 | Processo | Valutazione | Fabbisogno |"),
                "| --- | --- | --- | --- | --- |"]
        for a in aziende:
            codice = AT.normalizza(a["ateco"]) or "n.d."
            dal_tool = AT.da_famiglia(a.get("famiglia"))
            if dal_tool:
                giudizio, processo = dal_tool[0], dal_tool[1]
            else:
                processo = AT.descrizione(a["ateco"])
                giudizio = AT.verdetto(a["ateco"])
            if a["fabbisogno"] is None:
                quantita = "n.d."
            else:
                quantita = f"{circa(a['fabbisogno'])} t/anno"
                if a.get("stimato"):
                    quantita += " *"
            out.append(f"| {a['nome']} | {codice} | {processo} | {giudizio} | {quantita} |")
        out.append("")

        if stimato:
            out.append(tr("> I valori contrassegnati con l'asterisco sono una ripartizione indicativa del fabbisogno complessivo fra le aziende individuate, pesata sull'intensità di idrogeno tipica di ciascun settore. Non sostituiscono la rilevazione puntuale presso le singole imprese, che resta il passo successivo."))
            out.append("")

        # --- avvertenza sulle aziende senza codice ATECO utilizzabile
        da_classificare = aziende_da_classificare(aziende)
        if da_classificare:
            tutte = len(da_classificare) == len(aziende)
            quali = ", ".join(a["nome"] for a in da_classificare if a.get("nome"))
            out.append(tr("> **Dato da verificare prima di ogni uso.** ")
                       + (tr("Nessuna delle aziende individuate ha un codice ATECO classificabile")
                          if tutte else
                          tr("Per {a0} delle {a1} aziende individuate il codice ATECO non è classificabile").format(a0=len(da_classificare), a1=len(aziende)))
                       + (f" ({quali})" if quali else "")
                       + tr(": il processo produttivo non è determinato e quindi non è accertato che l'idrogeno sia tecnicamente necessario. ")
                       + (tr("Tutte le grandezze che seguono - energia, suolo, investimento, soglia di sostenibilità - discendono da questo fabbisogno e vanno lette come ipotesi di lavoro, non come risultato dell'analisi. ")
                          if tutte else "")
                       + tr("La verifica dei codici presso le imprese è il primo adempimento del cronoprogramma."))
            out.append("")

        # legenda dei verdetti effettivamente comparsi
        presenti = []
        for a in aziende:
            dal_tool = AT.da_famiglia(a.get("famiglia"))
            v = dal_tool[0] if dal_tool else AT.verdetto(a["ateco"])
            if v in AT.VERDETTI and v not in presenti:
                presenti.append(v)
        if presenti:
            out.append(tr("Criteri di valutazione applicati:"))
            out += [f"- **{v}** - {AT.VERDETTI[v].replace('**', '')}" for v in presenti]
            out.append("")

    # --- perché la domanda industriale è quella che conta
    out.append(testo_da_template("A21-offtake_it.md", {}, TESTO_OFFTAKE_PREDEFINITO))
    out.append("")

    # --- reality check su energia e suolo
    if ind:
        mwh = ind * 1000 * CONSUMO_ELETTROLISI_KWH_KG / 1000
        mwp = mwh * 1000 / RESA_PV_KWH_KWP / 1000
        ettari = mwp * SUPERFICIE_PV_HA_MWP
        campi = ettari * 10000 / SUPERFICIE_CAMPO_CALCIO_MQ

        idonee = numero(riga.get("T25_AREE_IDONEE_MQ"))
        if idonee:
            quota = ettari * 10000 / idonee * 100
            if quota > 100:
                giudizio = (tr("La superficie necessaria eccede le aree idonee censite sul territorio comunale: il fabbisogno industriale **non è copribile con la sola produzione locale a terra**. La strategia dovrà combinare generazione su coperture e aree dismesse con l'approvvigionamento da reti sovracomunali."))
            elif quota > 30:
                giudizio = (tr("L'impianto occuperebbe circa il {a0}% delle aree idonee censite: una quota rilevante, che impone di valutare il consumo di suolo rispetto agli altri usi possibili prima di procedere.").format(a0=decimale(quota)))
            else:
                giudizio = (tr("L'impianto occuperebbe circa il {a0}% delle aree idonee censite: il territorio dispone del margine necessario, e la scelta si sposta sulla qualità delle aree più che sulla loro estensione.").format(a0=decimale(quota)))
        else:
            giudizio = (tr("L'estensione richiesta mostra che difficilmente il fabbisogno industriale sarà coperto dalla sola produzione locale a terra: la pianificazione dovrà combinare generazione su coperture e aree dismesse con l'approvvigionamento da reti sovracomunali, in particolare il SoutH2 Corridor e le dorsali di trasporto."))

        valori = {
            "h2_ton": formatta_numero(ind),
            "mwh": formatta_numero(mwh),
            "gwh": formatta_numero(mwh / 1000),
            "mwp": formatta_numero(mwp),
            "ettari": formatta_numero(ettari),
            "campi": formatta_numero(round(campi)),
            "kwh_kg": formatta_numero(CONSUMO_ELETTROLISI_KWH_KG),
            "resa": formatta_numero(RESA_PV_KWH_KWP),
            "ha_mwp": formatta_numero(SUPERFICIE_PV_HA_MWP),
            "giudizio_suolo": giudizio,
        }
        out.append(testo_da_template("A21-realitycheck_it.md", valori,
                                     TESTO_REALITY_CHECK_PREDEFINITO))

    return "\n".join(out)



TESTO_FLOTTE_PREDEFINITO = tr("### Flotte e mobilità (Tool 2.2)\n\nNel trasporto la gerarchia di intervento è la stessa dell'industria, ma i confini\nsono più netti. Per i mezzi leggeri e per le percorrenze urbane la batteria è oggi\npiù efficiente, più economica e più matura: l'idrogeno vi sarebbe uno spreco di\nenergia primaria, perché per ogni kilowattora impiegato alla ruota ne servono circa\ntre alla produzione con una cella a combustibile, e fino a cinque o sei se la\nmolecola viene bruciata in un motore a combustione interna. È una differenza che\nconta nella scelta della tecnologia di bordo, non nel confronto con la batteria:\nanche nell'ipotesi migliore il divario con l'elettrico diretto resta di un fattore\ntre. Il vantaggio dell'idrogeno emerge dove la batteria incontra\nlimiti fisici — autonomie elevate senza soste lunghe, carichi utili che il peso\ndelle celle eroderebbe, mezzi in servizio continuo su più turni, temperature rigide\nche riducono la capacità disponibile.\n\nLa valutazione che segue si fonda sul costo totale di possesso, che considera\ninsieme l'acquisto del mezzo, il carburante, la manutenzione e il valore residuo:\nè il solo criterio che permette di confrontare tecnologie con costi iniziali e\ncosti di esercizio tanto diversi.\n")


def sezione_flotte(riga) -> str:
    """Sezione 2.2: analisi della flotta e del costo totale di possesso."""
    n_veicoli = numero(riga.get("T22_N_VEICOLI_ANALIZZATI"))
    fabbisogno = numero(riga.get("T22_FABBISOGNO_H2_TON_ANNO"))
    esito = riga.get("T22_ESITO_PREVALENTE")
    bev = riga.get("T22_BEV_FATTIBILE")
    delta_tco = numero(riga.get("T22_DELTA_TCO_EURO"))
    elettrico = numero(riga.get("T22_FABBISOGNO_ELETTRICO_MWH_ANNO"))
    elettrolisi = numero(riga.get("T22_ENERGIA_ELETTROLISI_MWH_ANNO"))
    co2 = numero(riga.get("T22_EMISSIONI_EVITATE_TCO2"))

    if not any(v is not None for v in (n_veicoli, fabbisogno, delta_tco)) and is_vuoto(esito):
        return ""

    out = [testo_da_template("A22-flotte_intro_it.md", {}, TESTO_FLOTTE_PREDEFINITO), ""]

    # --- quadro dell'analisi
    righe = []
    if n_veicoli:
        righe.append(riga_tab("Veicoli analizzati", f"{formatta_numero(n_veicoli)}"))
    if not is_vuoto(esito):
        righe.append(riga_tab("Esito prevalente", f"{str(esito).strip()}"))
    if fabbisogno:
        kg_giorno = fabbisogno * 1000 / GIORNI_OPERATIVI
        righe.append(riga_tab("Fabbisogno di idrogeno", f"{circa(fabbisogno)} t/anno"))
        righe.append(riga_tab("Erogazione media richiesta", f"{formatta_numero(kg_giorno)} kg/giorno"))
    if co2:
        righe.append(riga_tab("Emissioni evitate", f"{circa(co2)} tCO2/anno"))
    if righe:
        out += [tr("| Parametro | Valore |"), "| --- | --- |"] + righe + [""]

    # --- massa critica della sola mobilità
    if fabbisogno:
        kg_giorno = fabbisogno * 1000 / GIORNI_OPERATIVI
        out.append(tr("#### Sostenibilità del rifornimento"))
        bus_eq = kg_giorno / CONSUMO_BUS_KG_GIORNO
        if fabbisogno >= SOGLIA_MASSA_CRITICA_TON:
            out.append(tr("Con {a0} kg al giorno — l'equivalente di circa {a1} autobus urbani in servizio — la flotta raggiunge la scala che rende sostenibile **un impianto di rifornimento presso il proprio deposito**. È la configurazione più favorevole: i mezzi rientrano ogni sera, il rifornimento avviene in orario notturno e la domanda è interamente sotto il controllo dell'amministrazione, il che elimina il rischio di mercato che grava su qualunque stazione aperta al pubblico.").format(a0=formatta_numero(kg_giorno), a1=circa(bus_eq, 1)))
        elif fabbisogno >= SOGLIA_MOBILITA_AUTONOMA_TON:
            out.append(tr("Con {a0} kg al giorno la flotta supera la soglia tecnica di {a1} t/anno, sotto la quale una stazione non ammortizza i costi fissi di compressione e preraffreddamento. Resta però **al di sotto della scala di {a2} t/anno** — l'equivalente di una decina di mezzi pesanti — che i modelli di business individuano come punto di pareggio per un impianto dedicato al solo deposito comunale. L'infrastruttura è quindi tecnicamente possibile ma economicamente fragile se resta isolata: conviene dimensionarla per servire anche utenze esterne, oppure condividerla con Comuni limitrofi e operatori privati.").format(a0=formatta_numero(kg_giorno), a1=formatta_numero(SOGLIA_MOBILITA_AUTONOMA_TON), a2=circa(SOGLIA_MASSA_CRITICA_TON)))
        elif fabbisogno >= SOGLIA_MOBILITA_MINIMA_TON:
            out.append(tr("Con {a0} kg al giorno la flotta si colloca **sotto la soglia di una stazione dedicata**, pur restando sopra il minimo operativo. È la situazione tipica di chi avvia una flotta sperimentale di due o tre mezzi. Le strade praticabili sono due: aggregare la domanda con quella di Comuni vicini o di operatori privati fino a raggiungere la massa critica, oppure rifornirsi presso stazioni pubbliche esistenti lungo le direttrici TEN-T, verificando che la distanza sia compatibile con le percorrenze quotidiane dei mezzi.").format(a0=formatta_numero(kg_giorno)))
        else:
            out.append(tr("Con {a0} kg al giorno il fabbisogno comunale resta **inferiore al consumo di un solo autobus di linea**, che si attesta attorno ai {a1} kg al giorno. Progettare un'infrastruttura fissa per rifornire meno di un mezzo sarebbe un paradosso economico. La conversione resta praticabile solo in forma dimostrativa, con approvvigionamento tramite carro bombolaio o stazione mobile: soluzioni che riducono l'investimento iniziale a una frazione di quello di un impianto fisso, al prezzo di un costo per chilogrammo più alto.").format(a0=formatta_numero(kg_giorno), a1=formatta_numero(CONSUMO_BUS_KG_GIORNO)))
        out.append("")

    # --- alternativa elettrica
    if not is_vuoto(bev):
        out.append(tr("#### Confronto con l'alternativa elettrica"))
        if vero(bev):
            frase = (tr("Per una parte dei mezzi analizzati **l'alternativa a batteria risulta praticabile**. Dove la batteria arriva conviene usarla: l'efficienza dalla presa alla ruota è circa tre volte superiore. L'idrogeno va quindi riservato ai segmenti in cui la batteria non basta, perché destinare risorse pubbliche a convertire mezzi che potrebbero essere elettrici peggiora sia il bilancio economico sia quello energetico."))
        else:
            frase = (tr("Sui mezzi analizzati **l'alternativa a batteria non risulta praticabile**, per autonomia richiesta, carichi o continuità di servizio. L'idrogeno resta l'unica opzione a zero emissioni allo scarico per questo segmento, il che rafforza la solidità del caso d'uso: non si sta scegliendo fra due strade, se ne sta percorrendo l'unica disponibile."))
        out += [frase, ""]

    # --- confronto energetico
    if elettrico and elettrolisi:
        rapporto = elettrolisi / elettrico if elettrico else None
        out.append(tr("#### Energia richiesta dalle due strade"))
        out += [tr("| Voce | Valore |"), "| --- | --- |",
                riga_tab("Elettrificazione diretta della flotta", f"{formatta_numero(elettrico)} MWh/anno"),
                riga_tab("Produzione dell'idrogeno equivalente", f"{formatta_numero(elettrolisi)} MWh/anno")]
        if rapporto:
            out.append(riga_tab("Rapporto fra le due",
                                f"{decimale(rapporto)} {tr('volte')}"))
        out.append("")
        if rapporto and rapporto > 1.2:
            extra_mwh = elettrolisi - elettrico
            mwp_extra = extra_mwh * 1000 / RESA_PV_KWH_KWP / 1000
            out.append(tr("La via dell'idrogeno richiede **{a0} volte l'energia** della via elettrica diretta. Il divario nasce da tre perdite in sequenza, nessuna delle quali dipende dalla qualità delle macchine: l'elettrolisi restituisce in idrogeno circa i due terzi dell'elettricità che assorbe, la compressione a 350 o 700 bar ne consuma un'altra frazione, e la cella a combustibile a bordo del mezzo riconverte in movimento poco più della metà dell'energia chimica che riceve. Ogni passaggio è vincolato dalla termodinamica, non dallo stato dell'arte.").format(a0=decimale(rapporto)))
            out.append("")
            out.append(tr("Tradotto in termini concreti per il territorio: coprire questa flotta con idrogeno richiede {a0} MWh all'anno **in più** rispetto alla stessa flotta elettrificata, l'equivalente della produzione di circa {a1} MWp di fotovoltaico aggiuntivo, con il suolo e gli investimenti che questo comporta. È una quantità che va confrontata con le superfici rilevate nel percorso B, perché è lì che quel divario si traduce in ettari.").format(a0=formatta_numero(extra_mwh), a1=formatta_numero(mwp_extra)))
            out.append("")
            out.append(tr("Nulla di tutto ciò rende l'idrogeno una scelta sbagliata: significa che è una scelta **costosa in energia**, e che come tale va riservata ai casi in cui l'alternativa non esiste. Destinarlo a mezzi che la batteria servirebbe altrettanto bene sottrae energia rinnovabile ai segmenti che non hanno altra strada, e nel bilancio complessivo del territorio è un peggioramento, non un progresso."))
            out.append("")

    # --- costo totale di possesso
    if delta_tco is not None:
        out.append(tr("#### Costo totale di possesso"))
        if delta_tco > 0:
            per_mezzo = delta_tco / n_veicoli if n_veicoli else None
            frase = (tr("La conversione costa **Euro {a0} in più** rispetto ai mezzi convenzionali sull'intero ciclo di vita").format(a0=formatta_numero(delta_tco)))
            if per_mezzo:
                frase += f", pari a circa Euro {formatta_numero(per_mezzo)} per veicolo"
            frase += (tr(". Il divario va colmato con contributi in conto capitale — i bandi regionali e il PNRR coprono in genere il differenziale d'acquisto — e va rivalutato periodicamente, perché si riduce con la discesa del prezzo dell'idrogeno e con la scala di produzione dei veicoli."))
            out.append(frase)
        else:
            out.append(tr("La conversione risulta **conveniente di Euro {a0}** sul ciclo di vita rispetto ai mezzi convenzionali. È un risultato favorevole ma condizionato: dipende dal prezzo dell'idrogeno alla pompa assunto nella simulazione, che è la variabile più incerta dell'intero calcolo. Prima di deliberare l'investimento conviene verificare che quel prezzo sia coerente con l'offerta effettivamente disponibile sul territorio.").format(a0=formatta_numero(abs(delta_tco))))
        out.append("")

    return "\n".join(out).strip()



# Testo lungo del depuratore, tenuto fuori dalla funzione che lo stampa.
TESTO_DEPURATORE = (tr("Il depuratore può ospitare la produzione di idrogeno invece di consumarlo, per una ragione che nessun altro impianto comunale offre. L'elettrolisi genera otto chilogrammi di ossigeno puro per ogni chilogrammo di idrogeno, e l'ossigeno è il reagente che le vasche a fanghi attivi consumano: oggi lo si ottiene comprimendo aria, operazione che rappresenta la voce di consumo elettrico più alta dell'intero impianto, spesso oltre la metà del totale. Sostituire l'aria con ossigeno puro migliora inoltre la resa del processo biologico, perché aumenta la concentrazione disponibile ai batteri.\n\nLa seconda sinergia è l'acqua. L'elettrolisi richiede acqua demineralizzata in quantità modeste — circa undici litri per chilogrammo di idrogeno — mentre un depuratore ne tratta ogni giorno migliaia di metri cubi e dispone già di prelievo, pompaggio e competenze per gestirli. Il prelievo dell'elettrolizzatore resta nell'ordine di un millesimo della portata trattata: una risorsa di fatto illimitata e senza costo aggiuntivo.\n\nLa terza è il calore. Lo stack dissipa in calore circa un terzo dell'energia assorbita, disponibile a 55-60 °C: è la temperatura giusta per mantenere i digestori anaerobici in regime mesofilo, intorno ai 37 gradi. Recuperarlo evita di bruciare parte del biogas autoprodotto per riscaldare i fanghi, lasciandolo interamente disponibile per la trasformazione in biometano — che a sua volta può diventare idrogeno a basse emissioni senza passare dall'elettrolisi.\n\nInfine il profilo di carico. Un depuratore assorbe energia in modo pressoché costante tutto l'anno, senza le punte tipiche di altre utenze: accoppiato a un elettrolizzatore diventa un punto di flessibilità per la rete locale, capace di assorbire i surplus di produzione rinnovabile nei momenti in cui verrebbero altrimenti dispersi."))



def sezione_depuratore(riga) -> str:
    """Il depuratore come sito di produzione (domanda del 2.5).

    Stava fra gli usi di nicchia del 2.3, ma non e' un consumo: e' l'unico
    impianto comunale che offre insieme acqua, un impiego per l'ossigeno
    dell'elettrolisi e uno per il calore di scarto. Con la chiusura del 2.3 la
    domanda e' passata al 2.5 e la sezione al percorso B, accanto alle aree.

    Solo descrittiva: nessun questionario raccoglie piu' i driver fisici, e una
    tabella che compare per i pochi Comuni con dati storici del 2.3 e sparisce
    per tutti gli altri renderebbe i piani incoerenti fra loro.
    """
    if not vero(riga.get("T12_FLAG_DEPURATORI")):
        return ""
    return "\n".join([tr("### Il depuratore come sito di produzione"), "",
                      TESTO_DEPURATORE, ""])

TESTO_TERMICO_PREDEFINITO = tr("### Fabbisogno termico degli edifici pubblici (Tool 2.4)\n\nIl riscaldamento degli edifici è il caso in cui la gerarchia termodinamica si vede\ncon più chiarezza, ed è anche quello in cui l'idrogeno viene proposto più spesso a\nsproposito. La ragione è che il calore richiesto da una scuola o da un municipio si\nattesta fra i 40 e i 70 gradi: temperature che una pompa di calore raggiunge\nprelevando energia dall'ambiente, moltiplicando per tre o quattro ogni kilowattora\nelettrico consumato.\n\nBruciare idrogeno per ottenere lo stesso calore significa invece percorrere una\ncatena di trasformazioni — elettricità, elettrolisi, compressione, combustione — in\ncui ogni passaggio disperde energia. Il confronto che segue quantifica questa\ndifferenza sui consumi reali del patrimonio comunale.\n")


def sezione_termico(riga) -> str:
    """Sezione 2.4: fabbisogno termico e confronto fra le soluzioni."""
    termico = numero(riga.get("T24_FABBISOGNO_TERMICO_KWH_ANNO"))
    ottimale = riga.get("T24_SOLUZIONE_OTTIMALE")
    pulita = riga.get("T24_SOLUZIONE_PIU_PULITA")
    co2 = numero(riga.get("T24_EMISSIONI_EVITATE_KGCO2_ANNO"))

    if not termico and is_vuoto(ottimale):
        return ""

    out = [testo_da_template("A24-termico_intro_it.md", {}, TESTO_TERMICO_PREDEFINITO), ""]

    if termico:
        # stessa energia utile, due strade: quanta elettricità serve a ciascuna
        kg_h2 = termico / RENDIMENTO_CALDAIA_H2 / PCI_H2_KWH_KG
        elettrico_h2 = kg_h2 * CONSUMO_ELETTROLISI_KWH_KG
        elettrico_pdc = termico / COP_POMPA_CALORE
        rapporto = elettrico_h2 / elettrico_pdc if elettrico_pdc else None

        out.append(tr("#### Le due strade a confronto"))
        out += [tr("| Voce | Caldaia a idrogeno | Pompa di calore |"), "| --- | --- | --- |",
                riga_tab("Calore utile richiesto",
                         f"{formatta_numero(termico)} kWh/anno | "
                         f"{formatta_numero(termico)} kWh/anno"),
                riga_tab("Idrogeno necessario", f"{formatta_numero(round(kg_h2))} kg/anno | —"),
                riga_tab("Elettricità necessaria",
                         f"{formatta_numero(round(elettrico_h2))} kWh/anno | "
                         f"{formatta_numero(round(elettrico_pdc))} kWh/anno"), ""]

        elettrico_pdc_freddo = termico / COP_POMPA_CALORE_MONTAGNA
        rapporto_freddo = elettrico_h2 / elettrico_pdc_freddo if elettrico_pdc_freddo else None
        maggiorazione = (elettrico_pdc_freddo / elettrico_pdc - 1) * 100 if elettrico_pdc else 0

        if rapporto:
            out.append(tr("A parità di calore prodotto, la via dell'idrogeno consuma **{a0} volte l'energia elettrica** della pompa di calore. Il divario discende dal principio di funzionamento e non dallo stato della tecnologia: la pompa di calore sposta calore già presente nell'ambiente, l'elettrolisi lo produce da capo passando per la molecola.").format(a0=decimale(rapporto)))
            out.append("")
            out.append(tr("#### Effetto del clima"))
            out.append(tr("Il confronto sopra assume un coefficiente di prestazione stagionale di {a0}, valore corrente in pianura. In zona climatica F, con temperature di progetto sotto i -5 °C, la stessa macchina scende attorno a {a1}: il vantaggio sull'idrogeno resta netto ({a2} volte), ma il fabbisogno elettrico sale a {a3} kWh/anno, con una maggiorazione del {a4}%.").format(a0=decimale(COP_POMPA_CALORE), a1=decimale(COP_POMPA_CALORE_MONTAGNA), a2=decimale(rapporto_freddo), a3=formatta_numero(round(elettrico_pdc_freddo)), a4=decimale(maggiorazione)))
            out.append("")
            out.append(tr("Per l'amministrazione il dato rilevante è il picco di potenza che la rete elettrica locale deve reggere nei giorni di maggiore sollecitazione, più ancora del rendimento medio. Prima di elettrificare un patrimonio edilizio in quota va verificata con il distributore la capacità disponibile nelle ore critiche."))
            out.append("")
            out.append(tr("> Confronto condotto con un potere calorifico di {a0} kWh/kg, un rendimento di caldaia del {a1}%, un consumo di elettrolisi di {a2} kWh/kg e un coefficiente di prestazione stagionale di {a3} per la pompa di calore.").format(a0=decimale(PCI_H2_KWH_KG), a1=decimale(RENDIMENTO_CALDAIA_H2 * 100), a2=formatta_numero(CONSUMO_ELETTROLISI_KWH_KG), a3=decimale(COP_POMPA_CALORE)))
            out.append("")

    # --- esito dello strumento
    if not is_vuoto(ottimale) or not is_vuoto(pulita):
        out.append(tr("#### Esito dell'analisi"))
        righe = []
        if not is_vuoto(ottimale):
            righe.append(riga_tab("Soluzione economicamente ottimale", f"{str(ottimale).strip()}"))
        if not is_vuoto(pulita):
            righe.append(riga_tab("Soluzione a minori emissioni", f"{str(pulita).strip()}"))
        if co2:
            righe.append(riga_tab("Emissioni evitate", f"{circa(co2 / 1000)} tCO2/anno"))
        out += [tr("| Voce | Esito |"), "| --- | --- |"] + righe + [""]

        testo_ott = str(ottimale).strip().lower()
        testo_pul = str(pulita).strip().lower()
        h2_ottimale = "idrogeno" in testo_ott
        h2_piu_pulito = "idrogeno" in testo_pul
        pdc_ottimale = "pompa" in testo_ott or "calore" in testo_ott

        # Controllo di plausibilità: una caldaia a idrogeno non può risultare meno
        # emissiva di una pompa di calore, perché la prima consuma diverse volte
        # l'energia della seconda per lo stesso calore utile. Se l'esito lo afferma,
        # il dato è sbagliato e va segnalato invece di essere commentato.
        if h2_piu_pulito and pdc_ottimale:
            out.append(tr("> **Esito da verificare.** Il confronto energetico riportato sopra mostra che la caldaia a idrogeno consuma diverse volte l'energia della pompa di calore per produrre lo stesso calore: non può quindi risultare la soluzione a minori emissioni, a meno che l'idrogeno impiegato non provenga da un surplus altrimenti inutilizzato. Prima di procedere occorre rivedere le ipotesi inserite nel Tool 2.4, in particolare il fattore di emissione attribuito all'elettricità di rete e la provenienza dell'idrogeno."))
            out.append("")

        implausibile = h2_piu_pulito and pdc_ottimale

        if implausibile:
            pass
        elif not is_vuoto(ottimale) and not is_vuoto(pulita) and testo_ott == testo_pul:
            out.append(tr("La soluzione più conveniente coincide con quella a minori emissioni: non vi è alcun conflitto fra sostenibilità economica e obiettivo ambientale, e la decisione non richiede compromessi."))
        elif not is_vuoto(ottimale) and not is_vuoto(pulita):
            out.append(tr("La soluzione economicamente ottimale (*{a0}*) non coincide con quella a minori emissioni (*{a1}*). È una scelta politica prima che tecnica, e come tale va esplicitata nel piano: bisogna dichiarare quale criterio prevale, con quali risorse si copre l'eventuale differenza e su quale orizzonte la si recupera. Lasciare implicita questa decisione è il modo più rapido per trovarsi con un impianto che nessuno difende quando arriva il momento di finanziarlo.").format(a0=str(ottimale).strip(), a1=str(pulita).strip()))

        if h2_ottimale:
            out.append("")
            out.append(tr("L'idrogeno risulta la soluzione ottimale per il fabbisogno termico: è un esito raro. Di norma si verifica solo in presenza di condizioni particolari — edifici storici in cui non è possibile intervenire sugli impianti di distribuzione, temperature di processo elevate, o disponibilità di idrogeno di scarto già presente sul territorio. Se nessuna di queste ricorre, le ipotesi di calcolo vanno riviste prima di procedere."))
        elif termico:
            out.append("")
            out.append(tr("Prima di destinare idrogeno al riscaldamento conviene esaurire le misure che riducono il fabbisogno stesso: isolamento dell'involucro, sostituzione dei serramenti, regolazione degli impianti. Un edificio che consuma meno richiede una macchina più piccola, qualunque essa sia, e l'intervento sull'involucro ha una vita utile doppia rispetto a quella di qualsiasi generatore."))
        out.append("")

    return "\n".join(out).strip()




TESTO_PERCORSO_B_INTRO = tr("## Percorso B - L'offerta di idrogeno\n\nIl percorso B risponde alla domanda speculare rispetto al precedente: il territorio\nè in grado di produrre l'idrogeno di cui c'è bisogno, e a quali condizioni?\n\nLa risposta non dipende dalla tecnologia, che è disponibile e matura, ma da tre\nrisorse che il Comune possiede o non possiede: la superficie su cui installare\ngenerazione rinnovabile, la capacità della rete elettrica di accogliere quella\npotenza, e il consenso necessario perché entrambe si traducano in impianti\nrealizzati. Nessuna delle tre è acquisibile sul mercato, e la disponibilità di\nsuperficie determina la scala dell'intero intervento.\n\nL'analisi procede in due passaggi. Il primo censisce ciò che il territorio ha già —\nsuperfici, rinnovabili installate, margini di rete — distinguendo ciò su cui\nl'amministrazione decide da sola da ciò che dipende da terzi. Il secondo simula un\nimpianto su quella base, ora per ora lungo un anno intero, e ne restituisce\nproduzione, costo e conformità normativa.\n")

TESTO_AREE_PREDEFINITO = tr("### Aree e potenziale rinnovabile (Tool 2.5)\n\nProdurre idrogeno significa prima di tutto produrre elettricità rinnovabile, e\nquesto richiede superficie. È il vincolo che decide la scala di qualunque progetto,\nprima ancora del capitale disponibile: un elettrolizzatore si compra, un ettaro di\nterreno idoneo no.\n\nLa ricognizione che segue distingue le superfici per tipologia, perché differiscono\nper resa, costo di connessione e soprattutto per accettabilità sociale. Una\ncopertura industriale non toglie suolo a nessuno; un impianto a terra su superficie\nagricola apre una discussione che va affrontata prima della progettazione, non dopo.\n")


AREE_A_TERRA = (tr("Aree dismesse (brownfield)"), tr("Superfici incolte"),
                tr("Superficie agricola utilizzata"), tr("Aree gravate da servitù"))
AREE_SU_TETTO = (tr("Coperture industriali"), tr("Coperture civili"))
# Un punto di immissione ogni tot ettari: oltre questa soglia la superficie non
# e' collegabile a quello esistente e serve una nuova cabina. Valore di
# riferimento, non normativo: serve a distinguere "collegabile" da "da connettere".
ETTARI_PER_POD = 2.0


def _ettari(n) -> str:
    """'1 ettaro' / '21 ettari': il singolare va trattato, non arrotondato via."""
    testo = circa(n)
    return f"{testo} ettaro" if testo in ("1", "-1") else f"{testo} ettari"


def _commento_pod(disponibili: dict, pod_terra, pod_tetti) -> str:
    """Confronta superficie e punti di immissione dichiarati.

    La superficie da sola non dice se l'energia puo' uscire: senza un punto di
    immissione il collegamento va realizzato da zero, e quel costo non entra
    nelle stime del 2.6. E' il caso tipico delle aree lungo autostrada e
    ferrovia, idonee per legge ma spesso prive di connessione.
    """
    terra = sum(v for n, v in disponibili.items() if n in AREE_A_TERRA)
    tetti = sum(v for n, v in disponibili.items() if n in AREE_SU_TETTO)
    frasi = []

    for etichetta_area, mq, pod in (("a terra", terra, pod_terra),
                                    (tr("sulle coperture"), tetti, pod_tetti)):
        if mq <= 0:
            continue
        ettari = mq / 10000
        if not pod:
            frasi.append(tr("Le superfici {a0} coprono {a1} **senza alcun punto di immissione dichiarato**: il collegamento alla rete andrebbe realizzato ex novo, e il relativo costo non è compreso nelle stime di investimento del tool 2.6.").format(a0=etichetta_area, a1=_ettari(ettari)))
            continue
        per_pod = ettari / pod
        if per_pod > ETTARI_PER_POD:
            frasi.append(tr("Le superfici {a0} dispongono di {a1} punti di immissione per {a2}, pari a {a3} ettari per punto. La distribuzione è rada: una parte della superficie richiederà una connessione dedicata, che va preventivata a parte.").format(a0=etichetta_area, a1=circa(pod), a2=_ettari(ettari), a3=decimale(per_pod)))
        else:
            frasi.append(tr("Le superfici {a0} dispongono di {a1} punti di immissione per {a2}, pari a {a3} ettari per punto: la rete è già presente dove serve e il collegamento resta un'opera di allacciamento.").format(a0=etichetta_area, a1=circa(pod), a2=_ettari(ettari), a3=decimale(per_pod)))
    return " ".join(frasi)


def sezione_aree(riga) -> str:
    """Sezione 2.5: superfici, rete elettrica e attrito territoriale."""
    aree = {
        tr("Aree dismesse (brownfield)"): "T25_SUP_BROWNFIELD_MQ",
        tr("Coperture industriali"): "T25_SUP_TETTI_IND_MQ",
        tr("Coperture civili"): "T25_SUP_TETTI_CIV_MQ",
        tr("Superfici incolte"): "T25_SUP_INCOLTE_MQ",
        tr("Superficie agricola utilizzata"): "T25_SUP_SAU_MQ",
        tr("Aree gravate da servitù"): "T25_SUP_SERVITU_MQ",
    }
    disponibili = {n: (numero(riga.get(col)) or 0) for n, col in aree.items()}
    totale_mq = sum(disponibili.values())
    pubblica_mq = numero(riga.get("T25_SUP_PUBBLICA_MQ")) or 0
    fer = numero(riga.get("T25_FER_INSTALLATA_MW"))
    programmabili = numero(riga.get("T25_PROGRAMMABILI_MW"))
    cap_rete = numero(riga.get("T25_CAPACITA_RESIDUA_MW"))
    distanza = numero(riga.get("T25_DISTANZA_CABINA_PRIMARIA_KM"))
    pod_terra = numero(riga.get("T25_POD_TERRA"))
    # lo smistatore tiene separate coperture civili e industriali: qui servono
    # sommate, perche' per la connessione si comportano allo stesso modo.
    pod_civ = numero(riga.get("T25_POD_TETTI_CIV"))
    pod_ind = numero(riga.get("T25_POD_TETTI_IND"))
    pod_tetti = (None if pod_civ is None and pod_ind is None
                 else (pod_civ or 0) + (pod_ind or 0))
    sau_occupata = numero(riga.get("T25_SAU_OCCUPATA_PERC"))
    istanze = numero(riga.get("T25_PIPELINE_ISTANZE"))
    autorizzati = numero(riga.get("T25_PROGETTI_AUTORIZZATI"))

    if totale_mq == 0 and fer is None and cap_rete is None:
        return ""

    out = [testo_da_template("B25-aree_intro_it.md", {}, TESTO_AREE_PREDEFINITO), ""]

    # --- superfici
    if totale_mq > 0:
        out.append(tr("#### Superfici disponibili"))
        out += [tr("| Tipologia | Superficie | Quota |"), "| --- | --- | --- |"]
        for nome, mq in sorted(disponibili.items(), key=lambda x: -x[1]):
            if mq <= 0:
                continue
            out.append(f"| {nome} | {formatta_numero(mq / 10000)} ha | "
                       f"{decimale(mq / totale_mq * 100)}% |")
        out.append(riga_tab("**Totale**",
                            f"**{formatta_numero(totale_mq / 10000)} ha** |"))
        out.append("")

        # la leva vera: cosa il Comune controlla davvero
        if pubblica_mq > 0:
            quota_pub = pubblica_mq / totale_mq * 100
            out.append(tr("Di queste superfici, **{a0} ettari sono di proprietà pubblica**, pari {a1} del totale.").format(a0=formatta_numero(pubblica_mq / 10000), a1=percentuale_a(quota_pub)))
            if quota_pub >= 50:
                out.append(tr("È la condizione più favorevole che un Comune possa avere: la disponibilità delle aree non dipende da trattative con privati, e l'amministrazione può mettere a bando un diritto di superficie senza attendere nessuno. È anche la leva che rende un progetto attrattivo per un investitore, perché elimina il rischio più difficile da quantificare."))
            elif quota_pub >= 15:
                out.append(tr("La quota pubblica consente di avviare un primo lotto in autonomia, dimostrando la fattibilità prima di coinvolgere i proprietari privati. È una sequenza che riduce il rischio negoziale: si tratta da una posizione di progetto avviato, non di ipotesi."))
            else:
                out.append(tr("La quota pubblica è marginale: la realizzazione dipende quasi interamente dalla disponibilità dei proprietari privati. È il vincolo da affrontare per primo, perché nessun altro passaggio ha senso finché le aree non sono nella disponibilità del progetto."))
            out.append("")

    # --- rete elettrica
    if cap_rete is not None or distanza is not None or pod_terra or pod_tetti:
        out.append(tr("#### Connessione alla rete"))
        righe = []
        if fer is not None:
            righe.append(riga_tab("Rinnovabili già installate", f"{formatta_numero(fer)} MW"))
        if programmabili:
            righe.append(riga_tab("di cui fonti programmabili",
                                  f"{formatta_numero(programmabili)} MW"))
        if cap_rete is not None:
            righe.append(riga_tab("Capacità residua di rete", f"{decimale(cap_rete)} MW"))
        if distanza is not None:
            righe.append(riga_tab("Distanza dalla cabina primaria", f"{formatta_numero(distanza)} km"))
        if not is_vuoto(riga.get("T25_ENTRO_5KM_DORSALE")):
            righe.append(riga_tab("Entro 5 km dalla dorsale", f"{formatta(riga['T25_ENTRO_5KM_DORSALE'], 'T25_ENTRO_5KM_DORSALE')}"))
        if pod_terra is not None:
            righe.append(riga_tab("Punti di immissione sulle aree a terra", f"{circa(pod_terra)}"))
        if pod_tetti is not None:
            righe.append(riga_tab("Punti di immissione sulle coperture", f"{circa(pod_tetti)}"))
        out += [tr("| Parametro | Valore |"), "| --- | --- |"] + righe + [""]
        commento = _commento_pod(disponibili, pod_terra, pod_tetti)
        if commento:
            out += [commento, ""]

        if distanza is not None:
            if distanza <= 3:
                out.append(tr("Con {a0} km dalla cabina primaria la linea diretta è quasi sempre la scelta migliore: si paga il cavidotto una volta e si evita il pedaggio di trasporto per vent'anni.").format(a0=formatta_numero(distanza)))
            elif distanza >= 10:
                out.append(tr("I {a0} km che separano il sito dalla cabina primaria rendono improbabile la convenienza di una linea diretta: il costo del cavidotto supererebbe quello del pedaggio. Conviene ipotizzare la connessione alla rete pubblica e verificarne il costo nel Tool 2.6.").format(a0=formatta_numero(distanza)))
            else:
                out.append(tr("La distanza di {a0} km colloca il progetto nella fascia in cui linea diretta e rete pubblica si equivalgono: la scelta dipende dalla potenza installata, e va confrontata caso per caso nel Tool 2.6.").format(a0=formatta_numero(distanza)))
            out.append("")

        if programmabili:
            out.append(tr("La presenza di {a0} MW di fonti programmabili — idroelettrico, biomasse, recupero energetico — è una risorsa che il fotovoltaico da solo non offre: producono anche di notte e in inverno, quindi alzano le ore di funzionamento dell'elettrolizzatore e abbassano il costo dell'idrogeno. Vanno considerate nella simulazione del percorso B, caricandone il profilo orario reale.").format(a0=formatta_numero(programmabili)))
            out.append("")

    # --- attrito territoriale
    attriti = []
    if vero(riga.get("T25_FLAG_CONTESTAZIONI")):
        attriti.append(tr("Sul territorio si sono già registrate **contestazioni** su impianti rinnovabili. È l'informazione più importante di questa sezione: un progetto che non affronta il tema del consenso prima della progettazione rischia di fermarsi in fase autorizzativa, quando i costi sostenuti sono già rilevanti e le posizioni irrigidite."))
    if sau_occupata is not None and sau_occupata > 10:
        attriti.append(tr("Il {a0}% della superficie agricola comunale è già occupato da impianti. È una quota che rende il fotovoltaico a terra difficile da difendere politicamente: conviene concentrarsi su coperture e aree dismesse, che non sottraggono suolo produttivo.").format(a0=decimale(sau_occupata)))
    if istanze:
        attriti.append(f"Risultano {formatta_numero(istanze)} istanze in istruttoria"
                       + (f" e {formatta_numero(autorizzati)} progetti già autorizzati"
                          if autorizzati else "") +
                       tr(". Vanno verificate prima di ipotizzare nuove installazioni: potrebbero occupare la capacità di rete residua, che è la risorsa più contesa e meno visibile del territorio."))
    if attriti:
        out.append(tr("#### Vincoli di contesto"))
        out += [f"- {a}" for a in attriti] + [""]

    return "\n".join(out).strip()



TESTO_PRODUZIONE_PREDEFINITO = tr("### Dimensionamento della produzione (Tool 2.6)\n\nLa simulazione ricostruisce ora per ora un anno intero di esercizio: ottomilasettecentosessanta\nvalori di produzione rinnovabile, di assorbimento dell'elettrolizzatore, di carica e\nscarica dell'accumulo. Non è un dettaglio metodologico, è la sola scala a cui il\nproblema esiste davvero, perché l'idrogeno si produce quando c'è sole o vento, e non\nquando serve.\n\nDa quella simulazione discendono le tre grandezze che decidono la sostenibilità del\nprogetto: quanto idrogeno esce, quanto costa, e quanta parte è certificabile come\nrinnovabile ai sensi della normativa europea.\n")


def sezione_produzione(riga) -> str:
    """Sezione 2.6: esito della simulazione di produzione."""
    prod = numero(riga.get("T26_PRODUZIONE_H2_TON_ANNO"))
    taglia_ely = numero(riga.get("T26_TAGLIA_ELETTROLIZZATORE_MW"))
    taglia_fer = numero(riga.get("T26_TAGLIA_FER_INSTALLATA_MW"))
    bess = numero(riga.get("T26_CAPACITA_BESS_MWH"))
    rfnbo = numero(riga.get("T26_QUOTA_RFNBO_PERC"))
    curtail = numero(riga.get("T26_CURTAILMENT_PERC"))
    copertura = numero(riga.get("T26_COPERTURA_PERC"))
    lcoh = numero(riga.get("T26_LCOH_EURO_KG"))
    capex = numero(riga.get("T26_CAPEX_TOTALE_MLN"))
    payback = numero(riga.get("T26_PAYBACK_ANNI"))
    modalita = riga.get("T26_MODALITA")
    cap_rete = numero(riga.get("T25_CAPACITA_RESIDUA_MW"))

    if prod is None and taglia_ely is None:
        return ""

    out = [testo_da_template("B26-produzione_intro_it.md", {},
                             TESTO_PRODUZIONE_PREDEFINITO), ""]

    if not is_vuoto(modalita):
        out.append(tr("La simulazione è stata condotta in modalità {a0}.")
                   .format(a0=f"**{str(modalita).strip()}**"))
        out.append("")

    # --- configurazione
    righe = []
    for etichetta, valore_, unita in (
            (tr("Fotovoltaico a terra"), numero(riga.get("T26_PV_TERRA_MW")), "MW"),
            (tr("Fotovoltaico su coperture"), numero(riga.get("T26_PV_TETTI_MW")), "MW"),
            (tr("Fotovoltaico su capannoni"), numero(riga.get("T26_PV_CAPANNONI_MW")), "MW"),
            (tr("Eolico"), numero(riga.get("T26_EOLICO_MW")), "MW"),
            (tr("Potenza rinnovabile complessiva"), taglia_fer, "MW"),
            ("Elettrolizzatore", taglia_ely, "MW"),
            (tr("Accumulo elettrochimico"), bess, "MWh")):
        if valore_:
            righe.append(f"| {etichetta} | {formatta_numero(valore_)} {unita} |")
    if righe:
        out.append(tr("#### Configurazione dell'impianto"))
        out += [tr("| Componente | Taglia |"), "| --- | --- |"] + righe + [""]

    if taglia_ely and taglia_fer:
        rapporto = taglia_ely / taglia_fer * 100
        out.append(tr("L'elettrolizzatore è dimensionato al {a0}% della potenza rinnovabile installata. È il parametro che governa il compromesso centrale dell'impianto: una macchina piccola lavora molte ore ma lascia perdere i picchi di produzione, una grande li cattura tutti ma resta ferma per gran parte dell'anno, e il capitale immobilizzato pesa sul costo di ogni chilogrammo prodotto.").format(a0=decimale(rapporto)))
        out.append("")

    # --- esito produttivo
    if prod:
        kg_giorno = prod * 1000 / 365
        out.append(tr("#### Esito della simulazione"))
        righe = [riga_tab("Produzione di idrogeno", f"{circa(prod)} t/anno"),
                 riga_tab("Erogazione media", f"{formatta_numero(kg_giorno)} kg/giorno")]
        if rfnbo is not None:
            righe.append(riga_tab("Quota conforme RFNBO", f"{decimale(rfnbo)}%"))
        if curtail is not None:
            righe.append(riga_tab("Energia rinnovabile non utilizzata", f"{decimale(curtail)}%"))
        if copertura is not None:
            righe.append(riga_tab("Copertura del fabbisogno", f"{decimale(copertura)}%"))
        out += [tr("| Grandezza | Valore |"), "| --- | --- |"] + righe + [""]

    # --- conformità RFNBO
    if rfnbo is not None:
        out.append(tr("#### Conformità ai criteri RFNBO"))
        if rfnbo >= 99.5:
            out.append(tr("L'intera produzione risulta conforme ai criteri dell'Atto Delegato (UE) 2023/1184. È la condizione che apre l'accesso ai regimi di sostegno dedicati e che consente alle imprese utilizzatrici di computare l'idrogeno nelle quote obbligatorie della direttiva RED III: senza certificazione, per un'impresa Hard-to-Abate quel chilogrammo non vale nulla ai fini normativi."))
        elif rfnbo >= QUOTA_RFNBO_MINIMA_PERC:
            out.append(tr("Il {a0}% della produzione è conforme ai criteri RFNBO. La quota restante, prodotta con energia non certificabile, va venduta come idrogeno ordinario a un prezzo sensibilmente inferiore. Il piano economico deve tenere le due quote su righe distinte: un ricavo medio fra le due nasconde quanto il risultato dipenda dalla parte certificata.").format(a0=decimale(rfnbo)))
        else:
            emissioni = emissioni_h2(rfnbo)
            out.append(tr("Solo il {a0}% della produzione è conforme ai criteri RFNBO. **È una quota che mette a rischio l'intero impianto del progetto**: gran parte dell'idrogeno non sarebbe computabile nelle quote RED III né ammissibile agli incentivi dedicati, e sul piano ambientale l'insieme della produzione arriva a {a1} kg di CO2 per kg di idrogeno. Prima di procedere occorre rivedere la configurazione: aumentare la potenza rinnovabile dedicata, l'accumulo, oppure ridurre la taglia dell'elettrolizzatore.").format(a0=decimale(rfnbo), a1=formatta_numero(emissioni)))
        out.append("")

    # --- curtailment
    if curtail is not None and curtail > CURTAILMENT_ACCETTABILE_PERC:
        out.append(tr("Il {a0}% dell'energia rinnovabile prodotta non viene utilizzato, perché eccede la capacità di assorbimento dell'elettrolizzatore nei momenti di massima generazione. È energia pagata e non trasformata. Un accumulo maggiore o una taglia superiore dell'elettrolizzatore la recupererebbero: va verificato se a un costo inferiore a quello della loro installazione.").format(a0=decimale(curtail)))
        out.append("")

    # --- economia
    if lcoh is not None or capex is not None:
        out.append(tr("#### Sostenibilità economica"))
        righe = []
        if capex:
            righe.append(riga_tab("Investimento complessivo", f"{formatta_numero(capex)} milioni di Euro"))
        connessioni = numero(riga.get("T26_CAPEX_CONNESSIONI_EURO"))
        if connessioni:
            righe.append(riga_tab("di cui connessioni elettriche",
                                  f"Euro {formatta_numero(connessioni)}"))
        if lcoh is not None:
            righe.append(riga_tab("Costo livellato dell'idrogeno", f"Euro {formatta_numero(lcoh)}/kg"))
        if payback is not None:
            righe.append(riga_tab("Tempo di ritorno", f"{formatta_numero(payback)} anni"))
        out += [tr("| Voce | Valore |"), "| --- | --- |"] + righe + [""]

        if lcoh is not None:
            if lcoh <= LCOH_COMPETITIVO:
                out.append(tr("Un costo di produzione di circa Euro {a0} al chilogrammo colloca il progetto nella fascia competitiva del mercato europeo dell'idrogeno rinnovabile. La sostenibilità non dipende quindi da un contributo permanente, ma dalla capacità di contrattualizzare i volumi: senza acquirenti impegnati, un buon costo di produzione non basta.").format(a0=circa(lcoh)))
            elif lcoh <= LCOH_CRITICO:
                out.append(tr("Il costo, intorno a Euro {a0} al chilogrammo, si colloca nella fascia intermedia. Il progetto regge se assistito da un contributo in conto capitale che riduca il peso dell'ammortamento, oppure se l'idrogeno viene venduto a utilizzatori che ne hanno un obbligo normativo e per i quali l'alternativa è una sanzione, non un combustibile più economico.").format(a0=circa(lcoh)))
            else:
                out.append(tr("Il costo, intorno a Euro {a0} al chilogrammo, è **fuori mercato** rispetto ai riferimenti europei attuali. La configurazione va rivista prima di procedere: nella maggior parte dei casi la causa è un elettrolizzatore che lavora poche ore l'anno, quindi la strada è aumentare la potenza rinnovabile dedicata o ridurre la taglia della macchina.").format(a0=circa(lcoh)))
            out.append("")

        if payback is not None and payback > PAYBACK_ACCETTABILE_ANNI:
            out.append(tr("Un tempo di ritorno dell'ordine di {a0} anni eccede l'orizzonte che un'amministrazione può assumere senza un partner industriale. Il progetto va quindi costruito come partenariato pubblico-privato: il Comune conferisce aree e autorizzazioni, l'operatore porta capitale e gestione.").format(a0=circa(payback)))
            out.append("")

    # --- verifiche incrociate con il territorio
    verifiche = []
    if cap_rete and taglia_ely and taglia_ely > cap_rete:
        verifiche.append(tr("L'elettrolizzatore ({a0} MW) supera la capacità residua di rete dichiarata nel questionario 2.5 ({a1} MW). È il vincolo che più spesso determina i tempi di un progetto: va verificato con il distributore prima di qualunque altra cosa.").format(a0=formatta_numero(taglia_ely), a1=formatta_numero(cap_rete)))

    sup_terra = numero(riga.get("T26B_SUP_TERRA_HA"))
    disponibile_mq = sum(numero(riga.get(c)) or 0 for c in
                         ("T25_SUP_BROWNFIELD_MQ", "T25_SUP_INCOLTE_MQ",
                          "T25_SUP_SAU_MQ", "T25_SUP_SERVITU_MQ"))
    if sup_terra and disponibile_mq:
        quota = sup_terra * 10000 / disponibile_mq * 100
        if quota > 100:
            verifiche.append(tr("L'impianto richiede {a0} ettari a terra, più di quanti ne risultino disponibili dal questionario 2.5. La configurazione non è realizzabile così com'è: va ridotta la quota a terra a favore delle coperture, oppure esteso il perimetro oltre i confini comunali.").format(a0=formatta_numero(sup_terra)))
        elif quota > QUOTA_SUOLO_ATTENZIONE_PERC:
            verifiche.append(tr("L'impianto occuperebbe {a0} delle superfici a terra disponibili: il consumo di suolo diventa un tema da affrontare apertamente già in fase di progetto.").format(a0=percentuale(arrotonda(quota))))

    if verifiche:
        out.append(tr("#### Verifiche di coerenza con il territorio"))
        out += [f"- {v}" for v in verifiche] + [""]

    return "\n".join(out).strip()



TESTO_PREMESSA_PERCORSI = tr("## Premessa: che cosa stiamo davvero misurando\n\nL'idrogeno non è un obiettivo, è uno strumento. L'obiettivo è ridurre le emissioni\ndel territorio, e rispetto a quell'obiettivo l'idrogeno occupa una posizione precisa\ne circoscritta.\n\nLa gerarchia degli interventi di decarbonizzazione è ormai consolidata e non è\nopinabile. Al primo posto sta la riduzione dei consumi — isolare gli edifici,\nefficientare i processi, evitare gli sprechi — perché l'energia che non si consuma\nnon va né prodotta né trasportata. Al secondo posto sta l'**elettrificazione\ndiretta**: pompe di calore per il riscaldamento, veicoli a batteria per la mobilità\nurbana, forni elettrici e a induzione per i processi industriali che lo consentono.\nÈ la strada più efficiente, la più matura e quasi sempre la meno costosa.\n\nL'idrogeno viene dopo, e serve a coprire quello che resta: il **tratto finale della\ndecarbonizzazione**, i settori in cui l'elettrificazione incontra limiti fisici o\nchimici insuperabili. Sono una minoranza dei consumi complessivi, ma sono anche i\npiù difficili da abbattere, ed è per questo che meritano uno strumento dedicato.\nImpiegare idrogeno dove la batteria o la pompa di calore arrivano altrettanto bene\nnon accelera la transizione: la rallenta, perché consuma energia rinnovabile\npreziosa per ottenere un risultato che si sarebbe ottenuto con un terzo di quella\nstessa energia.\n\n### Perché questa analisi vale anche se l'idrogeno non serve\n\nC'è una conseguenza di questo ragionamento che conviene rendere esplicita fin\ndall'inizio, perché cambia il senso di tutto il documento.\n\nL'idrogeno rinnovabile si produce con elettricità rinnovabile: non esiste idrogeno\nverde senza un impianto fotovoltaico, eolico o idroelettrico che lo alimenti, e in\nquantità considerevoli, dato che ogni chilogrammo ne richiede una cinquantina di\nkilowattora. Ne discende che **misurare la capacità di un territorio di produrre\nidrogeno equivale a misurare la sua capacità di produrre energia rinnovabile**, e\nquindi la sua possibilità di decarbonizzarsi con qualunque tecnologia.\n\nLe rilevazioni che seguono censiscono superfici disponibili, capacità residua della\nrete elettrica, consumi termici degli edifici pubblici, percorrenze e costi delle\nflotte comunali, processi industriali energivori. Sono le stesse informazioni\nche servono per un piano di elettrificazione, per un Piano d'Azione per l'Energia\nSostenibile e il Clima, per una comunità energetica rinnovabile o per la\nprogrammazione degli interventi sul patrimonio edilizio.\n\nSe al termine dell'analisi risulterà che sul territorio l'idrogeno non ha un impiego\nsensato — esito legittimo e in molti casi corretto — il Comune non si troverà con un\ndocumento inutile, ma con la mappa della propria capacità di produrre energia pulita\ne con l'ordine di priorità degli interventi che la rendono realizzabile. Il valore\ndi questo Action Plan non dipende dal fatto che l'idrogeno risulti conveniente:\ndipende dal fatto che la risposta, qualunque sia, poggi su dati verificabili anziché\nsu aspettative.\n")

TESTO_PERCORSO_A_INTRO = tr("## Percorso A - La domanda di idrogeno\n\nIl percorso A risponde a una sola domanda: sul territorio comunale esiste qualcuno\nche ha bisogno di idrogeno, e per ragioni che nessuna altra tecnologia soddisfa?\n\nL'idrogeno non è un combustibile migliore degli altri: è un vettore costoso da\nprodurre, difficile da stoccare e soggetto a perdite di efficienza a ogni\npassaggio. Cercare la domanda significa quindi separare i casi in cui l'idrogeno è\nnecessario da quelli in cui sarebbe solo una scelta insostenibile, e il criterio di\nseparazione non è l'ambizione dell'amministrazione ma la termodinamica.\n\nL'analisi si articola in tre rilevazioni, condotte con altrettanti strumenti\ndel Toolkit:\n\n| Strumento | Oggetto | Domanda a cui risponde |\n| --- | --- | --- |\n| Tool 2.1 | Industria Hard-to-Abate | quali processi non possono fare a meno della molecola |\n| Tool 2.2 | Flotte e mobilità | quali mezzi la batteria non riesce a servire |\n| Tool 2.4 | Fabbisogno termico | se il riscaldamento pubblico rientri fra gli usi sensati |\n\nLe tre rilevazioni restituiscono volumi molto diversi fra loro, e il confronto\nfinale fra le componenti dice quale sarà la vera natura del progetto comunale.\n")



TESTO_PERCORSO_C_INTRO = tr("## Percorso C - Il transito e la logistica\n\nI primi due percorsi guardano dentro i confini comunali: chi consuma, chi può\nprodurre. Il terzo guarda a chi passa.\n\nUn nodo logistico non deve avere né industrie energivore né grandi superfici per\navere un ruolo nella filiera dell'idrogeno: gli basta trovarsi lungo una direttrice\npercorsa da mezzi pesanti che, per obbligo normativo, dovranno rifornirsi da\nqualche parte. È una domanda che non appartiene al territorio ma lo attraversa, e\nche si cattura soltanto se c'è una stazione dove fermarsi.\n\nLa differenza rispetto ai percorsi precedenti è sostanziale. La domanda locale si\nconosce, si contratta e si pianifica; quella di transito si stima, dipende da come\naltri costruiscono la propria rete e va contesa. Il regolamento europeo **AFIR**\nimpone una stazione di rifornimento a idrogeno ogni duecento chilometri lungo la\nrete centrale TEN-T entro il 2030: chi si colloca in un vuoto di quella maglia ha\nun vantaggio che nessun altro fattore locale può replicare, ma è un vantaggio che\nsi esaurisce nel momento in cui qualcun altro lo colma per primo.\n\nL'analisi procede in due passaggi: la valutazione della vocazione del nodo, e il\ndimensionamento della stazione che quella vocazione giustificherebbe.\n")

TESTO_TRANSITO_PREDEFINITO = tr("### Vocazione al transito (Tool 2.7)\n\nLa posizione di un Comune lungo le direttrici di traffico non è un dato che\nl'amministrazione può modificare: è una condizione data, che si sfrutta o si\nignora. Quello che l'amministrazione può fare è riconoscerla per tempo e\npredisporre gli strumenti urbanistici perché, quando un operatore cercherà un sito,\nil territorio sia pronto e non debba avviare una variante.\n")



def _verifica_potenziale(riga) -> str:
    """Confronta lo screening del 1.2 con la verifica di merito del 2.7.

    I due questionari rispondono a domande diverse: il 1.2 stima un potenziale
    sulla base di caratteristiche generali del territorio, il 2.7 verifica se
    quel potenziale regga l'esame dei dati puntuali. Il secondo può smentire il
    primo, ed è esattamente ciò che deve poter fare: uno screening che nessuna
    verifica successiva possa contraddire non è uno screening.
    """
    punteggio_12 = numero(riga.get("T12_SCORE_C"))
    tgm = numero(riga.get("T27_TGM_CAMION"))
    if punteggio_12 is None:
        return ""

    # elementi oggettivi rilevati dal 2.7, non punteggi
    conferme, smentite = [], []

    if tgm is not None:
        if tgm >= TGM_DIRETTRICE:
            conferme.append(tr("il traffico rilevato ({a0} mezzi pesanti al giorno) colloca il nodo su una direttrice di attraversamento").format(a0=formatta_numero(tgm)))
        elif tgm < TGM_MINIMO:
            smentite.append(tr("il traffico effettivamente rilevato è di {a0} mezzi pesanti al giorno, sotto la soglia che sostiene una stazione di rifornimento").format(a0=formatta_numero(tgm)))

    if vero(riga.get("T27_FLAG_AFIR_GAP")):
        conferme.append(tr("il sito colma un vuoto della rete AFIR, quindi la domanda è sostenuta da un obbligo normativo e non solo dal mercato"))
    if vero(riga.get("T27_FLAG_HUB_MERCI")):
        conferme.append(tr("la presenza di hub merci entro cinque chilometri rende la domanda concentrata e contrattualizzabile"))
    if vero(riga.get("T27_FLAG_SINERGIA_HTA")):
        conferme.append(tr("la contiguità con un distretto Hard-to-Abate consente di condividere produzione e stoccaggio con l'utenza industriale"))

    if not is_vuoto(riga.get("T27_FLAG_AREE_700BAR")) and not vero(riga.get("T27_FLAG_AREE_700BAR")):
        smentite.append(tr("il piano regolatore non individua aree compatibili con lo stoccaggio ad alta pressione, e senza quelle nessun progetto arriva in fondo all'iter autorizzativo"))

    if not conferme and not smentite:
        return ""

    out = [tr("#### Verifica del potenziale stimato"), "",
           tr("Il questionario 1.2 ha attribuito al percorso C un punteggio di {a0}, sufficiente ad aprirlo. Quel punteggio misura però un potenziale, stimato su caratteristiche generali del territorio; il questionario 2.7 verifica se quel potenziale regga l'esame dei dati puntuali, e può contraddirlo.").format(a0=formatta_numero(punteggio_12)), ""]

    if conferme:
        out.append(tr("**La verifica conferma il potenziale** per le seguenti ragioni:"))
        out += [f"- {c}" for c in conferme]
        out.append("")
    if smentite:
        out.append(tr("**La verifica solleva però questi rilievi:**"))
        out += [f"- {s}" for s in smentite]
        out.append("")

    if smentite and not conferme:
        out.append(tr("Nessun elemento rilevato dal 2.7 sostiene il potenziale stimato in fase di screening. **Il percorso C va considerato chiuso**, nonostante il punteggio iniziale: proseguire significherebbe dimensionare un'infrastruttura su una domanda che i dati non confermano. Le risorse vanno indirizzate sugli altri percorsi."))
    elif smentite and conferme:
        out.append(tr("Il quadro è misto: esistono ragioni fondate per proseguire, ma anche ostacoli che vanno rimossi prima di impegnare risorse. Nessuno dei rilievi è insuperabile, tutti richiedono però un'azione preventiva dell'amministrazione, che è precisamente ciò che il piano d'azione deve programmare."))
    else:
        out.append(tr("La verifica di merito conferma quanto stimato in fase di screening: il percorso può procedere al dimensionamento senza riserve preliminari."))
    out.append("")
    return "\n".join(out)


def sezione_transito(riga) -> str:
    """Sezione 2.7: vocazione logistica del nodo."""
    tgm = numero(riga.get("T27_TGM_CAMION"))
    snam = numero(riga.get("T27_DISTANZA_SNAM_KM"))
    scores = {c: numero(riga.get(c)) for c in
              ("T27_SCORE_C1", "T27_SCORE_C2", "T27_SCORE_C3", "T27_SCORE_GOV")}
    if tgm is None and all(v is None for v in scores.values()):
        return ""

    out = [testo_da_template("C27-transito_intro_it.md", {},
                             TESTO_TRANSITO_PREDEFINITO), ""]

    verifica = _verifica_potenziale(riga)
    if verifica:
        out += [verifica, ""]

    # --- flussi
    if tgm is not None:
        annui = tgm * 365
        out.append(tr("#### Flussi di traffico"))
        out += [tr("| Parametro | Valore |"), "| --- | --- |",
                riga_tab("Traffico giornaliero medio di mezzi pesanti", f"{formatta_numero(tgm)} mezzi/giorno"),
                riga_tab("Transiti annui", f"{formatta_numero(annui)} mezzi/anno")]
        if snam is not None and snam > 0:
            out.append(tr("| Distanza dalla dorsale di trasporto | {a0} km |").format(a0=formatta_numero(snam)))
        elif snam is not None:
            out.append(tr("| Distanza dalla dorsale di trasporto | da confermare (indicata come 0 km) |"))
        out.append("")

        if tgm >= TGM_DIRETTRICE:
            out.append(tr("Con {a0} mezzi pesanti al giorno il nodo si colloca su una **direttrice di attraversamento**. Il volume di traffico è sufficiente a sostenere una stazione di rifornimento; resta da stimare quanta parte di quel flusso si riesce effettivamente a intercettare.").format(a0=formatta_numero(tgm)))
        elif tgm >= TGM_MINIMO:
            out.append(tr("I {a0} mezzi al giorno collocano il nodo in una **fascia intermedia**. Il traffico da solo non basta a giustificare una stazione, ma può concorrere insieme ad altre componenti: una flotta locale, un'utenza industriale, un hub logistico. La stazione, se si farà, non sarà di puro transito.").format(a0=formatta_numero(tgm)))
        else:
            out.append(tr("Con {a0} mezzi al giorno **il traffico non sostiene una stazione di rifornimento**. Non è un limite del territorio ma una sua caratteristica: la vocazione al transito richiede volumi che qui non ci sono, e le risorse rendono di più sugli altri due percorsi.").format(a0=formatta_numero(tgm)))
        out.append("")

    # --- fattori qualificanti
    fattori = [
        ("T27_FLAG_AFIR_GAP", tr("Colma un vuoto della rete AFIR"),
         tr("È il fattore singolo più rilevante di questa sezione. Il regolamento europeo impone una stazione ogni {a0} km lungo la rete centrale TEN-T entro il 2030: dove quella maglia ha un vuoto, la domanda non dipende dalle scelte commerciali degli operatori ma da un obbligo di legge. È anche la condizione che rende accessibili i canali di finanziamento europei dedicati alle infrastrutture di rifornimento.").format(a0=formatta_numero(DISTANZA_AFIR_KM))),
        ("T27_FLAG_HUB_MERCI", tr("Hub merci o interporti entro 5 km"),
         tr("Cambia la natura della domanda: i mezzi che fanno capo a un interporto rientrano in deposito con regolarità, quindi la quota catturabile è molto più alta di quella di un nodo attraversato da traffico occasionale. Una domanda che rientra è una domanda contrattualizzabile.")),
        ("T27_FLAG_SINERGIA_HTA", tr("Distretto Hard-to-Abate confinante"),
         tr("Apre la possibilità di condividere produzione e stoccaggio con l'utenza industriale invece di costruirli per la sola stazione. È la configurazione economicamente più solida, perché ripartisce i costi fissi su due domande diverse e complementari: l'industria consuma in modo costante, il transito a picchi.")),
        ("T27_FLAG_ACCORDI_FILIERA", tr("Accordi di filiera già attivi"),
         tr("Indica che gli operatori del territorio si parlano già. È un capitale relazionale che accorcia i tempi: la parte più lenta di questi progetti non è la costruzione ma la costruzione del consenso fra chi dovrà usarli.")),
        ("T27_FLAG_PUMS", tr("Idrogeno nella pianificazione della mobilità"),
         tr("Se i corridoi e le aree per il rifornimento sono già negli strumenti urbanistici, l'iter autorizzativo si accorcia di anni. In caso contrario è il primo intervento da programmare, perché non costa nulla e va fatto comunque prima di qualunque investimento.")),
    ]
    presenti = [(et, testo) for col, et, testo in fattori
                if col in riga.index and vero(riga[col])]
    assenti = [(et, testo) for col, et, testo in fattori
               if col in riga.index and not is_vuoto(riga[col]) and not vero(riga[col])]

    if presenti:
        out.append(tr("#### Fattori favorevoli rilevati"))
        for et, testo in presenti:
            out.append(f"**{et}.** {testo}")
            out.append("")

    if assenti:
        out.append(tr("#### Fattori non presenti"))
        out.append(tr("Le condizioni che seguono non ricorrono sul territorio. Non sono preclusive, ma la loro assenza va messa in conto quando si valuta quanta parte del traffico la stazione riuscirà a catturare."))
        out += [f"- {et}" for et, _ in assenti]
        out.append("")

    # --- punteggi, letti come quota del rispettivo massimo
    out.append(_lettura_punteggi(scores))

    return "\n".join(out).strip()



ETICHETTE_SCORE = {
    "T27_SCORE_C1": tr("Flussi di traffico"),
    "T27_SCORE_C2": tr("Infrastrutture di supporto"),
    "T27_SCORE_C3": tr("Contesto territoriale"),
    "T27_SCORE_GOV": tr("Governance e pianificazione"),
}


def _quota_score(colonna, valore_):
    """Punteggio espresso come quota del massimo della propria scala."""
    massimo = SCORE_MAX_C.get(colonna)
    if not massimo or valore_ is None:
        return None
    return min(max(valore_ / massimo, 0.0), 1.0)


def _lettura_punteggi(scores) -> str:
    """Tabella dei punteggi e loro interpretazione.

    I quattro valori hanno scale di ampiezza diversa (17, 18, 11 e 20): letti in
    valore assoluto sarebbero incomparabili, e un 9 su contesto territoriale
    sembrerebbe uguale a un 9 su governance pur valendo quasi il doppio.
    """
    validi = {k: v for k, v in scores.items() if v is not None}
    if not validi:
        return ""

    out = [tr("#### Punteggi di valutazione"), "",
           tr("Ogni dimensione è misurata su una scala propria: la colonna della quota riporta il punteggio come percentuale del massimo ottenibile, ed è quella da leggere per confrontarle fra loro."), ""]
    out += [tr("| Dimensione | Punteggio | Quota del massimo |"), "| --- | --- | --- |"]
    quote = {}
    for colonna, valore_ in validi.items():
        massimo = SCORE_MAX_C.get(colonna)
        quota = _quota_score(colonna, valore_)
        quote[colonna] = quota
        out.append(f"| {ETICHETTE_SCORE[colonna]} | {formatta_numero(valore_)} su "
                   f"{formatta_numero(massimo)} | {decimale(quota * 100)}% |")
    out.append("")

    # --- lettura d'insieme
    forti = [ETICHETTE_SCORE[k] for k, q in quote.items() if q >= QUOTA_SCORE_FORTE]
    deboli = [ETICHETTE_SCORE[k] for k, q in quote.items() if q <= QUOTA_SCORE_DEBOLE]

    if forti:
        out.append(tr("Le dimensioni che raggiungono almeno i due terzi del punteggio ottenibile sono: ") + ", ".join(f.lower() for f in forti) + ".")
        out.append("")
    if deboli:
        out.append(tr("Restano sotto un terzo del massimo: ") +
                   ", ".join(d.lower() for d in deboli) + tr(". Su queste dimensioni le conclusioni della sezione successiva vanno prese con cautela, perché poggiano su condizioni che l'analisi non ha trovato pienamente verificate."))
        out.append("")

    # --- confronto fra capacità tecnica e capacità amministrativa
    gov = quote.get("T27_SCORE_GOV")
    tecniche = [q for k, q in quote.items() if k != "T27_SCORE_GOV"]
    if gov is not None and tecniche:
        media_tec = sum(tecniche) / len(tecniche)
        if gov < media_tec - 0.2:
            out.append(tr("La governance si ferma al {a0}% del massimo, contro il {a1}% medio delle dimensioni tecniche. **Il territorio ha le caratteristiche fisiche adatte ma non ancora gli strumenti amministrativi per valorizzarle.** È lo scarto più facile da colmare fra quelli possibili, perché dipende interamente da decisioni dell'ente e non richiede investimenti: inserire l'idrogeno negli strumenti di pianificazione e individuare le aree costa tempo, non denaro.").format(a0=decimale(gov * 100), a1=decimale(media_tec * 100)))
        elif media_tec < gov - 0.2:
            # La media delle dimensioni tecniche comprende i flussi di traffico:
            # dirla senza nominarla contraddiceva il paragrafo precedente, che
            # poteva avere appena dichiarato il traffico al massimo del punteggio.
            forti_tec = [ETICHETTE_SCORE[k] for k, q in quote.items()
                         if k != "T27_SCORE_GOV" and q >= QUOTA_SCORE_FORTE]
            frase = (tr("La governance raggiunge {a0} del massimo, contro una media {a1} sulle tre dimensioni tecniche. **L'amministrazione è più pronta del territorio.**").format(a0=percentuale(gov * 100), a1=percentuale_di(media_tec * 100)))
            if forti_tec:
                frase += (tr(" Il confronto è però su una media: ")
                          + ", ".join(f.lower() for f in forti_tec)
                          + (tr(" resta una dimensione forte")
                             if len(forti_tec) == 1 else tr(" restano dimensioni forti"))
                          + tr(", e su quella il nodo regge. Lo scarto si concentra sulle altre, che vanno colmate prima del dimensionamento."))
            else:
                frase += (tr(" È una capacità che conviene indirizzare sugli altri percorsi, dove le condizioni fisiche sono più favorevoli, oppure sulla cooperazione con i Comuni limitrofi: la preparazione amministrativa è la risorsa più scarsa di questi progetti e sprecarla su un nodo debole sarebbe un peccato."))
            out.append(frase)
        else:
            out.append(tr("Capacità tecnica e capacità amministrativa sono allineate: il territorio e l'ente procedono allo stesso passo, che è la condizione in cui i progetti arrivano in fondo."))
        out.append("")
    return "\n".join(out)


def verifica_coerenza_configurazione(riga) -> str:
    """Controlla che la configurazione scelta nel 2.8 regga i dati del 2.7.

    Il Tool 2.8 propone una configurazione ma l'utente può cambiarla: questo
    controllo verifica che la scelta finale non poggi su una dimensione che il
    questionario ha valutato debole.
    """
    config = str(riga.get("T28_CONFIGURAZIONE") or "").strip().lower()
    if not config:
        return ""

    rilievi = []
    q_flussi = _quota_score("T27_SCORE_C1", numero(riga.get("T27_SCORE_C1")))
    q_infra = _quota_score("T27_SCORE_C2", numero(riga.get("T27_SCORE_C2")))
    q_gov = _quota_score("T27_SCORE_GOV", numero(riga.get("T27_SCORE_GOV")))

    if "transito" in config and q_flussi is not None and q_flussi <= QUOTA_SCORE_DEBOLE:
        rilievi.append(tr("La configurazione scelta è di **puro transito**, ma il punteggio sui flussi di traffico raggiunge solo il {a0}% del massimo. La stazione sarebbe dimensionata su una domanda di attraversamento che il questionario non conferma: conviene verificare i dati di traffico con il gestore stradale prima di procedere.").format(a0=decimale(q_flussi * 100)))

    if ("hub" in config or "intermodale" in config) and q_infra is not None \
            and q_infra <= QUOTA_SCORE_DEBOLE:
        rilievi.append(tr("La configurazione **hub intermodale** presuppone un contorno logistico che il punteggio sulle infrastrutture non rileva ({a0}% del massimo). Va verificato che gli operatori a cui la stazione si rivolge esistano davvero sul territorio.").format(a0=decimale(q_infra * 100)))

    if ("valley" in config or "integrata" in config):
        prod = numero(riga.get("T26_PRODUZIONE_H2_TON_ANNO"))
        hta = vero(riga.get("T27_FLAG_SINERGIA_HTA"))
        if not prod and not hta:
            rilievi.append(tr("La configurazione **valley integrata** presuppone una produzione locale o un distretto industriale con cui condividere gli impianti: nessuna delle due condizioni risulta dai questionari. Senza, la stazione sostiene da sola costi dimensionati per essere ripartiti."))

    if q_gov is not None and q_gov <= QUOTA_SCORE_DEBOLE:
        rilievi.append(tr("Il punteggio di governance si ferma al {a0}% del massimo. Qualunque sia la configurazione, il primo intervento da programmare è l'adeguamento degli strumenti di pianificazione: senza, il progetto si arena in fase autorizzativa a prescindere dai suoi meriti tecnici.").format(a0=decimale(q_gov * 100)))

    if not rilievi:
        return ""
    out = [tr("#### Coerenza fra configurazione e dati rilevati"), ""]
    out += [f"- {r}" for r in rilievi]
    out.append("")
    return "\n".join(out)


TESTO_HRS_PREDEFINITO = tr("### Dimensionamento della stazione (Tool 2.8)\n\nUna stazione di rifornimento a idrogeno comprende compressori che portano il gas\nfino a 700 bar, un preraffreddamento a -40 °C richiesto dallo standard di erogazione\ne uno stoccaggio dimensionato per coprire le interruzioni di fornitura. Sono le voci\nche determinano l'investimento, e nessuna di esse dipende dal numero di mezzi\nserviti.\n\nI costi sono quindi in larga parte fissi: la stessa stazione che serve dieci mezzi\nal giorno ne può servire trenta con un aumento marginale di spesa. Il costo al\nchilogrammo dipende perciò più dalla saturazione che dal prezzo dell'impianto.\n")


def sezione_hrs(riga) -> str:
    """Sezione 2.8: dimensionamento e sostenibilità della stazione."""
    capacita = numero(riga.get("T28_CAPACITA_KG_GIORNO"))
    taglia = riga.get("T28_TAGLIA_HRS")
    config = riga.get("T28_CONFIGURAZIONE")
    supply = riga.get("T28_STRATEGIA_SUPPLY")
    potenza = numero(riga.get("T28_POTENZA_COMPRESSORE_KW"))
    dispenser = numero(riga.get("T28_N_DISPENSER"))
    area = numero(riga.get("T28_AREA_MINIMA_MQ"))
    capex = numero(riga.get("T28_CAPEX_COMPLESSIVO_EURO"))
    breakeven = numero(riga.get("T28_BREAK_EVEN_EURO_KG"))
    orizzonte = riga.get("T28_ORIZZONTE")
    quota_fcev = numero(riga.get("T28_QUOTA_FCEV_PERC"))

    if capacita is None and capex is None:
        return ""

    out = [testo_da_template("C28-hrs_intro_it.md", {}, TESTO_HRS_PREDEFINITO), ""]

    if not is_vuoto(orizzonte) and str(orizzonte).strip().lower() != "attuale":
        testo_quota = (tr(", con una quota di veicoli a celle a combustibile del {a0}% sul circolante pesante").format(a0=decimale(quota_fcev))
                       if quota_fcev else "")
        out.append(tr("Il dimensionamento è riferito all'orizzonte {a0}")
                   .format(a0=f"**{anno(orizzonte)}**") + testo_quota + ".")
        out.append("")

    # --- configurazione
    righe = []
    if not is_vuoto(config):
        righe.append(riga_tab("Configurazione", f"{str(config).strip()}"))
    if not is_vuoto(taglia):
        righe.append(riga_tab("Taglia", f"{str(taglia).strip()}"))
    if capacita:
        righe.append(riga_tab("Capacità di erogazione", f"{formatta_numero(capacita)} kg/giorno"))
        righe.append(riga_tab("Su base annua", f"{circa(capacita * 365 / 1000)} t/anno"))
    if dispenser:
        righe.append(riga_tab("Punti di erogazione", f"{formatta_numero(dispenser)}"))
    if potenza:
        righe.append(riga_tab("Potenza di compressione", f"{formatta_numero(potenza)} kW"))
    if not is_vuoto(supply):
        righe.append(riga_tab("Approvvigionamento", f"{str(supply).strip()}"))
    if righe:
        out.append(tr("#### Configurazione della stazione"))
        out += [tr("| Parametro | Valore |"), "| --- | --- |"] + righe + [""]

    # --- conformità AFIR
    if capacita:
        if capacita >= CAPACITA_AFIR_KG_GIORNO:
            out.append(tr("Con {a0} kg al giorno la stazione **soddisfa il requisito di capacità previsto dal regolamento AFIR** per le stazioni della rete centrale TEN-T, fissato a una tonnellata giornaliera. È la condizione per concorrere ai canali di finanziamento europei dedicati e per essere computata nella rete obbligatoria.").format(a0=formatta_numero(capacita)))
        else:
            out.append(tr("La capacità di {a0} kg al giorno resta sotto la tonnellata prevista dal regolamento AFIR per la rete centrale TEN-T. La stazione può servire una domanda locale, ma non concorre alla rete obbligatoria né ai canali di finanziamento a essa collegati: è una scelta legittima, purché consapevole.").format(a0=formatta_numero(capacita)))
        out.append("")

    # --- economia
    if capex is not None or breakeven is not None:
        out.append(tr("#### Sostenibilità economica"))
        righe = []
        if capex:
            righe.append(riga_tab("Investimento complessivo", f"Euro {formatta_numero(capex)}"))
            if capacita:
                per_kg = capex / (capacita * 365)
                righe.append(riga_tab("Investimento per kg erogato all'anno", f"Euro {formatta_numero(per_kg)}"))
        if breakeven is not None:
            righe.append(riga_tab("Prezzo minimo alla pompa", f"Euro {formatta_numero(breakeven)}/kg"))
        out += [tr("| Voce | Valore |"), "| --- | --- |"] + righe + [""]

        if breakeven is not None:
            litri = LITRI_DIESEL_PER_KG_H2
            equiv = breakeven / litri
            out.append(tr("Un chilogrammo di idrogeno percorre quanto circa {a0} litri di gasolio: il prezzo di {a1} Euro/kg equivale quindi a {a2} Euro per litro equivalente di gasolio.").format(a0=formatta_numero(litri), a1=formatta_numero(breakeven), a2=formatta_numero(equiv)))
            out.append("")
            if breakeven <= PREZZO_POMPA_SOSTENIBILE:
                out.append(tr("È un valore **competitivo**: a queste condizioni un operatore di trasporto non paga la conversione più di quanto pagherebbe il diesel, e la scelta smette di dipendere dagli incentivi."))
            elif breakeven <= PREZZO_POMPA_CRITICO:
                out.append(tr("È un valore **sostenibile solo per chi ha un obbligo di decarbonizzazione**: le imprese soggette a vincoli lo accettano in alternativa a una sanzione, le altre scelgono il gasolio. La stazione regge se la clientela vincolata è prevalente, condizione da verificare prima di procedere."))
            else:
                out.append(tr("È un valore **fuori mercato**. Nella maggior parte dei casi la causa non è il costo dell'impianto ma la sua saturazione: pochi mezzi al giorno spalmano i costi fissi su volumi troppo piccoli. Prima di rivedere la tecnologia conviene rivedere la domanda, cercando utenze aggiuntive o una collocazione diversa."))
            out.append("")

    # --- vincoli fisici e coerenza con il territorio
    verifiche = []
    if area:
        verifiche.append(tr("Il decreto ministeriale 23 ottobre 2018 impone distanze di sicurezza che si traducono in un lotto di almeno **{a0} m²**").format(a0=formatta_numero(area))
                         + (tr(". È una superficie che in ambito urbano è raramente disponibile senza una variante urbanistica: va individuata prima di ogni altra cosa.")
                            if area >= AREA_HRS_ATTENZIONE_MQ else
                            tr(", superficie compatibile con un'area di servizio ordinaria.")))
    if not is_vuoto(riga.get("T27_FLAG_AREE_700BAR")) and not vero(riga.get("T27_FLAG_AREE_700BAR")):
        verifiche.append(tr("Dal questionario 2.7 non risultano aree a piano regolatore compatibili con lo stoccaggio a 700 bar. È il vincolo che più spesso blocca questi progetti in fase autorizzativa, e va affrontato con l'ufficio urbanistica prima di qualunque investimento progettuale."))

    prod_locale = numero(riga.get("T26_PRODUZIONE_H2_TON_ANNO"))
    if prod_locale and capacita:
        annuo = capacita * 365 / 1000
        if prod_locale >= annuo:
            verifiche.append(tr("La produzione locale prevista dal percorso B ({a0} t/anno) copre interamente il fabbisogno della stazione ({a1} t/anno): la filiera si chiude sul territorio, senza trasporto della molecola e senza dipendenza da fornitori esterni.").format(a0=circa(prod_locale), a1=circa(annuo)))
        else:
            verifiche.append(tr("La produzione locale ({a0} t/anno) copre il {a1}% del fabbisogno della stazione: la quota restante va acquistata all'esterno, con il costo di trasporto che ne consegue.").format(a0=circa(prod_locale), a1=decimale(prod_locale / annuo * 100)))

    if verifiche:
        out.append("#### Vincoli e verifiche")
        out += [f"- {v}" for v in verifiche] + [""]

    coerenza = verifica_coerenza_configurazione(riga)
    if coerenza:
        out += [coerenza]

    return "\n".join(out).strip()


def testo_percorso_a(riga) -> str:
    """Percorso A: introduzione, tre rilevazioni, bilancio finale.

    La composizione sta in parti_percorso, cosi' il testo che finisce nel
    documento e il criterio con cui si decide se il capitolo ha dati restano
    una cosa sola e non possono divergere.
    """
    return commento_percorso(riga, "A")


def flotta_da_contare(riga):
    """Fabbisogno di idrogeno della flotta, al netto del verdetto del tool 2.2.

    Il 2.2 scrive sempre T22_FABBISOGNO_H2_TON_ANNO, anche quando conclude che
    la flotta va elettrificata: e' il fabbisogno che servirebbe SE si scegliesse
    l'idrogeno, non una domanda da soddisfare. Sommarlo comunque faceva dire al
    piano l'opposto di cio' che il tool aveva appena raccomandato, e gonfiava
    tutto quello che ne discende: massa critica, saldo, dimensionamento.

    Restituisce (contato, grezzo, elettrificabile):
      contato        quanto entra nella domanda complessiva (None se escluso)
      grezzo         il valore comunque scritto dal 2.2, per poterlo citare
      elettrificabile vero se il 2.2 ha dichiarato praticabile la batteria
    """
    grezzo = numero(riga.get("T22_FABBISOGNO_H2_TON_ANNO"))
    bev = riga.get("T22_BEV_FATTIBILE")
    elettrificabile = (not is_vuoto(bev)) and vero(bev)
    return (None if elettrificabile else grezzo), grezzo, elettrificabile


def saldo_domanda_offerta(riga, dom) -> str:
    """Confronto fra la domanda rilevata e la produzione simulata nel percorso B.

    È la grandezza che il documento non dichiarava: la domanda veniva sommata nel
    percorso A, la produzione dimensionata nel percorso B, e la differenza fra le
    due - cioè quanto idrogeno il territorio deve comprare fuori - non compariva
    in nessuna pagina. Per un piano che si fonda sul legare domanda e offerta era
    l'omissione più grave.
    """
    prod = numero(riga.get("T26_PRODUZIONE_H2_TON_ANNO"))
    if not dom or prod is None:
        return ""

    saldo = prod - dom
    copertura = prod / dom * 100 if dom else 0.0
    out = [tr("#### Saldo fra domanda e produzione locale"), "",
           tr("| Grandezza | Valore |"), "| --- | --- |",
           riga_tab("Domanda rilevata (percorso A)", f"{circa(dom)} t/anno"),
           riga_tab("Produzione simulata (percorso B)", f"{circa(prod)} t/anno"),
           f"| Saldo | {'+' if saldo >= 0 else '-'}"
           f"{circa(abs(saldo))} t/anno |",
           riga_tab("Copertura della domanda", f"{decimale(copertura)}%"), ""]

    if saldo < 0:
        out.append(tr("La produzione locale copre {a0} della domanda: restano **{a1} tonnellate all'anno da approvvigionare fuori dal territorio comunale**. Su questo divario si misura la convenienza ad aggregarsi con i Comuni limitrofi e ad aderire a un progetto di scala sovracomunale: senza quelli, la quota mancante si acquista sul mercato a prezzi su cui l'ente non ha alcuna leva.").format(a0=percentuale(copertura), a1=circa(abs(saldo))))
    elif saldo > 0:
        out.append(tr("La produzione simulata eccede la domanda locale di **{a0} tonnellate all'anno**. L'eccedenza va trattata come un rischio: un impianto che produce più di quanto il territorio consuma ha bisogno di un acquirente esterno contrattualizzato prima della costruzione, altrimenti lavora a carico parziale e il costo del chilogrammo sale in proporzione.").format(a0=circa(saldo)))
    else:
        out.append(tr("Produzione e domanda si equivalgono. La configurazione è efficiente sulla carta e fragile nei fatti: basta che un utilizzatore si sfili perché l'impianto resti scoperto, quindi il dimensionamento va accompagnato da contratti di acquisto e non da previsioni."))
    out.append("")
    return "\n".join(out)


def _nota_flotta_elettrificabile(riga) -> str:
    """Spiega perché il fabbisogno della flotta non entra nella somma."""
    _, grezzo, elettrificabile = flotta_da_contare(riga)
    if not (elettrificabile and grezzo):
        return ""
    return (tr("> La flotta è stata esclusa dal totale deliberatamente. Il tool 2.2 ha calcolato {a0} t/anno di idrogeno per i mezzi analizzati, ma ha anche concluso che per quegli stessi mezzi la batteria è praticabile. Quel valore indica quanto idrogeno servirebbe qualora si scegliesse l'idrogeno, e sommarlo qui significherebbe dimensionare un impianto su una domanda che il piano raccomanda di non creare. La flotta rientra nel piano come intervento di elettrificazione, da realizzare comunque e prima.").format(a0=circa(grezzo)))


def bilancio_domanda(riga, ind, flotta, dom) -> str:
    """Sintesi finale del percorso A: quanto pesa la domanda e cosa comporta."""
    nota_flotta = _nota_flotta_elettrificabile(riga)

    if not dom:
        testo = [tr("### Bilancio della domanda"), ""]
        if nota_flotta:
            testo += [tr("Per questo Comune non risulta una domanda di idrogeno da soddisfare."), "", nota_flotta, "",
                      tr("Resta da verificare la domanda industriale, che è l'unica componente continua su tutto l'anno e quindi quella che determina la sostenibilità di qualunque impianto.")]
        else:
            testo.append(
                tr("Per questo Comune non è stato quantificato alcun fabbisogno di idrogeno. L'analisi dei percorsi resta parziale finché i questionari sulla domanda industriale e sulle flotte non vengono completati: senza un volume, nessuna delle valutazioni successive su produzione e logistica può essere dimensionata."))
        return "\n".join(testo)

    kg_giorno = dom * 1000 / GIORNI_OPERATIVI
    bus_eq = kg_giorno / CONSUMO_BUS_KG_GIORNO
    litri = dom * 1000 * LITRI_DIESEL_PER_KG_H2
    co2_unit = co2_evitata_kg_per_kg_h2(riga)
    co2 = dom * co2_unit
    quota_rfnbo = numero(riga.get("T26_QUOTA_RFNBO_PERC"))

    out = [tr("### Bilancio della domanda"), ""]
    out.append(tr("Sommando le rilevazioni, la domanda potenziale complessiva del territorio ammonta a **{a0} tonnellate di idrogeno all'anno**, pari a circa {a1} kg al giorno su {a2} giorni operativi.").format(a0=circa(dom), a1=formatta_numero(kg_giorno), a2=GIORNI_OPERATIVI))
    out.append("")
    if nota_flotta:
        out += [nota_flotta, ""]

    if ind and flotta:
        quota_ind = ind / (ind + flotta) * 100
        out.append(tr("Il valore somma due domande di natura diversa, che non si sovrappongono. La **domanda di processo** riguarda l'idrogeno impiegato dentro il ciclo produttivo delle imprese, come materia prima o come combustibile per il calore ad alta temperatura: non comprende i mezzi di quelle stesse aziende. La **domanda di mobilità** riguarda i veicoli, pubblici e privati, censiti separatamente."))
        out.append("")
        out += [tr("| Componente | Fabbisogno | Quota |"), "| --- | --- | --- |",
                riga_tab("Processi industriali (Tool 2.1)",
                         f"{circa(ind)} t/anno | {decimale(quota_ind)}%"),
                riga_tab("Mobilità e flotte (Tool 2.2)",
                         f"{circa(flotta)} t/anno | {decimale(100 - quota_ind)}%"),
                ""]

        if quota_ind >= 70:
            out.append(tr("La domanda è **trainata dall'industria**: il progetto va costruito attorno agli utilizzatori privati, con il Comune nel ruolo di facilitatore autorizzativo e garante del percorso partecipativo più che di investitore diretto."))
        elif quota_ind <= 30:
            out.append(tr("La domanda è **trainata dalla flotta pubblica**: il Comune ha controllo diretto sull'utenza principale e può quindi impegnare volumi certi in sede di gara. È la configurazione che rende più semplice la bancabilità, perché elimina il rischio di mercato."))
        else:
            out.append(tr("Domanda pubblica e privata si equivalgono: la configurazione più adatta è un accordo di programma che vincoli entrambe le componenti prima dell'investimento infrastrutturale."))
        out.append("")

    # --- ordini di grandezza
    # Le equivalenze dipendono da cosa consuma l'idrogeno: una domanda di processo
    # non si traduce in autobus ne' in litri di gasolio.
    solo_processo = bool(ind) and not flotta
    out.append(tr("#### Ordini di grandezza della domanda"))
    righe_eq = [riga_tab("Domanda complessiva", f"{circa(dom)} t/anno"),
                riga_tab("Erogazione media giornaliera", f"{formatta_numero(kg_giorno)} kg/giorno")]

    if solo_processo:
        sm3 = dom * 1000 * SM3_METANO_PER_KG_H2
        co2_metano = dom * (CO2_METANO_SOSTITUITO_KG_KG_H2 - emissioni_h2(quota_rfnbo))
        co2_grigio = dom * (EMISSIONI_H2_GRIGIO_KG_CO2_KG - emissioni_h2(quota_rfnbo))
        righe_eq += [
            riga_tab("Metano sostituito, a pari energia utile",
                     f"{circa(sm3)} Sm³/anno"),
            tr("| Emissioni evitate sul calore di processo | {a0} tCO2/anno |").format(a0=circa(co2_metano)),
            riga_tab("Emissioni evitate se sostituisce idrogeno grigio",
                     f"{circa(co2_grigio)} tCO2/anno")]
    else:
        righe_eq += [
            riga_tab("Equivalente in autobus urbani alimentabili",
                     f"{tr('circa')} {circa(bus_eq, 1)} {tr('mezzi')}"),
            riga_tab("Gasolio sostituito", f"{formatta_numero(litri)} litri/anno"),
            riga_tab("Emissioni evitate al netto della produzione",
                     f"{circa(co2)} tCO2/anno")]

    out += [tr("| Riferimento | Valore |"), "| --- | --- |"] + righe_eq + [""]

    if solo_processo:
        out.append(tr("> La domanda rilevata è interamente di processo: non alimenta veicoli, e il termine di confronto non è il gasolio ma ciò che l'impianto brucia o acquista oggi. Le due righe sulle emissioni corrispondono alle due situazioni possibili: idrogeno che sostituisce metano in un forno, oppure idrogeno che sostituisce idrogeno grigio da reforming là dove la molecola entra nella reazione. Quale delle due valga dipende dal processo, e il processo si accerta azienda per azienda."))
        out.append("")
        # Un numero negativo in tabella passa inosservato, e qui dice una cosa
        # decisiva: con questa quota RFNBO sostituire metano peggiora il bilancio.
        if co2_metano <= 0:
            out.append(tr("**Il primo valore della tabella è negativo.** Alla quota di conformità RFNBO risultante dalla simulazione, un chilogrammo di questo idrogeno porta con sé più CO2 di quanta se ne eviti smettendo di bruciare metano: la sostituzione sul calore di processo **peggiorerebbe il bilancio di {a0} tonnellate all'anno**. Resta un beneficio solo dove l'idrogeno sostituisce idrogeno grigio, cioè negli usi come materia prima. Non è un limite della tecnologia ma della sua alimentazione: il beneficio climatico torna positivo solo aumentando la quota certificata rinnovabile, ed è il motivo per cui la configurazione del percorso B va rivista prima di procedere.").format(a0=formatta_numero(abs(co2_metano))))
            out.append("")

    if quota_rfnbo is None:
        out.append(tr("> **Le emissioni evitate sono calcolate nell'ipotesi peggiore**, cioè idrogeno prodotto con elettricità di rete non certificata: in quel caso ogni chilogrammo ne costa {a0} di CO2, più dell'idrogeno da metano. Il percorso B, se sviluppato, restituisce la quota effettivamente conforme ai criteri RFNBO e il bilancio va ricalcolato su quella.").format(a0=decimale(emissioni_h2(None))))
        out.append("")
    elif quota_rfnbo < 100:
        out.append(tr("> Il calcolo tiene conto che solo il {a0}% dell'idrogeno risulta conforme ai criteri RFNBO: la parte restante viene prodotta con elettricità di rete e porta con sé {a1} kg di CO2 per kg di idrogeno.").format(a0=decimale(quota_rfnbo), a1=formatta_numero(FATTORE_RETE_KG_CO2_KWH * CONSUMO_ELETTROLISI_KWH_KG)))
        out.append("")

    if co2_unit <= 0 and not solo_processo:
        out.append(tr("**La sostituzione peggiora il bilancio delle emissioni.** Con l'idrogeno prodotto nelle condizioni ipotizzate, ogni chilogrammo emette più CO2 del gasolio che sostituisce. Non è un difetto della tecnologia ma della sua alimentazione: finché l'elettrolisi non è certificata rinnovabile, la conversione non produce alcun beneficio climatico."))
        out.append("")

    # --- saldo fra la domanda rilevata e la produzione simulata nel percorso B
    # È il numero centrale del documento e prima non compariva: il piano
    # affermava di legare domanda e offerta e non ne dichiarava la differenza.
    out.append(saldo_domanda_offerta(riga, dom))

    # --- massa critica
    provvisoria = domanda_provvisoria(riga)
    out.append(tr("#### Massa critica"))
    if dom >= SOGLIA_MASSA_CRITICA_TON and provvisoria:
        out.append(tr("Il volume ipotizzato supera le {a0} t/anno assunte come soglia di sostenibilità economica per un progetto autonomo. **Il confronto non è però concludente**: il fabbisogno da cui deriva poggia su aziende il cui processo produttivo non è stato classificato, quindi non è accertato né che l'idrogeno serva né in quale quantità. La soglia va riverificata dopo il controllo dei codici ATECO presso le imprese, e fino a quel momento nessuna decisione di investimento può appoggiarsi su questo dato.").format(a0=circa(SOGLIA_MASSA_CRITICA_TON)))
    elif dom >= SOGLIA_MASSA_CRITICA_TON:
        out.append(tr("Il volume supera le {a0} t/anno assunte come soglia di sostenibilità economica per un progetto di conversione autonomo, corrispondenti a una flotta di una decina di mezzi pesanti in servizio continuo. **La domanda locale è di per sé sufficiente** a giustificare un'infrastruttura dedicata: la questione diventa la sua contrattualizzazione, non la sua esistenza.").format(a0=circa(SOGLIA_MASSA_CRITICA_TON)))
    elif dom >= SOGLIA_DOMANDA_MINIMA_TON:
        out.append(tr("Il volume si colloca fra le {a0} e le {a1} t/anno: **una fascia intermedia**, in cui un progetto autonomo resta fragile ma l'aggregazione con utenze di Comuni limitrofi, o con il traffico di transito, può portare rapidamente il bacino sopra la soglia di sostenibilità. È la situazione in cui la cooperazione sovracomunale produce il maggior beneficio marginale.").format(a0=formatta_numero(SOGLIA_DOMANDA_MINIMA_TON), a1=circa(SOGLIA_MASSA_CRITICA_TON)))
    else:
        out.append(tr("Il volume resta sotto le {a0} t/anno: **la domanda locale non basta** a sostenere una filiera dedicata. Questo non esclude l'idrogeno dal futuro del Comune, ma sposta il baricentro dell'azione: nel breve periodo conviene puntare su una fornitura esterna per usi dimostrativi, e nel medio periodo lavorare sull'aggregazione della domanda a scala d'ambito.").format(a0=formatta_numero(SOGLIA_DOMANDA_MINIMA_TON)))
    out.append("")
    # La nota deve dichiarare i parametri effettivamente usati sopra: con una
    # domanda di solo processo citava autobus e gasolio che non comparivano.
    if solo_processo:
        out.append(tr("> Equivalenze calcolate a pari energia utile, con un potere calorifico inferiore di {a0} kWh per Sm³ di gas naturale e {a1} kg di CO2 per Sm³ bruciato; l'idrogeno grigio da reforming è assunto a {a2} kg di CO2 per kg.").format(a0=decimale(PCI_METANO_KWH_SM3), a1=formatta_numero(EMISSIONI_METANO_KG_CO2_SM3), a2=decimale(EMISSIONI_H2_GRIGIO_KG_CO2_KG)))
    else:
        out.append(tr("> Equivalenze calcolate con i parametri di riferimento nazionali: {a0} kg/giorno per autobus urbano, {a1} km/kg per il mezzo pesante a idrogeno contro {a2} km/litro per il corrispondente diesel.").format(a0=formatta_numero(CONSUMO_BUS_KG_GIORNO), a1=decimale(EFFICIENZA_H2_KM_KG), a2=decimale(EFFICIENZA_DIESEL_KM_LITRO)))

    return "\n".join(out)


def parti_percorso(riga, codice: str):
    """Restituisce (premessa, sezioni) del percorso, tenute separate.

    La premessa e' identica per tutti i Comuni: se le sezioni che la seguono sono
    vuote, il capitolo non ha nulla da dire e non va aperto. Prima le due cose
    erano concatenate e un percorso senza dati usciva come titolo + tre capoversi
    di inquadramento, cioe' una sezione promessa dall'indice e priva di numeri.
    """
    if codice == "A":
        premessa = testo_da_template("A00-percorso_intro_it.md", {},
                                     TESTO_PERCORSO_A_INTRO)
        sezioni = [sezione_hta(riga), sezione_flotte(riga),
                   sezione_termico(riga)]
        ind = numero(riga.get("T21_FABBISOGNO_H2_TON_ANNO"))
        flotta, _, _ = flotta_da_contare(riga)
        valori = [v for v in (ind, flotta) if v is not None]
        dom = sum(valori) if valori else None
        sezioni.append(bilancio_domanda(riga, ind, flotta, dom))
        return premessa, [s for s in sezioni if sostanziale(s)]

    if codice == "B":
        premessa = testo_da_template("B00-percorso_intro_it.md", {},
                                     TESTO_PERCORSO_B_INTRO)
        sezioni = [sezione_aree(riga), sezione_depuratore(riga),
                   sezione_produzione(riga)]
        return premessa, [s for s in sezioni if sostanziale(s)]

    if codice == "C":
        premessa = testo_da_template("C00-percorso_intro_it.md", {},
                                     TESTO_PERCORSO_C_INTRO)
        sezioni = [sezione_transito(riga), sezione_hrs(riga)]
        return premessa, [s for s in sezioni if sostanziale(s)]

    return "", []


def commento_percorso(riga, codice: str) -> str:
    """Lettura del singolo percorso, prima delle tabelle."""
    premessa, sezioni = parti_percorso(riga, codice)
    if not sezioni:
        return ""
    return "\n\n".join([p for p in [premessa] + sezioni if p])



# =============================================================================
# PASSO 3 - IL PIANO D'AZIONE
# Struttura richiesta dall'Application Form del progetto (WP 2.3):
#   1. valutazione delle infrastrutture attuali e delle lacune
#   2. cronoprogramma con traguardi intermedi
#   3. attività specifiche di competenza comunale
#   4. sostenibilità economica e impatto climatico
# =============================================================================

TESTO_PIANO_INTRO = tr("## Il piano d'azione\n\nLe sezioni precedenti hanno risposto a tre domande: chi consuma, chi può produrre,\nchi transita. Questa risponde alla quarta, che è l'unica che riguarda direttamente\nl'amministrazione: che cosa fare, in che ordine e con quali risorse.\n\nIl piano che segue è articolato secondo i quattro elementi che il progetto H2READY\nrichiede a ciascun Action Plan comunale: la ricognizione delle infrastrutture\nesistenti e delle lacune da colmare, il cronoprogramma con i traguardi intermedi,\nle attività specifiche di competenza comunale e la valutazione di sostenibilità\neconomica e climatica.\n\nOgni azione elencata discende da un dato rilevato nelle sezioni precedenti. Dove il\ndato manca, l'azione consiste nel raccoglierlo.\n")


def _stato_infrastrutture(riga):
    """Ricognizione delle infrastrutture esistenti, per ambito."""
    voci = []

    # produzione
    fer = numero(riga.get("T25_FER_INSTALLATA_MW"))
    progr = numero(riga.get("T25_PROGRAMMABILI_MW"))
    if fer:
        testo = f"{formatta_numero(fer)} MW di rinnovabili in esercizio"
        if progr:
            testo += (tr(", di cui {a0} MW programmabili, utilizzabili anche nelle ore senza sole").format(a0=formatta_numero(progr)))
        voci.append((tr("Generazione rinnovabile"), testo, "presente"))
    else:
        voci.append((tr("Generazione rinnovabile"),
                     tr("nessun impianto rilevante censito sul territorio"), "lacuna"))

    # rete
    cap = numero(riga.get("T25_CAPACITA_RESIDUA_MW"))
    dist = numero(riga.get("T25_DISTANZA_CABINA_PRIMARIA_KM"))
    if cap is not None:
        testo = tr("{a0} MW di capacità residua").format(a0=formatta_numero(cap))
        if dist is not None:
            testo += f", a {formatta_numero(dist)} km dalla cabina primaria"
        stato = "presente" if cap >= 1 else "lacuna"
        voci.append((tr("Rete elettrica"), testo, stato))
    else:
        voci.append((tr("Rete elettrica"),
                     tr("capacità residua non verificata con il distributore"), "lacuna"))

    # produzione di idrogeno
    prod = numero(riga.get("T26_PRODUZIONE_H2_TON_ANNO"))
    if prod:
        voci.append((tr("Produzione di idrogeno"),
                     tr("nessun impianto esistente; il percorso B ne ipotizza uno da {a0} t/anno").format(a0=circa(prod)),
                     "da realizzare"))
    else:
        voci.append((tr("Produzione di idrogeno"),
                     tr("nessun impianto esistente né dimensionato"), "lacuna"))

    # rifornimento
    hrs = numero(riga.get("T28_CAPACITA_KG_GIORNO"))
    if hrs:
        voci.append((tr("Stazione di rifornimento"),
                     tr("nessuna stazione esistente; il percorso C ne dimensiona una da {a0} kg/giorno").format(a0=formatta_numero(hrs)), "da realizzare"))
    else:
        voci.append((tr("Stazione di rifornimento"),
                     tr("nessuna stazione esistente né dimensionata"), "lacuna"))

    # stoccaggio e trasporto
    snam = numero(riga.get("T27_DISTANZA_SNAM_KM"))
    if snam is not None and snam > 0:
        stato = "presente" if snam <= 10 else "lacuna"
        voci.append((tr("Trasporto della molecola"),
                     tr("dorsale di trasporto a {a0} km; ").format(a0=formatta_numero(snam))
                     + (tr("distanza compatibile con un allacciamento futuro")
                        if snam <= 10 else
                        tr("distanza che rende improbabile un collegamento diretto nel breve periodo")), stato))
    elif snam is not None:
        # Una distanza pari a zero e' quasi sempre un campo non compilato, non un
        # metanodotto che passa dentro il Comune: letta come caso migliore
        # produceva uno "Presente" dove invece il dato manca.
        voci.append((tr("Trasporto della molecola"),
                     tr("distanza dalla dorsale indicata come zero: valore da confermare, perché un campo non compilato produce lo stesso risultato"),
                     "lacuna"))

    # aree
    area = numero(riga.get("T28_AREA_MINIMA_MQ"))
    if area and not vero(riga.get("T27_FLAG_AREE_700BAR")):
        voci.append((tr("Aree urbanisticamente compatibili"),
                     tr("servono almeno {a0} m² per la stazione, ma il piano regolatore non individua aree idonee allo stoccaggio ad alta pressione").format(a0=formatta_numero(area)), "lacuna"))

    # La voce "Strumenti di pianificazione" stava qui e non c'e' piu'. La
    # domanda che la alimentava e' stata tolta dal 1.2 il 4 agosto 2026, in
    # italiano e in sloveno: da allora la colonna arrivava vuota, il vuoto
    # finiva nel ramo else e ogni piano accusava il Comune di non avere
    # l'idrogeno nei propri strumenti di pianificazione, vero o no. Un dato che
    # nessuno raccoglie piu' non puo' produrre una lacuna: si toglie la voce,
    # non si indovina la risposta.

    return voci


def testo_piano(riga, livello, profilo) -> str:
    """Passo 3: il piano d'azione nei quattro elementi richiesti."""
    dedicato = f"6-piano_{livello}_{profilo}_it.md"
    if os.path.exists(dedicato):
        return leggi_md(dedicato)

    out = [testo_da_template("6-piano_intro_it.md", {}, TESTO_PIANO_INTRO), ""]
    out += [_sezione_infrastrutture(riga), ""]
    out += [_sezione_cronoprogramma(riga, livello, profilo), ""]
    out += [_sezione_attivita(riga, profilo), ""]
    out += [_sezione_investimento(riga, livello), ""]
    out += [_sezione_sostenibilita(riga), ""]
    return "\n".join(p for p in out if p).strip()


def _sezione_infrastrutture(riga) -> str:
    """Elemento 1: stato delle infrastrutture e lacune da colmare."""
    voci = _stato_infrastrutture(riga)
    out = [tr("### Stato delle infrastrutture e lacune da colmare"), "",
           tr("La ricognizione distingue ciò che esiste da ciò che manca. È la base del cronoprogramma: le lacune diventano azioni, nell'ordine in cui si condizionano l'una con l'altra."), ""]
    out += [tr("| Ambito | Situazione rilevata | Stato |"), "| --- | --- | --- |"]
    etichette = {"presente": tr("Presente"), "lacuna": tr("Lacuna"),
                 "da realizzare": tr("Da realizzare")}
    for ambito, testo, stato in voci:
        out.append(f"| {ambito} | {testo} | {etichettatura(etichette[stato])} |")
    out.append("")

    lacune = [a for a, _, s in voci if s == "lacuna"]
    if lacune:
        out.append(f"Le lacune riguardano {len(lacune)} ambiti su {len(voci)}: "
                   + ", ".join(l.lower() for l in lacune) + ".")
        out.append("")
        if tr("Rete elettrica") in lacune:
            out.append(tr("Fra queste, la verifica della capacità di rete va affrontata per prima: è l'unica che può rendere irrealizzabile l'intero progetto e non dipende da risorse dell'ente, ma dai tempi del distributore. Si ottiene con una richiesta di preventivo di connessione al distributore competente, indicando il punto di consegna e la potenza ipotizzata; l'azione è collocata nella prima fase del cronoprogramma ed è quantificata nel prospetto dell'impegno comunale, entrambi più avanti in questa sezione."))
        elif tr("Strumenti di pianificazione") in lacune:
            out.append(tr("Fra queste, l'inserimento dell'idrogeno negli strumenti di pianificazione è la sola che non richieda risorse economiche e che condizioni tutte le altre: senza, ogni intervento successivo passa da una variante."))
        out.append("")
    return "\n".join(out)


def etichettatura(testo):
    """Le celle non interpretano il grassetto: si restituisce il testo semplice."""
    return testo



def _sezione_cronoprogramma(riga, livello, profilo) -> str:
    """Elemento 2: cronoprogramma con traguardi intermedi, per fase della filiera."""
    out = [tr("### Cronoprogramma di sviluppo"), "",
           tr("Le fasi seguono l'ordine in cui si condizionano: non si dimensiona un impianto senza conoscere la capacità di rete, non si autorizza senza aree individuate, non si costruisce senza contratti di acquisto. Ogni traguardo è la condizione del successivo."), ""]

    # orizzonti derivati dai dati, se ci sono
    avvio_flotta = numero(riga.get("T22_ANNO_AVVIO"))
    completa_flotta = numero(riga.get("T22_ANNO_FLOTTA_CONVERTITA"))
    orizzonte_hrs = riga.get("T28_ORIZZONTE")

    fasi = {
        "L1": [
            ("0-6 mesi", tr("Impostazione"),
             tr("Nomina del referente interno per la transizione energetica e richiesta formale al distributore della capacità residua di rete.")),
            ("6-12 mesi", tr("Conoscenza"),
             tr("Completamento del bilancio energetico comunale e del catasto delle flotte, con le percorrenze reali dei mezzi.")),
            ("12-24 mesi", tr("Pianificazione"),
             tr("Inserimento dell'idrogeno negli strumenti di pianificazione energetica e individuazione preliminare delle aree idonee.")),
            ("24-36 mesi", tr("Prefattibilità"),
             tr("Studio di prefattibilità sul primo caso d'uso e verifica dell'interesse degli utilizzatori individuati.")),
        ],
        "L2": [
            ("0-6 mesi", tr("Selezione"),
             tr("Scelta del caso d'uso prioritario e definizione del perimetro tecnico, con verifica della capacità di rete disponibile.")),
            ("6-12 mesi", tr("Fattibilità"),
             tr("Studio di fattibilità tecnico-economica con analisi degli investimenti e dei costi di esercizio, e prima manifestazione di interesse degli utilizzatori.")),
            ("12-24 mesi", tr("Autorizzazioni"),
             tr("Individuazione dell'area, variante urbanistica se necessaria e avvio "
             "dell'iter autorizzativo.")),
            ("24-36 mesi", tr("Finanziamento"),
             tr("Candidatura a bandi regionali, nazionali o europei, con i contratti di acquisto preliminari come allegato.")),
        ],
        "L3": [
            ("0-6 mesi", "Governance",
             tr("Definizione del modello di business, della forma societaria e degli impegni reciproci fra i soggetti coinvolti.")),
            ("6-12 mesi", tr("Progettazione"),
             tr("Progettazione definitiva, chiusura del piano finanziario e sottoscrizione dei contratti di acquisto pluriennali.")),
            ("12-24 mesi", tr("Affidamento"),
             tr("Gara e affidamento, anche in forma aggregata con i Comuni limitrofi.")),
            ("24-36 mesi", tr("Realizzazione"),
             tr("Costruzione, messa in esercizio e avvio del monitoraggio delle prestazioni.")),
        ],
    }
    out += [tr("| Orizzonte | Fase | Traguardo |"), "| --- | --- | --- |"]
    for orizzonte, fase, azione in fasi.get(livello, fasi["L1"]):
        out.append(f"| {orizzonte} | {fase} | {azione} |")
    out.append("")

    # --- sviluppo per segmento della filiera
    segmenti = []
    prod = numero(riga.get("T26_PRODUZIONE_H2_TON_ANNO"))
    if prod and "B" in (profilo or ""):
        segmenti.append((tr("Approvvigionamento"),
                         tr("Realizzazione dell'impianto di produzione da {a0} t/anno. È il segmento con i tempi autorizzativi più lunghi e va avviato per primo, anche se entrerà in esercizio per ultimo.").format(a0=circa(prod))))
    elif "A" in (profilo or "") or "C" in (profilo or ""):
        segmenti.append((tr("Approvvigionamento"),
                         tr("In assenza di produzione locale, l'idrogeno va acquistato da fornitori esterni. Il primo passo è una manifestazione di interesse sul mercato, per conoscere prezzi e condizioni reali invece di stimarli.")))

    hrs = numero(riga.get("T28_CAPACITA_KG_GIORNO"))
    if hrs:
        segmenti.append((tr("Distribuzione"),
                         tr("Stazione di rifornimento da {a0} kg/giorno").format(a0=formatta_numero(hrs))
                         + (tr(", riferita all'orizzonte {a0}").format(a0=anno(orizzonte_hrs))
                            if not is_vuoto(orizzonte_hrs)
                            and str(orizzonte_hrs).strip().lower() != "attuale" else "")
                         + tr(". Va realizzata prima dei mezzi che deve servire: un veicolo senza rifornimento resta fermo, una stazione senza veicoli resta sottoutilizzata ma funziona.")))

    stocc = numero(riga.get("T28_AREA_MINIMA_MQ"))
    if stocc:
        segmenti.append((tr("Stoccaggio"),
                         tr("Lo stoccaggio è parte della stazione e ne determina l'ingombro: il lotto deve misurare almeno {a0} m². L'individuazione dell'area è il primo atto di competenza esclusivamente comunale dell'intera filiera.").format(a0=formatta_numero(stocc))))

    if avvio_flotta and completa_flotta:
        segmenti.append((tr("Utilizzo finale"),
                         tr("Conversione della flotta comunale a partire dal {a0}, seguendo il fine vita dei mezzi, con completamento previsto entro il {a1}. La sostituzione anticipata di mezzi ancora efficienti non è né economica né sostenibile.").format(a0=formatta_numero(avvio_flotta), a1=formatta_numero(completa_flotta))))
    else:
        flotta = numero(riga.get("T22_FABBISOGNO_H2_TON_ANNO"))
        if flotta:
            segmenti.append((tr("Utilizzo finale"),
                             tr("Conversione progressiva della flotta comunale, per un fabbisogno a regime di {a0} t/anno. Il ritmo va allineato al fine vita dei mezzi.").format(a0=circa(flotta))))

    if segmenti:
        out.append(tr("#### Sviluppo per segmento della filiera"))
        for nome, testo in segmenti:
            out.append(f"**{nome}.** {testo}")
            out.append("")

    out.append(_sezione_impegno_comune(riga, livello, profilo))
    return "\n".join(out)


def _sezione_impegno_comune(riga, livello, profilo) -> str:
    """Quante giornate di lavoro costa al Comune il primo anno di questo piano.

    È la voce che non compare in nessun quadro economico e che decide se il
    piano parte: fra i Comuni pilota la carenza di personale è l'ostacolo
    indicato più spesso, molto prima delle risorse finanziarie. Dire cosa fare
    senza dire quanto tempo costa lascia la decisione senza il dato che serve.
    """
    mancanti = questionari_mancanti(riga)
    cap_nota = numero(riga.get("T25_CAPACITA_RESIDUA_MW")) is not None
    ha_area = numero(riga.get("T28_AREA_MINIMA_MQ")) or numero(riga.get("T26_CAPEX_TOTALE_MLN"))

    # (attività, scadenza, mezze giornate, chi, delegabile a)
    voci = []
    if mancanti:
        mezze = max(1, round(len(mancanti) * 0.8))
        quanti = (tr("il questionario mancante") if len(mancanti) == 1
                  else f"i {len(mancanti)} questionari mancanti")
        voci.append((f"Completare {quanti}", "3 mesi", mezze,
                     tr("Ufficio tecnico"), "Consulente o Regione"))
    if not cap_nota:
        voci.append((tr("Richiedere al distributore la capacità residua di rete"),
                     "3 mesi", 1, tr("Ufficio tecnico"), "No"))
    voci.append((tr("Diagnosi energetica degli edifici pubblici"), "6 mesi", 1,
                 tr("Ufficio tecnico, per il solo affidamento"),
                 "ESCO o professionista"))
    if ha_area:
        voci.append((tr("Individuazione dell'area e verifica urbanistica"),
                     "6 mesi", 3, tr("Ufficio tecnico"), "No"))
    if livello != "L1":
        voci.append((tr("Manifestazione di interesse verso operatori e aziende"),
                     "9 mesi", 2, tr("Ufficio tecnico con la parte politica"),
                     tr("Agenzia per l'energia o consorzio")))
        voci.append((tr("Delibera di indirizzo e passaggio in Giunta"), "12 mesi", 2,
                     tr("Segreteria con l'ufficio tecnico"), "No"))
    if "B" in (profilo or "") or "C" in (profilo or ""):
        voci.append((tr("Confronto con i Comuni limitrofi per l'aggregazione"),
                     "9 mesi", 2, tr("Parte politica"), tr("Unione dei Comuni")))

    totale = sum(m for _, _, m, _, _ in voci)
    delegabili = sum(m for _, _, m, _, d in voci if d != "No")

    out = ["", tr("#### Le azioni di competenza comunale, con tempi e carico di lavoro"), "",
           tr("Il quadro finanziario indica chi paga le opere. Questa tabella indica l'altra risorsa che il piano consuma, e che non compare da nessuna parte: le ore del personale comunale. Le stime sono prudenziali e riferite al **primo anno**. Il codice di ciascuna azione torna nel capitolo sul monitoraggio."), "",
           tr("| ID | Azione | Entro | Impegno | Chi | Delegabile |"),
           "| --- | --- | --- | --- | --- | --- |"]
    for i, (nome, quando, mezze, chi, deleg) in enumerate(voci, 1):
        out.append(f"| A{i} | {nome} | {quando} | {giornate(mezze)} | {chi} | {deleg} |")
    out.append("")

    out.append(tr("**In totale, dell'ordine di {a0} nel primo anno**, di cui {a1} affidabili all'esterno. Resta in capo all'ente ciò che nessun altro può fare al suo posto: chiedere la capacità di rete, individuare l'area, deliberare.").format(a0=giornate(totale), a1=giornate(delegabili)))
    out.append("")
    out.append(tr("Se questo impegno eccede la disponibilità reale degli uffici, la risposta non è rinunciare al piano ma spostarne il peso. Le vie già disponibili sono tre: l'assistenza tecnica regionale agli enti locali, la diagnosi energetica finanziata fino all'intero costo, e l'aggregazione con i Comuni vicini, che divide lo stesso lavoro istruttorio su più uffici."))
    return "\n".join(out)


def _sezione_attivita(riga, profilo) -> str:
    """Elemento 3: attività specifiche di competenza comunale.

    Ogni raccomandazione passa prima da una verifica di elettrificabilità: se la
    batteria o la pompa di calore coprono il fabbisogno, l'idrogeno non va
    raccomandato, e il piano deve dirlo invece di tacerlo.
    """
    out = [tr("### Attività di competenza comunale"), "",
           tr("Molto di ciò che precede dipende da soggetti terzi: distributori, imprese, operatori del trasporto. Le attività che seguono no: sono interamente nella disponibilità dell'amministrazione, e per questo sono quelle da cui conviene cominciare."), "",
           tr("Prima di elencarle va però ribadito il criterio che le governa. Un'attività entra in questo piano **come intervento a idrogeno solo se l'elettrificazione diretta non è praticabile**. Dove lo è, l'attività resta nel piano ma cambia natura: diventa un intervento di elettrificazione, che il Comune deve realizzare comunque e prima. Raccomandare idrogeno dove la batteria arriva significa spendere di più per ottenere meno, e sottrarre energia rinnovabile ai settori che non hanno alternative."), ""]

    attivita = []
    bev = riga.get("T22_BEV_FATTIBILE")
    esito = riga.get("T22_ESITO_PREVALENTE")
    n_veicoli = numero(riga.get("T22_N_VEICOLI_ANALIZZATI"))

    # --- flotta comunale: la raccomandazione dipende dall'esito del Tool 2.2
    if not is_vuoto(bev) or not is_vuoto(esito):
        if vero(bev):
            testo = (
                tr("L'analisi del Tool 2.2 indica che per i mezzi comunali analizzati **l'alternativa a batteria è praticabile**")
                + (f" ({formatta_numero(n_veicoli)} veicoli esaminati)" if n_veicoli else "")
                + tr(". Il Comune può quindi decarbonizzare la propria flotta senza attendere alcuna infrastruttura a idrogeno, con mezzi già in commercio e un costo di esercizio inferiore.\n\nIl trasporto scolastico è il caso più favorevole. Uno scuolabus percorre fra gli 80 e i 100 km al giorno e resta fermo in deposito tutta la notte: la ricarica può avvenire a bassa potenza nell'arco di otto ore, senza colonnine veloci e senza sollecitare il pacco batteria. Lo stesso servizio a idrogeno richiederebbe circa tre volte l'energia e un investimento superiore.\n\n**L'azione da inserire nel piano è l'elettrificazione del trasporto scolastico e dei servizi urbani**, con punti di ricarica al deposito. Per i mezzi che il Tool 2.2 ha indicato come non elettrificabili, se presenti, l'idrogeno resta l'opzione da valutare."))
        else:
            testo = (
                tr("L'analisi del Tool 2.2 indica che per i mezzi comunali analizzati **l'alternativa a batteria non è praticabile**")
                + (f": {str(esito).strip().lower()}" if not is_vuoto(esito) else "")
                + tr(". È la condizione che rende l'idrogeno una scelta fondata e non una preferenza, e va documentata negli atti: sarà la motivazione tecnica da allegare a qualunque richiesta di finanziamento.\n\nLa conversione va programmata sul fine vita dei mezzi, non anticipata. Rottamare un veicolo ancora efficiente per accelerare la transizione produce più emissioni di quante ne eviti, perché la costruzione del mezzo sostitutivo pesa più dei consumi risparmiati nei pochi anni guadagnati."))
        attivita.append((tr("Flotta comunale e trasporto scolastico"), testo))

    # --- edifici pubblici
    termico = numero(riga.get("T24_FABBISOGNO_TERMICO_KWH_ANNO"))
    if termico:
        ottimale = riga.get("T24_SOLUZIONE_OTTIMALE")
        h2_ottimale = "idrogeno" in str(ottimale).strip().lower()
        testo = tr("Il patrimonio edilizio comunale richiede {a0} kWh termici all'anno. ").format(a0=formatta_numero(termico))
        if h2_ottimale:
            testo += (tr("Il Tool 2.4 individua l'idrogeno come soluzione ottimale: è un esito raro, che va verificato prima di trasformarlo in un'azione. Ricorre solo in presenza di condizioni particolari, come edifici vincolati in cui non è possibile intervenire sugli impianti di distribuzione."))
        else:
            testo += (tr("Il Tool 2.4 mostra però che per scuole, uffici e palestre l'idrogeno consuma diverse volte l'energia di una pompa di calore a parità di calore prodotto. **L'intervento sugli edifici resta nel piano, ma come elettrificazione**, non come conversione a idrogeno"))
            if not is_vuoto(ottimale):
                testo += tr(": la soluzione individuata è {a0}").format(a0=str(ottimale).strip().lower())
            testo += (tr(". La precisazione va messa per iscritto: è la richiesta che più spesso arriva agli uffici tecnici e che più spesso va respinta con una motivazione tecnica.\n\nPrima di sostituire il generatore va ridotto il fabbisogno: l'intervento sull'involucro ha una vita utile doppia rispetto a quella di qualunque impianto e riduce la taglia della macchina da installare, qualunque essa sia."))
        attivita.append((tr("Edifici pubblici ad alto fabbisogno"), testo))

    if vero(riga.get("T12_FLAG_DEPURATORI")):
        attivita.append((
            tr("Depuratore come sito di produzione"),
            tr("Il depuratore comunale può ospitare la produzione di idrogeno: è l'unico impianto di proprietà pubblica che metta a disposizione insieme acqua di processo, un utilizzo diretto dell'ossigeno prodotto dall'elettrolisi e un impiego per il calore di scarto. Fra le attività qui elencate è la più innovativa, e richiede uno studio di fattibilità dedicato prima di entrare in un programma di spesa.")))

    # --- urbanistica
    if not vero(riga.get("T27_FLAG_PUMS")) and not is_vuoto(riga.get("T27_FLAG_PUMS")):
        attivita.append((
            tr("Adeguamento degli strumenti urbanistici"),
            tr("Individuare nelle previsioni di piano le aree compatibili con lo stoccaggio e il rifornimento di idrogeno. Non comporta spesa, non impegna l'amministrazione a realizzare nulla, e accorcia di anni l'iter di qualunque progetto futuro, anche di iniziativa privata. È l'azione con il miglior rapporto fra costo ed effetto dell'intero piano.")))

    # --- aggregazione
    if vero(riga.get("T12_FLAG_JOINT_PROCUREMENT")) or vero(riga.get("T12_FLAG_NAHV")):
        attivita.append((
            tr("Aggregazione della domanda"),
            tr("Il Comune ha già dichiarato disponibilità ad appalti congiunti o aderisce alla North Adriatic Hydrogen Valley. L'aggregazione incide sulla scala: un impianto di produzione diventa sostenibile a partire da volumi che un Comune di medie dimensioni raramente raggiunge da solo, mentre l'insieme dei Comuni limitrofi li raggiunge. La disponibilità già dichiarata va tradotta in un accordo con un perimetro e una scadenza.")))

    if not attivita:
        out.append(tr("Non emergono attività di competenza esclusivamente comunale: le informazioni raccolte non sono sufficienti a individuarle. È il segnale che i questionari sui consumi e sulle flotte vanno completati prima di procedere."))
        return "\n".join(out)

    for titolo, testo in attivita:
        out.append(f"#### {titolo}")
        out.append(testo)
        out.append("")
    return "\n".join(out)



# --- Misure di piano e strumenti di finanziamento ---------------------------
# Due cose diverse, che il piano teneva insieme in una tabella sola:
#   - le MISURE DI PIANO (PNIEC, PER FVG, FVGreen, Strategia Regionale Idrogeno)
#     sono il quadro a cui agganciare una delibera o una candidatura: non danno
#     soldi, danno la motivazione;
#   - gli STRUMENTI danno i soldi, e cambiano a ogni edizione.
# Il secondo elenco invecchia in fretta: la data di verifica e' esposta nel
# documento, cosi' chi lo legge sa quanto fidarsi e chi lo aggiorna sa da dove
# ripartire. Aggiornare questa data ogni volta che si rivede l'elenco.
DATA_VERIFICA_STRUMENTI = "5 ottobre 2026"

MISURE_PIANO = [
    ("PNIEC",
     tr("Idrogeno rinnovabile circoscritto ai settori in cui l'elettrificazione diretta non è praticabile; circa 5 GW di elettrolisi al 2030 per coprire il 2% della domanda finale di energia."),
     tr("L'intervento va motivato come **settore senza alternative**, non come quota di idrogeno da raggiungere. È il criterio con cui viene letto in istruttoria.")),
    (tr("Piano Energetico Regionale FVG"),
     tr("Cinque azioni dedicate all'idrogeno. Obiettivo al 2030: 79% di energia elettrica da fonti rinnovabili, con circa 3,3 GW di nuova potenza rispetto al 2020, indirizzata soprattutto al fotovoltaico."),
     tr("Le superfici censite nel percorso B sono il contributo del Comune a quei 3,3 GW: è così che vanno presentate in una candidatura, non come progetto isolato.")),
    (tr("Legge regionale 4/2023 (FVGreen)"),
     tr("Neutralità climatica del Friuli Venezia Giulia al 2045. Promuove l'adesione al Patto dei Sindaci e l'adozione dei PAESC."),
     tr("Il PAESC è il documento in cui questo piano si innesta. Se il Comune non ce l'ha, farlo è il primo atto: senza, diversi canali di finanziamento non sono nemmeno attivabili.")),
    (tr("Strategia Regionale per l'Idrogeno (dicembre 2025)"),
     tr("Neutralità tecnologica, North Adriatic Hydrogen Valley, South H2 Corridor "
     "e decarbonizzazione delle filiere Hard-to-Abate regionali."),
     tr("È il quadro da citare per candidarsi come area di produzione o come nodo logistico, e per chiedere di essere inseriti nella programmazione regionale.")),
]

# Le misure di piano slovene. Non sono la traduzione delle italiane: sono atti
# diversi, e la Slovenia non ha un livello regionale ne' un obiettivo regionale
# sull'idrogeno, quindi l'elenco e' piu' corto di uno. Le fonti sono quelle del
# documento di adeguamento SI/IT, le stesse del capitolo sul quadro normativo.
MISURE_PIANO_SL = [
    ("NEPN 2024",
     "Obnovljivi vodik v rabah, pri katerih neposredna elektrifikacija ni "
     "izvedljiva; 100 MW zmogljivosti elektrolize do leta 2030.",
     "Ukrep je treba utemeljiti kot **panogo brez alternativ**, in ne kot "
     "količino vodika, ki jo je treba doseči. To je merilo, po katerem se bere "
     "v postopku presoje."),
    ("EZ-2, 21. člen (LEK)",
     "Lokalni energetski koncept kot instrument občinskega energetskega "
     "načrtovanja, z obveznostjo letnega poročanja do 31. marca.",
     "LEK je dokument, v katerega se ta načrt vgradi. Če ga občina nima, je "
     "njegova izdelava prvo dejanje: brez njega več virov financiranja sploh "
     "ni dosegljivih."),
    ("ZUNPEOVE in ZUNPEOVE-B",
     "Prednostna območja in območja pospeševanja za obnovljive vire energije, "
     "na katerih dovoljenjski postopki potekajo po prednostnih poteh.",
     "Površine, popisane na poti B, je treba umestiti v to ureditev: to je "
     "najhitrejša pot od popisane površine do naprave, ki jo je mogoče "
     "zgraditi."),
    ("North Adriatic Hydrogen Valley",
     "Čezmejno sodelovanje med Slovenijo, Furlanijo - Julijsko krajino in "
     "Hrvaško za razvoj obnovljivega vodika.",
     "To je okvir, ki ga je treba navesti pri prijavi kot proizvodno območje "
     "ali kot logistično vozlišče, in pri povezovanju s sosednjimi občinami "
     "na obeh straneh meje."),
]

# Strumenti di finanziamento.
#   ambito    decide se la voce e' pertinente per questo Comune
#   stato     "aperto" | "atteso" | "chiuso" | "non_comuni"
# Gli stati "chiuso" e "non_comuni" NON vanno cancellati: sono le tre o quattro
# voci che circolano nella documentazione divulgativa e che fanno perdere tempo
# a chi le insegue. Dirlo esplicitamente vale piu' che ometterle.
STRUMENTI = [
    # ---------------------------------------------------------------- edifici
    {"nome": tr("Conto Termico 3.0"), "ambito": "edifici", "stato": "aperto",
     "chi": tr("Comuni, anche tramite ESCO come soggetto responsabile"),
     "cosa": tr("Involucro 40%, involucro e impianti insieme 55%, trasformazione in nZEB 65%, impianti a fonti rinnovabili termiche 65%. **Fino al 100% per gli edifici dei Comuni sotto i 15.000 abitanti** destinati ad attività pubbliche o sociali, per le scuole e per le strutture sanitarie pubbliche."),
     "nota": tr("Domande al GSE dal 2 febbraio 2026. È l'unico canale nazionale a sportello realmente aperto a un Comune, e la prenotazione è riservata proprio alla pubblica amministrazione. Il fotovoltaico entra solo se abbinato alla sostituzione del generatore con una pompa di calore.")},
    {"nome": tr("Diagnosi energetiche nel Conto Termico 3.0"), "ambito": "studi",
     "stato": "aperto",
     "chi": tr("Pubbliche amministrazioni"),
     "cosa": tr("**100% del costo della diagnosi energetica** entro i massimali di legge, con un anticipo del 50% alla richiesta."),
     "nota": tr("È il modo più rapido per finanziare proprio i dati che alimentano questo piano. Una condizione va però conosciuta prima di avviarla: **il saldo viene erogato solo dopo la realizzazione di almeno uno degli interventi che la diagnosi individua.** Chi si ferma alla diagnosi trattiene il solo anticipo.")},
    # ----------------------------------------------------------- rinnovabili
    {"nome": tr("FER X - accesso diretto"), "ambito": "rinnovabili", "stato": "aperto",
     "chi": tr("Impianti fino a 1 MW; nessuna esclusione soggettiva per gli enti pubblici"),
     "cosa": tr("Incentivo in accesso diretto per fotovoltaico, eolico, idroelettrico e gas di depurazione, senza qualifica preliminare né asta. Contingente 10 GW, validità fino al 31 dicembre 2030."),
     "nota": tr("In vigore dal 7 agosto 2026: i lavori non possono essere iniziati prima di quella data, e l'incentivo si chiede dopo l'entrata in esercizio. I prezzi di riferimento sono di competenza ARERA: verificarli prima di costruire un piano economico.")},
    {"nome": tr("FER X - procedure competitive"), "ambito": "rinnovabili",
     "stato": "atteso",
     "chi": tr("Impianti sopra 1 MW, previa qualifica preliminare"),
     "cosa": tr("Aste bandite dal GSE, con calendario pluriennale."),
     "nota": tr("La qualifica per la prima procedura è già scaduta. Per un impianto sopra 1 MW il percorso è la tornata successiva, e va messa in conto nel cronoprogramma.")},
    {"nome": tr("Comunità energetiche rinnovabili (CACER)"), "ambito": "rinnovabili",
     "stato": "aperto",
     "chi": tr("Comuni, come membri o come clienti finali"),
     "cosa": tr("**Tariffa incentivante** sull'energia condivisa, ancora richiedibile. Il contributo in conto capitale del PNRR, fino al 40%, è invece chiuso alle domande."),
     "nota": tr("La Regione ha aperto un proprio bando CER nel 2026 (40% sugli impianti, 30% sugli accumuli, fino a 1 milione per richiedente): l'edizione è chiusa, ma è il canale regionale da monitorare per la riapertura. In FVG esiste anche una CER di area vasta a cui diverse amministrazioni hanno già aderito.")},
    # ---------------------------------------------------------------- flotte
    {"nome": tr("Rinnovo del trasporto pubblico locale"), "ambito": "flotte",
     "stato": "chiuso",
     "chi": tr("Regioni e Comuni sopra i 100.000 abitanti"),
     "cosa": tr("Fondi PNRR per il parco autobus e Piano Strategico Nazionale Mobilità Sostenibile."),
     "nota": tr("Nessuno dei due è uno sportello aperto a un Comune di medie dimensioni: si passa dalla Regione o dall'azienda di trasporto. La strada praticabile è entrare nella programmazione regionale, non candidarsi direttamente.")},
    # ------------------------------------------------------------ produzione
    {"nome": tr("PNRR - Hydrogen Valleys e misure sull'idrogeno"), "ambito": "produzione",
     "stato": "chiuso",
     "chi": tr("Progetti già selezionati; nessuna finestra aperta"),
     "cosa": tr("Produzione in aree industriali dismesse, stazioni di rifornimento, "
             "usi hard-to-abate."),
     "nota": tr("La misura è in attuazione e in ritardo, con le scadenze di fine lavori già maturate. Citarla come fonte di copertura in una delibera oggi è un errore: serve semmai come precedente, per dimostrare che il modello è già stato finanziato in regione.")},
    {"nome": tr("Bandi regionali FVG sull'idrogeno"), "ambito": "produzione",
     "stato": "chiuso",
     "chi": tr("Prevalentemente imprese; una linea ammetteva anche le pubbliche amministrazioni"),
     "cosa": tr("Produzione di idrogeno rinnovabile in aree dismesse, con intensità molto elevate sulla spesa ammissibile."),
     "nota": tr("Le edizioni finora aperte si sono chiuse e sono state assegnate a imprese. È però il canale con la probabilità più alta di riaprire, e alla riapertura conta arrivare con l'area individuata e l'istruttoria urbanistica già avviata.")},
    # ----------------------------------------------------------- rifornimento
    {"nome": tr("CEF Transport e AFIF"), "ambito": "rifornimento", "stato": "chiuso",
     "chi": tr("Enti pubblici ammessi, con cofinanziamento di un istituto finanziario"),
     "cosa": tr("Infrastrutture per i combustibili alternativi sulla rete TEN-T."),
     "nota": tr("L'edizione 2026 è limitata alla ricarica elettrica dei veicoli pesanti e non copre le stazioni a idrogeno, al contrario di quanto si legge spesso. Prima di impostare una candidatura va verificato il perimetro tecnologico della call aperta in quel momento.")},
    {"nome": tr("Innovation Fund e Banca europea dell'idrogeno"), "ambito": "produzione",
     "stato": "non_comuni",
     "chi": tr("Produttori di idrogeno, con almeno 5 MW di elettrolisi su un solo sito"),
     "cosa": tr("Aste europee sul premio alla produzione di idrogeno rinnovabile."),
     "nota": tr("Fuori scala per un Comune come beneficiario diretto. Rilevante solo come canale del partner industriale: se un operatore vi propone un impianto, è lì che andrà a cercare le risorse, ed è utile saperlo prima di trattare.")},
    # ------------------------------------------------------------------ studi
    {"nome": tr("ELENA (Banca europea per gli investimenti)"), "ambito": "studi",
     "stato": "aperto",
     "chi": tr("Autorità locali, anche in forma aggregata"),
     "cosa": tr("Fino al 90% dei costi di sviluppo: studi tecnici, diagnosi, business plan, consulenza legale e finanziaria, gare, project management."),
     "nota": tr("Sportello continuo, senza scadenze, ma la soglia di investimento richiesta è alta: per un Comune di medie dimensioni è praticabile solo aggregandosi con i vicini o passando dalla Regione. È un buon motivo in più per costruire il progetto a scala sovracomunale.")},
    {"nome": tr("European City Facility e fondi di assistenza tecnica"),
     "ambito": "studi", "stato": "atteso",
     "chi": tr("Comuni ed enti locali dotati di un piano clima, tipicamente il PAESC"),
     "cosa": tr("Contributo forfettario per sviluppare un investment concept, cioè il documento che trasforma un'idea in un progetto finanziabile."),
     "nota": tr("Nuove call annunciate: importi e scadenze vanno verificati al momento. Il requisito del PAESC è un'altra ragione per averlo.")},
    {"nome": tr("Supporto tecnico di FVG Energia e di APE FVG"), "ambito": "studi",
     "stato": "aperto",
     "chi": tr("Comuni del Friuli Venezia Giulia"),
     "cosa": tr("Consulenza e assistenza tecnica sulla normativa energetica, sulle diagnosi, sulle analisi di fattibilità e sulle comunità energetiche."),
     "nota": tr("Il servizio è attivo, non comporta oneri per il Comune ed è coperto da un accordo con ANCI FVG fino al 2030. Rappresenta il primo riferimento da attivare.")},
]

ETICHETTE_STATO = {
    "aperto": "Aperto",
    "atteso": "Atteso",
    "chiuso": "Chiuso",
    "non_comuni": tr("Non per i Comuni"),
}

ORDINE_AMBITI = ["studi", "edifici", "rinnovabili", "flotte", "produzione",
                 "rifornimento"]

NOMI_AMBITO = {
    "studi": tr("Studi, diagnosi e progettazione"),
    "edifici": tr("Edifici pubblici ed efficienza"),
    "rinnovabili": tr("Rinnovabili e comunità energetiche"),
    "flotte": tr("Flotte e mobilità"),
    "produzione": tr("Produzione di idrogeno"),
    "rifornimento": tr("Stazione di rifornimento"),
}


def ambiti_pertinenti(riga) -> list:
    """Quali famiglie di strumenti hanno senso per questo Comune.

    Prima la tabella elencava sempre tutte le voci: un Comune senza flotta
    leggeva comunque la riga sui bandi per il trasporto pubblico, e un Comune
    senza stazione quella sulle infrastrutture di rifornimento. Qui si parte
    dai dati raccolti.
    """
    ambiti = ["studi", "edifici"]        # valgono per qualunque Comune

    if any(numero(riga.get(c)) for c in
           ("T25_AREE_IDONEE_MQ", "T25_SUP_BROWNFIELD_MQ", "T25_SUP_TETTI_CIV_MQ",
            "T25_SUP_TETTI_IND_MQ", "T26_TAGLIA_FER_INSTALLATA_MW",
            "T25_FER_INSTALLATA_MW")):
        ambiti.append("rinnovabili")

    if numero(riga.get("T22_N_VEICOLI_ANALIZZATI")) or \
            numero(riga.get("T22_FABBISOGNO_H2_TON_ANNO")):
        ambiti.append("flotte")

    if numero(riga.get("T26_PRODUZIONE_H2_TON_ANNO")) or \
            numero(riga.get("T21_FABBISOGNO_H2_TON_ANNO")):
        ambiti.append("produzione")

    if numero(riga.get("T28_CAPACITA_KG_GIORNO")) or \
            numero(riga.get("T27_TGM_CAMION")):
        ambiti.append("rifornimento")

    return [a for a in ORDINE_AMBITI if a in ambiti]


def _sezione_misure_piano() -> str:
    """Le misure di piano a cui agganciare la delibera o la candidatura."""
    out = [tr("#### A quali misure di piano si aggancia"), "",
           tr("Un intervento si finanzia se è riconoscibile dentro una programmazione già approvata. Questa tabella serve a scriverlo nella delibera e nella domanda: non sono fonti di risorse, sono le motivazioni che le rendono ammissibili."), "",
           tr("| Strumento di programmazione | Che cosa prevede | Come usarlo |"),
           "| --- | --- | --- |"]
    misure = MISURE_PIANO_SL if lingue.LINGUA == "sl" else MISURE_PIANO
    for nome, prevede, uso in misure:
        out.append(f"| **{nome}** | {prevede} | {uso} |")
    out.append("")
    return "\n".join(out)


AZIONABILI = ("aperto", "atteso")


def _schede_strumenti() -> str:
    """Il catalogo completo degli strumenti, per la Parte generale.

    Qui stanno tutti, compresi i canali chiusi o riservati a soggetti diversi
    da un ente locale: sono quelli che circolano di piu' nella documentazione
    divulgativa, e sapere perche' non sono percorribili fa risparmiare tempo.
    """
    out = [tr("# Strumenti di finanziamento"), "",
           tr("Il catalogo indica dove cercare, non quanto si otterrà: dotazioni e aliquote variano a ogni edizione. L'Action Plan di ciascun Comune richiama i soli strumenti pertinenti alla propria situazione e rinvia a queste schede per il dettaglio."), ""]
    for ambito in ORDINE_AMBITI:
        voci = [s for s in STRUMENTI if s["ambito"] == ambito]
        if not voci:
            continue
        out += [f"## {NOMI_AMBITO[ambito]}", "",
                tr("| Strumento | Stato | A chi si rivolge | Che cosa copre |"),
                "| --- | --- | --- | --- |"]
        for s in voci:
            out.append(f"| {s['nome']} | {ETICHETTE_STATO[s['stato']]} | "
                       f"{s['chi']} | {s['cosa']} |")
        out.append("")
        for s in voci:
            out += [f"**{s['nome']}.** {s['nota']}", ""]
    return "\n".join(out)


def _sezione_strumenti(riga, livello) -> str:
    """Gli strumenti pertinenti a questo Comune, senza le schede.

    Le schede sono nella Parte generale: qui resta la selezione, che dipende
    dagli ambiti di intervento emersi dai questionari e quindi dal Comune.
    """
    if lingue.LINGUA != "it":
        # vedi costruisci_parte_generale(): il catalogo e' italiano
        return ""
    pertinenti = ambiti_pertinenti(riga)
    out = [tr("#### Strumenti di finanziamento pertinenti"), "",
           tr("Gli strumenti selezionati in base agli ambiti di intervento emersi dall'analisi. Le schede di dettaglio, con requisiti e condizioni, sono riportate nella {a0}.").format(a0=tr(TITOLO_GENERALE)), ""]

    aperti = []
    righe = []
    for ambito in pertinenti:
        attivi = [s for s in STRUMENTI
                  if s["ambito"] == ambito and s["stato"] in AZIONABILI]
        for s in attivi:
            righe.append(f"| {NOMI_AMBITO[ambito]} | {s['nome']} | "
                         f"{ETICHETTE_STATO[s['stato']]} |")
            if s["stato"] == "aperto":
                aperti.append(s["nome"])
    if righe:
        out += ["| Ambito | Strumento | Stato |", "| --- | --- | --- |"]
        out += righe
        out.append("")

    esclusi = [NOMI_AMBITO[a] for a in ORDINE_AMBITI if a not in pertinenti]
    if esclusi:
        out.append(tr("Non sono riportati gli strumenti relativi a ")
                   + ", ".join(e.lower() for e in esclusi) +
                   tr(": i dati raccolti non mostrano interventi di quel tipo sul territorio. Se la situazione cambia, l'elenco si aggiorna da sé alla rigenerazione del piano."))
        out.append("")

    if aperti:
        out.append(tr("**Attivabili allo stato attuale:** ") + ", ".join(aperti) +
                   tr(". I restanti sono subordinati a una riapertura o fanno capo a soggetti diversi dall'Amministrazione."))
        out.append("")

    if livello == "L1":
        out.append(tr("Al livello di maturità rilevato, la voce da usare per prima è la diagnosi energetica nel Conto Termico 3.0: è coperta fino all'intero costo, produce i dati che tutte le altre candidature richiedono, e non impegna il Comune in nulla d'altro."))
    else:
        out.append(tr("La sequenza consigliata è: prima i fondi per diagnosi, studi e progettazione, che producono i documenti richiesti dagli altri bandi; poi la candidatura sulle infrastrutture, allegando i contratti di acquisto come prova della domanda; infine i contributi sulle flotte, che vanno richiesti quando il rifornimento è certo e non prima."))
    out.append("")
    out.append(tr("> Ricognizione aggiornata al {a0}. Gli strumenti di finanziamento cambiano più in fretta di questo documento: prima di impostare una candidatura va verificato lo stato della misura, e il supporto tecnico regionale è il modo più rapido per farlo.").format(a0=DATA_VERIFICA_STRUMENTI))
    out.append("")
    return "\n".join(out)


def componenti_investimento(riga):
    """Ripartizione dell'investimento per soggetto.

    Sta in una funzione sola perché la usano sia la sintesi esecutiva sia il
    piano di investimento: due calcoli paralleli dello stesso importo sono il
    modo in cui il documento era già arrivato a dichiarare due totali diversi.

    Restituisce (componenti, connessioni), dove componenti è una lista di
    (nome, importo, soggetto, nota) e connessioni è la quota di allacciamento
    già compresa nel CAPEX dell'impianto.
    """
    capex_prod = numero(riga.get("T26_CAPEX_TOTALE_MLN"))
    capex_hrs = numero(riga.get("T28_CAPEX_COMPLESSIVO_EURO"))
    delta_tco = numero(riga.get("T22_DELTA_TCO_EURO"))
    connessioni = numero(riga.get("T26_CAPEX_CONNESSIONI_EURO"))

    componenti = []
    if capex_prod:
        componenti.append(("Impianto di produzione", capex_prod * 1e6,
                           "Operatore privato o società mista",
                           tr("Il Comune conferisce aree, autorizzazioni e domanda; l'investimento è di norma a carico di un partner industriale.")))
    # Le connessioni elettriche sono già dentro il CAPEX dell'impianto: il tool 2.6
    # le restituisce come "di cui". Elencarle come voce autonoma le sommava una
    # seconda volta e il totale usciva gonfiato.
    if connessioni and not capex_prod:
        componenti.append(("Connessioni elettriche", connessioni,
                           "Titolare dell'impianto",
                           tr("Costo a carico di chi realizza l'impianto, ma soggetto ai tempi del distributore: va verificato prima di ogni impegno.")))
    if capex_hrs:
        componenti.append(("Stazione di rifornimento", capex_hrs,
                           "Operatore del settore carburanti",
                           tr("Raramente realizzata direttamente da un Comune. Il ruolo dell'ente è mettere a disposizione l'area e garantire i tempi autorizzativi.")))
    if delta_tco and delta_tco > 0:
        componenti.append(("Differenziale sulla flotta", delta_tco,
                           "Comune",
                           tr("È l'unica voce interamente pubblica, e quella su cui si "
                           "concentrano i contributi in conto capitale.")))
    return componenti, connessioni


def _sezione_investimento(riga, livello) -> str:
    """Piano finanziario: chi paga cosa, con quali strumenti e in quali anni."""
    capex_prod = numero(riga.get("T26_CAPEX_TOTALE_MLN"))
    capex_hrs = numero(riga.get("T28_CAPEX_COMPLESSIVO_EURO"))
    delta_tco = numero(riga.get("T22_DELTA_TCO_EURO"))

    ha_importi = bool(capex_prod or capex_hrs or (delta_tco and delta_tco > 0))

    out = [tr("### Piano di investimento"), ""]
    if ha_importi:
        out += [tr("Gli importi delle sezioni precedenti sono costi di realizzazione, non impegni di bilancio del Comune. Questa sezione li ripartisce per soggetto, indica gli strumenti di finanziamento a cui ciascuna componente può accedere e li colloca nel tempo."), ""]
    else:
        # Senza dati dai tool 2.6 e 2.8 non esiste alcun importo: la frase sopra
        # rimandava a "importi delle sezioni precedenti" che non c'erano.
        out += [tr("Nessuna delle analisi svolte ha prodotto un importo: i moduli che dimensionano l'impianto di produzione e la stazione di rifornimento non risultano compilati, e il differenziale sulla flotta non è stato calcolato. Questa sezione non può quindi ripartire costi fra soggetti: indica dove cercare le risorse e come scaglionare la spesa, perché sono informazioni utili anche prima di conoscere le cifre."), "",
                tr("Il primo importo da determinare è quello dello studio di fattibilità, che è anche la sola spesa certa di questo piano nel primo biennio."), ""]

    # --- ripartizione per soggetto
    componenti, connessioni = componenti_investimento(riga)

    if componenti:
        out.append(tr("#### Ripartizione per soggetto"))
        out += [tr("| Componente | Importo | A carico di |"), "| --- | --- | --- |"]
        for nome, importo, soggetto, _ in componenti:
            out.append(riga_tab(nome, f"Euro {formatta_numero(importo)} | {tr(soggetto)}"))
            # riga di dettaglio, non addendo: rientra nell'importo soprastante
            if nome == "Impianto di produzione" and connessioni:
                out.append(riga_tab(
                    "di cui connessioni elettriche",
                    f"Euro {formatta_numero(connessioni)} | "
                    + tr("Titolare dell'impianto")))
        out.append("")
        quota_comune = sum(i for n, i, s, _ in componenti if s == "Comune")
        totale = sum(i for _, i, _, _ in componenti)
        if totale:
            out.append(tr("Sul totale di Euro {a0}, la quota riconducibile direttamente al bilancio comunale è di Euro {a1}, pari {a2}. È il numero da portare in Consiglio: il resto misura la dimensione del progetto, non l'impegno dell'ente.").format(a0=formatta_numero(totale), a1=formatta_numero(quota_comune), a2=percentuale_a(quota_comune / totale * 100)))
            out.append("")
        for nome, _, _, nota in componenti:
            out.append(f"**{tr(nome)}.** {nota}")
            out.append("")
        if connessioni and capex_prod:
            out.append(tr("**Connessioni elettriche.** Sono comprese nell'investimento dell'impianto, non si sommano a esso. Il costo è di chi realizza l'impianto, ma dipende dai tempi del distributore: va verificato prima di ogni impegno."))
            out.append("")

    # --- misure di piano e strumenti di finanziamento
    out.append(_sezione_misure_piano())
    out.append(_sezione_strumenti(riga, livello))

    # --- scaglionamento
    out.append(tr("#### Scaglionamento della spesa"))
    out.append(tr("La spesa non si concentra in un esercizio. La ripartizione indicativa che segue serve alla programmazione di bilancio pluriennale, ed è la ragione per cui il cronoprogramma va approvato prima e non dopo il piano finanziario."))
    out.append("")
    fasi_spesa = [
        (tr("Primo biennio"), tr("Studi di fattibilità, progettazione preliminare, verifiche di rete e adeguamenti urbanistici. È la quota minore in valore ma quella che sblocca tutto il resto, e va coperta con risorse proprie o con fondi di assistenza tecnica.")),
        (tr("Secondo biennio"), tr("Progettazione definitiva, iter autorizzativi e candidature ai bandi. La spesa resta contenuta, ma richiede continuità: un iter interrotto va quasi sempre ricominciato.")),
        (tr("Terzo biennio"), tr("Realizzazione delle infrastrutture e primi acquisti di mezzi. È qui che si concentra la spesa, ed è qui che i contributi ottenuti nella fase precedente devono essere già acquisiti.")),
    ]
    out += ["| Periodo | Contenuto |", "| --- | --- |"]
    out += [f"| {p} | {t} |" for p, t in fasi_spesa]
    out.append("")
    out.append(tr("> Gli importi per periodo non sono qui quantificati perché dipendono dalle scelte progettuali e dall'esito delle candidature. La quantificazione è il primo prodotto atteso dallo studio di fattibilità, e va inserita in questo piano al suo aggiornamento."))
    return "\n".join(out)


def _sezione_sostenibilita(riga) -> str:
    """Elemento 4: sostenibilità economica e impatto climatico."""
    out = [tr("### Sostenibilità economica e impatto climatico"), ""]

    # Se nessun modulo tecnico ha prodotto numeri, la sezione usciva con il solo
    # paragrafo sugli obiettivi 2045: un titolo che l'indice prometteva e che il
    # documento non manteneva. Meglio dirlo.
    _ha_numeri = any(numero(riga.get(c)) is not None for c in
                     ("T26_CAPEX_TOTALE_MLN", "T28_CAPEX_COMPLESSIVO_EURO",
                      "T26_LCOH_EURO_KG", "T26_PAYBACK_ANNI",
                      "T28_BREAK_EVEN_EURO_KG", "T22_DELTA_TCO_EURO",
                      "T26_CO2_EVITATA_TON_ANNO", "T22_EMISSIONI_EVITATE_TCO2",
                      "T24_EMISSIONI_EVITATE_KGCO2_ANNO"))
    if not _ha_numeri:
        out += [tr("La valutazione di sostenibilità economica e climatica richiede i risultati dei moduli di calcolo: il costo livellato dell'idrogeno e il tempo di ritorno vengono dal tool 2.6, il prezzo di pareggio alla pompa dal tool 2.8, le emissioni evitate dai tool 2.2 e 2.4. Nessuno di questi risulta compilato per il Comune, quindi gli indicatori non sono calcolabili e non vengono stimati: una cifra inventata qui si ritroverebbe in una domanda di finanziamento."), "",
                tr("Resta valido, e indipendente dai dati, il quadro degli obiettivi di lungo periodo con cui il piano deve risultare coerente."), ""]

    capex_prod = numero(riga.get("T26_CAPEX_TOTALE_MLN"))
    capex_hrs = numero(riga.get("T28_CAPEX_COMPLESSIVO_EURO"))
    lcoh = numero(riga.get("T26_LCOH_EURO_KG"))
    payback = numero(riga.get("T26_PAYBACK_ANNI"))
    breakeven = numero(riga.get("T28_BREAK_EVEN_EURO_KG"))
    delta_tco = numero(riga.get("T22_DELTA_TCO_EURO"))

    # --- investimento complessivo
    voci_capex = []
    totale = 0.0
    if capex_prod:
        voci_capex.append((tr("Impianto di produzione (percorso B)"), capex_prod * 1e6))
        totale += capex_prod * 1e6
    if capex_hrs:
        voci_capex.append((tr("Stazione di rifornimento (percorso C)"), capex_hrs))
        totale += capex_hrs
    if delta_tco and delta_tco > 0:
        voci_capex.append((tr("Differenziale sulla flotta (percorso A)"), delta_tco))
        totale += delta_tco

    if voci_capex:
        out.append(tr("#### Investimento complessivo"))
        out += [tr("| Componente | Importo |"), "| --- | --- |"]
        out += [f"| {n} | Euro {formatta_numero(v)} |" for n, v in voci_capex]
        if len(voci_capex) > 1:
            out.append(riga_tab("**Totale**",
                                f"**Euro {formatta_numero(totale)}**"))
        out.append("")
        nota = (tr("Gli importi non sono tutti a carico dell'amministrazione: la produzione e la stazione sono investimenti che nella maggior parte dei casi vengono realizzati da operatori privati o da società miste, con il Comune che conferisce aree, autorizzazioni e domanda garantita."))
        # La frase sul differenziale di flotta compariva anche dove il 2.2 non era
        # stato compilato e nessuna flotta era in gioco.
        if delta_tco and delta_tco > 0:
            nota += (tr(" Il differenziale sulla flotta è invece interamente pubblico, ed è la voce su cui si concentrano i contributi in conto capitale."))
        else:
            nota += (tr(" Nessuna voce di questo quadro grava direttamente sul bilancio comunale: il contributo dell'ente è in aree, atti e tempi."))
        out.append(nota)
        out.append("")

    # --- costi di esercizio e ritorno
    righe = []
    if lcoh is not None:
        righe.append(riga_tab("Costo di produzione dell'idrogeno", f"Euro {formatta_numero(lcoh)}/kg"))
    if breakeven is not None:
        righe.append(riga_tab("Prezzo minimo alla pompa", f"Euro {formatta_numero(breakeven)}/kg"))
    if payback is not None:
        righe.append(tr("| Tempo di ritorno dell'impianto di produzione | {a0} anni |").format(a0=formatta_numero(payback)))
    if righe:
        out.append(tr("#### Ritorno dell'investimento"))
        out += [tr("| Indicatore | Valore |"), "| --- | --- |"] + righe + [""]
        if payback is not None:
            if payback <= PAYBACK_ACCETTABILE_ANNI:
                out.append(tr("Un ritorno dell'ordine di {a0} anni rientra nell'orizzonte di un investimento infrastrutturale ordinario ed è compatibile con la durata delle concessioni e dei contratti di acquisto pluriennali.").format(a0=circa(payback)))
            else:
                out.append(tr("Un ritorno dell'ordine di {a0} anni eccede l'orizzonte che un'amministrazione può assumere da sola. Non rende il progetto irrealizzabile, ma ne determina la forma: serve un partner industriale che porti capitale e gestione, oppure un contributo in conto capitale che riduca la quota da ammortizzare.").format(a0=circa(payback)))
            out.append("")

    # --- impatto climatico
    co2_voci = []
    co2_prod = numero(riga.get("T26_CO2_EVITATA_TON_ANNO"))
    co2_flotta = numero(riga.get("T22_EMISSIONI_EVITATE_TCO2"))
    co2_termico = numero(riga.get("T24_EMISSIONI_EVITATE_KGCO2_ANNO"))
    if co2_flotta:
        co2_voci.append((tr("Conversione della flotta"), co2_flotta))
    if co2_termico:
        co2_voci.append((tr("Interventi sugli edifici pubblici"), co2_termico / 1000))
    if co2_prod:
        co2_voci.append((tr("Produzione locale rinnovabile"), co2_prod))

    if co2_voci:
        totale_co2 = sum(v for _, v in co2_voci)
        out.append(tr("#### Impatto sulle emissioni"))
        out += [tr("| Intervento | Emissioni evitate |"), "| --- | --- |"]
        out += [f"| {n} | {circa(v)} tCO2/anno |" for n, v in co2_voci]
        if len(co2_voci) > 1:
            out.append(riga_tab("**Totale**",
                                f"**{circa(totale_co2)} tCO2/anno**"))
        out.append("")

        # costo della tonnellata evitata: il metro con cui si confrontano le misure
        if totale and totale_co2 > 0:
            anni = 20
            costo_ton = totale / (totale_co2 * anni)
            out.append(tr("Rapportando l'investimento complessivo, pari a {a0} milioni di euro, alle {a1} tonnellate di CO2 evitate ogni anno su un orizzonte di {a2} anni — quindi {a3} tonnellate complessive — il costo della tonnellata evitata è dell'ordine di **Euro {a4}**.").format(a0=circa(totale / 1e6), a1=circa(totale_co2), a2=anni, a3=circa(totale_co2 * anni), a4=circa(costo_ton)))
            out.append("")
            if costo_ton <= 100:
                out.append(tr("È un valore che regge il confronto con qualunque altra misura di decarbonizzazione: sotto i cento euro a tonnellata l'intervento è efficiente in senso assoluto, non solo rispetto alle alternative a idrogeno."))
            elif costo_ton <= 500:
                out.append(tr("È un valore nella media degli interventi su settori difficili da abbattere. Va confrontato con quanto costerebbe evitare la stessa CO2 con altre misure sul territorio: se l'efficienza energetica degli edifici o l'elettrificazione della mobilità leggera costano meno, quelle vanno fatte prima."))
            else:
                out.append(tr("È un valore alto. Non significa che l'intervento sia sbagliato — i settori Hard-to-Abate costano di più proprio perché non hanno alternative — ma significa che va motivato con la necessità tecnica, non con l'efficienza climatica. Le stesse risorse impiegate altrove eviterebbero più emissioni."))
            out.append("")
            out.append(tr("> Il calcolo rapporta l'intero investimento alle emissioni evitate in {a0} anni di esercizio, senza attualizzazione e senza considerare i contributi pubblici: è un ordine di grandezza per confrontare misure alternative, non un indicatore finanziario.").format(a0=anni))
            out.append("")

    # --- coerenza con gli obiettivi climatici
    out.append(tr("#### Coerenza con gli obiettivi di lungo periodo"))
    # La prima voce e' l'obiettivo di neutralita' climatica del livello
    # sovraordinato, e quel livello non e' lo stesso nei due Paesi: in Italia
    # e' la Regione, in Slovenia non esiste un livello regionale e il
    # riferimento e' la strategia nazionale di lungo periodo.
    if lingue.LINGUA == "sl":
        obiettivi = ["Resolucija o dolgoročni podnebni strategiji **ReDPS50** "
                     "določa podnebno nevtralnost Slovenije do leta 2050: "
                     "ukrepe tega načrta je treba načrtovati tako, da bodo do "
                     "tega roka v obratovanju in ne v fazi projekta."]
    else:
        obiettivi = [tr("La **Legge regionale 4/2023** fissa la neutralità climatica del Friuli Venezia Giulia al 2045: gli interventi di questo piano vanno programmati perché siano in esercizio, non in progetto, entro quella data.")]
    if vero(riga.get("T12_FLAG_NAHV")):
        obiettivi.append(tr("Il Comune aderisce alla **North Adriatic Hydrogen Valley**, che punta a 5.000 tonnellate annue di idrogeno rinnovabile su scala transfrontaliera: il fabbisogno locale rilevato va letto come quota di quel target, non come progetto isolato."))
    obiettivi.append(tr("Il **PNIEC** assegna all'idrogeno rinnovabile un ruolo circoscritto ai settori senza alternative: la coerenza con quel quadro non si misura dalla quantità di idrogeno impiegata, ma dalla correttezza degli impieghi scelti."))
    out += [f"- {o}" for o in obiettivi]
    out.append("")
    out.append(tr("> Il presente Action Plan è un documento vivo: va aggiornato a ogni variazione rilevante del quadro normativo, tecnologico o finanziario, e riesaminato comunque prima di ogni candidatura a finanziamento."))
    return "\n".join(out)


def riga_tab(etichetta: str, resto: str) -> str:
    """Una riga di tabella con l'etichetta di sinistra tradotta.

    Le righe nascevano come f-string intere: `riga_tab("Erogazione media", f"{x}")`.
    L'etichetta li' dentro non puo' passare da tr() senza annidare apici dentro
    l'f-string, cosa che fino a Python 3.12 non e' nemmeno consentita. Tenendo
    fuori l'etichetta la riga resta leggibile e traducibile, e il resto della
    riga -- numeri e unita' -- continua a essere un'f-string normale.
    """
    return f"| {tr(etichetta)} | {resto} |"


def normalizza_uscita(testo: str) -> str:
    """Ultima rete di sicurezza prima del renderer.

    Il renderer rende **grassetto** ma non *corsivo*, e non interpreta i
    backtick: un asterisco singolo o un nome di colonna fra apici inversi
    arrivavano stampati tali e quali nel documento consegnato al Comune. Qui
    passa tutto il testo generato, non solo quello che viene dai file .md, cosi'
    la svista non si ripresenta in una stringa scritta a mano piu' avanti.
    """
    if not testo:
        return testo
    testo = re.sub(r"`([^`\n]+)`", r"\1", testo)
    testo = re.sub(r"(?<![\*\w])\*(?!\*)([^\*\n]{1,160}?)(?<![\*\s])\*(?!\*)",
                   r"**\1**", testo)
    testo = traduci_unita(testo)
    return _sottotitoli_brevi(testo)


# Le unita' di misura non passano da tr(): nascono quasi sempre dentro una
# f-string, attaccate al numero che accompagnano, e li' una chiamata di
# funzione non ci sta senza rendere illeggibile la riga. Si traducono qui, in
# coda, dove passa tutto il testo generato: sono poche, regolari e non
# compaiono mai dentro una parola.
UNITA_SL = {
    "t/anno": "t/leto", "kg/anno": "kg/leto", "kg/giorno": "kg/dan",
    "t/giorno": "t/dan", "MWh/anno": "MWh/leto", "kWh/anno": "kWh/leto",
    "GWh/anno": "GWh/leto", "tCO2/anno": "tCO2/leto",
    "kgCO2/anno": "kgCO2/leto", "litri/anno": "litrov/leto",
    "Sm³/anno": "Sm³/leto", "mezzi/giorno": "vozil/dan",
    "mezzi/anno": "vozil/leto", "km/anno": "km/leto",
    "% di ore": "% ur", "mln Euro": "mio EUR",
    # La valuta: nel documento italiano e' "Euro", in quello sloveno il codice
    # EUR. Lo spazio nella chiave evita di toccare "Euro/kg".
    "Euro ": "EUR ", "Euro/kg": "EUR/kg", "Euro/kWh": "EUR/kWh",
}

# Unita' che compaiono dopo il numero come parola intera: si traducono solo
# quando un numero le precede, altrimenti si colpirebbe la prosa.
UNITA_DOPO_NUMERO_SL = {
    "anni": "let", "mezzi": "vozil", "ettari": "hektarjev",
    "campi da calcio": "nogometnih igrišč", "litri": "litrov",
}


def traduci_unita(testo: str) -> str:
    if lingue.LINGUA != "sl" or not testo:
        return testo
    for it, sl in UNITA_SL.items():
        testo = testo.replace(it, sl)
    # "20 anni" e' un'unita', "anni" dentro una frase no: si traduce solo
    # quando segue un numero.
    for it, sl in UNITA_DOPO_NUMERO_SL.items():
        testo = re.sub(r"(\d)(\s+)" + re.escape(it) + r"\b",
                       lambda m, sl=sl: m.group(1) + m.group(2) + sl, testo)
    return testo


# Sotto questa lunghezza un sottoparagrafo non e' una sezione: e' una frase con
# un titolo sopra. Il valore e' tarato sulle cinque righe di stampa.
SOGLIA_SOTTOTITOLO = 420


def _sottotitoli_brevi(testo: str) -> str:
    """Un #### con poche righe sotto diventa un grassetto a inizio paragrafo.

    Il documento era costellato di sottoparagrafi da tre righe, che spezzano la
    lettura e gonfiano l'indice senza aggiungere struttura. La conversione si
    fa qui, una volta per tutte, invece che ricordandosene a ogni punto in cui
    si scrive un titolo.

    Si convertono solo i sottoparagrafi di sola prosa: un titolo che introduce
    una tabella o un elenco non puo' essere assorbito nella riga che segue.
    """
    fuori, i = [], 0
    righe = testo.split("\n")
    while i < len(righe):
        riga = righe[i]
        if not riga.startswith("#### "):
            fuori.append(riga)
            i += 1
            continue

        corpo, j = [], i + 1
        while j < len(righe) and not righe[j].startswith("#"):
            corpo.append(righe[j])
            j += 1
        testo_corpo = "\n".join(corpo).strip()
        strutturato = any(r.lstrip().startswith(("|", "-", "*", ">"))
                          or re.match(r"^\s*\d+[.)]\s", r) for r in corpo)

        if testo_corpo and not strutturato and len(testo_corpo) < SOGLIA_SOTTOTITOLO:
            titolo = riga[5:].strip().rstrip(".")
            primo, _, resto = testo_corpo.partition("\n\n")
            fuori.append(f"**{titolo}.** " + primo.replace("\n", " ").strip())
            if resto.strip():
                fuori += ["", resto.strip()]
            fuori.append("")
        else:
            fuori.append(riga)
            fuori += corpo
        i = j
    return "\n".join(fuori)


# =============================================================================
# SINTESI ESECUTIVA
# =============================================================================
# I Comuni pilota hanno chiesto due cose incompatibili sulla lunghezza: chi
# amministra vuole poche pagine e ordini di grandezza, chi sta all'ufficio
# tecnico vuole il dettaglio e gli indicatori. Non sono due documenti: e' un
# documento a due livelli, con davanti la pagina che basta a decidere.

# Colonna che testimonia la compilazione di ciascun questionario, per poter
# dire quali mancano invece di tacere sui buchi.
TESTIMONE_QUESTIONARIO = [
    ("2.1", tr("censimento delle utenze industriali"), "T21_N_AZIENDE_IDONEE"),
    ("2.2", tr("flotte e costo totale di possesso"), "T22_N_VEICOLI_ANALIZZATI"),
    ("2.4", tr("fabbisogno termico degli edifici"), "T24_FABBISOGNO_TERMICO_KWH_ANNO"),
    ("2.5", tr("superfici e potenziale rinnovabile"), "T25_AREE_IDONEE_MQ"),
    ("2.6", tr("dimensionamento della produzione"), "T26_PRODUZIONE_H2_TON_ANNO"),
    ("2.7", tr("vocazione al transito"), "T27_SCORE_C1"),
    ("2.8", tr("progetto della stazione"), "T28_CAPACITA_KG_GIORNO"),
]


def questionari_mancanti(riga) -> list:
    """Questionari che non risultano compilati, come (codice, descrizione)."""
    fuori = []
    for codice, nome, colonna in TESTIMONE_QUESTIONARIO:
        if is_vuoto(riga.get(colonna)):
            fuori.append((codice, nome))
    return fuori


def _verdetto_sintesi(riga, livello, profilo, dom, prod) -> str:
    """Le due o tre frasi che un amministratore legge al posto del documento."""
    mancanti = questionari_mancanti(riga)
    provvisoria = domanda_provvisoria(riga)
    copertura = (prod / dom * 100) if (dom and prod) else None

    if not dom and not prod:
        return (tr("**Questo piano è, per ora, un inquadramento.** Dai dati raccolti non risulta né una domanda di idrogeno quantificata né una capacità di produzione dimensionata, quindi nessuna delle valutazioni economiche può essere svolta. Non significa che l'idrogeno non serva: significa che non lo sappiamo ancora, e le pagine che seguono dicono quali verifiche lo stabilirebbero. È un risultato utile: evita di avviare uno studio di fattibilità su un'ipotesi che potrebbe non reggere."))

    if dom and not prod:
        testo = (tr("**Sul territorio esiste una domanda potenziale di circa {a0} tonnellate di idrogeno all'anno**, ma non è ancora stato verificato dove e a che costo produrle. È la verifica che decide tutto il resto: senza, la domanda resta un numero che non si può né contrattualizzare né finanziare.").format(a0=circa(dom)))
        if dom < SOGLIA_MASSA_CRITICA_TON:
            testo += (tr(" Il volume è inoltre sotto le {a0} t/anno assunte come soglia di sostenibilità per un progetto autonomo: da solo il Comune non fa massa critica, e la strada praticabile è l'aggregazione con i territori vicini.").format(a0=circa(SOGLIA_MASSA_CRITICA_TON)))
        if provvisoria:
            testo += (tr(" **Il dato va però confermato**: le aziende da cui deriva non hanno un codice ATECO classificabile, quindi non è accertato che l'idrogeno sia per loro tecnicamente necessario."))
        return testo

    if prod and not dom:
        return (tr("**Il territorio potrebbe produrre circa {a0} tonnellate di idrogeno all'anno, ma non risulta chi le comprerebbe.** È la configurazione più rischiosa: un impianto senza acquirente contrattualizzato lavora a carico parziale e il costo del chilogrammo sale in proporzione. Prima di qualunque decisione sull'impianto va completato il censimento della domanda.").format(a0=circa(prod)))

    saldo = prod - dom
    if saldo < 0:
        testo = (tr("**Domanda e produzione sono entrambe quantificate, e non si coprono.** Il territorio consumerebbe circa {a0} tonnellate all'anno e ne produrrebbe {a1}: {a2} del fabbisogno, con **{a3} tonnellate da approvvigionare fuori dal territorio comunale**. Il divario costituisce il principale argomento a favore dell'aggregazione sovracomunale: in forma isolata, tale quota va acquisita sul mercato a condizioni di prezzo non negoziabili dal singolo ente.").format(a0=circa(dom), a1=circa(prod), a2=percentuale(arrotonda(copertura)), a3=circa(abs(saldo))))
    elif saldo > 0:
        testo = (tr("**La produzione ipotizzata eccede la domanda locale** di circa {a0} tonnellate all'anno. L'eccedenza va trattata come un rischio: serve un acquirente esterno contrattualizzato prima della costruzione, oppure l'impianto va ridimensionato.").format(a0=circa(saldo)))
    else:
        testo = (tr("**Domanda e produzione si equivalgono.** La configurazione è la più efficiente sulla carta e la più fragile nei fatti: basta che un utilizzatore si sfili perché l'impianto resti scoperto."))
    if mancanti:
        testo += (f" L'analisi resta parziale: {len(mancanti)} questionari su "
                  f"{len(TESTIMONE_QUESTIONARIO)} non risultano compilati.")
    return testo


def _mosse_sintesi(riga, livello, profilo, dom, prod) -> list:
    """Le prime tre cose da fare, dedotte dallo stato effettivo dei dati."""
    mosse = []
    mancanti = questionari_mancanti(riga)

    if domanda_provvisoria(riga):
        mosse.append(tr("**Verificare i codici ATECO** delle aziende censite: tutta la catena di calcolo che segue vi si appoggia, e oggi non è accertata. Si risolve con una telefonata per azienda."))

    if mancanti:
        quali = ", ".join(f"il {c} ({n})" for c, n in mancanti[:3])
        mosse.append(f"**Completare i questionari mancanti**: {quali}"
                     + (tr(" e gli altri") if len(mancanti) > 3 else "") +
                     tr(". Finché restano vuoti, le sezioni corrispondenti del piano non possono essere generate."))

    if dom and prod and prod < dom:
        mosse.append(tr("**Aprire il confronto con i Comuni limitrofi**: il fabbisogno che il territorio non copre da solo diventa finanziabile solo su scala sovracomunale."))
    elif dom and not prod:
        mosse.append(tr("**Dimensionare la produzione con il tool 2.6**, per sapere se quella domanda può essere servita localmente o va importata."))

    # Solo se non e' gia' nota: chiederla a chi l'ha gia' dichiarata fa sembrare
    # che il piano non abbia letto i dati che gli sono stati dati.
    if numero(riga.get("T25_CAPACITA_RESIDUA_MW")) is None:
        mosse.append(tr("**Richiedere al distributore la capacità residua** del nodo di connessione. È il vincolo che più spesso determina i tempi di un progetto; la richiesta non comporta oneri e va formalizzata prima di qualunque impegno di spesa."))

    mosse.append(tr("**Finanziare la diagnosi energetica** con il Conto Termico: alla pubblica amministrazione è riconosciuto il 100% della spesa entro i massimali di legge, con un anticipo del 50% alla richiesta. Il saldo però arriva solo dopo aver realizzato almeno uno degli interventi che la diagnosi individua: va messo in conto prima di avviarla. Resta il modo più economico per procurarsi i dati che oggi mancano."))
    return mosse[:3]


def sintesi_esecutiva(riga, livello, profilo, punteggi) -> str:
    """Le due pagine che precedono tutto il resto."""
    comune = str(riga.get(COL_NOME, "")).strip()
    ind = numero(riga.get("T21_FABBISOGNO_H2_TON_ANNO"))
    flotta, _, _ = flotta_da_contare(riga)
    valori = [v for v in (ind, flotta) if v is not None]
    dom = sum(valori) if valori else None
    prod = numero(riga.get("T26_PRODUZIONE_H2_TON_ANNO"))

    out = [tr("# In sintesi"), ""]
    if comune:
        out.append(tr("**Comune di {a0}** · livello di maturità {a1}").format(a0=comune, a1=livello)
                   + (f" · {tr('profilo strategico')} {profilo}" if profilo else ""))
        out.append("")
    out.append(tr("> La sezione è destinata ai soggetti decisori e riporta in forma sintetica gli esiti dell'analisi. I capitoli successivi ne espongono i dati, i calcoli e i riferimenti normativi."))
    out.append("")
    out.append(_verdetto_sintesi(riga, livello, profilo, dom, prod))
    out.append("")

    # ------------------------------------------------------------ i numeri
    righe = []
    if dom:
        righe.append(riga_tab("Domanda potenziale di idrogeno", f"{circa(dom)} t/anno"))
    if prod:
        righe.append(riga_tab("Produzione locale ipotizzata", f"{circa(prod)} t/anno"))
    if dom and prod:
        righe.append(riga_tab("Copertura del fabbisogno",
                              f"{circa(prod / dom * 100)}%"))
    sup = sum(numero(riga.get(c)) or 0 for c in
              ("T25_SUP_BROWNFIELD_MQ", "T25_SUP_INCOLTE_MQ", "T25_SUP_SAU_MQ",
               "T25_SUP_SERVITU_MQ"))
    if sup:
        righe.append(riga_tab("Superfici a terra disponibili",
                              f"{decimale(sup / 10000)} ha"))
    cap_rete = numero(riga.get("T25_CAPACITA_RESIDUA_MW"))
    if cap_rete:
        righe.append(riga_tab("Capacità residua di rete", f"{decimale(cap_rete)} MW"))

    componenti, _ = componenti_investimento(riga)
    if componenti:
        totale = sum(i for _, i, _, _ in componenti)
        quota = sum(i for _, i, s, _ in componenti if s == "Comune")
        righe.append(riga_tab("Investimento complessivo", f"Euro {formatta_numero(totale)}"))
        righe.append(tr("| **Di cui a carico del bilancio comunale** | **Euro {a0}** |").format(a0=formatta_numero(quota)))

    if righe:
        out += [tr("## I numeri"), "", "| | |", "| --- | --- |"] + righe + [""]

    # --------------------------------------------- che cosa comporta per il Comune
    out += [tr("## Che cosa comporta per il Comune"), ""]
    if componenti:
        quota = sum(i for _, i, s, _ in componenti if s == "Comune")
        totale = sum(i for _, i, _, _ in componenti)
        if quota == 0:
            out.append(tr("Nessuna delle voci di investimento grava sul bilancio comunale. Ciò che il Comune mette non sono soldi, ma tre cose che un investitore privato non può procurarsi da sé: le **aree** su cui costruire, gli **atti** che autorizzano l'impianto, e i **tempi** certi con cui quegli atti vengono rilasciati. A queste si aggiunge la capacità di aggregare più utilizzatori, condizione che rende il progetto finanziabile. Il ruolo dell'Amministrazione resta pertanto determinante anche in assenza di un impegno finanziario diretto."))
        else:
            out.append(tr("Degli Euro {a0} complessivi, la quota riconducibile al bilancio comunale è di **Euro {a1}**, pari {a2}. È l'importo da sottoporre al Consiglio comunale: la parte restante misura la dimensione complessiva del progetto e non l'impegno finanziario dell'ente. Oltre alla componente economica, il contributo dell'Amministrazione consiste in tre elementi non reperibili da un investitore privato: la disponibilità delle **aree**, gli **atti** autorizzativi e la **certezza dei tempi** di rilascio.").format(a0=formatta_numero(totale), a1=formatta_numero(quota), a2=percentuale_a(quota / totale * 100)))
    else:
        out.append(tr("A questo stadio non esiste alcun impegno di spesa per il Comune: ciò che serve è tempo di personale per completare la raccolta dei dati. La diagnosi energetica che la sostiene è coperta dal Conto Termico al 100% entro i massimali, con un anticipo della metà alla richiesta e il saldo subordinato alla realizzazione di almeno un intervento fra quelli che la diagnosi individua."))
    out.append("")

    # ---------------------------------------------------------- le prime mosse
    mosse = _mosse_sintesi(riga, livello, profilo, dom, prod)
    if mosse:
        out += [tr("## Le prime tre azioni"), ""]
        out += [f"{i}. {m}" for i, m in enumerate(mosse, 1)]
        out.append("")

    # -------------------------------------------------------- che cosa non sappiamo
    mancanti = questionari_mancanti(riga)
    if mancanti:
        out += [tr("## Che cosa questo piano non sa ancora"), "",
                tr("Le analisi che seguono si fermano dove si fermano i dati. Non risultano compilati:"), ""]
        out += [tr("- **Questionario {a0}** — {a1}").format(a0=c, a1=n)
                for c, n in mancanti]
        out += ["", tr("Non è una lacuna del metodo: è l'elenco delle verifiche che trasformerebbero questo inquadramento in un documento su cui si può deliberare."), ""]

    out.append(tr("> I capitoli successivi espongono, nell'ordine: lo stato dell'arte energetico del territorio, gli obiettivi al 2035, i risultati tecnici per ciascun percorso, il piano operativo con cronoprogramma e quadro finanziario, le modalità di coinvolgimento del tessuto produttivo e il sistema di monitoraggio. La scheda tecnica dei dati rilevati e l'esito della valutazione di maturità sono riportati in allegato."))
    out.append("")
    out.append(RIMANDO_GENERALE)
    return "\n".join(out)


# =============================================================================
# LO STATO DELL'ARTE ENERGETICO
# =============================================================================

# Il segnaposto che il renderer sostituisce con il diagramma di Sankey. Il
# contenuto resta testo fino all'ultimo momento, e l'immagine la mette chi
# disegna: contenuti.py non sa niente di PDF.
SEGNAPOSTO_SANKEY = "<<<SANKEY>>>"

ETICHETTE_SETTORE_SANKEY = {
    "edifici": tr("edifici comunali"), "ip": tr("illuminazione pubblica"),
    "residenziale": tr("residenziale"), "terziario": tr("terziario"),
    "industria": tr("industria"), "agricoltura": tr("agricoltura"),
    "trasporto": tr("trasporto privato e commerciale"),
    "parco_auto": tr("parco auto comunale"), "trasporto_pubblico": tr("trasporto pubblico"),
}


def _lettura_bilancio(misure) -> list:
    """Le tre cose che il diagramma dice e che conviene dire anche a parole."""
    finale = misure.get("consumo_finale") or 0
    elettrico = misure.get("elettrico") or 0
    autoprodotto = misure.get("autoprodotto") or 0
    primaria = misure.get("primaria") or 0
    unita = misure.get("unita", "MWh")
    per_settore = misure.get("per_settore") or {}
    out = []

    if finale and elettrico:
        quota = elettrico / finale * 100
        out.append(tr("**L'elettricità è {a0} dei consumi finali.** Tutto il resto sono molecole: gas e gasolio per il riscaldamento, benzina e gasolio nei trasporti, legna nel residenziale. È la proporzione da cui parte qualunque ragionamento sulla decarbonizzazione, perché dice quanto lavoro resta da fare fuori dalla presa di corrente.").format(a0=percentuale_a(quota)))

    if per_settore:
        primo, valore = max(per_settore.items(), key=lambda v: v[1])
        nome = ETICHETTE_SETTORE_SANKEY.get(primo, primo)
        quota = valore / finale * 100 if finale else 0
        out.append(tr("**Il settore più pesante è il {a0}**, con {a1} {a2} all'anno, {a3} del totale. È lì che un intervento sposta qualcosa; altrove si ottengono risultati che non si vedono nel bilancio.").format(a0=nome, a1=circa(valore), a2=unita, a3=percentuale_di(quota)))

    if primaria and elettrico:
        out.append(tr("**Per {a0} {a1} elettrici consumati ne servono {a2} di energia primaria.** Il divario è la conversione in centrale e il trasporto: ogni kilowattora elettrico ne è già costato più di due a monte. È la ragione per cui l'efficienza vale più della sostituzione di una fonte con un'altra.").format(a0=circa(elettrico), a1=unita, a2=circa(primaria)))

    if autoprodotto and elettrico:
        quota = autoprodotto / elettrico * 100
        out.append(tr("**L'autoproduzione locale copre {a0} dei consumi elettrici.** È il punto di partenza per capire quanta rinnovabile nuova serve: per l'idrogeno, in più, la RED III riconosce solo gli impianti nuovi, quindi questa quota non entra nel conto.").format(a0=percentuale_a(quota)))
    return out


# I Comuni pilota del progetto, gli unici per cui il bilancio energetico e'
# stato ricostruito: sono quelli dei fascicoli di progetto e del cluster SECAB,
# piu' i pilota sloveni. Il confronto e' sul nome normalizzato o
# sull'identificativo, perche' nel foglio compaiono entrambi.
#
# ELENCO DA CONFERMARE: il lato italiano viene dai fascicoli, quello sloveno
# dai Comuni partner. Un Comune che non e' qui dentro non riceve il capitolo
# sullo stato dell'arte, a meno che non carichi il proprio bilancio.
# Nomi di confronto, non testo: tradurli renderebbe impossibile riconoscere il
# Comune, perche' il nome arriva dal foglio dati e non dal catalogo.
COMUNI_PILOTA = {
    "san vito al tagliamento", "valvasone arzene", "valvasone", "sacile",
    "gemona del friuli", "savogna d isonzo", "savogna",
    "paluzza", "cercivento", "sutrio", "ravascletto", "treppo ligosullo",
    "ajdovscina", "crnice",
}


# Le stesse chiavi anche senza spazi: negli identificativi di progetto il nome
# arriva tutto attaccato ("GemonadelFriuli").
_CHIAVI_PILOTA = COMUNI_PILOTA | {k.replace(" ", "") for k in COMUNI_PILOTA}


def e_pilota(riga) -> bool:
    """Vero se il Comune e' fra i pilota del progetto."""
    for campo in (COL_NOME, COL_ID):
        valore = riga.get(campo)
        if is_vuoto(valore):
            continue
        chiave = _chiave_comune(valore)
        if chiave in _CHIAVI_PILOTA or chiave.replace(" ", "") in _CHIAVI_PILOTA:
            return True
    return False


def _chiave_comune(valore) -> str:
    """Il nome ridotto a lettere minuscole senza accenti, per il confronto."""
    testo = unicodedata.normalize("NFD", str(valore))
    testo = "".join(c for c in testo if unicodedata.category(c) != "Mn")
    return re.sub(r"[^a-z0-9]+", " ", testo.lower()).strip()


def sezione_stato_energetico(riga, bilancio=None) -> str:
    """Capitolo: il Comune oggi, in termini energetici.

    Con il bilancio caricato il capitolo si apre con il diagramma di Sankey e
    la sua lettura. Senza, resta quello che i questionari sanno gia': consumi
    termici pubblici, rinnovabili in esercizio, superfici. Non e' un
    ripiego muto, e in fondo dice come si ottiene la parte mancante.
    """
    comune = str(riga.get(COL_NOME, "")).strip()
    out = [tr("# Il Comune oggi"), "",
           tr("Prima di chiedersi dove il Comune di {a0} possa andare conviene sapere da dove parte. Questo capitolo mette in fila ciò che il territorio consuma, con quali vettori e in quali settori.").format(a0=comune), ""]

    misure = (bilancio or {}).get("misure")
    if misure:
        unita = misure.get("unita", "MWh")
        out += [tr("## Il bilancio energetico"), "", SEGNAPOSTO_SANKEY, "",
                tr("| Il bilancio in quattro numeri | |"), "| --- | --- |",
                riga_tab("Consumo finale totale",
                         f"{circa(misure['consumo_finale'])} {unita}/anno"),
                riga_tab("di cui elettrico",
                         f"{circa(misure['elettrico'])} {unita}/anno"),
                riga_tab("Autoproduzione locale",
                         f"{circa(misure['autoprodotto'])} {unita}/anno"),
                tr("| Energia primaria per la quota prelevata dalla rete | {a0} {a1}/anno |").format(a0=circa(misure['primaria']), a1=unita), "",
                tr("> Il diagramma è costruito con il mix elettrico nazionale {a0} e un fattore di energia primaria pari a {a1}. I consumi sono quelli dichiarati dal Comune.").format(a0=tr('italiano') if misure.get('paese') == 'IT' else tr('sloveno'), a1=decimale(misure.get('pef', 0), 2)), ""]
        letture = _lettura_bilancio(misure)
        if letture:
            out += [tr("### Che cosa dice"), ""]
            for riga_testo in letture:
                out += [riga_testo, ""]
    else:
        out += [tr("## Il bilancio energetico non è stato caricato"), "",
                tr("Il quadro completo dei consumi comunali — vettore per vettore e settore per settore — non fa parte dei questionari del Toolkit, perché è un dato che il Comune ha già: sta nel PAESC, nel piano energetico o nella contabilità delle utenze. Caricandolo nel generatore di Action Plan, questo capitolo si apre con il diagramma di flusso dell'energia del territorio e con il confronto fra i consumi e la capacità di produzione rilevata."), "",
                tr("Nel frattempo valgono i dati raccolti qui sotto."), ""]

    # ----------------------------------------------- quello che i questionari sanno
    voci = []
    termico = numero(riga.get("T24_FABBISOGNO_TERMICO_KWH_ANNO"))
    if termico:
        voci.append((tr("Fabbisogno termico degli edifici pubblici"),
                     f"{circa(termico / 1000)} MWh/anno"))
    fer = numero(riga.get("T25_FER_INSTALLATA_MW"))
    if fer:
        voci.append((tr("Rinnovabili già in esercizio sul territorio"), f"{decimale(fer)} MW"))
    cap = numero(riga.get("T25_CAPACITA_RESIDUA_MW"))
    if cap:
        voci.append((tr("Capacità residua del nodo di rete"), f"{decimale(cap)} MW"))
    sup = sum(numero(riga.get(c)) or 0 for c in
              ("T25_SUP_BROWNFIELD_MQ", "T25_SUP_INCOLTE_MQ", "T25_SUP_SAU_MQ",
               "T25_SUP_SERVITU_MQ"))
    if sup:
        voci.append((tr("Superfici a terra disponibili per nuovi impianti"), _ettari(sup / 10000)))
    tetti = (numero(riga.get("T25_SUP_TETTI_CIV_MQ")) or 0) + \
            (numero(riga.get("T25_SUP_TETTI_IND_MQ")) or 0)
    if tetti:
        voci.append((tr("Coperture disponibili"), f"{circa(tetti)} m²"))

    if voci:
        out += [tr("## Le grandezze rilevate dal Toolkit"), "", "| | |", "| --- | --- |"]
        out += [f"| {nome} | {valore} |" for nome, valore in voci]
        out.append("")

    return "\n".join(out)


# =============================================================================
# TAPPE, OSTACOLI E MONITORAGGIO
# =============================================================================

# Le cinque tappe go/no-go dell'Allegato 1 del documento di progetto D.1.2.1.
# Riportate nella stessa formulazione e nello stesso ordine: un Comune che
# legge questo piano e poi il documento di progetto deve ritrovare le medesime
# voci. L'ordine e' vincolante, poiche' ciascuna tappa presuppone la chiusura
# della precedente.
TAPPE = [
    ("M1", tr("Localizzazione e condizioni di rete confermate"),
     tr("Area individuata e preventivo di connessione acquisito dal distributore.")),
    ("M2", tr("Fabbisogno confermato, con la relativa dinamica di crescita"),
     tr("Consumo minimo, medio e massimo in kg/giorno, profilo orario e crescita attesa su un orizzonte di tre-cinque anni.")),
    ("M3", tr("Fattibilità autorizzativa verificata"),
     tr("Zonizzazione ATEX, sicurezza antincendio e apparecchiature a pressione, con il coinvolgimento del Comando dei Vigili del fuoco e del gestore di rete già in fase di concezione.")),
    ("M4", tr("Quadro finanziario definito"),
     tr("Contributi, ricorso al debito e quota propria in un unico piano finanziario, esteso ai primi due-tre anni di esercizio.")),
    ("M5", tr("Esercizio di prova, formazione e monitoraggio degli indicatori"),
     tr("Chilogrammi erogati al giorno, costo per chilogrammo e disponibilità "
     "dell'impianto.")),
]


def sezione_tappe() -> str:
    """Le cinque tappe go/no-go, nella formulazione del documento di progetto."""
    # Le voci di TAPPE si avvolgono qui e non alla definizione: la costante
    # resta una tabella leggibile, e il titolo breve — che il migratore
    # automatico non aveva preso perche' sotto i venticinque caratteri —
    # entra comunque nel catalogo.
    out = ["", "### " + tr("Le tappe di verifica"), "",
           tr("Il documento di progetto D.1.2.1 individua cinque punti di verifica sequenziali. Ciascuno condiziona il successivo: il finanziamento di una fase presuppone la chiusura della precedente."), "",
           tr("| | Tappa | Condizione di chiusura |"), "| --- | --- | --- |"]
    for codice, titolo, significato in TAPPE:
        out.append(f"| {codice} | {tr(titolo)} | {tr(significato)} |")
    out += ["",
            tr("Le prime quattro tappe ricadono entro la verifica intermedia definita nel capitolo sulla visione, sede in cui se ne accerta la chiusura."),
            ""]
    return "\n".join(out)


# Gli ostacoli ricorrenti, nell'ordine in cui si presentano lungo la filiera.
# Derivano dal confronto con i Comuni pilota e dall'analisi per anelli della
# catena contenuta nel documento di progetto.
OSTACOLI = [
    ("Produzione",
     tr("L'impianto rinnovabile dedicato non è ancora realizzato e, in assenza di addizionalità, l'idrogeno non è qualificabile come RFNBO"),
     tr("Avviare il procedimento per il nuovo impianto prima di quello relativo all'elettrolizzatore")),
    (tr("Rete elettrica"),
     tr("La capacità residua del nodo non è sufficiente alla potenza richiesta"),
     tr("Richiedere il preventivo di connessione in via preliminare: non comporta oneri e vincola il dimensionamento dell'intero progetto")),
    ("Domanda",
     tr("L'utilizzatore manifesta interesse ma non assume impegni contrattuali, poiché l'onere ricade sulla conversione dei propri impianti"),
     tr("Far coincidere la disponibilità di idrogeno con la finestra di sostituzione dei macchinari dell'utilizzatore")),
    ("Trasporto e stoccaggio",
     tr("Compressione, trasporto e stoccaggio comportano un costo energetico "
     "frequentemente sottostimato"),
     tr("Mantenere produzione e consumo sul medesimo sito finché i volumi restano "
     "contenuti")),
    ("Autorizzazioni",
     tr("Zonizzazione ATEX, prevenzione incendi e apparecchiature a pressione richiedono competenze di norma non presenti in un ufficio tecnico comunale"),
     tr("Coinvolgere Vigili del fuoco e gestore di rete in fase di concezione e non a progetto depositato")),
    (tr("Risorse di personale"),
     tr("Le giornate-uomo necessarie non sono disponibili"),
     tr("Assistenza tecnica regionale, diagnosi finanziate, aggregazione con i "
     "Comuni contermini")),
]


def sezione_ostacoli() -> str:
    """I punti critici ricorrenti e le relative misure di superamento."""
    out = ["", "### " + tr("Criticità ricorrenti lungo la filiera"), "",
           tr("Sei criticità ricorrono con regolarità nei progetti a idrogeno. Nessuna di esse è insuperabile, ma ciascuna va affrontata nella fase appropriata: l'intervento tardivo ne aumenta sensibilmente il costo."), "",
           tr("| Anello della filiera | Criticità | Misura di superamento |"),
           "| --- | --- | --- |"]
    for anello, ostacolo, rimedio in OSTACOLI:
        out.append(f"| {tr(anello)} | {tr(ostacolo)} | {tr(rimedio)} |")
    out.append("")
    return "\n".join(out)


def sezione_monitoraggio(riga) -> str:
    """Capitolo: oggetto, fonte, frequenza e responsabilita' della misurazione.

    La tabella riporta fonte e frequenza perche' l'indicatore sia verificabile:
    un indicatore privo di fonte individuata non viene rilevato.
    """
    prod = numero(riga.get("T26_PRODUZIONE_H2_TON_ANNO"))
    hrs = numero(riga.get("T28_CAPACITA_KG_GIORNO"))

    # (indicatore, unita', fonte, frequenza, chi)
    voci = [
        (tr("Fabbisogno termico degli edifici pubblici"), "MWh/anno",
         tr("Bollette e contabilizzazione"), tr("Annuale"), tr("Ufficio tecnico")),
        (tr("Potenza rinnovabile in esercizio sul territorio"), "MW",
         tr("Atlaimpianti GSE e pratiche comunali"), tr("Annuale"), tr("Ufficio tecnico")),
        (tr("Capacità residua del nodo di rete"), "MW",
         tr("Distributore, su richiesta dell'ente"), tr("Biennale"), tr("Ufficio tecnico")),
        (tr("Azioni del piano chiuse"), tr("numero su totale"),
         tr("Questo piano, elenco delle azioni"), "Semestrale", "Segreteria"),
        (tr("Questionari del Toolkit aggiornati"), tr("numero"),
         "Toolkit H2READY", tr("Annuale"), tr("Ufficio tecnico")),
    ]
    if prod:
        voci.append((tr("Idrogeno prodotto"), "kg/giorno",
                     tr("Contatore dell'impianto"), tr("Mensile"), tr("Gestore dell'impianto")))
        voci.append((tr("Costo dell'idrogeno prodotto"), "Euro/kg",
                     tr("Contabilità dell'impianto"), tr("Annuale"), tr("Gestore dell'impianto")))
    if hrs:
        voci.append((tr("Disponibilità della stazione di rifornimento"), "% di ore",
                     tr("Registro del gestore"), tr("Mensile"), tr("Gestore della stazione")))

    out = [tr("# Monitoraggio e revisione"), "",
           tr("Il piano è concepito per essere aggiornato periodicamente. Gli indicatori riportati di seguito corrispondono a quelli del capitolo sulla visione, integrati da quelli che si rendono disponibili soltanto a progetto avviato. Per ciascuno sono indicate la fonte del dato e la frequenza di rilevazione."), "",
           tr("| Indicatore | Unità | Fonte | Frequenza | Soggetto responsabile |"),
           "| --- | --- | --- | --- | --- |"]
    for indicatore, unita, fonte, frequenza, chi in voci:
        out.append(f"| {indicatore} | {unita} | {fonte} | {frequenza} | {chi} |")
    out.append("")

    out += [tr("## Casi di revisione del piano"), "",
            tr("La revisione del documento è prevista in tre circostanze. Al di fuori di esse non è opportuno riaprire un atto di indirizzo."), "",
            tr("1. **In occasione della verifica intermedia del {a0}**, con l'esito dell'accertamento delle quattro condizioni.").format(a0=ANNO_DECISIONE),
            tr("2. **Al mutare di un dato strutturale**: la capacità residua di rete, la disponibilità di un'area, l'insediamento o la cessazione di un utilizzatore industriale."),
            tr("3. **All'apertura di un canale di finanziamento** che richieda un piano aggiornato quale requisito di accesso."), "",
            tr("Negli altri casi l'aggiornamento si limita alla tabella degli "
            "indicatori."), ""]
    return "\n".join(out)


# =============================================================================
# LA VISIONE AL 2035
# =============================================================================

# Le cinque direzioni del piano, nell'ordine della gerarchia di
# decarbonizzazione: riduzione dei consumi, produzione rinnovabile locale,
# impiego dell'idrogeno nei soli usi non elettrificabili, infrastrutturazione
# delle direttrici di transito, capacita' amministrativa.
#
# Gli obiettivi sono i medesimi per ogni Comune; cambia il valore di partenza,
# che viene dai questionari. I traguardi al 2030 e al 2035 restano "da
# confermare" perche' competono alla deliberazione dell'organo politico.
OBIETTIVI = [
    ("SG1", tr("Riduzione dei consumi ed elettrificazione diretta"),
     tr("Costituisce il primo livello della gerarchia di decarbonizzazione, in quanto l'energia non consumata non richiede né produzione né trasporto. Per un'Amministrazione comunale si traduce negli interventi sull'involucro degli edifici pubblici, sull'illuminazione e nell'installazione di pompe di calore dove il profilo termico lo consente.")),
    ("SG2", tr("Produzione rinnovabile sul territorio comunale"),
     tr("Rappresenta la precondizione di qualunque percorso di decarbonizzazione e, per l'idrogeno rinnovabile, un requisito normativo: la direttiva RED III riconosce la qualifica RFNBO ai soli impianti di nuova realizzazione.")),
    ("SG3", tr("Impiego dell'idrogeno negli usi non elettrificabili"),
     tr("Riguarda la quota residua e tecnicamente più complessa della domanda energetica: i processi industriali ad alta temperatura e i mezzi pesanti non serviti dalla trazione elettrica a batteria.")),
    ("SG4", tr("Infrastrutturazione delle direttrici di transito"),
     tr("Interessa i Comuni collocati su assi di traffico rilevanti. La stazione di rifornimento non risponde a un fabbisogno interno, ma alla domanda generata dai flussi che attraversano il territorio.")),
    ("SG5", tr("Capacità amministrativa e tecnica dell'ente"),
     tr("Condizione trasversale agli obiettivi precedenti, che presuppongono personale formato, atti istruttori predisposti e previsioni coerenti negli strumenti di pianificazione.")),
]


def _indicatori_visione(riga):
    """Il valore di partenza di ciascun obiettivo, letto dai questionari.

    Dove il dato non c'e' l'indicatore resta, e la casella dice che non e'
    stato rilevato: un obiettivo senza baseline e' comunque un obiettivo, ma
    senza baseline non e' misurabile, e il piano deve dirlo.
    """
    termico = numero(riga.get("T24_FABBISOGNO_TERMICO_KWH_ANNO"))
    fer = numero(riga.get("T25_FER_INSTALLATA_MW"))
    ind = numero(riga.get("T21_FABBISOGNO_H2_TON_ANNO"))
    flotta, _, _ = flotta_da_contare(riga)
    domanda = sum(v for v in (ind, flotta) if v) or None
    tgm = numero(riga.get("T27_TGM_CAMION"))
    mancanti = questionari_mancanti(riga)

    return [
        ("SG1", tr("Fabbisogno termico degli edifici pubblici"),
         f"{circa(termico / 1000)} MWh/anno" if termico else ""),
        ("SG2", tr("Potenza rinnovabile in esercizio sul territorio"),
         f"{decimale(fer)} MW" if fer else ""),
        ("SG3", tr("Domanda di idrogeno servita da produzione locale"),
         "0 t/anno" + (tr(", su {a0} t/anno potenziali").format(a0=circa(domanda)) if domanda else "")),
        ("SG4", tr("Stazioni di rifornimento a idrogeno sul territorio"),
         tr("nessuna") + (tr(", a fronte di {a0} mezzi pesanti al giorno").format(a0=formatta_numero(round(tgm))) if tgm else "")),
        ("SG5", tr("Questionari del Toolkit compilati"),
         f"{len(TESTIMONE_QUESTIONARIO) - len(mancanti)} su "
         f"{len(TESTIMONE_QUESTIONARIO)}"),
    ]


def sezione_visione(riga, livello, profilo) -> str:
    """Capitolo 4: dove il Comune vuole essere nel 2035.

    Il capitolo non inventa traguardi. Mette in fila gli obiettivi, ci attacca
    un indicatore misurabile e il valore di oggi, e lascia vuote le colonne del
    2030 e del 2035 perche' siano riempite in sede politica. E' il contrario di
    come nascono di solito questi documenti, e serve a evitare che il piano
    diventi la lista dei desideri di chi lo ha scritto.
    """
    comune = str(riga.get(COL_NOME, "")).strip()
    out = [tr("# La visione al 2035"), "",
           tr("Il capitolo definisce gli obiettivi strategici che il Comune di {a0} assume all'orizzonte 2035 e gli indicatori con cui il loro conseguimento viene misurato.").format(a0=comune), "",
           tr("> I traguardi al 2030 e al 2035 sono riportati come **da confermare**. I valori di partenza sono rilevati dal Toolkit; la definizione dei traguardi compete alla deliberazione dell'organo politico."), ""]

    out += [tr("## Gli obiettivi strategici"), ""]
    for codice, titolo, spiegazione in OBIETTIVI:
        out += [f"**{codice} — {titolo}.** {spiegazione}", ""]

    out += [tr("## Gli indicatori e i valori di partenza"), "",
            "| | Indicatore | Oggi | 2030 | 2035 |",
            "| --- | --- | --- | --- | --- |"]
    for codice, indicatore, valore in _indicatori_visione(riga):
        out.append(f"| {codice} | {indicatore} | {valore or tr('non rilevato')} "
                   f"| {tr('da confermare')} | {tr('da confermare')} |")
    out.append("")

    out += _punto_di_decisione(riga, profilo)
    return "\n".join(out)


# L'anno della verifica intermedia. Non e' una data simbolica: e' l'ultimo
# esercizio utile perche' un impianto deliberato entri in esercizio entro il
# 2030, considerati i tempi autorizzativi e realizzativi di un elettrolizzatore
# e della capacita' rinnovabile che lo alimenta.
ANNO_DECISIONE = 2028


def _punto_di_decisione(riga, profilo) -> list:
    """La verifica intermedia, con le condizioni fissate in anticipo.

    Il titolo precedente, "punto di decisione", non diceva da se' che cosa
    fosse. Le condizioni sono quattro e vanno verificate congiuntamente:
    nessuna di esse, isolatamente, rende realizzabile il progetto.
    """
    prod = numero(riga.get("T26_PRODUZIONE_H2_TON_ANNO"))
    cap = numero(riga.get("T25_CAPACITA_RESIDUA_MW"))
    lcoh = numero(riga.get("T26_LCOH_EURO_KG"))

    out = [tr("## Verifica intermedia di fattibilità ({a0})").format(a0=ANNO_DECISIONE), "",
           tr("Il piano prevede una verifica intermedia da svolgersi entro il {a0}, al termine della quale l'Amministrazione determina se proseguire nel percorso sull'idrogeno o destinare le risorse all'elettrificazione diretta. L'anno non è scelto in via convenzionale: è l'ultimo esercizio utile perché un impianto deliberato possa entrare in esercizio entro il 2030. Le condizioni oggetto di verifica sono quattro e vengono fissate in questa sede, prima dell'avvio delle attività.").format(a0=ANNO_DECISIONE), "",
           tr("| Condizione | Modalità di verifica | Stato alla data del piano |"),
           "| --- | --- | --- |"]

    impegno = (tr("Nessun contratto in essere") if not vero(riga.get("T12_FLAG_JOINT_PROCUREMENT"))
               else tr("Disponibilità dichiarata ad appalti congiunti"))
    out.append(tr("| Esiste almeno un utilizzatore impegnato per dieci anni | Lettera di intenti o contratto di off-take firmato | {a0} |").format(a0=impegno))

    stato_rete = f"{decimale(cap)} MW dichiarati" if cap else tr("Capacità residua non verificata")
    out.append(tr("| La rete elettrica accetta la potenza rinnovabile necessaria | Preventivo di connessione richiesto al distributore | {a0} |").format(a0=stato_rete))

    if lcoh:
        stato_costo = tr("Costo stimato {a0} Euro/kg").format(a0=circa(lcoh))
    elif prod:
        stato_costo = tr("Simulazione effettuata, costo non disponibile")
    else:
        stato_costo = tr("Simulazione non effettuata")
    out.append(tr("| Il costo dell'idrogeno è sostenibile o coperto da un sostegno | Confronto con il prezzo che l'utilizzatore accetta di pagare | {a0} |").format(a0=stato_costo))

    out.append(tr("| Esiste un canale di finanziamento aperto | Bando regionale, nazionale o europeo con scadenza compatibile | Da verificare all'apertura dei bandi |"))
    out.append("")

    out += [tr("Le quattro condizioni devono risultare soddisfatte congiuntamente. Qualora al {a0} anche una sola di esse non sia verificata, l'indicazione del piano è di **sospendere il percorso sull'idrogeno e riallocare le risorse**. Le superfici censite, la capacità di rete verificata e i consumi rilevati conservano piena validità per l'installazione di impianti fotovoltaici, per la costituzione di una comunità energetica rinnovabile o per l'efficientamento del patrimonio edilizio pubblico.").format(a0=ANNO_DECISIONE), ""]
    return out


# =============================================================================
# LA SCHEDA TECNICA DI APERTURA
# =============================================================================

# Le voci della scheda, raggruppate per strumento. Ogni voce e'
# (colonna, etichetta, formato, unita'): la colonna puo' essere una tupla di
# alternative, perche' alcune grandezze hanno cambiato nome di colonna strada
# facendo e il foglio di un Comune vecchio porta ancora quello di prima.
#
# La scheda non e' la sintesi esecutiva: quella sceglie sette numeri per chi
# decide, questa li riporta tutti per chi verifica. Sono due letture diverse
# dello stesso documento e servono entrambe.
SCHEDA_TECNICA = [
    (tr("Inquadramento amministrativo"), "1.1 e 1.2", [
        ("T12_FLAG_NAHV", tr("Adesione alla North Adriatic Hydrogen Valley"), "flag", ""),
        ("T12_FLAG_JOINT_PROCUREMENT", tr("Disponibilità ad appalti congiunti"), "flag", ""),
        ("T12_FLAG_DEPURATORI", tr("Depuratori o impianti di trattamento rifiuti"), "flag", ""),
    ]),
    (tr("Domanda industriale"), "2.1", [
        ("T21_N_AZIENDE_IDONEE", tr("Aziende idonee individuate"), "intero", ""),
        ("T21_FABBISOGNO_H2_TON_ANNO", tr("Fabbisogno di idrogeno del comparto"), "circa", "t/anno"),
    ]),
    (tr("Flotte e mobilità"), "2.2", [
        ("T22_N_VEICOLI_ANALIZZATI", tr("Veicoli analizzati"), "intero", ""),
        ("T22_ESITO_PREVALENTE", tr("Esito prevalente dell'analisi"), "testo", ""),
        ("T22_FABBISOGNO_H2_TON_ANNO", tr("Fabbisogno di idrogeno della flotta"), "circa", "t/anno"),
        ("T22_DELTA_TCO_EURO", tr("Differenziale di costo totale di possesso"), "euro", ""),
    ]),
    (tr("Fabbisogno termico degli edifici pubblici"), "2.4", [
        ("T24_FABBISOGNO_TERMICO_KWH_ANNO", tr("Fabbisogno termico"), "migliaia", "MWh/anno"),
        ("T24_SOLUZIONE_OTTIMALE", tr("Soluzione ottimale individuata"), "testo", ""),
    ]),
    (tr("Aree e rete elettrica"), "2.5", [
        ("_SUP_TERRA", tr("Superfici a terra disponibili"), "ettari", ""),
        ("_SUP_TETTI", tr("Coperture disponibili"), "circa", "m²"),
        ("_POD", tr("Punti di immissione dichiarati"), "intero", ""),
        ("T25_CAPACITA_RESIDUA_MW", tr("Capacità residua di rete"), "decimale", "MW"),
        ("T25_DISTANZA_CABINA_PRIMARIA_KM", tr("Distanza dalla cabina primaria"), "decimale", "km"),
        ("T25_FER_INSTALLATA_MW", tr("Rinnovabili già installate"), "decimale", "MW"),
    ]),
    (tr("Produzione di idrogeno"), "2.6", [
        ("T26_TAGLIA_FER_INSTALLATA_MW", tr("Potenza rinnovabile da installare"), "decimale", "MW"),
        ("T26_TAGLIA_ELETTROLIZZATORE_MW", tr("Taglia dell'elettrolizzatore"), "decimale", "MW"),
        ("T26_PRODUZIONE_H2_TON_ANNO", tr("Produzione di idrogeno"), "circa", "t/anno"),
        ("T26_QUOTA_RFNBO_PERC", tr("Quota conforme RFNBO"), "perc", ""),
        ("T26_LCOH_EURO_KG", tr("Costo livellato dell'idrogeno"), "circa", "Euro/kg"),
        ("T26_CAPEX_TOTALE_MLN", tr("Investimento complessivo"), "circa", tr("milioni di euro")),
        ("T26_CO2_EVITATA_TON_ANNO", tr("CO2 evitata"), "circa", "t/anno"),
    ]),
    (tr("Transito e logistica"), "2.7", [
        ("T27_TGM_CAMION", tr("Traffico giornaliero medio di mezzi pesanti"), "intero", "mezzi/giorno"),
        ("T27_DISTANZA_SNAM_KM", tr("Distanza dalla rete di trasporto gas"), "decimale", "km"),
        ("T27_FLAG_AFIR_GAP", tr("Colma un vuoto della rete AFIR"), "flag", ""),
        ("T27_FLAG_HUB_MERCI", tr("Hub merci o interporti entro 5 km"), "flag", ""),
    ]),
    (tr("Stazione di rifornimento"), "2.8", [
        ("T28_CONFIGURAZIONE", tr("Configurazione impiantistica"), "testo", ""),
        ("T28_CAPACITA_KG_GIORNO", tr("Capacità di erogazione"), "circa", "kg/giorno"),
        (("T28_N_EROGATORI", "T28_N_DISPENSER"), tr("Erogatori previsti"), "intero", ""),
        ("T28_AREA_MINIMA_MQ", tr("Area minima richiesta"), "circa", "m²"),
        ("T28_CAPEX_COMPLESSIVO_EURO", tr("Investimento complessivo"), "euro", ""),
        (("T28_PREZZO_BREAKEVEN_EURO_KG", "T28_BREAK_EVEN_EURO_KG"),
         tr("Prezzo di pareggio alla pompa"), "circa", "Euro/kg"),
    ]),
]

# Le grandezze che non stanno in una colonna sola ma si sommano da piu' colonne.
# Stanno qui e non dentro SCHEDA_TECNICA perche' quella resta una tabella di
# sole etichette, leggibile senza seguire il codice.
AGGREGATI_SCHEDA = {
    "_SUP_TERRA": ("T25_SUP_BROWNFIELD_MQ", "T25_SUP_INCOLTE_MQ",
                   "T25_SUP_SAU_MQ", "T25_SUP_SERVITU_MQ"),
    "_SUP_TETTI": ("T25_SUP_TETTI_CIV_MQ", "T25_SUP_TETTI_IND_MQ"),
    "_POD": ("T25_POD_TERRA", "T25_POD_TETTI_CIV", "T25_POD_TETTI_IND"),
}


def _grezzo_scheda(riga, colonna):
    """Il valore di una voce, qualunque forma abbia la sua chiave.

    Tre casi: un aggregato da sommare, piu' nomi alternativi della stessa
    colonna, una colonna sola.
    """
    if colonna in AGGREGATI_SCHEDA:
        parti = [numero(riga.get(c)) for c in AGGREGATI_SCHEDA[colonna]]
        totale = sum(p for p in parti if p)
        return totale if totale else None
    if isinstance(colonna, tuple):
        for c in colonna:
            if not is_vuoto(riga.get(c)):
                return riga.get(c)
        return None
    return riga.get(colonna)


def _valore_scheda(riga, colonna, formato, unita):
    """La voce formattata, o una stringa vuota se il dato non c'e'."""
    grezzo = _grezzo_scheda(riga, colonna)
    if is_vuoto(grezzo):
        return ""

    if formato == "flag":
        return si_no(vero(grezzo), maiuscola=False)
    if formato == "testo":
        return str(grezzo).strip()

    n = numero(grezzo)
    if n is None:
        return str(grezzo).strip()

    if formato == "intero":
        testo = formatta_numero(round(n))
    elif formato == "decimale":
        testo = decimale(n)
    elif formato == "perc":
        # percentuale() restituisce la forma discorsiva ("il 95,2%"), giusta nel
        # testo e sbagliata in una cella di tabella.
        testo = f"{decimale(n)}%"
    elif formato == "euro":
        return f"Euro {formatta_numero(round(n))}"
    elif formato == "migliaia":
        testo = circa(n / 1000)
    elif formato == "ettari":
        return _ettari(n / 10000)
    else:
        testo = circa(n)

    return f"{testo} {unita}".strip()


def scheda_tecnica(riga, livello, profilo, punteggi) -> str:
    """Tutti i dati raccolti, strumento per strumento, in poche pagine.

    I Comuni hanno chiesto di trovare i numeri senza doverli cercare dentro la
    prosa. Un blocco senza nessun dato non diventa una tabella di «non
    rilevato»: diventa una riga sola che dice che la rilevazione non c'e'
    stata: una tabella di "non rilevato" e' indistinguibile da un errore del
    documento.
    """
    out = [tr("**Comune di {a0}** · livello di maturità {a1}").format(a0=str(riga.get(COL_NOME, '')).strip(), a1=livello)
           + (f" · {tr('profilo strategico')} {profilo}" if profilo else ""),
           "",
           tr("Riepilogo dei valori rilevati dai questionari del Toolkit, ordinati per strumento di raccolta. L'allegato consente il riscontro dei dati richiamati nel corpo del documento."), ""]

    non_rilevati = []
    for titolo, strumento, voci in SCHEDA_TECNICA:
        righe = []
        for colonna, etichetta, formato, unita in voci:
            valore = _valore_scheda(riga, colonna, formato, unita)
            if valore:
                righe.append(f"| {etichetta} | {valore} |")
        if righe:
            out += [f"## {titolo}", "",
                    tr("| Questionario {a0} | |").format(
                        a0=str(strumento).replace(" e ", tr(" e "))),
                    "| --- | --- |"] + righe + [""]
        else:
            non_rilevati.append(f"{titolo} (questionario {strumento})")

    if non_rilevati:
        out += [tr("## Rilevazioni non effettuate"), "",
                tr("Per i seguenti ambiti il piano non dispone di dati, con conseguente limitazione delle valutazioni che li riguardano:"), ""]
        out += [f"- {v}" for v in non_rilevati]
        out.append("")

    return "\n".join(out)


# =============================================================================
# LA PARTE GENERALE
# =============================================================================

# Il titolo del documento comune, che compare in copertina e nei rimandi.
TITOLO_GENERALE = tr("Parte generale del Toolkit")

# Il rimando che sostituisce, nel piano del Comune, i blocchi spostati.
RIMANDO_GENERALE = (
    tr("> Il contesto normativo, il metodo di analisi, le tappe di verifica, le criticità ricorrenti e le schede degli strumenti di finanziamento sono raccolti nella **{a0}**, documento comune a tutti i Comuni del progetto e aggiornato separatamente. Il presente piano riporta i soli contenuti riferiti a questo Comune.").format(a0=tr(TITOLO_GENERALE)))

# I capitoli del documento comune. Sono i blocchi che uscivano identici nel
# piano di ogni Comune: ripeterli in ciascun documento significava, oltre a
# sessanta pagine di carta, dover rigenerare tutti i piani a ogni modifica
# normativa. Qui si aggiornano una volta sola.
STRUTTURA_GENERALE = [
    ("quadro",     tr("Il quadro di riferimento"),            False),
    ("metodo",     tr("Il metodo di analisi"),                False),
    ("percorsi",   tr("I percorsi strategici"),               False),
    ("attuazione", "Attuazione: tappe e criticità",       False),
    ("strumenti",  tr("Strumenti di finanziamento"),          False),
]


def costruisci_parte_generale() -> dict:
    """Il documento comune, nella stessa forma di quello comunale.

    Restituisce lo stesso dizionario che si da' in pasto ai renderer, con la
    lista "capitoli" gia' numerata: documenti.py non distingue i due documenti
    e non va toccato.
    """
    testi = {
        "quadro": [leggi_md(FILE_QUADRO)],
        "metodo": [leggi_md("3-maturita_intro_it.md"),
                   leggi_md("4-profilo_intro_it.md")],
        "percorsi": [intro_percorsi(),
                     testo_da_template("5-premessa_it.md", {},
                                       TESTO_PREMESSA_PERCORSI)],
        "attuazione": [sezione_tappe(), sezione_ostacoli()],
        # Il catalogo degli strumenti e' italiano: Conto Termico, PNRR, bandi
        # regionali FVG. In un documento sloveno non e' testo da tradurre, e'
        # il Paese sbagliato, e un ripiego sull'italiano darebbe a un Comune
        # sloveno canali a cui non puo' accedere. Finche' non esiste il
        # catalogo sloveno il capitolo non viene emesso.
        "strumenti": [_schede_strumenti()] if lingue.LINGUA == "it" else [],
    }

    capitoli, n = [], 0
    for chiave, titolo, _allegato in STRUTTURA_GENERALE:
        pezzi = [t for t in testi.get(chiave, []) if t and t.strip()]
        if not pezzi:
            continue
        n += 1
        capitoli.append((f"{tr('Capitolo')} {n}", tr(titolo), "",
                         [normalizza_uscita(t) for t in pezzi]))

    # Nessun front matter: la copertina dice gia' che documento e', e una
    # pagina che spiega che cosa contiene un documento di venti pagine con
    # l'indice davanti non aggiunge niente.
    return {
        "livello": "", "profilo": "", "comune": tr(TITOLO_GENERALE),
        "intro": "", "capitoli": capitoli, "sankey_png": None,
    }


# =============================================================================
# LA STRUTTURA DEL DOCUMENTO
# =============================================================================

# L'indice del piano. Prima questa lista stava in documenti.py come costante
# PASSI — tre passi cablati nel renderer, scritti con le chiavi del dizionario
# dei contenuti — e un capitolo nuovo andava aggiunto in tre punti distinti:
# la costante, il dizionario e il ramo Word. Il renderer, per di piu', doveva
# sapere che cosa fosse un "profilo_calcolato". Qui invece la struttura sta
# accanto al contenuto che la riempie, e il renderer riceve solo capitoli con
# dentro i testi gia' composti.
#
# Il terzo campo distingue i capitoli numerati (1, 2, 3...) dagli allegati
# (A, B, C...), che si contano a parte e stanno in fondo.
STRUTTURA = [
    ("statoarte",    tr("Il Comune oggi"),                               False),
    ("visione",      tr("La visione al 2035"),                           False),
    ("percorsi",     tr("I percorsi individuati"),                       False),
    ("piano",        tr("Il piano operativo"),                           False),
    ("territorio",   tr("Rapporti con le imprese del territorio"),       False),
    ("monitoraggio", "Monitoraggio e revisione",                     False),
    # In coda, come allegati: la scheda tecnica e' materiale di riscontro, si
    # consulta quando si vuole verificare un numero citato nel corpo, e in
    # apertura rimandava la lettura del piano di cinque pagine di tabelle.
    ("sintesi",      tr("Scheda tecnica del Comune"),                    True),
    ("metodo",       tr("Livello di maturità e profilo del Comune"),     True),
]


def _testi_dei_capitoli(riga, livello, profilo, punteggi, profilo_file, bilancio) -> dict:
    """Che cosa finisce dentro ciascun capitolo di STRUTTURA.

    Le voci con lista vuota sono i capitoli ancora da costruire: restano qui,
    e non in un commento, perche' l'elenco dica da solo che cosa manca.
    """
    return {
        "sintesi": [scheda_tecnica(riga, livello, profilo, punteggi),
                    testo_profilo(profilo, punteggi)],
        # Il contesto normativo, i percorsi, le tappe, le criticita' e le
        # schede degli strumenti stanno nella Parte generale: identici per
        # ogni Comune, si aggiornano una volta sola quando cambia una norma.
        "quadro": [],
        # Lo stato dell'arte energetico esiste per i Comuni pilota, gli unici
        # per cui il bilancio e' stato ricostruito, e per chiunque carichi il
        # proprio: altrove sarebbe un capitolo che ripete la scheda tecnica.
        "statoarte": [sezione_stato_energetico(riga, bilancio)
                      if (bilancio and bilancio.get("misure")) or e_pilota(riga)
                      else ""],
        "visione": [sezione_visione(riga, livello, profilo)],
        # L'introduzione al metodo dei percorsi apre il capitolo che quei
        # percorsi li applica: il lettore deve sapere come sono fatti appena
        # prima di vederne il risultato, non venti pagine avanti.
        "percorsi": [testo_passo2(riga, profilo)],
        "piano": [testo_piano(riga, livello, profilo)],
        # Le due pagine staccabili: quella da portare all'azienda e quella su
        # cio' che al Comune resta comunque. Sono le uniche due che un
        # amministratore tira fuori dalla cartella, e stanno insieme.
        "territorio": [_sezione_azienda(riga), _sezione_eredita(riga)],
        "monitoraggio": [sezione_monitoraggio(riga)],
        # Il metodo di calcolo sta nella Parte generale; qui resta l'esito
        # che riguarda questo Comune.
        "metodo": [leggi_md(f"3-maturita_{livello}_it.md"),
                   leggi_md(profilo_file) if profilo else ""],
    }


def costruisci_capitoli(riga, livello, profilo, punteggi, profilo_file,
                        bilancio=None) -> list:
    """I capitoli effettivamente da stampare, gia' numerati.

    Un capitolo senza testo non viene emesso: in un indice un capitolo vuoto e'
    peggio di un capitolo assente. La numerazione si forma dopo lo scarto, cosi'
    non restano buchi fra un numero e il successivo.

    Ogni voce e' (occhiello, titolo, sottotitolo, [testi]).
    """
    testi = _testi_dei_capitoli(riga, livello, profilo, punteggi, profilo_file,
                                bilancio)
    capitoli, n_capitolo, n_allegato = [], 0, 0

    for chiave, titolo, e_allegato in STRUTTURA:
        pezzi = [t for t in testi.get(chiave, []) if t and t.strip()]
        if not pezzi:
            continue
        if e_allegato:
            n_allegato += 1
            occhiello = f"{tr('Allegato')} {chr(ord('A') + n_allegato - 1)}"
        else:
            n_capitolo += 1
            occhiello = f"{tr('Capitolo')} {n_capitolo}"
        # Nessun sottotitolo sulle divisorie: il nome del Comune sta in
        # copertina e in apertura della sintesi, e ripeterlo sulla prima
        # divisoria lo legava a un capitolo invece che al documento.
        capitoli.append((occhiello, tr(titolo), "", pezzi))

    return capitoli


def costruisci_contenuti(riga, livello, profilo, punteggi, bilancio=None) -> dict:
    """bilancio e' il risultato di sankey.prepara(), o None se il Comune non ha
    caricato il file dei consumi: in quel caso il capitolo sullo stato dell'arte
    esce lo stesso, con i soli dati dei questionari."""
    profilo_file = f"4-profilo_{profilo}_it.md" if profilo else ""
    grezzi = _contenuti_grezzi(riga, livello, profilo, punteggi, profilo_file,
                               bilancio)
    contenuti = {k: _normalizza_valore(v) for k, v in grezzi.items()}
    # l'immagine viaggia a parte: e' l'unico pezzo del documento che non e' testo
    contenuti["sankey_png"] = (bilancio or {}).get("png")
    return contenuti


def _normalizza_valore(valore):
    """normalizza_uscita() sui testi, dovunque si trovino.

    I capitoli sono una lista di tuple con dentro i testi: senza questo passaggio
    sarebbero l'unica parte del documento a saltare la normalizzazione, e la
    differenza si vedrebbe solo a PDF stampato.
    """
    if isinstance(valore, str):
        return normalizza_uscita(valore)
    if isinstance(valore, list):
        return [(occhiello, titolo, sotto, [normalizza_uscita(t) for t in pezzi])
                for occhiello, titolo, sotto, pezzi in valore]
    return valore


def _contenuti_grezzi(riga, livello, profilo, punteggi, profilo_file,
                      bilancio=None) -> dict:
    return {
        "livello": livello,
        "profilo": profilo,
        "comune": str(riga[COL_NOME]),
        # Il front matter e' un blocco solo, di due pagine: la sintesi per chi
        # decide. Le due pagine che lo precedevano — "Il ruolo dell'idrogeno
        # nella transizione energetica" e "La struttura dell'Action Plan" —
        # spiegavano il documento prima che il documento cominciasse. Il
        # contenuto della prima e' confluito nella premessa del capitolo sui
        # percorsi, quello della seconda nelle righe di chiusura della sintesi.
        "intro": sintesi_esecutiva(riga, livello, profilo, punteggi),
        # Serve all'anteprima a schermo del tool, che mostra i soli percorsi.
        "passo2": testo_passo2(riga, profilo),
        "capitoli": costruisci_capitoli(riga, livello, profilo, punteggi,
                                        profilo_file, bilancio),
    }


# Il quadro normativo, ora Capitolo 2. Nella prima versione occupava le sette
# pagine di apertura e il Comune trovava PNIEC e Strategia FVG prima del proprio
# nome; per un periodo e' finito in fondo come allegato. Sta bene qui: la
# scheda del Comune resta davanti, e i vincoli arrivano prima dei percorsi che
# da quei vincoli dipendono.
#
# Il file e' organizzato sui quattro livelli — europeo, nazionale, regionale,
# comunale — perche' la versione slovena cambia i due centrali e lascia intatti
# il primo e l'ultimo.
FILE_QUADRO = "2b-quadro_it.md"


def _sezione_eredita(riga) -> str:
    """Che cosa resta al Comune anche se l'idrogeno non si fa.

    In apertura il documento promette che l'analisi vale comunque. È una delle
    cose migliori che dice, ma resta una promessa generica. Qui la promessa
    viene mantenuta con i dati effettivamente raccolti per questo Comune, e
    conta: nessuno dei Comuni pilota mette l'idrogeno fra le proprie priorità,
    e ciò che hanno indicato come urgente — efficientamento degli edifici,
    fotovoltaico, parco mezzi — è esattamente ciò che queste rilevazioni
    servono.
    """
    beni = []

    sup = sum(numero(riga.get(c)) or 0 for c in
              ("T25_SUP_BROWNFIELD_MQ", "T25_SUP_INCOLTE_MQ", "T25_SUP_SAU_MQ",
               "T25_SUP_SERVITU_MQ"))
    tetti = (numero(riga.get("T25_SUP_TETTI_CIV_MQ")) or 0) + \
            (numero(riga.get("T25_SUP_TETTI_IND_MQ")) or 0)
    if sup or tetti:
        voce = tr("La mappa delle superfici su cui il territorio può produrre energia: ")
        parti = []
        if sup:
            parti.append(f"{decimale(sup / 10000)} ettari a terra")
        if tetti:
            parti.append(f"{circa(tetti)} m² di coperture")
        beni.append((" e ".join(parti).capitalize() + tr(" già censiti e qualificati"),
                     tr("Serve per il PAESC, per una comunità energetica rinnovabile e per qualunque candidatura su bandi fotovoltaici: è la parte più lenta di quelle istruttorie, ed è fatta.")))

    cap = numero(riga.get("T25_CAPACITA_RESIDUA_MW"))
    if cap:
        beni.append((tr("La capacità residua del nodo di rete, pari a {a0} MW").format(a0=decimale(cap)),
                     tr("È il vincolo che determina quanta potenza rinnovabile il territorio può effettivamente connettere, a prescindere dalla tecnologia. Averla verificata evita di progettare impianti che la rete non accetterebbe.")))

    term = numero(riga.get("T24_FABBISOGNO_TERMICO_KWH_ANNO"))
    if term:
        beni.append((tr("Il fabbisogno termico del patrimonio edilizio pubblico, {a0} MWh all'anno").format(a0=circa(term / 1000)),
                     tr("È il dato di partenza per il Conto Termico e per qualunque intervento di efficientamento, che è la voce indicata più spesso come prioritaria dalle amministrazioni.")))

    veicoli = numero(riga.get("T22_N_VEICOLI_ANALIZZATI"))
    if veicoli:
        beni.append((tr("L'analisi del costo totale di possesso su {a0} mezzi della flotta comunale").format(a0=formatta_numero(veicoli)),
                     tr("Vale per qualunque scelta di alimentazione: dice quali mezzi conviene elettrificare, quali tenere a gasolio fino al fine vita e quali non hanno alternativa. È utilizzabile alla prossima gara.")))

    aziende = numero(riga.get("T21_N_AZIENDE_IDONEE"))
    if aziende:
        beni.append((tr("Il censimento dei processi energivori sul territorio, {a0} aziende").format(a0=formatta_numero(aziende)),
                     tr("Identifica dove si concentrano i consumi industriali e quali processi sono elettrificabili: è la base per un dialogo con le imprese che prescinde dall'idrogeno.")))

    if not beni:
        return ""

    out = ["", "<<<PAGINA>>>", "", tr("## Risultati acquisiti indipendentemente dall'esito"), "",
           tr("Qualora al termine del percorso risulti che sul territorio l'idrogeno non trova un impiego sostenibile, esito legittimo e in molti casi corretto, il lavoro svolto conserva la propria utilità. Di seguito sono elencati i risultati già conseguiti, utilizzabili a prescindere da qualunque determinazione sull'idrogeno."), ""]
    for titolo, uso in beni:
        out.append(f"**{titolo}.** {uso}")
        out.append("")
    out.append(tr("Per questa ragione il percorso è utile anche alle amministrazioni che collocano l'idrogeno fra le priorità di lungo periodo: l'onere si riduce alla raccolta dei dati, che risultano comunque necessari."))
    out.append("")
    return "\n".join(out)


def _sezione_azienda(riga) -> str:
    """Pagina staccabile per il colloquio con un'impresa del territorio.

    Dove la domanda di idrogeno è industriale, il progetto non si decide in
    Comune ma in azienda, e l'amministrazione deve saper condurre quella
    conversazione senza essere esperta di idrogeno. Questa pagina le dà le
    domande da fare e le cose che può mettere sul tavolo.
    """
    aziende = numero(riga.get("T21_N_AZIENDE_IDONEE"))
    if not aziende:
        return ""

    out = ["", "<<<PAGINA>>>", "", tr("## Elementi per l'interlocuzione con l'impresa"), "",
           tr("La sezione raccoglie le informazioni da acquisire presso l'impresa e gli elementi che l'Amministrazione può offrire in sede di confronto. È predisposta per essere stampata e utilizzata durante l'incontro."), "",
           tr("### Informazioni da acquisire"), "",
           tr("| Domanda | Perché serve |"), "| --- | --- |",
           tr("| Quanta energia termica consuma il processo, in MWh all'anno, e con quale combustibile oggi | È il dato da cui discende l'intero dimensionamento |"),
           tr("| A che temperatura lavora il processo | Al di sotto dei 150 °C una pompa di calore svolge la medesima funzione a un terzo del costo |"),
           tr("| Il processo è continuo o discontinuo, e su quante ore l'anno | La continuità del prelievo determina la sostenibilità dell'impianto |"),
           tr("| L'idrogeno serve come combustibile o entra nella reazione | Come materia prima non esiste alternativa elettrica, e il progetto poggia su basi più solide |"),
           tr("| Sareste disposti a firmare un contratto di acquisto pluriennale, e per quale volume | Distingue una manifestazione di interesse da un impegno, ed è il requisito richiesto da istituti di credito e bandi |"), "",
           tr("### Contributo dell'Amministrazione"), "",
           tr("- **Un'area** individuata e verificata sotto il profilo urbanistico: è il contributo non reperibile autonomamente da un operatore privato e quello che incide maggiormente sui tempi."),
           tr("- **La certezza dei tempi autorizzativi**, ossia l'impegno a istruire il procedimento in via prioritaria, che per un investitore ha un valore equiparabile a quello di un contributo."),
           tr("- **L'aggregazione della domanda**, ossia il coinvolgimento di più utilizzatori, condizione che porta il progetto oltre la soglia di sostenibilità."),
           tr("- **La candidatura congiunta** a bandi regionali o europei, dove la presenza dell'ente pubblico è spesso un requisito e quasi sempre un punteggio."), "",
           tr("> È opportuno precisare in apertura di colloquio che l'eventuale emergere dell'elettrificabilità del processo costituisce un esito favorevole e non un insuccesso: accertarlo in questa fase comporta per entrambe le parti un onere assai inferiore rispetto a uno studio di fattibilità."), ""]
    return "\n".join(out)


def file_attesi(livello, profilo):
    attesi = ["3-maturita_intro_it.md", f"3-maturita_{livello}_it.md",
              "4-profilo_intro_it.md", "5-percorsi_intro_it.md",
              "5-premessa_it.md", FILE_QUADRO]
    if profilo:
        attesi.append(f"4-profilo_{profilo}_it.md")
    return attesi


def modelli_non_tradotti(livello, profilo) -> list:
    """I modelli che in questa lingua ricadranno sull'italiano.

    Serve a dirlo prima di generare: un documento sloveno con tre capitoli in
    italiano si consegna lo stesso, ma chi lo consegna deve saperlo.
    """
    if lingue.LINGUA == "it":
        return []
    fuori = []
    for atteso in file_attesi(livello, profilo):
        nomi = nomi_md(atteso)
        if len(nomi) > 1 and not os.path.exists(nomi[0]):
            fuori.append(nomi[0])
    return fuori