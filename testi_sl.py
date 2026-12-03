# -*- coding: utf-8 -*-
"""Catalogo delle traduzioni slovene dei testi generati da contenuti.py.

La chiave e' il testo italiano cosi' come compare nel sorgente, dentro tr().
Una voce mancante ricade sull'italiano: il documento esce lo stesso, con la
frase non tradotta, e il tool elenca che cosa manca.

Le stringhe con {a0}, {a1}... sono modelli: i segnaposto vanno riportati tali
e quali nella traduzione, nello stesso numero, altrimenti la riga va in
errore al momento della composizione.

Stato: titoli dei capitoli, tappe di verifica e criticita' di filiera.
Mancano i capitoli sui percorsi e sul piano operativo.
"""

TESTI = {
    # ------------------------------------------------ struttura del documento
    "Capitolo": "Poglavje",
    "Allegato": "Priloga",
    "Il quadro di riferimento": "Zakonodajni okvir",
    "Il metodo di analisi": "Metoda analize",
    "I percorsi strategici": "Strateške poti",
    "Attuazione: tappe e criticità": "Izvajanje: mejniki in ovire",
    "Strumenti di finanziamento": "Viri financiranja",
    "Il Comune oggi": "Občina danes",
    "La visione al 2035": "Vizija do leta 2035",
    "I percorsi individuati": "Opredeljene poti",
    "Il piano operativo": "Izvedbeni načrt",
    "Rapporti con le imprese del territorio": "Odnosi s podjetji na območju",
    "Monitoraggio e revisione": "Spremljanje in revizija",
    "Scheda tecnica del Comune": "Tehnični list občine",
    "Livello di maturità e profilo del Comune":
        "Raven zrelosti in profil občine",

    # ------------------------------------------------------ tappe di verifica
    "Le tappe di verifica": "Mejniki preverjanja",
    "Il documento di progetto D.1.2.1 individua cinque punti di verifica "
    "sequenziali. Ciascuno condiziona il successivo: il finanziamento di una "
    "fase presuppone la chiusura della precedente.":
        "Projektni dokument D.1.2.1 določa pet zaporednih točk preverjanja. "
        "Vsaka pogojuje naslednjo: financiranje posamezne faze predpostavlja "
        "zaključek predhodne.",
    "| | Tappa | Condizione di chiusura |": "| | Mejnik | Pogoj za zaključek |",
    "Localizzazione e condizioni di rete confermate":
        "Potrjena lokacija in omrežni pogoji",
    "Area individuata e preventivo di connessione acquisito dal distributore.":
        "Določeno območje in pridobljena ponudba za priključitev od "
        "distributerja.",
    "Fabbisogno confermato, con la relativa dinamica di crescita":
        "Potrjene potrebe z ustrezno dinamiko rasti",
    "Consumo minimo, medio e massimo in kg/giorno, profilo orario e crescita "
    "attesa su un orizzonte di tre-cinque anni.":
        "Najmanjša, povprečna in največja poraba v kg/dan, urni profil in "
        "pričakovana rast na obdobje treh do petih let.",
    "Fattibilità autorizzativa verificata": "Preverjena izvedljivost dovoljenj",
    "Zonizzazione ATEX, sicurezza antincendio e apparecchiature a pressione, "
    "con il coinvolgimento del Comando dei Vigili del fuoco e del gestore di "
    "rete già in fase di concezione.":
        "Coniranje ATEX, požarna varnost in tlačna oprema, z vključitvijo "
        "URSZR in operaterja omrežja že v fazi zasnove.",
    "Quadro finanziario definito": "Opredeljen finančni okvir",
    "Contributi, ricorso al debito e quota propria in un unico piano "
    "finanziario, esteso ai primi due-tre anni di esercizio.":
        "Subvencije, zadolževanje in lastna sredstva v enotnem finančnem "
        "načrtu, ki zajema prva dve do tri leta obratovanja.",
    "Esercizio di prova, formazione e monitoraggio degli indicatori":
        "Poskusno obratovanje, usposabljanje in spremljanje kazalnikov",
    "Chilogrammi erogati al giorno, costo per chilogrammo e disponibilità "
    "dell'impianto.":
        "Oddani kilogrami na dan, strošek na kilogram in razpoložljivost "
        "naprave.",
    "Le prime quattro tappe ricadono entro la verifica intermedia definita "
    "nel capitolo sulla visione, sede in cui se ne accerta la chiusura.":
        "Prvi štirje mejniki sodijo v vmesno preverjanje, opredeljeno v "
        "poglavju o viziji, kjer se ugotovi njihov zaključek.",

    # -------------------------------------------------- criticità di filiera
    "Criticità ricorrenti lungo la filiera":
        "Ponavljajoče se ovire v verigi",
    "Sei criticità ricorrono con regolarità nei progetti a idrogeno. Nessuna "
    "di esse è insuperabile, ma ciascuna va affrontata nella fase appropriata: "
    "l'intervento tardivo ne aumenta sensibilmente il costo.":
        "Šest ovir se v vodikovih projektih pojavlja redno. Nobena ni "
        "nepremostljiva, vsako pa je treba obravnavati v ustrezni fazi: "
        "prepozno ukrepanje občutno poveča njen strošek.",
    "| Anello della filiera | Criticità | Misura di superamento |":
        "| Člen verige | Ovira | Ukrep za premostitev |",
    "Produzione": "Proizvodnja",
    "L'impianto rinnovabile dedicato non è ancora realizzato e, in assenza di "
    "addizionalità, l'idrogeno non è qualificabile come RFNBO":
        "Namenska naprava na obnovljive vire še ni zgrajena in brez "
        "dodatnosti vodika ni mogoče opredeliti kot RFNBO",
    "Avviare il procedimento per il nuovo impianto prima di quello relativo "
    "all'elettrolizzatore":
        "Postopek za novo napravo začeti pred postopkom za elektrolizer",
    "Rete elettrica": "Elektroenergetsko omrežje",
    "La capacità residua del nodo non è sufficiente alla potenza richiesta":
        "Preostala zmogljivost vozlišča ne zadošča zahtevani moči",
    "Richiedere il preventivo di connessione in via preliminare: non comporta "
    "oneri e vincola il dimensionamento dell'intero progetto":
        "Ponudbo za priključitev pridobiti vnaprej: ne povzroča stroškov in "
        "določa dimenzioniranje celotnega projekta",
    "Domanda": "Povpraševanje",
    "L'utilizzatore manifesta interesse ma non assume impegni contrattuali, "
    "poiché l'onere ricade sulla conversione dei propri impianti":
        "Odjemalec izraža zanimanje, a ne prevzema pogodbenih obveznosti, saj "
        "breme nosi predelava lastnih naprav",
    "Far coincidere la disponibilità di idrogeno con la finestra di "
    "sostituzione dei macchinari dell'utilizzatore":
        "Razpoložljivost vodika uskladiti z obdobjem zamenjave strojev "
        "odjemalca",
    "Trasporto e stoccaggio": "Prevoz in skladiščenje",
    "Compressione, trasporto e stoccaggio comportano un costo energetico "
    "frequentemente sottostimato":
        "Stiskanje, prevoz in skladiščenje pomenijo pogosto podcenjen "
        "energetski strošek",
    "Mantenere produzione e consumo sul medesimo sito finché i volumi restano "
    "contenuti":
        "Proizvodnjo in porabo ohraniti na isti lokaciji, dokler so količine "
        "omejene",
    "Autorizzazioni": "Dovoljenja",
    "Zonizzazione ATEX, prevenzione incendi e apparecchiature a pressione "
    "richiedono competenze di norma non presenti in un ufficio tecnico comunale":
        "Coniranje ATEX, požarna preventiva in tlačna oprema zahtevajo znanja, "
        "ki jih občinska tehnična služba praviloma nima",
    "Coinvolgere Vigili del fuoco e gestore di rete in fase di concezione e "
    "non a progetto depositato":
        "URSZR in operaterja omrežja vključiti v fazi zasnove in ne ob "
        "oddaji projekta",
    "Risorse di personale": "Kadrovski viri",
    "Le giornate-uomo necessarie non sono disponibili":
        "Potrebni človek-dnevi niso na voljo",
    "Assistenza tecnica regionale, diagnosi finanziate, aggregazione con i "
    "Comuni contermini":
        "Tehnična podpora na nacionalni ravni, financirane energetske "
        "preglede in povezovanje s sosednjimi občinami",
}
