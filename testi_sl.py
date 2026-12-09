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
    # ----------------------------------------- copertina, indice, intestazioni
    "ACTION PLAN": "AKCIJSKI NAČRT",
    "COMUNE DI": "OBČINA",
    "Parte generale del Toolkit": "Splošni del orodja Toolkit",
    "Livello di maturità": "Raven zrelosti",
    "Profilo strategico": "Strateški profil",
    "Documento generato il {a0}": "Dokument izdelan dne {a0}",
    "Documento strategico di transizione energetica":
        "Strateški dokument energetskega prehoda",
    "Progetto cofinanziato dall'Unione Europea - Interreg VI-A Italia-Slovenia":
        "Projekt sofinancira Evropska unija - Interreg VI-A Italija-Slovenija",
    "Indice": "Kazalo",
    "Pagina": "Stran",
    "H2READY - Interreg VI-A Italia-Slovenia":
        "H2READY - Interreg VI-A Italija-Slovenija",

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

    # ---- stringhe del codice
    "**Comune di {a0}** · livello di maturità {a1}":
        "**Občina {a0}** · raven zrelosti {a1}",
    "> La sezione è destinata ai soggetti decisori e riporta in forma sintetica gli esiti dell'analisi. I capitoli successivi ne espongono i dati, i calcoli e i riferimenti normativi.":
        "> Razdelek je namenjen odločevalcem in v strnjeni obliki podaja izide analize. Naslednja poglavja predstavijo podatke, izračune in pravne podlage.",
    "**Domanda e produzione sono entrambe quantificate, e non si coprono.** Il territorio consumerebbe circa {a0} tonnellate all'anno e ne produrrebbe {a1}: {a2} del fabbisogno, con **{a3} tonnellate da approvvigionare fuori dal territorio comunale**. Il divario costituisce il principale argomento a favore dell'aggregazione sovracomunale: in forma isolata, tale quota va acquisita sul mercato a condizioni di prezzo non negoziabili dal singolo ente.":
        "**Povpraševanje in proizvodnja sta oboje ovrednotena in se ne pokrivata.** Območje bi porabilo približno {a0} ton na leto, proizvedlo pa {a1}: {a2} potreb, pri čemer je **{a3} ton treba zagotoviti zunaj občinskega območja**. Ta razkorak je glavni argument za povezovanje med občinami: sama bi morala občina ta delež kupiti na trgu po cenah, na katere nima vpliva.",
    "Il Comune conferisce aree, autorizzazioni e domanda; l'investimento è di norma a carico di un partner industriale.":
        "Občina prispeva zemljišča, dovoljenja in povpraševanje; naložbo praviloma prevzame industrijski partner.",
    "Raramente realizzata direttamente da un Comune. Il ruolo dell'ente è mettere a disposizione l'area e garantire i tempi autorizzativi.":
        "Občina tega redko izvede neposredno. Vloga občine je dati na voljo zemljišče in zagotoviti roke za izdajo dovoljenj.",
    "| **Di cui a carico del bilancio comunale** | **Euro {a0}** |":
        "| **Od tega v breme občinskega proračuna** | **EUR {a0}** |",
    "## Che cosa comporta per il Comune":
        "## Kaj to pomeni za občino",
    "Degli Euro {a0} complessivi, la quota riconducibile al bilancio comunale è di **Euro {a1}**, pari {a2}. È l'importo da sottoporre al Consiglio comunale: la parte restante misura la dimensione complessiva del progetto e non l'impegno finanziario dell'ente. Oltre alla componente economica, il contributo dell'Amministrazione consiste in tre elementi non reperibili da un investitore privato: la disponibilità delle **aree**, gli **atti** autorizzativi e la **certezza dei tempi** di rilascio.":
        "Od skupnih EUR {a0} znaša delež, ki ga je mogoče pripisati občinskemu proračunu, **EUR {a1}**, kar je {a2}. To je znesek, ki ga je treba predložiti občinskemu svetu: preostanek meri skupni obseg projekta in ne finančne obveznosti občine. Poleg gospodarske sestavine prispevek uprave obsega tri elemente, ki jih pri zasebnem vlagatelju ni mogoče dobiti: razpoložljivost **zemljišč**, **akte** za izdajo dovoljenj in **zanesljivost rokov** izdaje.",
    "**Aprire il confronto con i Comuni limitrofi**: il fabbisogno che il territorio non copre da solo diventa finanziabile solo su scala sovracomunale.":
        "**Začeti pogovore s sosednjimi občinami**: potrebe, ki jih območje samo ne pokrije, postanejo financirljive šele na medobčinski ravni.",
    "**Richiedere al distributore la capacità residua** del nodo di connessione. È il vincolo che più spesso determina i tempi di un progetto; la richiesta non comporta oneri e va formalizzata prima di qualunque impegno di spesa.":
        "**Pri distributerju zahtevati preostalo zmogljivost** priključnega vozlišča. To je omejitev, ki najpogosteje odloča o rokih projekta; zahteva ne povzroča stroškov in jo je treba vložiti pred vsako obveznostjo za izdatek.",
    "**Finanziare la diagnosi energetica** con il Conto Termico: alla pubblica amministrazione è riconosciuto il 100% della spesa entro i massimali di legge, con un anticipo del 50% alla richiesta. Il saldo però arriva solo dopo aver realizzato almeno uno degli interventi che la diagnosi individua: va messo in conto prima di avviarla. Resta il modo più economico per procurarsi i dati che oggi mancano.":
        "**Zagotoviti financiranje energetskega pregleda**: je najcenejši način za pridobitev podatkov, ki danes manjkajo. Razpoložljive sheme podpore je treba preveriti vnaprej, saj je izplačilo preostanka pogosto vezano na dejansko izvedbo vsaj enega od ukrepov, ki jih pregled opredeli.",
    "> I capitoli successivi espongono, nell'ordine: lo stato dell'arte energetico del territorio, gli obiettivi al 2035, i risultati tecnici per ciascun percorso, il piano operativo con cronoprogramma e quadro finanziario, le modalità di coinvolgimento del tessuto produttivo e il sistema di monitoraggio. La scheda tecnica dei dati rilevati e l'esito della valutazione di maturità sono riportati in allegato.":
        "> Naslednja poglavja po vrsti predstavijo: energetsko stanje območja, cilje do leta 2035, tehnične izide za vsako pot, izvedbeni načrt s časovnico in finančnim okvirom, načine vključevanja gospodarstva in sistem spremljanja. Tehnični list zbranih podatkov in izid presoje zrelosti sta v prilogi.",
    "I valori derivano dai questionari e dagli strumenti di calcolo del Toolkit H2READY. I campi non compilati non compaiono nelle tabelle.":
        "Vrednosti izhajajo iz vprašalnikov in iz računskih orodij nabora H2READY. Neizpolnjena polja se v preglednicah ne pojavijo.",
    "Lo screening ha individuato {a0} sul territorio comunale. Per ciascuna, il codice ATECO determina il processo produttivo e quindi se l'impiego di idrogeno sia tecnicamente fondato o meno.":
        "Pregled je na občinskem območju opredelil {a0}. Za vsako od njih šifra SKD 2008 določa proizvodni proces in s tem, ali je raba vodika tehnično utemeljena ali ne.",
    "La superficie necessaria eccede le aree idonee censite sul territorio comunale: il fabbisogno industriale **non è copribile con la sola produzione locale a terra**. La strategia dovrà combinare generazione su coperture e aree dismesse con l'approvvigionamento da reti sovracomunali.":
        "Potrebna površina presega primerna zemljišča, popisana na občinskem območju: industrijskih potreb **ni mogoče pokriti zgolj z lokalno proizvodnjo na tleh**. Strategija bo morala združiti proizvodnjo na strehah in opuščenih zemljiščih z oskrbo iz medobčinskih omrežij.",
    "Con {a0} kg al giorno la flotta supera la soglia tecnica di {a1} t/anno, sotto la quale una stazione non ammortizza i costi fissi di compressione e preraffreddamento. Resta però **al di sotto della scala di {a2} t/anno** — l'equivalente di una decina di mezzi pesanti — che i modelli di business individuano come punto di pareggio per un impianto dedicato al solo deposito comunale. L'infrastruttura è quindi tecnicamente possibile ma economicamente fragile se resta isolata: conviene dimensionarla per servire anche utenze esterne, oppure condividerla con Comuni limitrofi e operatori privati.":
        "Z {a0} kg na dan vozni park presega tehnični prag {a1} t/leto, pod katerim postaja ne pokrije stalnih stroškov stiskanja in predhlajenja. Ostaja pa **pod obsegom {a2} t/leto** — kar ustreza približno desetim težkim vozilom — ki ga poslovni modeli opredeljujejo kot prag donosnosti za napravo, namenjeno zgolj občinskemu voznemu parku. Infrastruktura je torej tehnično mogoča, a gospodarsko krhka, če ostane osamljena: smiselno jo je dimenzionirati tudi za zunanje odjemalce ali jo deliti s sosednjimi občinami in zasebnimi operaterji.",
    "Per una parte dei mezzi analizzati **l'alternativa a batteria risulta praticabile**. Dove la batteria arriva conviene usarla: l'efficienza dalla presa alla ruota è circa tre volte superiore. L'idrogeno va quindi riservato ai segmenti in cui la batteria non basta, perché destinare risorse pubbliche a convertire mezzi che potrebbero essere elettrici peggiora sia il bilancio economico sia quello energetico.":
        "Za del obravnavanih vozil je **baterijska različica izvedljiva**. Kjer baterija zadošča, jo velja uporabiti: izkoristek od vtičnice do kolesa je približno trikrat večji. Vodik je zato treba prihraniti za segmente, v katerih baterija ne zadošča, saj namenjanje javnih sredstev za predelavo vozil, ki bi lahko bila električna, poslabša tako gospodarsko kot energetsko bilanco.",
    "La via dell'idrogeno richiede **{a0} volte l'energia** della via elettrica diretta. Il divario nasce da tre perdite in sequenza, nessuna delle quali dipende dalla qualità delle macchine: l'elettrolisi restituisce in idrogeno circa i due terzi dell'elettricità che assorbe, la compressione a 350 o 700 bar ne consuma un'altra frazione, e la cella a combustibile a bordo del mezzo riconverte in movimento poco più della metà dell'energia chimica che riceve. Ogni passaggio è vincolato dalla termodinamica, non dallo stato dell'arte.":
        "Vodikova pot terja **{a0}-krat več energije** kot neposredna električna. Razkorak nastane iz treh zaporednih izgub, od katerih nobena ni odvisna od kakovosti strojev: elektroliza v vodiku vrne približno dve tretjini elektrike, ki jo porabi, stiskanje na 350 ali 700 barov porabi nadaljnji delež, gorivna celica na vozilu pa v gibanje pretvori nekaj več kot polovico kemijske energije, ki jo prejme. Vsak korak omejuje termodinamika in ne stanje tehnike.",
    "Tradotto in termini concreti per il territorio: coprire questa flotta con idrogeno richiede {a0} MWh all'anno **in più** rispetto alla stessa flotta elettrificata, l'equivalente della produzione di circa {a1} MWp di fotovoltaico aggiuntivo, con il suolo e gli investimenti che questo comporta. È una quantità che va confrontata con le superfici rilevate nel percorso B, perché è lì che quel divario si traduce in ettari.":
        "Prevedeno v konkretne razsežnosti za območje: pokrivanje tega voznega parka z vodikom terja {a0} MWh na leto **več** kot isti vozni park na elektriko, kar ustreza proizvodnji približno {a1} MWp dodatne sončne elektrarne, z zemljišči in naložbami, ki jih to prinaša. To količino je treba primerjati s površinami, ugotovljenimi na poti B, saj se razkorak prav tam pretvori v hektarje.",
    "Nulla di tutto ciò rende l'idrogeno una scelta sbagliata: significa che è una scelta **costosa in energia**, e che come tale va riservata ai casi in cui l'alternativa non esiste. Destinarlo a mezzi che la batteria servirebbe altrettanto bene sottrae energia rinnovabile ai segmenti che non hanno altra strada, e nel bilancio complessivo del territorio è un peggioramento, non un progresso.":
        "Nič od tega vodika ne naredi za napačno izbiro: pomeni, da je izbira, **draga v energiji**, in da jo je kot tako treba prihraniti za primere, v katerih druge možnosti ni. Namenjati ga vozilom, ki bi jih baterija enako dobro postregla, odvzema obnovljivo energijo segmentom, ki druge poti nimajo, in je v celotni bilanci območja poslabšanje, ne napredek.",
    "La conversione costa **Euro {a0} in più** rispetto ai mezzi convenzionali sull'intero ciclo di vita":
        "Predelava stane **EUR {a0} več** kot običajna vozila skozi celotno življenjsko dobo",
    ". Il divario va colmato con contributi in conto capitale — i bandi regionali e il PNRR coprono in genere il differenziale d'acquisto — e va rivalutato periodicamente, perché si riduce con la discesa del prezzo dell'idrogeno e con la scala di produzione dei veicoli.":
        ". Razkorak je treba zapolniti z nepovratnimi sredstvi za naložbe — razpisi in NOO praviloma pokrijejo razliko v nabavni ceni — in ga redno ovrednotiti znova, saj se z nižanjem cene vodika in z obsegom proizvodnje vozil zmanjšuje.",
    "A parità di calore prodotto, la via dell'idrogeno consuma **{a0} volte l'energia elettrica** della pompa di calore. Il divario discende dal principio di funzionamento e non dallo stato della tecnologia: la pompa di calore sposta calore già presente nell'ambiente, l'elettrolisi lo produce da capo passando per la molecola.":
        "Pri enaki proizvedeni toploti vodikova pot porabi **{a0}-krat več električne energije** kot toplotna črpalka. Razkorak izhaja iz načela delovanja in ne iz stanja tehnologije: toplotna črpalka prestavi toploto, ki je v okolju že prisotna, elektroliza pa jo ustvari od začetka prek molekule.",
    "Il confronto sopra assume un coefficiente di prestazione stagionale di {a0}, valore corrente in pianura. In zona climatica F, con temperature di progetto sotto i -5 °C, la stessa macchina scende attorno a {a1}: il vantaggio sull'idrogeno resta netto ({a2} volte), ma il fabbisogno elettrico sale a {a3} kWh/anno, con una maggiorazione del {a4}%.":
        "Zgornja primerjava predpostavlja sezonsko grelno število {a0}, kar je običajna vrednost v nižinskem pasu. V hladnejših območjih, s projektno temperaturo pod -5 °C, isti stroj pade na približno {a1}: prednost pred vodikom ostaja izrazita ({a2}-kratna), potrebe po elektriki pa narastejo na {a3} kWh/leto, kar je za {a4} % več.",
    "Per l'amministrazione il dato rilevante è il picco di potenza che la rete elettrica locale deve reggere nei giorni di maggiore sollecitazione, più ancora del rendimento medio. Prima di elettrificare un patrimonio edilizio in quota va verificata con il distributore la capacità disponibile nelle ore critiche.":
        "Za upravo je pomemben podatek konica moči, ki jo mora lokalno elektroenergetsko omrežje prenesti v dneh največje obremenitve, bolj kot povprečni izkoristek. Pred elektrifikacijo stavbnega fonda na višje ležečih območjih je treba pri distributerju preveriti razpoložljivo zmogljivost v kritičnih urah.",
    "> Confronto condotto con un potere calorifico di {a0} kWh/kg, un rendimento di caldaia del {a1}%, un consumo di elettrolisi di {a2} kWh/kg e un coefficiente di prestazione stagionale di {a3} per la pompa di calore.":
        "> Primerjava je izvedena s kurilno vrednostjo {a0} kWh/kg, izkoristkom kotla {a1} %, porabo elektrolize {a2} kWh/kg in sezonskim grelnim številom {a3} za toplotno črpalko.",
    "La soluzione economicamente ottimale (*{a0}*) non coincide con quella a minori emissioni (*{a1}*). È una scelta politica prima che tecnica, e come tale va esplicitata nel piano: bisogna dichiarare quale criterio prevale, con quali risorse si copre l'eventuale differenza e su quale orizzonte la si recupera. Lasciare implicita questa decisione è il modo più rapido per trovarsi con un impianto che nessuno difende quando arriva il momento di finanziarlo.":
        "Gospodarsko najugodnejša rešitev (*{a0}*) ne sovpada s tisto z najmanjšimi izpusti (*{a1}*). To je prej politična kot tehnična izbira in jo je kot tako treba v načrtu izrecno navesti: povedati je treba, katero merilo prevlada, s katerimi sredstvi se pokrije morebitna razlika in na kakšnem obdobju se povrne. Pustiti to odločitev nedorečeno je najhitrejša pot do naprave, ki je ob financiranju nihče ne zagovarja.",
    "Prima di destinare idrogeno al riscaldamento conviene esaurire le misure che riducono il fabbisogno stesso: isolamento dell'involucro, sostituzione dei serramenti, regolazione degli impianti. Un edificio che consuma meno richiede una macchina più piccola, qualunque essa sia, e l'intervento sull'involucro ha una vita utile doppia rispetto a quella di qualsiasi generatore.":
        "Preden se vodik nameni ogrevanju, velja izčrpati ukrepe, ki zmanjšajo same potrebe: izolacijo ovoja, zamenjavo stavbnega pohištva, uravnavanje naprav. Stavba z manjšo porabo terja manjši stroj, kakršen koli že je, poseg v ovoj pa ima dvakrat daljšo življenjsko dobo kot kateri koli generator.",
    "> La flotta è stata esclusa dal totale deliberatamente. Il tool 2.2 ha calcolato {a0} t/anno di idrogeno per i mezzi analizzati, ma ha anche concluso che per quegli stessi mezzi la batteria è praticabile. Quel valore indica quanto idrogeno servirebbe qualora si scegliesse l'idrogeno, e sommarlo qui significherebbe dimensionare un impianto su una domanda che il piano raccomanda di non creare. La flotta rientra nel piano come intervento di elettrificazione, da realizzare comunque e prima.":
        "> Vozni park je bil iz seštevka izvzet namerno. Orodje 2.2 je za obravnavana vozila izračunalo {a0} t/leto vodika, obenem pa je ugotovilo, da je za ista vozila baterija izvedljiva. Ta vrednost pove, koliko vodika bi bilo potrebno, če bi se izbral vodik, in prišteti jo sem bi pomenilo dimenzionirati napravo na povpraševanje, ki ga načrt odsvetuje ustvarjati. Vozni park je v načrt vključen kot ukrep elektrifikacije, ki ga je treba izvesti tako ali tako in prej.",
    "Sommando le rilevazioni, la domanda potenziale complessiva del territorio ammonta a **{a0} tonnellate di idrogeno all'anno**, pari a circa {a1} kg al giorno su {a2} giorni operativi.":
        "Po seštevku popisov znaša skupno potencialno povpraševanje območja **{a0} ton vodika na leto**, kar je približno {a1} kg na dan v {a2} obratovalnih dneh.",
    "#### Ordini di grandezza della domanda":
        "#### Velikostni redi povpraševanja",
    "| Emissioni evitate sul calore di processo | {a0} tCO2/anno |":
        "| Preprečeni izpusti pri procesni toploti | {a0} tCO2/leto |",
    "> La domanda rilevata è interamente di processo: non alimenta veicoli, e il termine di confronto non è il gasolio ma ciò che l'impianto brucia o acquista oggi. Le due righe sulle emissioni corrispondono alle due situazioni possibili: idrogeno che sostituisce metano in un forno, oppure idrogeno che sostituisce idrogeno grigio da reforming là dove la molecola entra nella reazione. Quale delle due valga dipende dal processo, e il processo si accerta azienda per azienda.":
        "> Ugotovljeno povpraševanje je v celoti procesno: ne napaja vozil, primerjalno merilo pa ni dizelsko gorivo, temveč to, kar naprava danes sežiga ali kupuje. Vrstici o izpustih ustrezata dvema mogočima položajema: vodik, ki nadomesti zemeljski plin v peči, ali vodik, ki nadomesti sivi vodik iz reforminga tam, kjer molekula vstopa v reakcijo. Katera od obeh velja, je odvisno od procesa, proces pa se ugotovi za vsako podjetje posebej.",
    "**Il primo valore della tabella è negativo.** Alla quota di conformità RFNBO risultante dalla simulazione, un chilogrammo di questo idrogeno porta con sé più CO2 di quanta se ne eviti smettendo di bruciare metano: la sostituzione sul calore di processo **peggiorerebbe il bilancio di {a0} tonnellate all'anno**. Resta un beneficio solo dove l'idrogeno sostituisce idrogeno grigio, cioè negli usi come materia prima. Non è un limite della tecnologia ma della sua alimentazione: il beneficio climatico torna positivo solo aumentando la quota certificata rinnovabile, ed è il motivo per cui la configurazione del percorso B va rivista prima di procedere.":
        "**Prva vrednost v preglednici je negativna.** Pri deležu skladnosti RFNBO, ki izhaja iz simulacije, en kilogram tega vodika prinese več CO2, kot se ga prepreči z opustitvijo sežiganja zemeljskega plina: nadomestitev pri procesni toploti bi **bilanco poslabšala za {a0} ton na leto**. Korist ostane le tam, kjer vodik nadomešča sivi vodik, torej pri rabi kot surovina. To ni omejitev tehnologije, temveč njenega napajanja: podnebna korist postane spet pozitivna šele z zvišanjem potrjenega obnovljivega deleža, in prav zato je treba zasnovo poti B pregledati pred nadaljevanjem.",
    "> Il calcolo tiene conto che solo il {a0}% dell'idrogeno risulta conforme ai criteri RFNBO: la parte restante viene prodotta con elettricità di rete e porta con sé {a1} kg di CO2 per kg di idrogeno.":
        "> Izračun upošteva, da je le {a0} % vodika skladnega z merili RFNBO: preostanek nastane z elektriko iz omrežja in prinese {a1} kg CO2 na kg vodika.",
    "La produzione locale copre {a0} della domanda: restano **{a1} tonnellate all'anno da approvvigionare fuori dal territorio comunale**. Su questo divario si misura la convenienza ad aggregarsi con i Comuni limitrofi e ad aderire a un progetto di scala sovracomunale: senza quelli, la quota mancante si acquista sul mercato a prezzi su cui l'ente non ha alcuna leva.":
        "Lokalna proizvodnja pokrije {a0} povpraševanja: ostane **{a1} ton na leto, ki jih je treba zagotoviti zunaj občinskega območja**. Na tem razkoraku se meri smiselnost povezovanja s sosednjimi občinami in pristopa k projektu medobčinskega obsega: brez tega se manjkajoči delež kupi na trgu po cenah, na katere občina nima nobenega vpliva.",
    "Il volume supera le {a0} t/anno assunte come soglia di sostenibilità economica per un progetto di conversione autonomo, corrispondenti a una flotta di una decina di mezzi pesanti in servizio continuo. **La domanda locale è di per sé sufficiente** a giustificare un'infrastruttura dedicata: la questione diventa la sua contrattualizzazione, non la sua esistenza.":
        "Količina presega {a0} t/leto, privzetih kot prag gospodarske vzdržnosti za samostojen projekt predelave, kar ustreza voznemu parku približno desetih težkih vozil v neprekinjenem obratovanju. **Lokalno povpraševanje samo po sebi zadošča** za utemeljitev namenske infrastrukture: vprašanje postane njegova pogodbena vezava, ne njegov obstoj.",
    "> Equivalenze calcolate a pari energia utile, con un potere calorifico inferiore di {a0} kWh per Sm³ di gas naturale e {a1} kg di CO2 per Sm³ bruciato; l'idrogeno grigio da reforming è assunto a {a2} kg di CO2 per kg.":
        "> Enakovrednosti so izračunane pri enaki koristni energiji, s spodnjo kurilno vrednostjo {a0} kWh na Sm³ zemeljskega plina in {a1} kg CO2 na sežgani Sm³; sivi vodik iz reforminga je privzet pri {a2} kg CO2 na kg.",
    "Di queste superfici, **{a0} ettari sono di proprietà pubblica**, pari {a1} del totale.":
        "Od teh površin je **{a0} hektarjev v javni lasti**, kar je {a1} celote.",
    "È la condizione più favorevole che un Comune possa avere: la disponibilità delle aree non dipende da trattative con privati, e l'amministrazione può mettere a bando un diritto di superficie senza attendere nessuno. È anche la leva che rende un progetto attrattivo per un investitore, perché elimina il rischio più difficile da quantificare.":
        "To je najugodnejši položaj, kar jih občina lahko ima: razpoložljivost zemljišč ni odvisna od pogajanj z zasebniki in uprava lahko stavbno pravico odda na razpis, ne da bi kogar koli čakala. Je tudi vzvod, ki projekt naredi privlačen za vlagatelja, saj odpravi tveganje, ki ga je najtežje ovrednotiti.",
    "Le superfici {a0} dispongono di {a1} punti di immissione per {a2}, pari a {a3} ettari per punto: la rete è già presente dove serve e il collegamento resta un'opera di allacciamento.":
        "Površine {a0} razpolagajo z {a1} vnosnimi točkami za {a2}, kar je {a3} hektarjev na točko: omrežje je že tam, kjer je potrebno, priključitev pa ostaja gradnja priključka.",
    "Con {a0} km dalla cabina primaria la linea diretta è quasi sempre la scelta migliore: si paga il cavidotto una volta e si evita il pedaggio di trasporto per vent'anni.":
        "Pri {a0} km od razdelilne transformatorske postaje je neposredni vod skoraj vedno najboljša izbira: kabelska kanalizacija se plača enkrat, omrežnina za prenos pa se prihrani za dvajset let.",
    "L'elettrolizzatore è dimensionato al {a0}% della potenza rinnovabile installata. È il parametro che governa il compromesso centrale dell'impianto: una macchina piccola lavora molte ore ma lascia perdere i picchi di produzione, una grande li cattura tutti ma resta ferma per gran parte dell'anno, e il capitale immobilizzato pesa sul costo di ogni chilogrammo prodotto.":
        "Elektrolizer je dimenzioniran na {a0} % vgrajene moči obnovljivih virov. To je parameter, ki ureja osrednji kompromis naprave: majhen stroj dela veliko ur, a zamudi proizvodne konice, velik jih ujame vse, a večji del leta stoji, vezani kapital pa bremeni strošek vsakega proizvedenega kilograma.",
    "Solo il {a0}% della produzione è conforme ai criteri RFNBO. **È una quota che mette a rischio l'intero impianto del progetto**: gran parte dell'idrogeno non sarebbe computabile nelle quote RED III né ammissibile agli incentivi dedicati, e sul piano ambientale l'insieme della produzione arriva a {a1} kg di CO2 per kg di idrogeno. Prima di procedere occorre rivedere la configurazione: aumentare la potenza rinnovabile dedicata, l'accumulo, oppure ridurre la taglia dell'elettrolizzatore.":
        "Le {a0} % proizvodnje je skladnega z merili RFNBO. **To je delež, ki ogroža celotno zasnovo projekta**: velikega dela vodika ne bi bilo mogoče šteti v deleže RED III niti ne bi bil upravičen do namenskih spodbud, z okoljskega vidika pa celotna proizvodnja doseže {a1} kg CO2 na kg vodika. Pred nadaljevanjem je treba zasnovo pregledati: povečati namensko moč obnovljivih virov, hranilnik ali zmanjšati velikost elektrolizerja.",
    "Il costo, intorno a Euro {a0} al chilogrammo, è **fuori mercato** rispetto ai riferimenti europei attuali. La configurazione va rivista prima di procedere: nella maggior parte dei casi la causa è un elettrolizzatore che lavora poche ore l'anno, quindi la strada è aumentare la potenza rinnovabile dedicata o ridurre la taglia della macchina.":
        "Strošek, okrog EUR {a0} na kilogram, je **zunaj tržnih okvirov** glede na sedanje evropske primerjave. Zasnovo je treba pregledati pred nadaljevanjem: v večini primerov je vzrok elektrolizer, ki dela malo ur na leto, zato je pot povečanje namenske moči obnovljivih virov ali zmanjšanje velikosti stroja.",
    "L'impianto occuperebbe {a0} delle superfici a terra disponibili: il consumo di suolo diventa un tema da affrontare apertamente già in fase di progetto.":
        "Naprava bi zasedla {a0} razpoložljivih površin na tleh: raba zemljišč postane vprašanje, ki ga je treba odkrito obravnavati že v fazi načrtovanja.",
    "#### Verifiche di coerenza con il territorio":
        "#### Preverjanje skladnosti z območjem",
    "il sito colma un vuoto della rete AFIR, quindi la domanda è sostenuta da un obbligo normativo e non solo dal mercato":
        "lokacija zapolnjuje vrzel v omrežju AFIR, zato povpraševanje podpira zakonska obveznost in ne le trg",
    "la contiguità con un distretto Hard-to-Abate consente di condividere produzione e stoccaggio con l'utenza industriale":
        "bližina območja Hard-to-Abate omogoča delitev proizvodnje in skladiščenja z industrijskim odjemalcem",
    "Il questionario 1.2 ha attribuito al percorso C un punteggio di {a0}, sufficiente ad aprirlo. Quel punteggio misura però un potenziale, stimato su caratteristiche generali del territorio; il questionario 2.7 verifica se quel potenziale regga l'esame dei dati puntuali, e può contraddirlo.":
        "Vprašalnik 1.2 je poti C pripisal {a0} točk, kar zadošča za njeno odprtje. Te točke pa merijo potencial, ocenjen po splošnih značilnostih območja; vprašalnik 2.7 preveri, ali ta potencial vzdrži preizkus natančnih podatkov, in mu lahko tudi nasprotuje.",
    "**La verifica conferma il potenziale** per le seguenti ragioni:":
        "**Preverjanje potrdi potencial** iz naslednjih razlogov:",
    "La verifica di merito conferma quanto stimato in fase di screening: il percorso può procedere al dimensionamento senza riserve preliminari.":
        "Vsebinsko preverjanje potrdi oceno iz faze pregleda: pot lahko preide v dimenzioniranje brez predhodnih zadržkov.",
    "| Distanza dalla dorsale di trasporto | {a0} km |":
        "| Oddaljenost od prenosne hrbtenice | {a0} km |",
    "I {a0} mezzi al giorno collocano il nodo in una **fascia intermedia**. Il traffico da solo non basta a giustificare una stazione, ma può concorrere insieme ad altre componenti: una flotta locale, un'utenza industriale, un hub logistico. La stazione, se si farà, non sarà di puro transito.":
        "Z {a0} vozili na dan se vozlišče uvršča v **vmesni pas**. Promet sam po sebi ne zadošča za utemeljitev postaje, lahko pa k njej prispeva skupaj z drugimi sestavinami: lokalnim voznim parkom, industrijskim odjemalcem, logističnim vozliščem. Postaja, če bo, ne bo zgolj tranzitna.",
    "Colma un vuoto della rete AFIR":
        "Zapolnjuje vrzel v omrežju AFIR",
    "È il fattore singolo più rilevante di questa sezione. Il regolamento europeo impone una stazione ogni {a0} km lungo la rete centrale TEN-T entro il 2030: dove quella maglia ha un vuoto, la domanda non dipende dalle scelte commerciali degli operatori ma da un obbligo di legge. È anche la condizione che rende accessibili i canali di finanziamento europei dedicati alle infrastrutture di rifornimento.":
        "To je posamično najpomembnejši dejavnik tega razdelka. Evropska uredba nalaga postajo vsakih {a0} km ob jedrnem omrežju TEN-T do leta 2030: kjer ima ta mreža vrzel, povpraševanje ni odvisno od poslovnih odločitev operaterjev, temveč od zakonske obveznosti. To je tudi pogoj, ki odpira dostop do evropskih virov financiranja, namenjenih polnilni infrastrukturi.",
    "Cambia la natura della domanda: i mezzi che fanno capo a un interporto rientrano in deposito con regolarità, quindi la quota catturabile è molto più alta di quella di un nodo attraversato da traffico occasionale. Una domanda che rientra è una domanda contrattualizzabile.":
        "Spremeni naravo povpraševanja: vozila, ki izhajajo iz blagovnega terminala, se redno vračajo v bazo, zato je ujemljivi delež veliko višji kot pri vozlišču, skozi katero teče občasen promet. Povpraševanje, ki se vrača, je povpraševanje, ki ga je mogoče pogodbeno vezati.",
    "Apre la possibilità di condividere produzione e stoccaggio con l'utenza industriale invece di costruirli per la sola stazione. È la configurazione economicamente più solida, perché ripartisce i costi fissi su due domande diverse e complementari: l'industria consuma in modo costante, il transito a picchi.":
        "Odpira možnost delitve proizvodnje in skladiščenja z industrijskim odjemalcem, namesto da bi ju gradili le za postajo. To je gospodarsko najtrdnejša sestava, saj stalne stroške porazdeli na dve različni in dopolnjujoči se povpraševanji: industrija porablja enakomerno, tranzit v konicah.",
    "Indica che gli operatori del territorio si parlano già. È un capitale relazionale che accorcia i tempi: la parte più lenta di questi progetti non è la costruzione ma la costruzione del consenso fra chi dovrà usarli.":
        "Kaže, da se operaterji na območju že pogovarjajo. To je odnosni kapital, ki skrajša roke: najpočasnejši del teh projektov ni gradnja, temveč gradnja soglasja med tistimi, ki jih bodo uporabljali.",
    "Idrogeno nella pianificazione della mobilità":
        "Vodik v načrtovanju mobilnosti",
    "Se i corridoi e le aree per il rifornimento sono già negli strumenti urbanistici, l'iter autorizzativo si accorcia di anni. In caso contrario è il primo intervento da programmare, perché non costa nulla e va fatto comunque prima di qualunque investimento.":
        "Če so koridorji in območja za polnjenje že vključeni v prostorske akte, se postopek pridobivanja dovoljenj skrajša za leta. V nasprotnem primeru je to prvi ukrep za uvrstitev v načrt, saj nič ne stane in ga je treba opraviti tako ali tako pred vsako naložbo.",
    "Le condizioni che seguono non ricorrono sul territorio. Non sono preclusive, ma la loro assenza va messa in conto quando si valuta quanta parte del traffico la stazione riuscirà a catturare.":
        "Pogoji, ki sledijo, na območju niso izpolnjeni. Niso izključujoči, vendar je njihovo odsotnost treba upoštevati pri presoji, kolikšen del prometa bo postaja zmogla ujeti.",
    "Ogni dimensione è misurata su una scala propria: la colonna della quota riporta il punteggio come percentuale del massimo ottenibile, ed è quella da leggere per confrontarle fra loro.":
        "Vsaka razsežnost je merjena na svoji lestvici: stolpec z deležem navaja točke kot odstotek najvišjega dosegljivega števila in je tisti, ki ga je treba brati pri medsebojni primerjavi.",
    "Le dimensioni che raggiungono almeno i due terzi del punteggio ottenibile sono: ":
        "Razsežnosti, ki dosegajo vsaj dve tretjini dosegljivih točk, so: ",
    "Restano sotto un terzo del massimo: ":
        "Pod tretjino najvišje vrednosti ostajajo: ",
    ". Su queste dimensioni le conclusioni della sezione successiva vanno prese con cautela, perché poggiano su condizioni che l'analisi non ha trovato pienamente verificate.":
        ". Pri teh razsežnostih je treba sklepe naslednjega razdelka jemati previdno, saj slonijo na pogojih, za katere analiza ni ugotovila, da so v celoti izpolnjeni.",
    "La governance raggiunge {a0} del massimo, contro una media {a1} sulle tre dimensioni tecniche. **L'amministrazione è più pronta del territorio.**":
        "Upravljanje dosega {a0} najvišje vrednosti, proti povprečju {a1} pri treh tehničnih razsežnostih. **Uprava je bolj pripravljena kot območje.**",
    " Il confronto è però su una media: ":
        " Primerjava pa je narejena na povprečju: ",
    ", e su quella il nodo regge. Lo scarto si concentra sulle altre, che vanno colmate prima del dimensionamento.":
        ", pri tej pa vozlišče vzdrži. Razkorak se zgošča pri drugih, ki jih je treba zapolniti pred dimenzioniranjem.",
    ", con una quota di veicoli a celle a combustibile del {a0}% sul circolante pesante":
        ", z deležem vozil na gorivne celice {a0} % v voznem parku težkih vozil",
    "La capacità di {a0} kg al giorno resta sotto la tonnellata prevista dal regolamento AFIR per la rete centrale TEN-T. La stazione può servire una domanda locale, ma non concorre alla rete obbligatoria né ai canali di finanziamento a essa collegati: è una scelta legittima, purché consapevole.":
        "Zmogljivost {a0} kg na dan ostaja pod eno tono, ki jo za jedrno omrežje TEN-T predvideva uredba AFIR. Postaja lahko postreže lokalno povpraševanje, ne prispeva pa k obveznemu omrežju niti do virov financiranja, povezanih z njim: to je dopustna izbira, če je le premišljena.",
    "Un chilogrammo di idrogeno percorre quanto circa {a0} litri di gasolio: il prezzo di {a1} Euro/kg equivale quindi a {a2} Euro per litro equivalente di gasolio.":
        "En kilogram vodika prepelje približno toliko kot {a0} litrov dizelskega goriva: cena {a1} EUR/kg torej ustreza {a2} EUR na enakovredni liter dizelskega goriva.",
    "È un valore **sostenibile solo per chi ha un obbligo di decarbonizzazione**: le imprese soggette a vincoli lo accettano in alternativa a una sanzione, le altre scelgono il gasolio. La stazione regge se la clientela vincolata è prevalente, condizione da verificare prima di procedere.":
        "To je vrednost, **vzdržna le za tistega, ki ima obveznost razogljičenja**: podjetja z zavezami jo sprejmejo namesto kazni, druga izberejo dizelsko gorivo. Postaja vzdrži, če prevladujejo zavezani odjemalci, kar je treba preveriti pred nadaljevanjem.",
    "Il decreto ministeriale 23 ottobre 2018 impone distanze di sicurezza che si traducono in un lotto di almeno **{a0} m²**":
        "Varnostni odmiki, ki jih nalagajo predpisi o požarni varnosti, se prevedejo v parcelo velikosti najmanj **{a0} m²**",
    ", superficie compatibile con un'area di servizio ordinaria.":
        ", kar je površina, združljiva z običajnim oskrbnim postajališčem.",
    "La produzione locale prevista dal percorso B ({a0} t/anno) copre interamente il fabbisogno della stazione ({a1} t/anno): la filiera si chiude sul territorio, senza trasporto della molecola e senza dipendenza da fornitori esterni.":
        "Lokalna proizvodnja, predvidena na poti B ({a0} t/leto), v celoti pokrije potrebe postaje ({a1} t/leto): veriga se sklene na območju, brez prevoza molekule in brez odvisnosti od zunanjih dobaviteljev.",
    "Riepilogo dei valori rilevati dai questionari del Toolkit, ordinati per strumento di raccolta. L'allegato consente il riscontro dei dati richiamati nel corpo del documento.":
        "Povzetek vrednosti, zbranih z vprašalniki nabora Toolkit, urejenih po orodju za zbiranje. Priloga omogoča preverjanje podatkov, navedenih v osrednjem delu dokumenta.",
    "Il Comune ricade nel **profilo {a0}**, con le seguenti vocazioni:":
        "Občina sodi v **profil {a0}**, z naslednjimi usmeritvami:",
    "Prima di chiedersi dove il Comune di {a0} possa andare conviene sapere da dove parte. Questo capitolo mette in fila ciò che il territorio consuma, con quali vettori e in quali settori.":
        "Preden se vprašamo, kam lahko občina {a0} gre, velja vedeti, od kod izhaja. To poglavje razvrsti, kaj območje porablja, s katerimi nosilci in v katerih panogah.",
    "## Il bilancio energetico non è stato caricato":
        "## Energetska bilanca ni bila naložena",
    "Il quadro completo dei consumi comunali — vettore per vettore e settore per settore — non fa parte dei questionari del Toolkit, perché è un dato che il Comune ha già: sta nel PAESC, nel piano energetico o nella contabilità delle utenze. Caricandolo nel generatore di Action Plan, questo capitolo si apre con il diagramma di flusso dell'energia del territorio e con il confronto fra i consumi e la capacità di produzione rilevata.":
        "Celovita slika občinske porabe — nosilec za nosilcem in panoga za panogo — ni del vprašalnikov nabora Toolkit, ker je to podatek, ki ga občina že ima: je v LEK, v energetskem načrtu ali v evidenci odjemnih mest. Če se naloži v generator akcijskega načrta, se to poglavje odpre z diagramom energetskih tokov območja in s primerjavo med porabo in ugotovljeno proizvodno zmogljivostjo.",
    "## Le grandezze rilevate dal Toolkit":
        "## Količine, ugotovljene z naborom Toolkit",
    "Il capitolo definisce gli obiettivi strategici che il Comune di {a0} assume all'orizzonte 2035 e gli indicatori con cui il loro conseguimento viene misurato.":
        "Poglavje opredeli strateške cilje, ki jih občina {a0} prevzema na obzorju 2035, in kazalnike, s katerimi se meri njihovo doseganje.",
    "> I traguardi al 2030 e al 2035 sono riportati come **da confermare**. I valori di partenza sono rilevati dal Toolkit; la definizione dei traguardi compete alla deliberazione dell'organo politico.":
        "> Cilji za leti 2030 in 2035 so navedeni kot **za potrditev**. Izhodiščne vrednosti so zbrane z naborom Toolkit; opredelitev ciljev je v pristojnosti sklepa političnega organa.",
    "## Gli indicatori e i valori di partenza":
        "## Kazalniki in izhodiščne vrednosti",
    "Stazioni di rifornimento a idrogeno sul territorio":
        "Vodikove polnilnice na območju",
    "Il piano prevede una verifica intermedia da svolgersi entro il {a0}, al termine della quale l'Amministrazione determina se proseguire nel percorso sull'idrogeno o destinare le risorse all'elettrificazione diretta. L'anno non è scelto in via convenzionale: è l'ultimo esercizio utile perché un impianto deliberato possa entrare in esercizio entro il 2030. Le condizioni oggetto di verifica sono quattro e vengono fissate in questa sede, prima dell'avvio delle attività.":
        "Načrt predvideva vmesno preverjanje, ki ga je treba opraviti do {a0} in po katerem uprava odloči, ali bo nadaljevala po vodikovi poti ali bo sredstva namenila neposredni elektrifikaciji. Leto ni izbrano po dogovoru: je zadnje poslovno leto, v katerem lahko naprava, o kateri je sprejet sklep, začne obratovati do leta 2030. Pogoji, ki so predmet preverjanja, so štirje in se določijo na tem mestu, pred začetkom dejavnosti.",
    "| Condizione | Modalità di verifica | Stato alla data del piano |":
        "| Pogoj | Način preverjanja | Stanje na dan načrta |",
    "| Esiste almeno un utilizzatore impegnato per dieci anni | Lettera di intenti o contratto di off-take firmato | {a0} |":
        "| Obstaja vsaj en odjemalec, zavezan za deset let | Pismo o nameri ali podpisana odkupna pogodba | {a0} |",
    "| La rete elettrica accetta la potenza rinnovabile necessaria | Preventivo di connessione richiesto al distributore | {a0} |":
        "| Elektroenergetsko omrežje sprejme potrebno moč iz obnovljivih virov | Ponudba za priključitev, zahtevana pri distributerju | {a0} |",
    "| Il costo dell'idrogeno è sostenibile o coperto da un sostegno | Confronto con il prezzo che l'utilizzatore accetta di pagare | {a0} |":
        "| Strošek vodika je vzdržen ali pokrit s podporo | Primerjava s ceno, ki jo je odjemalec pripravljen plačati | {a0} |",
    "| Esiste un canale di finanziamento aperto | Bando regionale, nazionale o europeo con scadenza compatibile | Da verificare all'apertura dei bandi |":
        "| Obstaja odprt vir financiranja | Razpis na nacionalni ali evropski ravni z ustreznim rokom | Preveriti ob odprtju razpisov |",
    "Le quattro condizioni devono risultare soddisfatte congiuntamente. Qualora al {a0} anche una sola di esse non sia verificata, l'indicazione del piano è di **sospendere il percorso sull'idrogeno e riallocare le risorse**. Le superfici censite, la capacità di rete verificata e i consumi rilevati conservano piena validità per l'installazione di impianti fotovoltaici, per la costituzione di una comunità energetica rinnovabile o per l'efficientamento del patrimonio edilizio pubblico.":
        "Vsi štirje pogoji morajo biti izpolnjeni hkrati. Če do {a0} ni izpolnjen že en sam, je usmeritev načrta **vodikovo pot zaustaviti in sredstva prerazporediti**. Popisane površine, preverjena zmogljivost omrežja in ugotovljena poraba ohranijo polno veljavo za postavitev sončnih elektrarn, za ustanovitev skupnosti na obnovljive vire energije ali za energetsko prenovo javnega stavbnega fonda.",
    "capacità residua non verificata con il distributore":
        "preostala zmogljivost ni preverjena pri distributerju",
    "nessuna stazione esistente; il percorso C ne dimensiona una da {a0} kg/giorno":
        "nobene obstoječe postaje; pot C jo dimenzionira na {a0} kg/dan",
    "distanza che rende improbabile un collegamento diretto nel breve periodo":
        "razdalja, ki naredi neposredno povezavo v kratkem roku malo verjetno",
    "La ricognizione distingue ciò che esiste da ciò che manca. È la base del cronoprogramma: le lacune diventano azioni, nell'ordine in cui si condizionano l'una con l'altra.":
        "Popis loči tisto, kar obstaja, od tistega, kar manjka. To je podlaga časovnice: vrzeli postanejo ukrepi, in to v vrstnem redu, v katerem se med seboj pogojujejo.",
    "Fra queste, la verifica della capacità di rete va affrontata per prima: è l'unica che può rendere irrealizzabile l'intero progetto e non dipende da risorse dell'ente, ma dai tempi del distributore. Si ottiene con una richiesta di preventivo di connessione al distributore competente, indicando il punto di consegna e la potenza ipotizzata; l'azione è collocata nella prima fase del cronoprogramma ed è quantificata nel prospetto dell'impegno comunale, entrambi più avanti in questa sezione.":
        "Med njimi je treba najprej obravnavati preverjanje zmogljivosti omrežja: je edino, ki lahko naredi celoten projekt neizvedljiv, in ni odvisno od sredstev občine, temveč od rokov distributerja. Pridobi se z zahtevo za ponudbo za priključitev pri pristojnem distributerju, z navedbo prevzemno-predajnega mesta in predvidene moči; ukrep je uvrščen v prvo fazo časovnice in ovrednoten v pregledu občinskih obveznosti, oboje v nadaljevanju tega razdelka.",
    "Le fasi seguono l'ordine in cui si condizionano: non si dimensiona un impianto senza conoscere la capacità di rete, non si autorizza senza aree individuate, non si costruisce senza contratti di acquisto. Ogni traguardo è la condizione del successivo.":
        "Faze si sledijo po vrstnem redu, v katerem se pogojujejo: naprave ni mogoče dimenzionirati brez poznavanja zmogljivosti omrežja, dovoljenja ni mogoče izdati brez določenih zemljišč, graditi ni mogoče brez odkupnih pogodb. Vsak mejnik je pogoj za naslednjega.",
    "Nomina del referente interno per la transizione energetica e richiesta formale al distributore della capacità residua di rete.":
        "Imenovanje notranjega skrbnika za energetski prehod in uradna zahteva pri distributerju za preostalo zmogljivost omrežja.",
    "Completamento del bilancio energetico comunale e del catasto delle flotte, con le percorrenze reali dei mezzi.":
        "Dopolnitev občinske energetske bilance in evidence voznih parkov z dejanskimi prevoženimi razdaljami vozil.",
    "Inserimento dell'idrogeno negli strumenti di pianificazione energetica e individuazione preliminare delle aree idonee.":
        "Vključitev vodika v akte energetskega načrtovanja in predhodna določitev primernih območij.",
    "Studio di prefattibilità sul primo caso d'uso e verifica dell'interesse degli utilizzatori individuati.":
        "Študija predizvedljivosti za prvi primer rabe in preveritev zanimanja opredeljenih odjemalcev.",
    "Scelta del caso d'uso prioritario e definizione del perimetro tecnico, con verifica della capacità di rete disponibile.":
        "Izbira prednostnega primera rabe in opredelitev tehničnega obsega, s preveritvijo razpoložljive zmogljivosti omrežja.",
    "Studio di fattibilità tecnico-economica con analisi degli investimenti e dei costi di esercizio, e prima manifestazione di interesse degli utilizzatori.":
        "Tehnično-ekonomska študija izvedljivosti z analizo naložb in obratovalnih stroškov ter prvo izražanje zanimanja odjemalcev.",
    "Candidatura a bandi regionali, nazionali o europei, con i contratti di acquisto preliminari come allegato.":
        "Prijava na nacionalne ali evropske razpise, s predhodnimi odkupnimi pogodbami kot prilogo.",
    "Definizione del modello di business, della forma societaria e degli impegni reciproci fra i soggetti coinvolti.":
        "Opredelitev poslovnega modela, pravnoorganizacijske oblike in medsebojnih zavez med udeleženimi subjekti.",
    "Progettazione definitiva, chiusura del piano finanziario e sottoscrizione dei contratti di acquisto pluriennali.":
        "Izvedbeno načrtovanje, zaključek finančnega načrta in podpis večletnih odkupnih pogodb.",
    "Gara e affidamento, anche in forma aggregata con i Comuni limitrofi.":
        "Javno naročilo in oddaja, tudi v povezani obliki s sosednjimi občinami.",
    "Costruzione, messa in esercizio e avvio del monitoraggio delle prestazioni.":
        "Gradnja, zagon in začetek spremljanja obratovanja.",
    "Realizzazione dell'impianto di produzione da {a0} t/anno. È il segmento con i tempi autorizzativi più lunghi e va avviato per primo, anche se entrerà in esercizio per ultimo.":
        "Izgradnja proizvodne naprave za {a0} t/leto. To je člen z najdaljšimi roki za pridobitev dovoljenj in ga je treba začeti prvega, čeprav bo začel obratovati zadnji.",
    ". Va realizzata prima dei mezzi che deve servire: un veicolo senza rifornimento resta fermo, una stazione senza veicoli resta sottoutilizzata ma funziona.":
        ". Postaviti jo je treba pred vozili, ki jih mora oskrbovati: vozilo brez polnjenja stoji, postaja brez vozil ostane premalo izkoriščena, a deluje.",
    "Lo stoccaggio è parte della stazione e ne determina l'ingombro: il lotto deve misurare almeno {a0} m². L'individuazione dell'area è il primo atto di competenza esclusivamente comunale dell'intera filiera.":
        "Skladiščenje je del postaje in določa njen prostorski obseg: parcela mora meriti najmanj {a0} m². Določitev območja je prvo dejanje v celotni verigi, ki je izključno v občinski pristojnosti.",
    "Conversione progressiva della flotta comunale, per un fabbisogno a regime di {a0} t/anno. Il ritmo va allineato al fine vita dei mezzi.":
        "Postopna predelava občinskega voznega parka, za ustaljene potrebe {a0} t/leto. Ritem je treba uskladiti s koncem življenjske dobe vozil.",
    "#### Sviluppo per segmento della filiera":
        "#### Razvoj po členih verige",
    "Richiedere al distributore la capacità residua di rete":
        "Pri distributerju zahtevati preostalo zmogljivost omrežja",
    "Ufficio tecnico, per il solo affidamento":
        "Tehnična služba, le za oddajo naročila",
    "Ufficio tecnico con la parte politica":
        "Tehnična služba s političnim delom",
    "Confronto con i Comuni limitrofi per l'aggregazione":
        "Pogovori s sosednjimi občinami o povezovanju",
    "#### Le azioni di competenza comunale, con tempi e carico di lavoro":
        "#### Ukrepi v občinski pristojnosti, z roki in delovno obremenitvijo",
    "Il quadro finanziario indica chi paga le opere. Questa tabella indica l'altra risorsa che il piano consuma, e che non compare da nessuna parte: le ore del personale comunale. Le stime sono prudenziali e riferite al **primo anno**. Il codice di ciascuna azione torna nel capitolo sul monitoraggio.":
        "Finančni okvir pove, kdo plača dela. Ta preglednica navaja drugi vir, ki ga načrt porabi in ki se nikjer ne pojavi: ure občinskih zaposlenih. Ocene so previdne in se nanašajo na **prvo leto**. Šifra vsakega ukrepa se vrne v poglavju o spremljanju.",
    "**In totale, dell'ordine di {a0} nel primo anno**, di cui {a1} affidabili all'esterno. Resta in capo all'ente ciò che nessun altro può fare al suo posto: chiedere la capacità di rete, individuare l'area, deliberare.":
        "**Skupaj, reda velikosti {a0} v prvem letu**, od tega {a1} mogoče oddati zunanjim izvajalcem. Občini ostane tisto, česar namesto nje ne more storiti nihče: zahtevati zmogljivost omrežja, določiti območje, sprejeti sklep.",
    "Se questo impegno eccede la disponibilità reale degli uffici, la risposta non è rinunciare al piano ma spostarne il peso. Le vie già disponibili sono tre: l'assistenza tecnica regionale agli enti locali, la diagnosi energetica finanziata fino all'intero costo, e l'aggregazione con i Comuni vicini, che divide lo stesso lavoro istruttorio su più uffici.":
        "Če ta obremenitev presega dejansko razpoložljivost služb, odgovor ni odpoved načrtu, temveč prerazporeditev njegove teže. Na voljo so tri poti: tehnična podpora občinam na nacionalni ravni, energetski pregled, financiran do celotnega stroška, in povezovanje s sosednjimi občinami, ki isto pripravljalno delo porazdeli med več služb.",
    "Molto di ciò che precede dipende da soggetti terzi: distributori, imprese, operatori del trasporto. Le attività che seguono no: sono interamente nella disponibilità dell'amministrazione, e per questo sono quelle da cui conviene cominciare.":
        "Veliko od navedenega je odvisno od tretjih: distributerjev, podjetij, prevoznikov. Dejavnosti, ki sledijo, niso: so v celoti v pristojnosti uprave in prav zato so tiste, s katerimi velja začeti.",
    "Prima di elencarle va però ribadito il criterio che le governa. Un'attività entra in questo piano **come intervento a idrogeno solo se l'elettrificazione diretta non è praticabile**. Dove lo è, l'attività resta nel piano ma cambia natura: diventa un intervento di elettrificazione, che il Comune deve realizzare comunque e prima. Raccomandare idrogeno dove la batteria arriva significa spendere di più per ottenere meno, e sottrarre energia rinnovabile ai settori che non hanno alternative.":
        "Preden jih naštejemo, pa je treba znova poudariti merilo, ki jih ureja. Dejavnost vstopi v ta načrt **kot vodikov ukrep le, če neposredna elektrifikacija ni izvedljiva**. Kjer je, dejavnost v načrtu ostane, a spremeni naravo: postane ukrep elektrifikacije, ki ga mora občina izvesti tako ali tako in prej. Priporočati vodik tam, kamor baterija seže, pomeni porabiti več za manj in odvzeti obnovljivo energijo panogam, ki drugih možnosti nimajo.",
    "L'analisi del Tool 2.2 indica che per i mezzi comunali analizzati **l'alternativa a batteria è praticabile**":
        "Analiza z orodjem 2.2 kaže, da je za obravnavana občinska vozila **baterijska različica izvedljiva**",
    ". Il Comune può quindi decarbonizzare la propria flotta senza attendere alcuna infrastruttura a idrogeno, con mezzi già in commercio e un costo di esercizio inferiore.\n"
    "\n"
    "Il trasporto scolastico è il caso più favorevole. Uno scuolabus percorre fra gli 80 e i 100 km al giorno e resta fermo in deposito tutta la notte: la ricarica può avvenire a bassa potenza nell'arco di otto ore, senza colonnine veloci e senza sollecitare il pacco batteria. Lo stesso servizio a idrogeno richiederebbe circa tre volte l'energia e un investimento superiore.\n"
    "\n"
    "**L'azione da inserire nel piano è l'elettrificazione del trasporto scolastico e dei servizi urbani**, con punti di ricarica al deposito. Per i mezzi che il Tool 2.2 ha indicato come non elettrificabili, se presenti, l'idrogeno resta l'opzione da valutare.":
        ". Občina lahko torej svoj vozni park razogljiči, ne da bi čakala kakršno koli vodikovo infrastrukturo, z vozili, ki so že na trgu, in z nižjimi obratovalnimi stroški.\n"
        "\n"
        "Šolski prevoz je najugodnejši primer. Šolski avtobus prevozi med 80 in 100 km na dan in vso noč stoji v bazi: polnjenje lahko poteka z nizko močjo v osmih urah, brez hitrih polnilnic in brez obremenjevanja baterijskega sklopa. Ista storitev na vodik bi terjala približno trikrat več energije in višjo naložbo.\n"
        "\n"
        "**Ukrep, ki ga je treba uvrstiti v načrt, je elektrifikacija šolskega prevoza in mestnih storitev**, s polnilnimi mesti v bazi. Za vozila, ki jih je orodje 2.2 označilo kot neprimerna za elektrifikacijo, če taka so, vodik ostaja možnost za presojo.",
    "Il Tool 2.4 mostra però che per scuole, uffici e palestre l'idrogeno consuma diverse volte l'energia di una pompa di calore a parità di calore prodotto. **L'intervento sugli edifici resta nel piano, ma come elettrificazione**, non come conversione a idrogeno":
        "Orodje 2.4 pa kaže, da vodik za šole, pisarne in telovadnice pri enaki proizvedeni toploti porabi večkratnik energije toplotne črpalke. **Poseg v stavbe v načrtu ostane, vendar kot elektrifikacija**, in ne kot predelava na vodik",
    ". La precisazione va messa per iscritto: è la richiesta che più spesso arriva agli uffici tecnici e che più spesso va respinta con una motivazione tecnica.\n"
    "\n"
    "Prima di sostituire il generatore va ridotto il fabbisogno: l'intervento sull'involucro ha una vita utile doppia rispetto a quella di qualunque impianto e riduce la taglia della macchina da installare, qualunque essa sia.":
        ". To pojasnilo je treba zapisati: to je zahteva, ki najpogosteje prispe na tehnične službe in jo je najpogosteje treba zavrniti s tehnično utemeljitvijo.\n"
        "\n"
        "Preden se zamenja generator, je treba zmanjšati potrebe: poseg v ovoj ima dvakrat daljšo življenjsko dobo kot katera koli naprava in zmanjša velikost stroja, ki ga je treba vgraditi, kakršen koli že je.",
    "Individuare nelle previsioni di piano le aree compatibili con lo stoccaggio e il rifornimento di idrogeno. Non comporta spesa, non impegna l'amministrazione a realizzare nulla, e accorcia di anni l'iter di qualunque progetto futuro, anche di iniziativa privata. È l'azione con il miglior rapporto fra costo ed effetto dell'intero piano.":
        "V določilih prostorskega akta opredeliti območja, združljiva s skladiščenjem in polnjenjem vodika. Ne povzroča izdatka, upravi ne nalaga nobene gradnje in postopek za vsak prihodnji projekt, tudi zasebni, skrajša za leta. To je ukrep z najboljšim razmerjem med stroškom in učinkom v celotnem načrtu.",
    "Il Comune ha già dichiarato disponibilità ad appalti congiunti o aderisce alla North Adriatic Hydrogen Valley. L'aggregazione incide sulla scala: un impianto di produzione diventa sostenibile a partire da volumi che un Comune di medie dimensioni raramente raggiunge da solo, mentre l'insieme dei Comuni limitrofi li raggiunge. La disponibilità già dichiarata va tradotta in un accordo con un perimetro e una scadenza.":
        "Občina je že izrazila pripravljenost na skupna javna naročila ali pa je vključena v North Adriatic Hydrogen Valley. Povezovanje vpliva na obseg: proizvodna naprava postane vzdržna pri količinah, ki jih srednje velika občina sama redko doseže, skupina sosednjih občin pa jih doseže. Izraženo pripravljenost je treba pretvoriti v dogovor z določenim obsegom in rokom.",
    "Gli importi delle sezioni precedenti sono costi di realizzazione, non impegni di bilancio del Comune. Questa sezione li ripartisce per soggetto, indica gli strumenti di finanziamento a cui ciascuna componente può accedere e li colloca nel tempo.":
        "Zneski iz prejšnjih razdelkov so stroški izvedbe, ne proračunske obveznosti občine. Ta razdelek jih razporedi po subjektih, navede vire financiranja, do katerih lahko posamezna sestavina dostopa, in jih umesti v čas.",
    "Sul totale di Euro {a0}, la quota riconducibile direttamente al bilancio comunale è di Euro {a1}, pari {a2}. È il numero da portare in Consiglio: il resto misura la dimensione del progetto, non l'impegno dell'ente.":
        "Od skupnih EUR {a0} znaša delež, ki ga je mogoče neposredno pripisati občinskemu proračunu, EUR {a1}, kar je {a2}. To je številka, ki jo je treba predložiti občinskemu svetu: preostanek meri obseg projekta, ne obveznosti občine.",
    "**Connessioni elettriche.** Sono comprese nell'investimento dell'impianto, non si sommano a esso. Il costo è di chi realizza l'impianto, ma dipende dai tempi del distributore: va verificato prima di ogni impegno.":
        "**Električne priključitve.** Vključene so v naložbo v napravo in se ji ne prištevajo. Strošek nosi graditelj naprave, odvisen pa je od rokov distributerja: preveriti ga je treba pred vsako obveznostjo.",
    "Un intervento si finanzia se è riconoscibile dentro una programmazione già approvata. Questa tabella serve a scriverlo nella delibera e nella domanda: non sono fonti di risorse, sono le motivazioni che le rendono ammissibili.":
        "Ukrep je financirljiv, če ga je mogoče prepoznati znotraj že sprejetega načrtovanja. Ta preglednica rabi temu, da se to zapiše v sklep in v vlogo: to niso viri sredstev, temveč utemeljitve, ki sredstva naredijo dosegljiva.",
    "| Strumento di programmazione | Che cosa prevede | Come usarlo |":
        "| Načrtovalni akt | Kaj predvideva | Kako ga uporabiti |",
    "La spesa non si concentra in un esercizio. La ripartizione indicativa che segue serve alla programmazione di bilancio pluriennale, ed è la ragione per cui il cronoprogramma va approvato prima e non dopo il piano finanziario.":
        "Izdatek se ne zgosti v enem poslovnem letu. Okvirna razporeditev, ki sledi, rabi načrtovanju večletnega proračuna in je razlog, zakaj je treba časovnico sprejeti pred finančnim načrtom in ne po njem.",
    "Studi di fattibilità, progettazione preliminare, verifiche di rete e adeguamenti urbanistici. È la quota minore in valore ma quella che sblocca tutto il resto, e va coperta con risorse proprie o con fondi di assistenza tecnica.":
        "Študije izvedljivosti, idejno načrtovanje, preverjanje omrežja in prostorske prilagoditve. To je po vrednosti najmanjši delež, a tisti, ki sprosti vse drugo, in ga je treba pokriti z lastnimi sredstvi ali s sredstvi za tehnično podporo.",
    "Progettazione definitiva, iter autorizzativi e candidature ai bandi. La spesa resta contenuta, ma richiede continuità: un iter interrotto va quasi sempre ricominciato.":
        "Izvedbeno načrtovanje, postopki pridobivanja dovoljenj in prijave na razpise. Izdatek ostaja zmeren, terja pa neprekinjenost: prekinjen postopek je skoraj vedno treba začeti znova.",
    "Realizzazione delle infrastrutture e primi acquisti di mezzi. È qui che si concentra la spesa, ed è qui che i contributi ottenuti nella fase precedente devono essere già acquisiti.":
        "Izgradnja infrastrukture in prvi nakupi vozil. Tu se izdatek zgosti in tu morajo biti sredstva, pridobljena v prejšnji fazi, že zagotovljena.",
    "> Gli importi per periodo non sono qui quantificati perché dipendono dalle scelte progettuali e dall'esito delle candidature. La quantificazione è il primo prodotto atteso dallo studio di fattibilità, e va inserita in questo piano al suo aggiornamento.":
        "> Zneski po obdobjih tu niso ovrednoteni, ker so odvisni od projektnih odločitev in od izida prijav. Ovrednotenje je prvi pričakovani izid študije izvedljivosti in ga je treba v ta načrt vnesti ob njegovi posodobitvi.",
    "Gli importi non sono tutti a carico dell'amministrazione: la produzione e la stazione sono investimenti che nella maggior parte dei casi vengono realizzati da operatori privati o da società miste, con il Comune che conferisce aree, autorizzazioni e domanda garantita.":
        "Zneski niso vsi v breme uprave: proizvodnja in postaja sta naložbi, ki ju v večini primerov izvedejo zasebni operaterji ali mešane družbe, pri čemer občina prispeva zemljišča, dovoljenja in zagotovljeno povpraševanje.",
    " Il differenziale sulla flotta è invece interamente pubblico, ed è la voce su cui si concentrano i contributi in conto capitale.":
        " Razlika pri voznem parku pa je v celoti javna in je postavka, na katero se zgoščajo nepovratna sredstva za naložbe.",
    "Rapportando l'investimento complessivo, pari a {a0} milioni di euro, alle {a1} tonnellate di CO2 evitate ogni anno su un orizzonte di {a2} anni — quindi {a3} tonnellate complessive — il costo della tonnellata evitata è dell'ordine di **Euro {a4}**.":
        "Če skupno naložbo, ki znaša {a0} milijonov evrov, primerjamo z {a1} tonami preprečenega CO2 na leto na obzorju {a2} let — torej {a3} tonami skupaj — znaša strošek preprečene tone reda **EUR {a4}**.",
    "È un valore che regge il confronto con qualunque altra misura di decarbonizzazione: sotto i cento euro a tonnellata l'intervento è efficiente in senso assoluto, non solo rispetto alle alternative a idrogeno.":
        "To je vrednost, ki vzdrži primerjavo s katerim koli drugim ukrepom razogljičenja: pod sto evri na tono je poseg učinkovit v absolutnem smislu, in ne le v primerjavi z vodikovimi različicami.",
    "> Il calcolo rapporta l'intero investimento alle emissioni evitate in {a0} anni di esercizio, senza attualizzazione e senza considerare i contributi pubblici: è un ordine di grandezza per confrontare misure alternative, non un indicatore finanziario.":
        "> Izračun primerja celotno naložbo s preprečenimi izpusti v {a0} letih obratovanja, brez diskontiranja in brez upoštevanja javnih sredstev: je velikostni red za primerjavo različnih ukrepov, ne finančni kazalnik.",
    "#### Coerenza con gli obiettivi di lungo periodo":
        "#### Skladnost z dolgoročnimi cilji",
    "Il Comune aderisce alla **North Adriatic Hydrogen Valley**, che punta a 5.000 tonnellate annue di idrogeno rinnovabile su scala transfrontaliera: il fabbisogno locale rilevato va letto come quota di quel target, non come progetto isolato.":
        "Občina je vključena v **North Adriatic Hydrogen Valley**, ki cilja na 5.000 ton obnovljivega vodika na leto v čezmejnem obsegu: ugotovljene lokalne potrebe je treba brati kot delež tega cilja in ne kot osamljen projekt.",
    "Il **PNIEC** assegna all'idrogeno rinnovabile un ruolo circoscritto ai settori senza alternative: la coerenza con quel quadro non si misura dalla quantità di idrogeno impiegata, ma dalla correttezza degli impieghi scelti.":
        "**NEPN** obnovljivemu vodiku pripisuje vlogo, omejeno na panoge brez alternativ: skladnost s tem okvirom se ne meri po količini uporabljenega vodika, temveč po pravilnosti izbranih rab.",
    "> Il presente Action Plan è un documento vivo: va aggiornato a ogni variazione rilevante del quadro normativo, tecnologico o finanziario, e riesaminato comunque prima di ogni candidatura a finanziamento.":
        "> Ta akcijski načrt je živ dokument: posodobiti ga je treba ob vsaki pomembni spremembi zakonodajnega, tehnološkega ali finančnega okvira, pregledati pa ga je treba tudi pred vsako prijavo na financiranje.",
    "## Elementi per l'interlocuzione con l'impresa":
        "## Gradivo za pogovor s podjetjem",
    "La sezione raccoglie le informazioni da acquisire presso l'impresa e gli elementi che l'Amministrazione può offrire in sede di confronto. È predisposta per essere stampata e utilizzata durante l'incontro.":
        "Razdelek zbira podatke, ki jih je treba pridobiti pri podjetju, in elemente, ki jih uprava lahko ponudi med pogovorom. Pripravljen je tako, da ga je mogoče natisniti in uporabiti na srečanju.",
    "| Quanta energia termica consuma il processo, in MWh all'anno, e con quale combustibile oggi | È il dato da cui discende l'intero dimensionamento |":
        "| Koliko toplotne energije porablja proces, v MWh na leto, in s katerim gorivom danes | To je podatek, iz katerega izhaja celotno dimenzioniranje |",
    "| A che temperatura lavora il processo | Al di sotto dei 150 °C una pompa di calore svolge la medesima funzione a un terzo del costo |":
        "| Pri kateri temperaturi proces deluje | Pod 150 °C toplotna črpalka opravi isto nalogo za tretjino stroška |",
    "| Il processo è continuo o discontinuo, e su quante ore l'anno | La continuità del prelievo determina la sostenibilità dell'impianto |":
        "| Ali je proces neprekinjen ali prekinjen in koliko ur na leto | Stalnost odjema določa vzdržnost naprave |",
    "| L'idrogeno serve come combustibile o entra nella reazione | Come materia prima non esiste alternativa elettrica, e il progetto poggia su basi più solide |":
        "| Ali vodik rabi kot gorivo ali vstopa v reakcijo | Kot surovina nima električne alternative in projekt stoji na trdnejših temeljih |",
    "| Sareste disposti a firmare un contratto di acquisto pluriennale, e per quale volume | Distingue una manifestazione di interesse da un impegno, ed è il requisito richiesto da istituti di credito e bandi |":
        "| Ali bi bili pripravljeni podpisati večletno odkupno pogodbo in za kakšno količino | Loči izraz zanimanja od zaveze in je pogoj, ki ga zahtevajo kreditne institucije in razpisi |",
    "- **Un'area** individuata e verificata sotto il profilo urbanistico: è il contributo non reperibile autonomamente da un operatore privato e quello che incide maggiormente sui tempi.":
        "- **Zemljišče**, določeno in preverjeno z vidika prostorskih aktov: to je prispevek, ki ga zasebni operater sam ne more pridobiti, in tisti, ki najbolj vpliva na roke.",
    "- **La certezza dei tempi autorizzativi**, ossia l'impegno a istruire il procedimento in via prioritaria, che per un investitore ha un valore equiparabile a quello di un contributo.":
        "- **Zanesljivost rokov za izdajo dovoljenj**, torej zaveza, da se postopek obravnava prednostno, kar ima za vlagatelja vrednost, primerljivo z nepovratnimi sredstvi.",
    "- **L'aggregazione della domanda**, ossia il coinvolgimento di più utilizzatori, condizione che porta il progetto oltre la soglia di sostenibilità.":
        "- **Združevanje povpraševanja**, torej vključitev več odjemalcev, kar je pogoj, ki projekt popelje čez prag vzdržnosti.",
    "- **La candidatura congiunta** a bandi regionali o europei, dove la presenza dell'ente pubblico è spesso un requisito e quasi sempre un punteggio.":
        "- **Skupna prijava** na nacionalne ali evropske razpise, kjer je navzočnost javnega subjekta pogosto pogoj in skoraj vedno prinese točke.",
    "> È opportuno precisare in apertura di colloquio che l'eventuale emergere dell'elettrificabilità del processo costituisce un esito favorevole e non un insuccesso: accertarlo in questa fase comporta per entrambe le parti un onere assai inferiore rispetto a uno studio di fattibilità.":
        "> Na začetku pogovora velja pojasniti, da je morebitna ugotovitev, da je proces mogoče elektrificirati, ugoden izid in ne neuspeh: ugotoviti to v tej fazi je za obe strani bistveno manj obremenjujoče kot študija izvedljivosti.",
    "La mappa delle superfici su cui il territorio può produrre energia: ":
        "Zemljevid površin, na katerih območje lahko proizvaja energijo: ",
    "Serve per il PAESC, per una comunità energetica rinnovabile e per qualunque candidatura su bandi fotovoltaici: è la parte più lenta di quelle istruttorie, ed è fatta.":
        "Potreben je za LEK, za skupnost na obnovljive vire energije in za vsako prijavo na razpise za sončne elektrarne: to je najpočasnejši del teh postopkov in je opravljen.",
    "Il fabbisogno termico del patrimonio edilizio pubblico, {a0} MWh all'anno":
        "Potrebe po toploti v javnem stavbnem fondu, {a0} MWh na leto",
    "È il dato di partenza per il Conto Termico e per qualunque intervento di efficientamento, che è la voce indicata più spesso come prioritaria dalle amministrazioni.":
        "To je izhodiščni podatek za vsak ukrep energetske prenove, ki je postavka, ki jo uprave najpogosteje navajajo kot prednostno.",
    "L'analisi del costo totale di possesso su {a0} mezzi della flotta comunale":
        "Analiza skupnih stroškov lastništva za {a0} vozil občinskega voznega parka",
    "Vale per qualunque scelta di alimentazione: dice quali mezzi conviene elettrificare, quali tenere a gasolio fino al fine vita e quali non hanno alternativa. È utilizzabile alla prossima gara.":
        "Velja za vsako izbiro pogona: pove, katera vozila se splača elektrificirati, katera obdržati na dizelskem gorivu do konca življenjske dobe in katera nimajo alternative. Uporabna je pri naslednjem javnem naročilu.",
    "Il censimento dei processi energivori sul territorio, {a0} aziende":
        "Popis energetsko intenzivnih procesov na območju, {a0} podjetij",
    "Identifica dove si concentrano i consumi industriali e quali processi sono elettrificabili: è la base per un dialogo con le imprese che prescinde dall'idrogeno.":
        "Opredeli, kje se zgoščajo industrijske porabe in kateri procesi so primerni za elektrifikacijo: to je podlaga za pogovor s podjetji, ki z vodikom nima zveze.",
    "Qualora al termine del percorso risulti che sul territorio l'idrogeno non trova un impiego sostenibile, esito legittimo e in molti casi corretto, il lavoro svolto conserva la propria utilità. Di seguito sono elencati i risultati già conseguiti, utilizzabili a prescindere da qualunque determinazione sull'idrogeno.":
        "Če se ob koncu poti izkaže, da vodik na območju ne najde vzdržne rabe, kar je dopusten in v mnogih primerih pravilen izid, opravljeno delo ohrani svojo vrednost. V nadaljevanju so navedeni že doseženi izidi, uporabni ne glede na katero koli odločitev o vodiku.",
    "Per questa ragione il percorso è utile anche alle amministrazioni che collocano l'idrogeno fra le priorità di lungo periodo: l'onere si riduce alla raccolta dei dati, che risultano comunque necessari.":
        "Prav zato je pot koristna tudi za uprave, ki vodik uvrščajo med dolgoročne prednostne naloge: breme se zoži na zbiranje podatkov, ki so potrebni tako ali tako.",
    "Capacità residua del nodo di rete":
        "Preostala zmogljivost omrežnega vozlišča",
    "Questo piano, elenco delle azioni":
        "Ta načrt, seznam ukrepov",
    "Disponibilità della stazione di rifornimento":
        "Razpoložljivost polnilne postaje",
    "Il piano è concepito per essere aggiornato periodicamente. Gli indicatori riportati di seguito corrispondono a quelli del capitolo sulla visione, integrati da quelli che si rendono disponibili soltanto a progetto avviato. Per ciascuno sono indicate la fonte del dato e la frequenza di rilevazione.":
        "Načrt je zasnovan tako, da se redno posodablja. Spodaj navedeni kazalniki ustrezajo tistim iz poglavja o viziji, dopolnjeni s tistimi, ki so na voljo šele ob začetem projektu. Za vsakega sta navedena vir podatka in pogostost zajema.",
    "## Casi di revisione del piano":
        "## Primeri revizije načrta",
    "La revisione del documento è prevista in tre circostanze. Al di fuori di esse non è opportuno riaprire un atto di indirizzo.":
        "Revizija dokumenta je predvidena v treh okoliščinah. Zunaj njih ni smiselno znova odpirati usmerjevalnega akta.",
    "1. **In occasione della verifica intermedia del {a0}**, con l'esito dell'accertamento delle quattro condizioni.":
        "1. **Ob vmesnem preverjanju {a0}**, z izidom ugotavljanja štirih pogojev.",
    "2. **Al mutare di un dato strutturale**: la capacità residua di rete, la disponibilità di un'area, l'insediamento o la cessazione di un utilizzatore industriale.":
        "2. **Ob spremembi strukturnega podatka**: preostale zmogljivosti omrežja, razpoložljivosti zemljišča, naselitve ali prenehanja industrijskega odjemalca.",
    "3. **All'apertura di un canale di finanziamento** che richieda un piano aggiornato quale requisito di accesso.":
        "3. **Ob odprtju vira financiranja**, ki posodobljen načrt zahteva kot pogoj za dostop.",
    "Impianto di produzione":
        "Proizvodna naprava",
    "Operatore privato o società mista":
        "Zasebni operater ali mešana družba",
    "Stazione di rifornimento":
        "Polnilna postaja",
    "Operatore del settore carburanti":
        "Operater na področju goriv",
    "Differenziale sulla flotta":
        "Razlika pri voznem parku",
    "È l'unica voce interamente pubblica, e quella su cui si concentrano i contributi in conto capitale.":
        "To je edina v celoti javna postavka in tista, na katero se zgoščajo nepovratna sredstva za naložbe.",
    "## Le prime tre azioni":
        "## Prvi trije ukrepi",
    "# Sintesi dei risultati tecnici":
        "# Povzetek tehničnih izidov",
    "una sola azienda idonea":
        "eno samo primerno podjetje",
    "Criteri di valutazione applicati:":
        "Uporabljena merila presoje:",
    "#### Sostenibilità del rifornimento":
        "#### Vzdržnost oskrbe z gorivom",
    "#### Confronto con l'alternativa elettrica":
        "#### Primerjava z električno različico",
    "#### Energia richiesta dalle due strade":
        "#### Energija, ki jo terjata obe poti",
    "#### Costo totale di possesso":
        "#### Skupni stroški lastništva",
    "#### Le due strade a confronto":
        "#### Primerjava obeh poti",
    "| Voce | Caldaia a idrogeno | Pompa di calore |":
        "| Postavka | Vodikov kotel | Toplotna črpalka |",
    "#### Effetto del clima":
        "#### Vpliv podnebja",
    "#### Esito dell'analisi":
        "#### Izid analize",
    "#### Saldo fra domanda e produzione locale":
        "#### Razmerje med povpraševanjem in lokalno proizvodnjo",
    "#### Massa critica":
        "#### Kritična masa",
    "Aree dismesse (brownfield)":
        "Opuščena zemljišča (brownfield)",
    "Coperture industriali":
        "Industrijske strehe",
    "Coperture civili":
        "Strehe stanovanjskih stavb",
    "Superfici incolte":
        "Neobdelane površine",
    "Superficie agricola utilizzata":
        "Uporabljena kmetijska površina",
    "Aree gravate da servitù":
        "Zemljišča, obremenjena s služnostjo",
    "#### Superfici disponibili":
        "#### Razpoložljive površine",
    "#### Connessione alla rete":
        "#### Priključitev na omrežje",
    "sulle coperture":
        "na strehah",
    "Fotovoltaico su coperture":
        "Sončna elektrarna na strehah",
    "Fotovoltaico su capannoni":
        "Sončna elektrarna na halah",
    "Potenza rinnovabile complessiva":
        "Skupna moč obnovljivih virov",
    "Accumulo elettrochimico":
        "Elektrokemijski hranilnik",
    "#### Configurazione dell'impianto":
        "#### Zasnova naprave",
    "#### Esito della simulazione":
        "#### Izid simulacije",
    "#### Conformità ai criteri RFNBO":
        "#### Skladnost z merili RFNBO",
    "#### Sostenibilità economica":
        "#### Gospodarska vzdržnost",
    "#### Verifica del potenziale stimato":
        "#### Preveritev ocenjenega potenciala",
    "#### Flussi di traffico":
        "#### Prometni tokovi",
    "Hub merci o interporti entro 5 km":
        "Blagovna ali logistična vozlišča v krogu 5 km",
    "Distretto Hard-to-Abate confinante":
        "Sosednje območje Hard-to-Abate",
    "Accordi di filiera già attivi":
        "Že sklenjeni dogovori v verigi",
    "#### Fattori favorevoli rilevati":
        "#### Ugotovljeni ugodni dejavniki",
    "#### Fattori non presenti":
        "#### Dejavniki, ki niso prisotni",
    "#### Punteggi di valutazione":
        "#### Točke presoje",
    "| Dimensione | Punteggio | Quota del massimo |":
        "| Razsežnost | Točke | Delež najvišje vrednosti |",
    " resta una dimensione forte":
        " ostaja močna razsežnost",
    "#### Configurazione della stazione":
        "#### Zasnova postaje",
    "## Profilo strategico identificato":
        "## Opredeljeni strateški profil",
    "# Il Comune oggi":
        "# Občina danes",
    "Nel frattempo valgono i dati raccolti qui sotto.":
        "Do takrat veljajo spodaj zbrani podatki.",
    "Fabbisogno termico degli edifici pubblici":
        "Potrebe po toploti v javnih stavbah",
    "Rinnovabili già in esercizio sul territorio":
        "Obnovljivi viri, ki na območju že obratujejo",
    "Superfici a terra disponibili per nuovi impianti":
        "Površine na tleh, razpoložljive za nove naprave",
    "Coperture disponibili":
        "Razpoložljive strehe",
    "# La visione al 2035":
        "# Vizija do leta 2035",
    "## Gli obiettivi strategici":
        "## Strateški cilji",
    "Potenza rinnovabile in esercizio sul territorio":
        "Moč obnovljivih virov v obratovanju na območju",
    "Domanda di idrogeno servita da produzione locale":
        "Povpraševanje po vodiku, pokrito z lokalno proizvodnjo",
    "Questionari del Toolkit compilati":
        "Izpolnjeni vprašalniki nabora Toolkit",
    "Disponibilità dichiarata ad appalti congiunti":
        "Izražena pripravljenost na skupna javna naročila",
    "Capacità residua non verificata":
        "Preostala zmogljivost ni preverjena",
    "Generazione rinnovabile":
        "Proizvodnja iz obnovljivih virov",
    "Produzione di idrogeno":
        "Proizvodnja vodika",
    "Trasporto della molecola":
        "Prevoz molekule",
    "| Ambito | Situazione rilevata | Stato |":
        "| Področje | Ugotovljeno stanje | Stanje |",
    "Individuazione dell'area, variante urbanistica se necessaria e avvio dell'iter autorizzativo.":
        "Določitev območja, sprememba prostorskega akta, če je potrebna, in začetek postopka za pridobitev dovoljenj.",
    "Utilizzo finale":
        "Končna raba",
    "Diagnosi energetica degli edifici pubblici":
        "Energetski pregled javnih stavb",
    "Individuazione dell'area e verifica urbanistica":
        "Določitev območja in preveritev prostorskih aktov",
    "Manifestazione di interesse verso operatori e aziende":
        "Izražanje zanimanja pri operaterjih in podjetjih",
    "Agenzia per l'energia o consorzio":
        "Energetska agencija ali konzorcij",
    "Delibera di indirizzo e passaggio in Giunta":
        "Usmerjevalni sklep in obravnava na županstvu",
    "Segreteria con l'ufficio tecnico":
        "Tajništvo s tehnično službo",
    "Parte politica":
        "Politični del",
    "Unione dei Comuni":
        "Zveza občin",
    "mezza giornata":
        "pol delovnega dne",
    "Flotta comunale e trasporto scolastico":
        "Občinski vozni park in šolski prevoz",
    "Edifici pubblici ad alto fabbisogno":
        "Javne stavbe z visokimi potrebami",
    "Adeguamento degli strumenti urbanistici":
        "Prilagoditev prostorskih aktov",
    "Aggregazione della domanda":
        "Združevanje povpraševanja",
    "#### Ripartizione per soggetto":
        "#### Razdelitev po subjektih",
    "| Componente | Importo | A carico di |":
        "| Sestavina | Znesek | V breme |",
    "#### A quali misure di piano si aggancia":
        "#### Na katere načrtovalne akte se navezuje",
    "#### Scaglionamento della spesa":
        "#### Razporeditev izdatka",
    "Primo biennio":
        "Prvo dvoletje",
    "Secondo biennio":
        "Drugo dvoletje",
    "Terzo biennio":
        "Tretje dvoletje",
    "Impianto di produzione (percorso B)":
        "Proizvodna naprava (pot B)",
    "Stazione di rifornimento (percorso C)":
        "Polnilna postaja (pot C)",
    "Differenziale sulla flotta (percorso A)":
        "Razlika pri voznem parku (pot A)",
    "#### Investimento complessivo":
        "#### Skupna naložba",
    "#### Ritorno dell'investimento":
        "#### Povrnitev naložbe",
    "Conversione della flotta":
        "Predelava voznega parka",
    "Interventi sugli edifici pubblici":
        "Posegi v javne stavbe",
    "Produzione locale rinnovabile":
        "Lokalna proizvodnja iz obnovljivih virov",
    "#### Impatto sulle emissioni":
        "#### Vpliv na izpuste",
    "| Intervento | Emissioni evitate |":
        "| Ukrep | Preprečeni izpusti |",
    "| Domanda | Perché serve |":
        "| Vprašanje | Zakaj je potrebno |",
    " già censiti e qualificati":
        " že popisanih in ovrednotenih",
    "## Risultati acquisiti indipendentemente dall'esito":
        "## Izidi, pridobljeni ne glede na razplet",
    "Atlaimpianti GSE e pratiche comunali":
        "Register naprav in občinske evidence",
    "Distributore, su richiesta dell'ente":
        "Distributer, na zahtevo občine",
    "Azioni del piano chiuse":
        "Zaključeni ukrepi načrta",
    "numero su totale":
        "število od skupnega števila",
    "Questionari del Toolkit aggiornati":
        "Posodobljeni vprašalniki nabora Toolkit",
    "Idrogeno prodotto":
        "Proizvedeni vodik",
    "Contatore dell'impianto":
        "Števec naprave",
    "Gestore dell'impianto":
        "Upravljavec naprave",
    "Costo dell'idrogeno prodotto":
        "Strošek proizvedenega vodika",
    "Contabilità dell'impianto":
        "Računovodstvo naprave",
    "Registro del gestore":
        "Evidenca upravljavca",
    "Gestore della stazione":
        "Upravljavec postaje",
    "| Indicatore | Unità | Fonte | Frequenza | Soggetto responsabile |":
        "| Kazalnik | Enota | Vir | Pogostost | Odgovorni subjekt |",
    "Negli altri casi l'aggiornamento si limita alla tabella degli indicatori.":
        "V drugih primerih se posodobitev omeji na preglednico kazalnikov.",
    " aziende idonee":
        " primernih podjetij",
    "Sui mezzi analizzati **l'alternativa a batteria non risulta praticabile**, per autonomia richiesta, carichi o continuità di servizio. L'idrogeno resta l'unica opzione a zero emissioni allo scarico per questo segmento, il che rafforza la solidità del caso d'uso: non si sta scegliendo fra due strade, se ne sta percorrendo l'unica disponibile.":
        "Za obravnavana vozila **baterijska različica ni izvedljiva**, in to zaradi zahtevanega dosega, tovorov ali neprekinjenosti storitve. Vodik ostaja edina možnost brez izpustov na izpuhu za ta segment, kar primer rabe le še utrdi: ne izbira se med dvema potema, prehodi se edino, ki je na voljo.",
    "Il valore somma due domande di natura diversa, che non si sovrappongono. La **domanda di processo** riguarda l'idrogeno impiegato dentro il ciclo produttivo delle imprese, come materia prima o come combustibile per il calore ad alta temperatura: non comprende i mezzi di quelle stesse aziende. La **domanda di mobilità** riguarda i veicoli, pubblici e privati, censiti separatamente.":
        "Vrednost sešteva dve povpraševanji različne narave, ki se ne prekrivata. **Procesno povpraševanje** zadeva vodik, uporabljen znotraj proizvodnega cikla podjetij, kot surovino ali kot gorivo za toploto pri visokih temperaturah: ne zajema vozil teh istih podjetij. **Povpraševanje v mobilnosti** zadeva vozila, javna in zasebna, ki so popisana posebej.",
    "La domanda è **trainata dall'industria**: il progetto va costruito attorno agli utilizzatori privati, con il Comune nel ruolo di facilitatore autorizzativo e garante del percorso partecipativo più che di investitore diretto.":
        "Povpraševanje **poganja industrija**: projekt je treba zgraditi okrog zasebnih odjemalcev, pri čemer je občina bolj v vlogi olajševalca dovoljenjskih postopkov in porok sodelovalnega postopka kot neposrednega vlagatelja.",
    "> Equivalenze calcolate con i parametri di riferimento nazionali: {a0} kg/giorno per autobus urbano, {a1} km/kg per il mezzo pesante a idrogeno contro {a2} km/litro per il corrispondente diesel.":
        "> Enakovrednosti so izračunane z nacionalnimi referenčnimi parametri: {a0} kg/dan za mestni avtobus, {a1} km/kg za težko vozilo na vodik proti {a2} km/liter za ustrezno dizelsko vozilo.",
    "Le superfici {a0} coprono {a1} **senza alcun punto di immissione dichiarato**: il collegamento alla rete andrebbe realizzato ex novo, e il relativo costo non è compreso nelle stime di investimento del tool 2.6.":
        "Površine {a0} pokrivajo {a1} **brez ene same navedene vnosne točke**: priključitev na omrežje bi bilo treba izvesti na novo, njen strošek pa ni zajet v naložbenih ocenah orodja 2.6.",
    "Un tempo di ritorno dell'ordine di {a0} anni eccede l'orizzonte che un'amministrazione può assumere senza un partner industriale. Il progetto va quindi costruito come partenariato pubblico-privato: il Comune conferisce aree e autorizzazioni, l'operatore porta capitale e gestione.":
        "Doba vračila reda {a0} let presega obzorje, ki ga uprava lahko prevzame brez industrijskega partnerja. Projekt je zato treba zasnovati kot javno-zasebno partnerstvo: občina prispeva zemljišča in dovoljenja, operater pa kapital in upravljanje.",
    "il traffico rilevato ({a0} mezzi pesanti al giorno) colloca il nodo su una direttrice di attraversamento":
        "ugotovljeni promet ({a0} težkih vozil na dan) umešča vozlišče na prehodno smer",
    "Con {a0} mezzi pesanti al giorno il nodo si colloca su una **direttrice di attraversamento**. Il volume di traffico è sufficiente a sostenere una stazione di rifornimento; resta da stimare quanta parte di quel flusso si riesce effettivamente a intercettare.":
        "Z {a0} težkimi vozili na dan se vozlišče umešča na **prehodno smer**. Obseg prometa zadošča za vzdrževanje polnilne postaje; oceniti pa je treba še, kolikšen del tega toka je dejansko mogoče prestreči.",
    "La governance si ferma al {a0}% del massimo, contro il {a1}% medio delle dimensioni tecniche. **Il territorio ha le caratteristiche fisiche adatte ma non ancora gli strumenti amministrativi per valorizzarle.** È lo scarto più facile da colmare fra quelli possibili, perché dipende interamente da decisioni dell'ente e non richiede investimenti: inserire l'idrogeno negli strumenti di pianificazione e individuare le aree costa tempo, non denaro.":
        "Upravljanje se ustavi pri {a0} % najvišje vrednosti, proti {a1} % povprečja tehničnih razsežnosti. **Območje ima ustrezne fizične značilnosti, nima pa še upravnih orodij za njihovo uveljavitev.** To je najlažje premostljiv razkorak med mogočimi, saj je v celoti odvisen od odločitev občine in ne terja naložb: vključiti vodik v akte načrtovanja in določiti območja stane čas, ne denarja.",
    "Con {a0} kg al giorno la stazione **soddisfa il requisito di capacità previsto dal regolamento AFIR** per le stazioni della rete centrale TEN-T, fissato a una tonnellata giornaliera. È la condizione per concorrere ai canali di finanziamento europei dedicati e per essere computata nella rete obbligatoria.":
        "Z {a0} kg na dan postaja **izpolnjuje zahtevo po zmogljivosti iz uredbe AFIR** za postaje jedrnega omrežja TEN-T, določeno pri eni toni na dan. To je pogoj za sodelovanje pri namenskih evropskih virih financiranja in za uvrstitev v obvezno omrežje.",
    "La produzione locale ({a0} t/anno) copre il {a1}% del fabbisogno della stazione: la quota restante va acquistata all'esterno, con il costo di trasporto che ne consegue.":
        "Lokalna proizvodnja ({a0} t/leto) pokrije {a1} % potreb postaje: preostali delež je treba kupiti zunaj, s pripadajočim stroškom prevoza.",
    "## Rilevazioni non effettuate":
        "## Neizvedeni popisi",
    "Per i seguenti ambiti il piano non dispone di dati, con conseguente limitazione delle valutazioni che li riguardano:":
        "Za naslednja področja načrt nima podatkov, kar omejuje presoje, ki se nanje nanašajo:",
    "Nessun contratto in essere":
        "Nobene veljavne pogodbe",
    "nessun impianto rilevante censito sul territorio":
        "na območju ni popisane nobene pomembne naprave",
    "Aree urbanisticamente compatibili":
        "Prostorsko združljiva območja",
    "servono almeno {a0} m² per la stazione, ma il piano regolatore non individua aree idonee allo stoccaggio ad alta pressione":
        "za postajo je potrebnih najmanj {a0} m², a prostorski akt ne določa območij, primernih za skladiščenje pri visokem tlaku",
    "Strumenti di pianificazione":
        "Akti načrtovanja",
    "In assenza di produzione locale, l'idrogeno va acquistato da fornitori esterni. Il primo passo è una manifestazione di interesse sul mercato, per conoscere prezzi e condizioni reali invece di stimarli.":
        "Brez lokalne proizvodnje je vodik treba kupiti pri zunanjih dobaviteljih. Prvi korak je izražanje zanimanja na trgu, da se namesto ocenjevanja spoznajo dejanske cene in pogoji.",
    "L'analisi del Tool 2.2 indica che per i mezzi comunali analizzati **l'alternativa a batteria non è praticabile**":
        "Analiza z orodjem 2.2 kaže, da za obravnavana občinska vozila **baterijska različica ni izvedljiva**",
    "| Tempo di ritorno dell'impianto di produzione | {a0} anni |":
        "| Doba vračila proizvodne naprave | {a0} let |",
    "Un ritorno dell'ordine di {a0} anni eccede l'orizzonte che un'amministrazione può assumere da sola. Non rende il progetto irrealizzabile, ma ne determina la forma: serve un partner industriale che porti capitale e gestione, oppure un contributo in conto capitale che riduca la quota da ammortizzare.":
        "Vračilo reda {a0} let presega obzorje, ki ga uprava lahko prevzame sama. Projekta to ne naredi neizvedljivega, določi pa njegovo obliko: potreben je industrijski partner, ki prinese kapital in upravljanje, ali nepovratna sredstva za naložbo, ki zmanjšajo delež za amortizacijo.",
    "È un valore alto. Non significa che l'intervento sia sbagliato — i settori Hard-to-Abate costano di più proprio perché non hanno alternative — ma significa che va motivato con la necessità tecnica, non con l'efficienza climatica. Le stesse risorse impiegate altrove eviterebbero più emissioni.":
        "To je visoka vrednost. Ne pomeni, da je ukrep napačen — panoge Hard-to-Abate stanejo več prav zato, ker nimajo alternativ — pomeni pa, da ga je treba utemeljiti s tehnično nujnostjo in ne s podnebno učinkovitostjo. Ista sredstva, vložena drugam, bi preprečila več izpustov.",
    "La capacità residua del nodo di rete, pari a {a0} MW":
        "Preostala zmogljivost omrežnega vozlišča, ki znaša {a0} MW",
    "È il vincolo che determina quanta potenza rinnovabile il territorio può effettivamente connettere, a prescindere dalla tecnologia. Averla verificata evita di progettare impianti che la rete non accetterebbe.":
        "To je omejitev, ki določa, koliko moči iz obnovljivih virov lahko območje dejansko priključi, ne glede na tehnologijo. Njena preveritev prepreči načrtovanje naprav, ki jih omrežje ne bi sprejelo.",
    "La compresenza di più vocazioni indica un territorio in cui le azioni vanno coordinate fra loro: la scala e la sequenza degli interventi contano quanto la loro natura.":
        "Sočasnost več usmeritev kaže na območje, kjer je ukrepe treba med seboj uskladiti: obseg in zaporedje posegov štejeta prav toliko kot njihova narava.",
    "**Sul territorio esiste una domanda potenziale di circa {a0} tonnellate di idrogeno all'anno**, ma non è ancora stato verificato dove e a che costo produrle. È la verifica che decide tutto il resto: senza, la domanda resta un numero che non si può né contrattualizzare né finanziare.":
        "**Na območju obstaja potencialno povpraševanje po približno {a0} tonah vodika na leto**, ni pa še preverjeno, kje in po kakšni ceni ga proizvesti. To je preveritev, ki odloča o vsem drugem: brez nje povpraševanje ostane številka, ki je ni mogoče niti pogodbeno vezati niti financirati.",
    " Il volume è inoltre sotto le {a0} t/anno assunte come soglia di sostenibilità per un progetto autonomo: da solo il Comune non fa massa critica, e la strada praticabile è l'aggregazione con i territori vicini.":
        " Količina je poleg tega pod {a0} t/leto, privzetimi kot prag vzdržnosti za samostojen projekt: občina sama ne doseže kritične mase, izvedljiva pot pa je povezovanje s sosednjimi območji.",
    " **Il dato va però confermato**: le aziende da cui deriva non hanno un codice ATECO classificabile, quindi non è accertato che l'idrogeno sia per loro tecnicamente necessario.":
        " **Podatek je vendarle treba potrditi**: podjetja, iz katerih izhaja, nimajo šifre SKD 2008, ki bi jo bilo mogoče uvrstiti, zato ni ugotovljeno, ali je vodik zanje tehnično potreben.",
    "A questo stadio non esiste alcun impegno di spesa per il Comune: ciò che serve è tempo di personale per completare la raccolta dei dati. La diagnosi energetica che la sostiene è coperta dal Conto Termico al 100% entro i massimali, con un anticipo della metà alla richiesta e il saldo subordinato alla realizzazione di almeno un intervento fra quelli che la diagnosi individua.":
        "Na tej stopnji za občino ne obstaja nobena obveznost za izdatek: potreben je čas zaposlenih za dokončanje zbiranja podatkov. Energetski pregled, ki to podpira, je treba financirati iz razpoložljivih shem podpore, katerih pogoje je treba preveriti vnaprej.",
    "**Verificare i codici ATECO** delle aziende censite: tutta la catena di calcolo che segue vi si appoggia, e oggi non è accertata. Si risolve con una telefonata per azienda.":
        "**Preveriti šifre SKD 2008** popisanih podjetij: nanje se opira celotna računska veriga, ki sledi, danes pa niso ugotovljene. Vprašanje se reši z enim telefonskim klicem na podjetje.",
    " e gli altri":
        " in drugi",
    ". Finché restano vuoti, le sezioni corrispondenti del piano non possono essere generate.":
        ". Dokler ostajajo prazni, ustreznih razdelkov načrta ni mogoče izdelati.",
    "**Dimensionare la produzione con il tool 2.6**, per sapere se quella domanda può essere servita localmente o va importata.":
        "**Dimenzionirati proizvodnjo z orodjem 2.6**, da se ugotovi, ali je to povpraševanje mogoče pokriti lokalno ali ga je treba uvoziti.",
    "## Che cosa questo piano non sa ancora":
        "## Česa ta načrt še ne ve",
    "Le analisi che seguono si fermano dove si fermano i dati. Non risultano compilati:":
        "Analize, ki sledijo, se ustavijo tam, kjer se ustavijo podatki. Niso izpolnjeni:",
    "Non è una lacuna del metodo: è l'elenco delle verifiche che trasformerebbero questo inquadramento in un documento su cui si può deliberare.":
        "To ni pomanjkljivost metode: to je seznam preveritev, ki bi to umestitev spremenile v dokument, o katerem je mogoče sprejeti sklep.",
    "Processo non classificato: verificare il codice ATECO.":
        "Proces ni uvrščen: preveriti šifro SKD 2008.",
    "> **Dato da verificare prima di ogni uso.** ":
        "> **Podatek je treba preveriti pred vsako uporabo.** ",
    "Nessuna delle aziende individuate ha un codice ATECO classificabile":
        "Nobeno od opredeljenih podjetij nima šifre SKD 2008, ki bi jo bilo mogoče uvrstiti",
    ": il processo produttivo non è determinato e quindi non è accertato che l'idrogeno sia tecnicamente necessario. ":
        ": proizvodni proces ni določen in zato ni ugotovljeno, ali je vodik tehnično potreben. ",
    "Tutte le grandezze che seguono - energia, suolo, investimento, soglia di sostenibilità - discendono da questo fabbisogno e vanno lette come ipotesi di lavoro, non come risultato dell'analisi. ":
        "Vse količine, ki sledijo - energija, zemljišča, naložba, prag vzdržnosti - izhajajo iz teh potreb in jih je treba brati kot delovno predpostavko, ne kot izid analize. ",
    "La verifica dei codici presso le imprese è il primo adempimento del cronoprogramma.":
        "Preveritev šifer pri podjetjih je prva naloga v časovnici.",
    "L'estensione richiesta mostra che difficilmente il fabbisogno industriale sarà coperto dalla sola produzione locale a terra: la pianificazione dovrà combinare generazione su coperture e aree dismesse con l'approvvigionamento da reti sovracomunali, in particolare il SoutH2 Corridor e le dorsali di trasporto.":
        "Potrebna razsežnost kaže, da industrijskih potreb težko pokrije zgolj lokalna proizvodnja na tleh: načrtovanje bo moralo združiti proizvodnjo na strehah in opuščenih zemljiščih z oskrbo iz nadobčinskih omrežij, zlasti iz koridorja SoutH2 Corridor in prenosnih hrbtenic.",
    "> **Le emissioni evitate sono calcolate nell'ipotesi peggiore**, cioè idrogeno prodotto con elettricità di rete non certificata: in quel caso ogni chilogrammo ne costa {a0} di CO2, più dell'idrogeno da metano. Il percorso B, se sviluppato, restituisce la quota effettivamente conforme ai criteri RFNBO e il bilancio va ricalcolato su quella.":
        "> **Preprečeni izpusti so izračunani po najslabši predpostavki**, torej za vodik, proizveden z nepotrjeno elektriko iz omrežja: v tem primeru vsak kilogram stane {a0} CO2, več kot vodik iz zemeljskega plina. Pot B, če se razvije, poda delež, ki je dejansko skladen z merili RFNBO, in bilanco je treba preračunati na njem.",
    "Il volume si colloca fra le {a0} e le {a1} t/anno: **una fascia intermedia**, in cui un progetto autonomo resta fragile ma l'aggregazione con utenze di Comuni limitrofi, o con il traffico di transito, può portare rapidamente il bacino sopra la soglia di sostenibilità. È la situazione in cui la cooperazione sovracomunale produce il maggior beneficio marginale.":
        "Količina se umešča med {a0} in {a1} t/leto: **vmesni pas**, v katerem samostojen projekt ostaja krhek, povezovanje z odjemalci sosednjih občin ali s tranzitnim prometom pa lahko bazen hitro dvigne nad prag vzdržnosti. To je položaj, v katerem medobčinsko sodelovanje prinese največjo mejno korist.",
    "Simulazione non effettuata":
        "Simulacija ni bila izvedena",
    "nessun impianto esistente né dimensionato":
        "nobene obstoječe ali dimenzionirane naprave",
    "nessuna stazione esistente né dimensionata":
        "nobene obstoječe ali dimenzionirane postaje",
    "Non emergono attività di competenza esclusivamente comunale: le informazioni raccolte non sono sufficienti a individuarle. È il segnale che i questionari sui consumi e sulle flotte vanno completati prima di procedere.":
        "Dejavnosti v izključno občinski pristojnosti se ne pokažejo: zbrani podatki ne zadoščajo za njihovo opredelitev. To je znamenje, da je treba vprašalnika o porabi in o voznih parkih dopolniti pred nadaljevanjem.",
    "Nessuna delle analisi svolte ha prodotto un importo: i moduli che dimensionano l'impianto di produzione e la stazione di rifornimento non risultano compilati, e il differenziale sulla flotta non è stato calcolato. Questa sezione non può quindi ripartire costi fra soggetti: indica dove cercare le risorse e come scaglionare la spesa, perché sono informazioni utili anche prima di conoscere le cifre.":
        "Nobena od opravljenih analiz ni dala zneska: moduli, ki dimenzionirajo proizvodno napravo in polnilno postajo, niso izpolnjeni, razlika pri voznem parku pa ni izračunana. Ta razdelek zato ne more razporediti stroškov med subjekte: navaja, kje iskati sredstva in kako razporediti izdatek, saj sta to koristni informaciji tudi pred poznavanjem zneskov.",
    "Il primo importo da determinare è quello dello studio di fattibilità, che è anche la sola spesa certa di questo piano nel primo biennio.":
        "Prvi znesek, ki ga je treba določiti, je znesek študije izvedljivosti, ki je tudi edini zanesljivi izdatek tega načrta v prvem dvoletju.",
    "La valutazione di sostenibilità economica e climatica richiede i risultati dei moduli di calcolo: il costo livellato dell'idrogeno e il tempo di ritorno vengono dal tool 2.6, il prezzo di pareggio alla pompa dal tool 2.8, le emissioni evitate dai tool 2.2 e 2.4. Nessuno di questi risulta compilato per il Comune, quindi gli indicatori non sono calcolabili e non vengono stimati: una cifra inventata qui si ritroverebbe in una domanda di finanziamento.":
        "Presoja gospodarske in podnebne vzdržnosti terja izide računskih modulov: izravnani strošek vodika in doba vračila izhajata iz orodja 2.6, prag donosnosti na polnilnici iz orodja 2.8, preprečeni izpusti pa iz orodij 2.2 in 2.4. Nobeno od teh za občino ni izpolnjeno, zato kazalnikov ni mogoče izračunati in se jih ne ocenjuje: izmišljena številka bi se na tem mestu znašla v vlogi za financiranje.",
    "Resta valido, e indipendente dai dati, il quadro degli obiettivi di lungo periodo con cui il piano deve risultare coerente.":
        "Veljaven in od podatkov neodvisen ostaja okvir dolgoročnih ciljev, s katerimi mora biti načrt skladen.",
    "## Percorsi aperti dal profilo ma non ancora documentati":
        "## Poti, ki jih profil odpira, a še niso dokumentirane",
    "Il profilo strategico assegnato al Comune apre ":
        "Strateški profil, dodeljen občini, odpira ",
    ", ma i questionari che li alimentano non risultano compilati. Le sezioni corrispondenti non sono state generate: un capitolo con il titolo e senza numeri non aiuterebbe a decidere.":
        ", vprašalniki, ki jih napajajo, pa niso izpolnjeni. Ustrezni razdelki niso bili izdelani: poglavje z naslovom in brez številk pri odločanju ne bi pomagalo.",
    "È il primo adempimento del cronoprogramma: senza questi dati il piano d'azione resta dimensionato su una parte sola del territorio.":
        "To je prva naloga v časovnici: brez teh podatkov akcijski načrt ostane dimenzioniran le na en del območja.",
    "**Il territorio potrebbe produrre circa {a0} tonnellate di idrogeno all'anno, ma non risulta chi le comprerebbe.** È la configurazione più rischiosa: un impianto senza acquirente contrattualizzato lavora a carico parziale e il costo del chilogrammo sale in proporzione. Prima di qualunque decisione sull'impianto va completato il censimento della domanda.":
        "**Območje bi lahko proizvedlo približno {a0} ton vodika na leto, ni pa znano, kdo bi ga kupil.** To je najbolj tvegana sestava: naprava brez pogodbeno vezanega kupca dela pri delni obremenitvi in strošek kilograma sorazmerno naraste. Pred vsako odločitvijo o napravi je treba dokončati popis povpraševanja.",
    "Nessuna delle voci di investimento grava sul bilancio comunale. Ciò che il Comune mette non sono soldi, ma tre cose che un investitore privato non può procurarsi da sé: le **aree** su cui costruire, gli **atti** che autorizzano l'impianto, e i **tempi** certi con cui quegli atti vengono rilasciati. A queste si aggiunge la capacità di aggregare più utilizzatori, condizione che rende il progetto finanziabile. Il ruolo dell'Amministrazione resta pertanto determinante anche in assenza di un impegno finanziario diretto.":
        "Nobena od naložbenih postavk ne bremeni občinskega proračuna. Tisto, kar prispeva občina, ni denar, temveč tri stvari, ki si jih zasebni vlagatelj sam ne more priskrbeti: **zemljišča**, na katerih se gradi, **akte**, ki napravo dovolijo, in **zanesljive roke**, v katerih se ti akti izdajo. K temu se pridruži sposobnost združiti več odjemalcev, kar je pogoj, ki projekt naredi financirljiv. Vloga uprave zato ostaja odločilna tudi brez neposredne finančne obveznosti.",
    "Il questionario 2.1 non risulta compilato per questo Comune: lo screening del tessuto industriale non è stato svolto. **Non si può quindi affermare né che esista né che manchi** una domanda industriale sul territorio. È la prima verifica da fare, perché la domanda di processo è l'unica componente continua su tutto l'anno e quindi quella che determina la sostenibilità di qualunque impianto.":
        "Vprašalnik 2.1 za to občino ni izpolnjen: pregled industrijskega tkiva ni bil opravljen. **Zato ni mogoče trditi niti, da industrijsko povpraševanje na območju obstaja, niti, da ga ni.** To je prva preveritev, ki jo je treba opraviti, saj je procesno povpraševanje edina sestavina, ki je stalna skozi vse leto, in zato tista, ki odloča o vzdržnosti vsake naprave.",
    "Per questo Comune non è stato quantificato alcun fabbisogno di idrogeno. L'analisi dei percorsi resta parziale finché i questionari sulla domanda industriale e sulle flotte non vengono completati: senza un volume, nessuna delle valutazioni successive su produzione e logistica può essere dimensionata.":
        "Za to občino ni ovrednotena nobena potreba po vodiku. Analiza poti ostaja delna, dokler nista izpolnjena vprašalnika o industrijskem povpraševanju in o voznih parkih: brez količine ni mogoče dimenzionirati nobene nadaljnje presoje o proizvodnji in logistiki.",
    "Simulazione effettuata, costo non disponibile":
        "Simulacija izvedena, strošek ni na voljo",
    " Nessuna voce di questo quadro grava direttamente sul bilancio comunale: il contributo dell'ente è in aree, atti e tempi.":
        " Nobena postavka tega okvira ne bremeni neposredno občinskega proračuna: prispevek občine so zemljišča, akti in roki.",
    "**Questo piano è, per ora, un inquadramento.** Dai dati raccolti non risulta né una domanda di idrogeno quantificata né una capacità di produzione dimensionata, quindi nessuna delle valutazioni economiche può essere svolta. Non significa che l'idrogeno non serva: significa che non lo sappiamo ancora, e le pagine che seguono dicono quali verifiche lo stabilirebbero. È un risultato utile: evita di avviare uno studio di fattibilità su un'ipotesi che potrebbe non reggere.":
        "**Ta načrt je zaenkrat umestitev.** Iz zbranih podatkov ne izhaja niti ovrednoteno povpraševanje po vodiku niti dimenzionirana proizvodna zmogljivost, zato ni mogoče opraviti nobene gospodarske presoje. To ne pomeni, da vodik ni potreben: pomeni, da tega še ne vemo, strani, ki sledijo, pa povedo, katere preveritve bi to ugotovile. To je koristen izid: prepreči začetek študije izvedljivosti na predpostavki, ki morda ne vzdrži.",
    "**La produzione ipotizzata eccede la domanda locale** di circa {a0} tonnellate all'anno. L'eccedenza va trattata come un rischio: serve un acquirente esterno contrattualizzato prima della costruzione, oppure l'impianto va ridimensionato.":
        "**Predvidena proizvodnja presega lokalno povpraševanje** za približno {a0} ton na leto. Presežek je treba obravnavati kot tveganje: potreben je pogodbeno vezan zunanji kupec pred gradnjo, sicer je napravo treba zmanjšati.",
    "L'impianto occuperebbe circa il {a0}% delle aree idonee censite: una quota rilevante, che impone di valutare il consumo di suolo rispetto agli altri usi possibili prima di procedere.":
        "Naprava bi zasedla približno {a0} % popisanih primernih območij: to je znaten delež, ki terja presojo rabe zemljišč v primerjavi z drugimi mogočimi rabami pred nadaljevanjem.",
    "Domanda pubblica e privata si equivalgono: la configurazione più adatta è un accordo di programma che vincoli entrambe le componenti prima dell'investimento infrastrutturale.":
        "Javno in zasebno povpraševanje sta izenačena: najprimernejša sestava je programski dogovor, ki obe sestavini zaveže pred infrastrukturno naložbo.",
    "La produzione simulata eccede la domanda locale di **{a0} tonnellate all'anno**. L'eccedenza va trattata come un rischio: un impianto che produce più di quanto il territorio consuma ha bisogno di un acquirente esterno contrattualizzato prima della costruzione, altrimenti lavora a carico parziale e il costo del chilogrammo sale in proporzione.":
        "Simulirana proizvodnja presega lokalno povpraševanje za **{a0} ton na leto**. Presežek je treba obravnavati kot tveganje: naprava, ki proizvede več, kot območje porabi, potrebuje pogodbeno vezanega zunanjega kupca pred gradnjo, sicer dela pri delni obremenitvi in strošek kilograma sorazmerno naraste.",
    "### Bilancio della domanda":
        "### Bilanca povpraševanja",
    "### Stato delle infrastrutture e lacune da colmare":
        "### Stanje infrastrukture in vrzeli, ki jih je treba zapolniti",
    "### Cronoprogramma di sviluppo":
        "### Časovnica razvoja",
    "### Attività di competenza comunale":
        "### Dejavnosti v občinski pristojnosti",
    "### Piano di investimento":
        "### Naložbeni načrt",
    "### Sostenibilità economica e impatto climatico":
        "### Gospodarska vzdržnost in podnebni vpliv",
    "### Informazioni da acquisire":
        "### Podatki, ki jih je treba pridobiti",
    "### Contributo dell'Amministrazione":
        "### Prispevek uprave",
    ". È la condizione che rende l'idrogeno una scelta fondata e non una preferenza, e va documentata negli atti: sarà la motivazione tecnica da allegare a qualunque richiesta di finanziamento.\n"
    "\n"
    "La conversione va programmata sul fine vita dei mezzi, non anticipata. Rottamare un veicolo ancora efficiente per accelerare la transizione produce più emissioni di quante ne eviti, perché la costruzione del mezzo sostitutivo pesa più dei consumi risparmiati nei pochi anni guadagnati.":
        ". To je pogoj, ki vodik naredi za utemeljeno izbiro in ne za preferenco, in ga je treba dokumentirati v aktih: to bo tehnična utemeljitev, ki jo je treba priložiti vsaki vlogi za financiranje.\n"
        "\n"
        "Predelavo je treba načrtovati ob koncu življenjske dobe vozil in je ne pospeševati. Razgradnja še brezhibnega vozila zaradi pospešitve prehoda povzroči več izpustov, kot jih prepreči, saj izdelava nadomestnega vozila tehta več kot poraba, prihranjena v nekaj pridobljenih letih.",
    "Calore ad alta temperatura":
        "Toplota pri visokih temperaturah",
    "Elettrificazione diretta":
        "Neposredna elektrifikacija",
    "Vetro cavo":
        "Votlo steklo",
    "fusione della miscela vetrificabile e condizionamento del vetro fuso":
        "taljenje steklarske mešanice in obdelava staljenega stekla",
    "calcinazione del carbonato di calcio in forno verticale o rotativo":
        "žganje kalcijevega karbonata v jaškovni ali rotacijski peči",
    "Consumo - la domanda locale traina la transizione":
        "Poraba - lokalno povpraševanje poganja prehod",
    "Produzione - il territorio può generare idrogeno rinnovabile":
        "Proizvodnja - območje lahko pridobiva obnovljivi vodik",
    "Transito - il Comune si colloca su direttrici logistiche rilevanti":
        "Tranzit - občina leži ob pomembnih logističnih smereh",
    "Altri parametri di produzione":
        "Drugi parametri proizvodnje",
    "Aziende idonee individuate":
        "Opredeljena primerna podjetja",
    "Veicoli analizzati":
        "Obravnavana vozila",
    "Esito prevalente dell'analisi":
        "Prevladujoči izid analize",
    "Differenziale di costo totale di possesso":
        "Razlika v skupnih stroških lastništva",
    "Depuratori o impianti di trattamento rifiuti":
        "Čistilne naprave ali obrati za obdelavo odpadkov",
    "Punti di immissione sulle aree a terra":
        "Vnosne točke na površinah na tleh",
    "Soluzione ottimale individuata":
        "Opredeljena najugodnejša rešitev",
    "Soluzione a minori emissioni":
        "Rešitev z najmanjšimi izpusti",
    "Rinnovabili già installate":
        "Že vgrajeni obnovljivi viri",
    "Distanza dalla cabina primaria":
        "Oddaljenost od razdelilne transformatorske postaje",
    "Capacità residua di rete":
        "Preostala zmogljivost omrežja",
    "Entro 5 km dalla dorsale":
        "V krogu 5 km od hrbtenice",
    "Zona di riferimento":
        "Referenčno območje",
    "Obiettivo di produzione":
        "Cilj proizvodnje",
    "Taglia dell'elettrolizzatore":
        "Velikost elektrolizerja",
    "Quota conforme RFNBO":
        "Delež, skladen z RFNBO",
    "Copertura del fabbisogno":
        "Pokritost potreb",
    "Coperture impegnate":
        "Zasedene strehe",
    "Capannoni impegnati":
        "Zasedene hale",
    "Traffico giornaliero medio di mezzi pesanti":
        "Povprečni dnevni promet težkih vozil",
    "Distanza dalla rete di trasporto gas":
        "Oddaljenost od prenosnega plinskega omrežja",
    "Configurazione impiantistica":
        "Zasnova naprav",
    "Capacità di erogazione":
        "Zmogljivost polnjenja",
    "Erogatori previsti":
        "Predvideni polnilniki",
    "Potenza di compressione":
        "Moč stiskanja",
    "Area minima richiesta":
        "Najmanjša potrebna površina",
    "Prezzo di pareggio alla pompa":
        "Prag donosnosti na polnilnici",
    "Adesione alla North Adriatic Hydrogen Valley":
        "Vključenost v North Adriatic Hydrogen Valley",
    "Disponibilità ad appalti congiunti":
        "Pripravljenost na skupna javna naročila",
    "il 2.5 (aree e potenziale rinnovabile)":
        "orodje 2.5 (površine in potencial obnovljivih virov)",
    "il 2.6 (dimensionamento della produzione)":
        "orodje 2.6 (dimenzioniranje proizvodnje)",
    "il 2.7 (vocazione al transito)":
        "orodje 2.7 (usmerjenost v tranzit)",
    "il 2.8 (progetto della stazione)":
        "orodje 2.8 (zasnova postaje)",
    "Infrastrutture di supporto":
        "Podporna infrastruktura",
    "Contesto territoriale":
        "Značilnosti območja",
    "dimensionamento della produzione":
        "dimenzioniranje proizvodnje",
    "vocazione al transito":
        "usmerjenost v tranzit",
    "progetto della stazione":
        "zasnova postaje",
    "Riduzione dei consumi ed elettrificazione diretta":
        "Zmanjšanje porabe in neposredna elektrifikacija",
    "Costituisce il primo livello della gerarchia di decarbonizzazione, in quanto l'energia non consumata non richiede né produzione né trasporto. Per un'Amministrazione comunale si traduce negli interventi sull'involucro degli edifici pubblici, sull'illuminazione e nell'installazione di pompe di calore dove il profilo termico lo consente.":
        "To je prva raven hierarhije razogljičenja, saj energija, ki se ne porabi, ne terja niti proizvodnje niti prevoza. Za občinsko upravo se to prevede v posege v ovoj javnih stavb, v razsvetljavo in v vgradnjo toplotnih črpalk tam, kjer toplotni profil to dopušča.",
    "Produzione rinnovabile sul territorio comunale":
        "Proizvodnja iz obnovljivih virov na občinskem območju",
    "Rappresenta la precondizione di qualunque percorso di decarbonizzazione e, per l'idrogeno rinnovabile, un requisito normativo: la direttiva RED III riconosce la qualifica RFNBO ai soli impianti di nuova realizzazione.":
        "To je predpogoj vsake poti razogljičenja, za obnovljivi vodik pa tudi normativna zahteva: direktiva RED III priznava status RFNBO zgolj novozgrajenim napravam.",
    "Impiego dell'idrogeno negli usi non elettrificabili":
        "Raba vodika v rabah, ki jih ni mogoče elektrificirati",
    "Riguarda la quota residua e tecnicamente più complessa della domanda energetica: i processi industriali ad alta temperatura e i mezzi pesanti non serviti dalla trazione elettrica a batteria.":
        "Zadeva preostali in tehnično najzahtevnejši del energetskih potreb: industrijske procese pri visokih temperaturah in težka vozila, ki jih baterijski električni pogon ne pokrije.",
    "Infrastrutturazione delle direttrici di transito":
        "Opremljanje tranzitnih smeri z infrastrukturo",
    "Interessa i Comuni collocati su assi di traffico rilevanti. La stazione di rifornimento non risponde a un fabbisogno interno, ma alla domanda generata dai flussi che attraversano il territorio.":
        "Zadeva občine ob pomembnih prometnih oseh. Polnilna postaja ne pokriva notranjih potreb, temveč povpraševanje, ki ga ustvarjajo tokovi skozi območje.",
    "Capacità amministrativa e tecnica dell'ente":
        "Upravna in tehnična zmogljivost občine",
    "Condizione trasversale agli obiettivi precedenti, che presuppongono personale formato, atti istruttori predisposti e previsioni coerenti negli strumenti di pianificazione.":
        "To je pogoj, ki je skupen prejšnjim ciljem, saj ti predpostavljajo usposobljene zaposlene, pripravljene upravne akte in usklajena določila v aktih načrtovanja.",
    "Inquadramento amministrativo":
        "Upravna umestitev",
    "Domanda industriale":
        "Industrijsko povpraševanje",
    "Fabbisogno di idrogeno del comparto":
        "Potrebe panoge po vodiku",
    "Fabbisogno di idrogeno della flotta":
        "Potrebe voznega parka po vodiku",
    "Aree e rete elettrica":
        "Površine in elektroenergetsko omrežje",
    "Punti di immissione dichiarati":
        "Navedene vnosne točke",
    "Potenza rinnovabile da installare":
        "Moč obnovljivih virov za postavitev",
    "Costo livellato dell'idrogeno":
        "Izravnani strošek vodika",
    "Emissioni evitate":
        "Preprečeni izpusti",
    "Investimento complessivo":
        "Skupna naložba",
    "Tempo di ritorno":
        "Doba vračila",
    "Flussi di traffico":
        "Prometni tokovi",
    "Fabbisogno termico":
        "Potrebe po toploti",
    "Superfici a terra disponibili":
        "Razpoložljive površine na tleh",
    "milioni di euro":
        "milijonov evrov",
    "Ufficio tecnico":
        "Tehnična služba",
    "CO2 evitata":
        "Preprečen CO2",
    "| Azienda | SKD 2008 | Processo | Valutazione | Fabbisogno |":
        "| Podjetje | SKD 2008 | Proces | Presoja | Potrebe |",
    "Esito prevalente":
        "Prevladujoči izid",
    "Fabbisogno di idrogeno":
        "Potrebe po vodiku",
    "Erogazione media richiesta":
        "Zahtevano povprečno polnjenje",
    "| Parametro | Valore |":
        "| Parameter | Vrednost |",
    "Elettrificazione diretta della flotta":
        "Neposredna elektrifikacija voznega parka",
    "Produzione dell'idrogeno equivalente":
        "Proizvodnja enakovredne količine vodika",
    "Rapporto fra le due":
        "Razmerje med potema",
    "Idrogeno necessario":
        "Potrebni vodik",
    "Soluzione economicamente ottimale":
        "Gospodarsko najugodnejša rešitev",
    "Domanda complessiva":
        "Skupno povpraševanje",
    "Erogazione media giornaliera":
        "Povprečno dnevno polnjenje",
    "Domanda rilevata (percorso A)":
        "Ugotovljeno povpraševanje (pot A)",
    "Produzione simulata (percorso B)":
        "Simulirana proizvodnja (pot B)",
    "Copertura della domanda":
        "Pokritost povpraševanja",
    "Punti di immissione sulle coperture":
        "Vnosne točke na strehah",
    "Erogazione media":
        "Povprečno polnjenje",
    "Energia rinnovabile non utilizzata":
        "Neizrabljena obnovljiva energija",
    "Transiti annui":
        "Letni tranziti",
    "Configurazione":
        "Zasnova",
    "Taglia":
        "Velikost",
    "Su base annua":
        "Na letni osnovi",
    "Punti di erogazione":
        "Polnilna mesta",
    "Approvvigionamento":
        "Oskrba",
    "Investimento per kg erogato all'anno":
        "Naložba na kilogram, oddan na leto",
    "Prezzo minimo alla pompa":
        "Najnižja cena na polnilnici",
    "A - Consumo":
        "A - Poraba",
    "B - Produzione":
        "B - Proizvodnja",
    "C - Transito":
        "C - Tranzit",
    "da confermare":
        "za potrditev",
    "Costo stimato {a0} Euro/kg":
        "Ocenjeni strošek {a0} EUR/kg",
    "Presente":
        "Prisotno",
    "Lacuna":
        "Vrzel",
    "Da realizzare":
        "Za izvedbo",
    "Titolare dell'impianto":
        "Lastnik naprave",
    "di cui connessioni elettriche":
        "od tega električne priključitve",
    "Comune":
        "Občina",
    "Costo di produzione dell'idrogeno":
        "Strošek proizvodnje vodika",
    "Bollette e contabilizzazione":
        "Računi in obračun porabe",
    "Annuale":
        "Letno",
    "Biennale":
        "Vsaki dve leti",
    "numero":
        "število",
    "Mensile":
        "Mesečno",
    "Gasolio sostituito":
        "Nadomeščeno dizelsko gorivo",
    "Calore utile richiesto":
        "Zahtevana koristna toplota",
    "Elettricità necessaria":
        "Potrebna elektrika",
    "Emissioni evitate se sostituisce idrogeno grigio":
        "Preprečeni izpusti, če nadomesti sivi vodik",
    "| Riferimento | Valore |":
        "| Postavka | Vrednost |",
    "| Grandezza | Valore |":
        "| Količina | Vrednost |",
    "nessuna":
        "nobene",
    "nessun impianto esistente; il percorso B ne ipotizza uno da {a0} t/anno":
        "nobene obstoječe naprave; pot B predvideva eno z {a0} t/leto",
    "Il patrimonio edilizio comunale richiede {a0} kWh termici all'anno. ":
        "Občinski stavbni fond terja {a0} kWh toplote na leto. ",
    "| Componente | Fabbisogno | Quota |":
        "| Sestavina | Potrebe | Delež |",
    "circa":
        "približno",
    "Equivalente in autobus urbani alimentabili":
        "Enakovredno v mestnih avtobusih, ki jih je mogoče napajati",
    "Emissioni evitate al netto della produzione":
        "Preprečeni izpusti, zmanjšani za proizvodnjo",
    "Percorso":
        "Pot",
    "da compilare":
        "izpolniti",
    " e ":
        " in ",
    "Feedstock chimico":
        "Kemijska surovina",
    "L'idrogeno entra come materia prima chimica, nella sintesi dell'ammoniaca o nell'idrotrattamento di raffineria: serve alla reazione, non al calore, e nessuna alternativa elettrica può sostituirlo.":
        "Vodik vstopa kot kemijska surovina, pri sintezi amoniaka ali pri hidroobdelavi v rafineriji: potreben je za reakcijo in ne za toploto, nadomestiti pa ga ne more nobena električna različica.",
    "Nella riduzione diretta del minerale di ferro l'idrogeno sostituisce il carbonio come agente riducente, lasciando acqua al posto della CO2: è la via principale per l'acciaio primario a zero emissioni.":
        "Pri neposredni redukciji železove rude vodik nadomešča ogljik kot redukcijsko sredstvo in namesto CO2 pušča vodo: to je glavna pot do primarnega jekla brez izpustov.",
    "I forni fusori del vetro lavorano in continuo attorno ai 1.500 °C: oltre una certa taglia l'elettrificazione totale è limitata dalla durata degli elettrodi e dalla densità di potenza.":
        "Talilne peči za steklo obratujejo neprekinjeno pri približno 1.500 °C: nad določeno velikostjo popolno elektrifikacijo omejujeta življenjska doba elektrod in gostota moči.",
    "La calcinazione di cemento, calce e refrattari può usare idrogeno, ma compete con biometano e combustibili solidi secondari; inoltre gran parte delle emissioni è di processo e non si elimina cambiando il solo combustibile.":
        "Pri žganju cementa, apna in ognjevzdržnih materialov je vodik mogoče uporabiti, a tekmuje z biometanom in trdnimi alternativnimi gorivi; poleg tega je velik del izpustov procesne narave in ne izgine z zamenjavo samega goriva.",
    "Trattamenti termici e rivestimenti metallici stanno fra i 500 e i 1.200 °C: forni a induzione o a resistenza sono spesso più efficienti, e l'idrogeno si giustifica dove serve un'atmosfera chimica specifica.":
        "Toplotne obdelave in kovinski premazi potekajo med 500 in 1.200 °C: indukcijske ali uporovne peči so pogosto učinkovitejše, vodik pa se upraviči tam, kjer je potrebna posebna kemijska atmosfera.",
    "Processo termico a media temperatura in un settore non prioritario: va verificato caso per caso, ma di norma l'elettrificazione diretta resta preferibile.":
        "Toplotni proces pri srednji temperaturi v panogi, ki ni prednostna: preveriti je treba za vsak primer posebej, praviloma pa ostaja neposredna elektrifikacija boljša.",
    "Lo steam cracking genera idrogeno come sottoprodotto: non è un fabbisogno da pianificare ed è escluso dalle quote RED III.":
        "Parno krekiranje ustvarja vodik kot stranski proizvod: to niso potrebe, ki bi jih bilo treba načrtovati, in so izvzete iz deležev RED III.",
    "Lo steam methane reforming produce idrogeno grigio: non è un consumatore da convertire, ma un impianto da sostituire con l'elettrolisi.":
        "Parni reforming metana daje sivi vodik: to ni odjemalec, ki bi ga bilo treba predelati, temveč naprava, ki jo je treba nadomestiti z elektrolizo.",
    "Qui l'idrogeno è un sottoprodotto industriale, spesso già recuperato in loco e non computabile ai fini delle quote RED III.":
        "Tu je vodik industrijski stranski proizvod, pogosto že predelan na kraju samem, in ga ni mogoče šteti v deleže RED III.",
    "Vapore, generazione elettrica, edilizia e data center richiedono calore a bassa temperatura o sola elettricità: bruciare idrogeno qui è uno spreco termodinamico.":
        "Para, proizvodnja elektrike, gradbeništvo in podatkovna središča terjajo toploto pri nizkih temperaturah ali zgolj elektriko: sežigati vodik tu je termodinamično zapravljanje.",
    "Codice non prioritario o processo a bassa temperatura facilmente elettrificabile.":
        "Šifra ni prednostna ali gre za proces pri nizki temperaturi, ki ga je mogoče zlahka elektrificirati.",
    "**Idoneo** - l'idrogeno entra nella reazione chimica: nessuna alternativa elettrica è possibile.":
        "**Primerno** - vodik vstopa v kemijsko reakcijo: nobena električna različica ni mogoča.",
    "**Idoneo** - il calore richiesto supera i limiti pratici dell'elettrificazione diretta.":
        "**Primerno** - zahtevana toplota presega praktične meje neposredne elektrifikacije.",
    "**Da verificare** - le temperature in gioco sono aggredibili anche per via elettrica: l'idrogeno va giustificato caso per caso.":
        "**Za preveritev** - temperature, za katere gre, je mogoče doseči tudi po električni poti: vodik je treba upravičiti za vsak primer posebej.",
    "**Non prioritario** - il fabbisogno termico è a bassa temperatura, dove pompe di calore e resistenze sono nettamente più efficienti.":
        "**Ni prednostno** - potrebe po toploti so pri nizki temperaturi, kjer so toplotne črpalke in grelni upori občutno učinkovitejši.",
    "Siderurgia primaria":
        "Primarna jeklarska industrija",
    "riduzione del minerale di ferro; l'idrogeno sostituisce il carbone come agente riducente nel processo DRI":
        "redukcija železove rude; vodik nadomešča premog kot redukcijsko sredstvo v procesu DRI",
    "Tubi e profilati in acciaio":
        "Jeklene cevi in profili",
    "riscaldo dei semilavorati e trattamenti termici in forno":
        "ogrevanje polizdelkov in toplotne obdelave v peči",
    "Prima trasformazione dell'acciaio":
        "Prva predelava jekla",
    "ricottura e zincatura a caldo, con forni a fiamma diretta":
        "žarjenje in vroče cinkanje v pečeh z neposrednim plamenom",
    "Produzione di alluminio":
        "Proizvodnja aluminija",
    "fusione e mantenimento del bagno metallico":
        "taljenje in vzdrževanje kovinske taline",
    "Metallurgia dei metalli non ferrosi":
        "Metalurgija neželeznih kovin",
    "fusione e affinazione di rame, piombo, zinco e leghe":
        "taljenje in rafinacija bakra, svinca, cinka in zlitin",
    "fusione di ghisa, acciaio o leghe leggere in forno":
        "taljenje litine, jekla ali lahkih zlitin v peči",
    "Raffinazione del petrolio":
        "Rafinacija nafte",
    "idrotrattamento e desolforazione, dove l'idrogeno è reagente di processo":
        "hidroobdelava in razžveplanje, kjer je vodik procesni reagent",
    "Gas industriali":
        "Industrijski plini",
    "produzione e liquefazione di gas tecnici, fra cui l'idrogeno stesso":
        "proizvodnja in utekočinjanje tehničnih plinov, med njimi vodika samega",
    "Fertilizzanti e composti azotati":
        "Gnojila in dušikove spojine",
    "sintesi dell'ammoniaca: l'idrogeno è il reagente principale del processo Haber-Bosch":
        "sinteza amoniaka: vodik je glavni reagent postopka Haber-Bosch",
    "Chimica organica di base":
        "Osnovna organska kemija",
    "sintesi di metanolo e intermedi organici a partire da gas di sintesi":
        "sinteza metanola in organskih vmesnih snovi iz sinteznega plina",
    "Chimica di base":
        "Osnovna kemija",
    "processi di sintesi che impiegano idrogeno come reagente o come vettore termico":
        "sintezni procesi, ki vodik uporabljajo kot reagent ali kot nosilec toplote",
    "Altri prodotti chimici":
        "Drugi kemični izdelki",
    "idrogenazione di oli e grassi e sintesi di specialità chimiche":
        "hidrogeniranje olj in maščob ter sinteza kemijskih specialitet",
    "idrogenazione catalitica nella sintesi di principi attivi":
        "katalitsko hidrogeniranje pri sintezi učinkovin",
    "Vetro piano":
        "Ravno steklo",
    "forno fusorio a bacino in esercizio continuo":
        "bazenska talilna peč v neprekinjenem obratovanju",
    "Industria del vetro":
        "Steklarska industrija",
    "fusione in forno con fiamma diretta sul bagno di vetro":
        "taljenje v peči z neposrednim plamenom na stekleni talini",
    "Materiali refrattari":
        "Ognjevzdržni materiali",
    "cottura di prodotti refrattari in forno a tunnel":
        "žganje ognjevzdržnih izdelkov v tunelski peči",
    "Laterizi e materiali per l'edilizia":
        "Opeka in gradbeni materiali",
    "essiccazione e cottura di laterizi in forno continuo":
        "sušenje in žganje opeke v neprekinjeni peči",
    "cottura di prodotti ceramici e smaltatura":
        "žganje keramičnih izdelkov in glaziranje",
    "calcinazione del clinker in forno rotativo; resta la quota di CO2 di processo, che l'idrogeno non elimina":
        "žganje klinkerja v rotacijski peči; ostane delež procesnega CO2, ki ga vodik ne odpravi",
    "produzione di vapore di processo e essiccazione del foglio":
        "proizvodnja procesne pare in sušenje papirnega traku",
    "Articoli di carta e cartone":
        "Izdelki iz papirja in kartona",
    "essiccazione e trasformazione, con calore a media temperatura":
        "sušenje in predelava, s toploto pri srednji temperaturi",
    "Industria tessile":
        "Tekstilna industrija",
    "tintura, finissaggio e essiccazione con vapore":
        "barvanje, plemenitenje in sušenje s paro",
    "Industria del legno":
        "Lesna industrija",
    "essiccazione del legname in cella":
        "sušenje lesa v sušilnici",
    "Industria alimentare":
        "Živilska industrija",
    "cottura, pastorizzazione ed essiccazione":
        "kuhanje, pasterizacija in sušenje",
    "Industria delle bevande":
        "Industrija pijač",
    "processi di cottura e sterilizzazione":
        "procesi kuhanja in sterilizacije",
    "Trattamento e rivestimento dei metalli":
        "Obdelava in prevleke kovin",
    "trattamenti termici in atmosfera controllata, dove l'idrogeno è già impiegato come gas di processo":
        "toplotne obdelave v nadzorovani atmosferi, kjer se vodik že uporablja kot procesni plin",
    "Prodotti in metallo":
        "Kovinski izdelki",
    "lavorazioni meccaniche con fabbisogno termico limitato":
        "strojna obdelava z omejenimi potrebami po toploti",
    "Fabbricazione di macchinari":
        "Proizvodnja strojev",
    "Gomma e materie plastiche":
        "Guma in plastika",
    "estrusione e stampaggio con riscaldamento elettrico prevalente":
        "iztiskanje in brizganje s pretežno električnim ogrevanjem",
    "Trasporto merci su strada":
        "Cestni tovorni prevoz",
    "trazione di mezzi pesanti su lunga percorrenza":
        "pogon težkih vozil na dolgih razdaljah",
    "movimentazione con carrelli elevatori a ciclo continuo":
        "manipulacija z viličarji v neprekinjenem obratovanju",
    "Fornitura di energia":
        "Oskrba z energijo",
    "generazione elettrica di bilanciamento e accumulo stagionale":
        "izravnalna proizvodnja elektrike in sezonsko hranjenje",
    "Trattamento dei rifiuti":
        "Ravnanje z odpadki",
    "termovalorizzazione e trattamento con recupero energetico":
        "sežig z energetsko izrabo in obdelava z izrabo energije",
    "Percorso A - Domanda di idrogeno":
        "Pot A - Povpraševanje po vodiku",
    "mln Euro":
        "mio EUR",
    "Aziende individuate":
        "Opredeljena podjetja",
    "Fabbisogno H2 del comparto produttivo":
        "Potrebe proizvodne panoge po H2",
    "Alternativa elettrica a batteria praticabile":
        "Baterijska električna različica je izvedljiva",
    "Fabbisogno H2 della flotta":
        "Potrebe voznega parka po H2",
    "Fabbisogno elettrico equivalente":
        "Enakovredne potrebe po elektriki",
    "Energia richiesta dall'elettrolisi":
        "Energija, ki jo terja elektroliza",
    "Consumo per aerazione depuratori":
        "Poraba za prezračevanje čistilnih naprav",
    "Punti di immissione sulle coperture civili":
        "Vnosne točke na strehah stanovanjskih stavb",
    "Punti di immissione sulle coperture industriali":
        "Vnosne točke na industrijskih strehah",
    "Fabbisogno termico degli edifici":
        "Potrebe stavb po toploti",
    "Superficie agricola già occupata da impianti":
        "Kmetijska zemljišča, že zasedena z napravami",
    "Istanze in corso di istruttoria":
        "Vloge v postopku obravnave",
    "Progetti già autorizzati":
        "Že dovoljeni projekti",
    "Contenziosi o opposizioni in corso":
        "Odprti spori ali nasprotovanja",
    "Aree idonee complessive":
        "Skupna primerna območja",
    "Aree dismesse":
        "Opuščena zemljišča",
    "Modalità di simulazione":
        "Način simulacije",
    "Energia non utilizzabile":
        "Neuporabna energija",
    "Costo delle connessioni":
        "Strošek priključitev",
    "Costo livellato dell'idrogeno (LCOH)":
        "Izravnani strošek vodika (LCOH)",
    "Suolo agricolo impegnato":
        "Zasedena kmetijska zemljišča",
    "Punteggio flussi di traffico":
        "Točke za prometne tokove",
    "Punteggio infrastrutture":
        "Točke za infrastrukturo",
    "Punteggio contesto":
        "Točke za značilnosti območja",
    "Punteggio di governance":
        "Točke za upravljanje",
    "Aree compatibili con rifornimento a 700 bar":
        "Območja, združljiva s polnjenjem pri 700 barih",
    "Taglia della stazione":
        "Velikost postaje",
    "Strategia di approvvigionamento":
        "Strategija oskrbe",
    "Orizzonte temporale":
        "Časovno obzorje",
    "Quota di veicoli a celle a combustibile":
        "Delež vozil na gorivne celice",
    "Hydrogen Valley già finanziata nell'area":
        "Hydrogen Valley, že financirana na območju",
    "Superfici di proprietà pubblica":
        "Površine v javni lasti",
    "Fotovoltaico a terra già installato":
        "Že vgrajena sončna elektrarna na tleh",
    "Fonti programmabili in esercizio":
        "Vodljivi viri v obratovanju",
    "Aree con ventosità adeguata":
        "Območja z ustrezno vetrovnostjo",
    "Interesse ai mercati di dispacciamento":
        "Zanimanje za izravnalne trge",
    "Sinergia con distretti Hard-to-Abate":
        "Sinergija z območji Hard-to-Abate",
    "Idrogeno negli strumenti di pianificazione":
        "Vodik v aktih načrtovanja",
    "il 2.1 (industria Hard-to-Abate)":
        "orodje 2.1 (industrija Hard-to-Abate)",
    "il 2.4 (fabbisogno termico)":
        "orodje 2.4 (potrebe po toploti)",
    "Non per i Comuni":
        "Ni za občine",
    "Edifici pubblici ed efficienza":
        "Javne stavbe in učinkovitost",
    "Rinnovabili e comunità energetiche":
        "Obnovljivi viri in energetske skupnosti",
    "censimento delle utenze industriali":
        "popis industrijskih odjemalcev",
    "flotte e costo totale di possesso":
        "vozni parki in skupni stroški lastništva",
    "fabbisogno termico degli edifici":
        "potrebe stavb po toploti",
    "superfici e potenziale rinnovabile":
        "površine in potencial obnovljivih virov",
    "edifici comunali":
        "občinske stavbe",
    "illuminazione pubblica":
        "javna razsvetljava",
    "trasporto privato e commerciale":
        "zasebni in gospodarski promet",
    "parco auto comunale":
        "občinski vozni park",
    "trasporto pubblico":
        "javni potniški promet",
    "> Il contesto normativo, il metodo di analisi, le tappe di verifica, le criticità ricorrenti e le schede degli strumenti di finanziamento sono raccolti nella **{a0}**, documento comune a tutti i Comuni del progetto e aggiornato separatamente. Il presente piano riporta i soli contenuti riferiti a questo Comune.":
        "> Zakonodajni okvir, metoda analize, mejniki preverjanja, ponavljajoče se ovire in pregled virov financiranja so zbrani v dokumentu **{a0}**, ki je skupen vsem občinam v projektu in se posodablja posebej. Ta načrt vsebuje le vsebine, ki se nanašajo na to občino.",
    "Domanda potenziale di idrogeno":
        "Potencialno povpraševanje po vodiku",
    "Produzione locale ipotizzata":
        "Predvidena lokalna proizvodnja",
    ", su {a0} t/anno potenziali":
        ", od {a0} t/leto potencialnih",
    ", a fronte di {a0} mezzi pesanti al giorno":
        ", ob {a0} težkih vozilih na dan",
    "mezzi":
        "vozil",
    "il percorso {a0}":
        "pot {a0}",
    "profilo strategico":
        "strateški profil",
    "| Voce | Valore |":
        "| Postavka | Vrednost |",
    "Metano sostituito, a pari energia utile":
        "Nadomeščeni zemeljski plin, pri enaki koristni energiji",
    "| Tipologia | Superficie | Quota |":
        "| Vrsta | Površina | Delež |",
    "| Componente | Taglia |":
        "| Sestavina | Velikost |",
    "dorsale di trasporto a {a0} km; ":
        "prenosna hrbtenica na {a0} km; ",
    ": la soluzione individuata è {a0}":
        ": opredeljena rešitev je {a0}",
    "| Componente | Importo |":
        "| Sestavina | Znesek |",
    "| Voce | Esito |":
        "| Postavka | Izid |",
    "| Indicatore | Valore |":
        "| Kazalnik | Vrednost |",
    "# In sintesi":
        "# Povzetek",
    "## I numeri":
        "## Številke",
    "Nucleare":
        "Jedrska energija",
    "Carbone / lignite":
        "Premog / lignit",
    "Gas naturale, GNL, GPL":
        "Zemeljski plin, UZP, UNP",
    "Petrolio (benzina, gasolio)":
        "Nafta (bencin, dizel)",
    "Rifiuti":
        "Odpadki",
    "Altro":
        "Drugo",
    "Biocombustibili":
        "Biogoriva",
    "Idroelettrico":
        "Hidroenergija",
    "Eolico":
        "Vetrna energija",
    "Solare fotovoltaico":
        "Sončna fotovoltaika",
    "Biomasse legnose":
        "Lesna biomasa",
    "Teleriscaldamento":
        "Daljinsko ogrevanje",
    "Energia elettrica":
        "Električna energija",
    "Perdite di conversione":
        "Izgube pri pretvorbi",
    "Edifici comunali":
        "Občinske stavbe",
    "Illuminazione pubblica":
        "Javna razsvetljava",
    "Residenziale":
        "Stanovanjski sektor",
    "Terziario":
        "Storitvene dejavnosti",
    "Industria":
        "Industrija",
    "Agricoltura":
        "Kmetijstvo",
    "Trasporto privato e commerciale":
        "Zasebni in gospodarski promet",
    "Parco auto comunale":
        "Občinski vozni park",
    "Trasporto pubblico":
        "Javni prevoz",
    "Bilancio energetico di {a0} ({a1}/anno)":
        "Energetska bilanca občine {a0} ({a1}/leto)",
    "La soluzione più conveniente coincide con quella a minori emissioni: non vi è alcun conflitto fra sostenibilità economica e obiettivo ambientale, e la decisione non richiede compromessi.":
        "Gospodarsko najugodnejša rešitev sovpada s tisto z najmanjšimi izpusti: med ekonomsko vzdržnostjo in okoljskim ciljem ni nasprotja, odločitev pa ne terja kompromisov.",
    "La presenza di {a0} MW di fonti programmabili — idroelettrico, biomasse, recupero energetico — è una risorsa che il fotovoltaico da solo non offre: producono anche di notte e in inverno, quindi alzano le ore di funzionamento dell'elettrolizzatore e abbassano il costo dell'idrogeno. Vanno considerate nella simulazione del percorso B, caricandone il profilo orario reale.":
        "Razpoložljivih {a0} MW vodljivih virov — hidroenergija, biomasa, energetska izraba — je vir, ki ga sončna elektrarna sama ne ponuja: proizvajajo tudi ponoči in pozimi, zato zvišujejo število obratovalnih ur elektrolizerja in znižujejo strošek vodika. Upoštevati jih je treba v simulaciji poti B, tako da se vnese njihov dejanski urni profil.",
    "Il costo, intorno a Euro {a0} al chilogrammo, si colloca nella fascia intermedia. Il progetto regge se assistito da un contributo in conto capitale che riduca il peso dell'ammortamento, oppure se l'idrogeno viene venduto a utilizzatori che ne hanno un obbligo normativo e per i quali l'alternativa è una sanzione, non un combustibile più economico.":
        "Strošek okrog {a0} EUR na kilogram se uvršča v srednji pas. Projekt vzdrži, če ga podpre nepovratno sredstvo za naložbo, ki zmanjša breme amortizacije, ali če se vodik prodaja odjemalcem, ki imajo zakonsko obveznost in za katere je alternativa kazen in ne cenejše gorivo.",
    "L'impianto richiede {a0} ettari a terra, più di quanti ne risultino disponibili dal questionario 2.5. La configurazione non è realizzabile così com'è: va ridotta la quota a terra a favore delle coperture, oppure esteso il perimetro oltre i confini comunali.":
        "Naprava terja {a0} hektarjev na tleh, več, kot jih je na voljo po vprašalniku 2.5. Zasnova v tej obliki ni izvedljiva: zmanjšati je treba delež na tleh v korist streh ali razširiti obseg čez občinske meje.",
    "la presenza di hub merci entro cinque chilometri rende la domanda concentrata e contrattualizzabile":
        "navzočnost blagovnih vozlišč v krogu petih kilometrov naredi povpraševanje zgoščeno in pogodbeno vezljivo",
    "Capacità tecnica e capacità amministrativa sono allineate: il territorio e l'ente procedono allo stesso passo, che è la condizione in cui i progetti arrivano in fondo.":
        "Tehnična in upravna zmogljivost sta usklajeni: območje in uprava napredujeta enako hitro, kar je pogoj, pri katerem projekti pridejo do konca.",
    "È un valore **competitivo**: a queste condizioni un operatore di trasporto non paga la conversione più di quanto pagherebbe il diesel, e la scelta smette di dipendere dagli incentivi.":
        "To je **konkurenčna** vrednost: pri teh pogojih prevoznik za predelavo ne plača več, kot bi plačal za dizelsko gorivo, in izbira preneha biti odvisna od spodbud.",
    "## Il bilancio energetico":
        "## Energetska bilanca",
    "| Il bilancio in quattro numeri | |":
        "| Bilanca v štirih številkah | |",
    "Consumo finale totale":
        "Skupna končna poraba",
    "di cui elettrico":
        "od tega električna",
    "Autoproduzione locale":
        "Lastna lokalna proizvodnja",
    "| Energia primaria per la quota prelevata dalla rete | {a0} {a1}/anno |":
        "| Primarna energija za delež, prevzet iz omrežja | {a0} {a1}/leto |",
    "> Il diagramma è costruito con il mix elettrico nazionale {a0} e un fattore di energia primaria pari a {a1}. I consumi sono quelli dichiarati dal Comune.":
        "> Diagram je izdelan z {a0} nacionalnim mešanim virom elektrike in s faktorjem primarne energije {a1}. Poraba je tista, ki jo je sporočila občina.",
    "sloveno":
        "slovenskim",
    "**L'elettricità è {a0} dei consumi finali.** Tutto il resto sono molecole: gas e gasolio per il riscaldamento, benzina e gasolio nei trasporti, legna nel residenziale. È la proporzione da cui parte qualunque ragionamento sulla decarbonizzazione, perché dice quanto lavoro resta da fare fuori dalla presa di corrente.":
        "**Elektrika pomeni {a0} končne porabe.** Vse drugo so molekule: plin in kurilno olje za ogrevanje, bencin in dizelsko gorivo v prometu, les v stanovanjskem sektorju. To je razmerje, iz katerega izhaja vsako razmišljanje o razogljičenju, saj pove, koliko dela ostane zunaj električne vtičnice.",
    "**Il settore più pesante è il {a0}**, con {a1} {a2} all'anno, {a3} del totale. È lì che un intervento sposta qualcosa; altrove si ottengono risultati che non si vedono nel bilancio.":
        "**Najtežji sektor je {a0}** z {a1} {a2} na leto, kar je {a3} celote. Tam ukrep nekaj premakne; drugje se dosežejo izidi, ki se v bilanci ne poznajo.",
    "**Per {a0} {a1} elettrici consumati ne servono {a2} di energia primaria.** Il divario è la conversione in centrale e il trasporto: ogni kilowattora elettrico ne è già costato più di due a monte. È la ragione per cui l'efficienza vale più della sostituzione di una fonte con un'altra.":
        "**Za {a0} {a1} porabljene elektrike jih je potrebnih {a2} primarne energije.** Razkorak sta pretvorba v elektrarni in prenos: vsaka kilovatna ura elektrike je zgoraj stala že več kot dve. To je razlog, zakaj učinkovitost zaleže več kot zamenjava enega vira z drugim.",
    ", di cui {a0} MW programmabili, utilizzabili anche nelle ore senza sole":
        ", od tega {a0} MW vodljivih, uporabnih tudi v urah brez sonca",
    "distanza compatibile con un allacciamento futuro":
        "razdalja, združljiva s prihodnjo priključitvijo",
    "Depuratore come sito di produzione":
        "Čistilna naprava kot lokacija proizvodnje",
    "Il depuratore comunale può ospitare la produzione di idrogeno: è l'unico impianto di proprietà pubblica che metta a disposizione insieme acqua di processo, un utilizzo diretto dell'ossigeno prodotto dall'elettrolisi e un impiego per il calore di scarto. Fra le attività qui elencate è la più innovativa, e richiede uno studio di fattibilità dedicato prima di entrare in un programma di spesa.":
        "Občinska čistilna naprava lahko gosti proizvodnjo vodika: je edina naprava v javni lasti, ki hkrati daje na voljo procesno vodo, neposredno rabo kisika iz elektrolize in izrabo odpadne toplote. Med tu navedenimi dejavnostmi je najbolj inovativna in pred uvrstitvijo v program izdatkov terja namensko študijo izvedljivosti.",
    "È un valore nella media degli interventi su settori difficili da abbattere. Va confrontato con quanto costerebbe evitare la stessa CO2 con altre misure sul territorio: se l'efficienza energetica degli edifici o l'elettrificazione della mobilità leggera costano meno, quelle vanno fatte prima.":
        "To je vrednost v povprečju ukrepov v panogah, ki jih je težko razogljičiti. Primerjati jo je treba s tem, koliko bi isti CO2 stalo preprečiti z drugimi ukrepi na območju: če energetska prenova stavb ali elektrifikacija lahke mobilnosti stane manj, je treba te izvesti prej.",
    "### Il depuratore come sito di produzione":
        "### Čistilna naprava kot lokacija proizvodnje",
    "### Che cosa dice": "### Kaj pove",
    "residenziale":
        "stanovanjski sektor",
    "terziario":
        "storitvene dejavnosti",
    "industria":
        "industrija",
    "agricoltura":
        "kmetijstvo",
    "Solare di {a0}":
        "Sončna energija občine {a0}",
    "**L'autoproduzione locale copre {a0} dei consumi elettrici.** È il punto di partenza per capire quanta rinnovabile nuova serve: per l'idrogeno, in più, la RED III riconosce solo gli impianti nuovi, quindi questa quota non entra nel conto.":
        "**Lastna lokalna proizvodnja pokrije {a0} porabe elektrike.** To je izhodišče za oceno, koliko novih obnovljivih virov je potrebnih: pri vodiku direktiva RED III priznava le nove naprave, zato ta delež v izračun ne šteje.",
    "Il depuratore può ospitare la produzione di idrogeno invece di consumarlo, per una ragione che nessun altro impianto comunale offre. L'elettrolisi genera otto chilogrammi di ossigeno puro per ogni chilogrammo di idrogeno, e l'ossigeno è il reagente che le vasche a fanghi attivi consumano: oggi lo si ottiene comprimendo aria, operazione che rappresenta la voce di consumo elettrico più alta dell'intero impianto, spesso oltre la metà del totale. Sostituire l'aria con ossigeno puro migliora inoltre la resa del processo biologico, perché aumenta la concentrazione disponibile ai batteri.\n"
    "\n"
    "La seconda sinergia è l'acqua. L'elettrolisi richiede acqua demineralizzata in quantità modeste — circa undici litri per chilogrammo di idrogeno — mentre un depuratore ne tratta ogni giorno migliaia di metri cubi e dispone già di prelievo, pompaggio e competenze per gestirli. Il prelievo dell'elettrolizzatore resta nell'ordine di un millesimo della portata trattata: una risorsa di fatto illimitata e senza costo aggiuntivo.\n"
    "\n"
    "La terza è il calore. Lo stack dissipa in calore circa un terzo dell'energia assorbita, disponibile a 55-60 °C: è la temperatura giusta per mantenere i digestori anaerobici in regime mesofilo, intorno ai 37 gradi. Recuperarlo evita di bruciare parte del biogas autoprodotto per riscaldare i fanghi, lasciandolo interamente disponibile per la trasformazione in biometano — che a sua volta può diventare idrogeno a basse emissioni senza passare dall'elettrolisi.\n"
    "\n"
    "Infine il profilo di carico. Un depuratore assorbe energia in modo pressoché costante tutto l'anno, senza le punte tipiche di altre utenze: accoppiato a un elettrolizzatore diventa un punto di flessibilità per la rete locale, capace di assorbire i surplus di produzione rinnovabile nei momenti in cui verrebbero altrimenti dispersi.":
        "Čistilna naprava lahko gosti proizvodnjo vodika, namesto da bi ga porabljala, in to iz razloga, ki ga nobena druga občinska naprava ne ponuja. Elektroliza da osem kilogramov čistega kisika na vsak kilogram vodika, kisik pa je prav reagent, ki ga porabljajo bazeni z aktivnim blatom: danes ga pridobivajo s stiskanjem zraka, kar je postavka z največjo porabo elektrike v celotni napravi, pogosto več kot polovica vse porabe. Zamenjava zraka s čistim kisikom poleg tega izboljša izkoristek biološkega procesa, saj poveča koncentracijo, ki je na voljo bakterijam.\n"
        "\n"
        "Druga sinergija je voda. Elektroliza terja demineralizirano vodo v skromnih količinah — približno enajst litrov na kilogram vodika — čistilna naprava pa jih vsak dan obdela na tisoče kubičnih metrov in že razpolaga z zajemom, črpanjem in znanjem za njihovo upravljanje. Odvzem elektrolizerja ostaja v velikostnem redu tisočinke obdelanega pretoka: vir, ki je tako rekoč neomejen in brez dodatnega stroška.\n"
        "\n"
        "Tretja je toplota. Sklad razprši v toploto približno tretjino prejete energije, in to pri 55-60 °C: to je prava temperatura za vzdrževanje anaerobnih gniliščnih reaktorjev v mezofilnem območju, okrog 37 stopinj. Njena izraba prepreči sežiganje dela lastnega bioplina za ogrevanje blata in ga v celoti pusti na voljo za pretvorbo v biometan — ta pa lahko postane nizkoogljični vodik, ne da bi šel skozi elektrolizo.\n"
        "\n"
        "Nazadnje profil obremenitve. Čistilna naprava prevzema energijo skoraj enakomerno skozi vse leto, brez konic, značilnih za druge odjemalce: povezana z elektrolizerjem postane točka prožnosti za lokalno omrežje, sposobna prevzeti presežke proizvodnje iz obnovljivih virov v trenutkih, ko bi se sicer razpršili.",
    "Governance e pianificazione":
        "Upravljanje in načrtovanje",
    "## Verifica intermedia di fattibilità ({a0})":
        "## Vmesno preverjanje izvedljivosti ({a0})",
    "Progettazione":
        "Načrtovanje",
    "Affidamento":
        "Oddaja naročila",
    "Realizzazione":
        "Izvedba",
    "# Monitoraggio e revisione":
        "# Spremljanje in revizija",
    "non rilevato":
        "ni ugotovljeno",
    "{a0} MW di capacità residua":
        "{a0} MW preostale zmogljivosti",
    "Fotovoltaico a terra":
        "Sončna elektrarna na tleh",
    "Flotte e mobilità":
        "Vozni parki in mobilnost",
    "volte":
        "krat",
    "di cui fonti programmabili":
        "od tega vodljivi viri",
    "La simulazione è stata condotta in modalità {a0}.":
        "Simulacija je bila izvedena v načinu {a0}.",
    "Impostazione":
        "Umestitev",
    "Conoscenza":
        "Spoznavanje",
    "Pianificazione":
        "Načrtovanje v aktih",
    "Prefattibilità":
        "Predizvedljivost",
    "Selezione":
        "Izbira",
    "Fattibilità":
        "Izvedljivost",
    "Finanziamento":
        "Financiranje",
    "Processi industriali (Tool 2.1)":
        "Industrijski procesi (orodje 2.1)",
    "Mobilità e flotte (Tool 2.2)":
        "Vozni parki in mobilnost (orodje 2.2)",
    "**Totale**":
        "**Skupaj**",
    "| ID | Azione | Entro | Impegno | Chi | Delegabile |":
        "| ID | Ukrep | Do | Obremenitev | Kdo | Mogoče oddati |",
    "| Orizzonte | Fase | Traguardo |":
        "| Obdobje | Faza | Cilj |",
    "Distribuzione":
        "Distribucija",
    "Stazione di rifornimento da {a0} kg/giorno":
        "Polnilna postaja z zmogljivostjo {a0} kg/dan",
    ", riferita all'orizzonte {a0}":
        ", z obzorjem {a0}",
    "Stoccaggio":
        "Skladiščenje",
    "Il dimensionamento è riferito all'orizzonte {a0}":
        "Dimenzioniranje se nanaša na obzorje {a0}",
    "| Questionario {a0} | |":
        "| Vprašalnik {a0} | |",
    "- **Questionario {a0}** \u2014 {a1}":
        "- **Vpra\u0161alnik {a0}** \u2014 {a1}",
    "Transito e logistica":
        "Tranzit in logistika",
    "Calce e gesso":
        "Apno in mavec",
    "Da classificare":
        "Za uvrstitev",
    "Marginale":
        "Obrobno",
    "Fonderie":
        "Livarne",
    "Farmaceutica":
        "Farmacevtska industrija",
    "Ceramica e porcellana":
        "Keramika in porcelan",
    "Cemento":
        "Cement",
    "Pasta-carta e cartiere":
        "Celuloza in papirnice",
    "assemblaggio e lavorazioni a freddo":
        "sestavljanje in hladna obdelava",
    "Magazzinaggio e logistica":
        "Skladiščenje in logistika",
    "Studi, diagnosi e progettazione":
        "Študije, pregledi in načrtovanje",
    "Percorso B - Offerta e produzione":
        "Pot B - Ponudba in proizvodnja",
    "Percorso C - Transito e rifornimento":
        "Pot C - Tranzit in polnjenje",
}
