// Igal real on sõna, pilt ja tähendusvihje. Sidekriipsud märgivad silbipiire.
const vocabulary = {
  Loomad: [
    ["ka-la","🐟","Tal on uimed ja lõpused."],
    ["ka-ru","🐻","Ta on suur ja magab talveund."],
    ["jä-nes","🐇","Tal on pikad kõrvad ja lühike saba."],
    ["re-ba-ne","🦊","Tal on punakas kasukas ja kohev saba."],
    ["o-rav","🐿️","Ta hüppab oksalt oksale ja peidab pähkleid."],
    ["lib-li-kas","🦋","Tal on neli suurt värvilist tiiba."],
    ["me-si-la-ne","🐝","Ta kogub õitelt nektarit ja teeb mett."],
    ["ti-gu","🐌","Ta kannab oma koda seljas."],
    ["kass","🐈","Ta nurrub ja püüab hiiri."],
    ["koer","🐕","Ta haugub ja liputab saba."],
    ["lam-mas","🐑","Ta määgib ja annab villa."],
    ["ka-na","🐔","Ta kaagutab ja muneb."]
  ],
  Toit: [
    ["mu-na","🥚","Koore all on valge ja kollane osa."],
    ["õun","🍎","See punane vili kasvab puu otsas. Selle sees on seemned."],
    ["pirn","🍐","See vili on alt lai ja ülevalt kitsas."],
    ["por-gand","🥕","See oranž juurvili kasvab mullas."],
    ["to-mat","🍅","Seda punast vilja pannakse tihti salatisse."],
    ["ba-naan","🍌","See kollane vili on pikk ja kõver."],
    ["sid-run","🍋","See kollane vili on väga hapu."],
    ["maa-si-kas","🍓","Selle punase marja pinnal on väikesed täpikesed."]
  ],
  Kodu: [
    ["ma-ja","🏠","Sellel on katus, uks ja aknad."],
    ["raa-mat","📖","Selles on palju lehekülgi."],
    ["plii-ats","✏️","Sellega saab joonistada ja seda saab teritada."],
    ["kää-rid","✂️","Nendega saab paberit lõigata."],
    ["pall","⚽","Seda saab veeretada ja jalaga lüüa."],
    ["kell","⏰","See näitab aega."],
    ["kin-nas","🧤","See hoiab kätt soojas."],
    ["kleit","👗","Sellel rõival on ülaosa ja seelik kokku õmmeldud."]
  ],
  Loodus: [
    ["päi-ke","☀️","See annab meile valgust ja soojust."],
    ["pilv","☁️","Sellest võib sadada vihma."],
    ["lu-mi","❄️","Sellest saab talvel memme teha."],
    ["vihm","🌧️","See sajab taevast veepiiskadena."],
    ["puu","🌳","Sellel on tüvi ja oksad."],
    ["lill","🌷","Sellel on vars ja ilus õis."],
    ["leht","🍁","Sügisel langeb see puult maha."],
    ["ki-vi","🪨","See on kõva ja seda võib leida rannast."]
  ],
  Liiklus: [
    ["au-to","🚗","Sellel on tavaliselt neli ratast ja rool."],
    ["buss","🚌","See peatub bussipeatuses."],
    ["rong","🚂","See sõidab rööbastel."],
    ["laev","🚢","See sõidab merel ja peatub sadamas."],
    ["len-nuk","✈️","See tõuseb lennurajalt õhku."],
    ["jalg-ra-tas","🚲","Sellel on kaks ratast. Sellega sõites väntad pedaale."]
  ]
}
// Sõna, õige vastus ja kaks tähenduselt sobimatut valikut.
const opposites = [
 ["kuum","külm","märg","pikk"],["kõrge","madal","lai","kitsas"],["raske","kerge","kiire","värske"],
 ["pime","valge","kõva","ümar"],["kiire","aeglane","rõõmus","väike"],["pikk","lühike","pehme","külm"],
 ["märg","kuiv","vaikne","tühi"],["lai","kitsas","ümar","paks"],["puhas","must","kõrge","magus"],
 ["täis","tühi","soe","raske"],["kaugel","lähedal","üleval","väljas"],["enne","pärast","eile","koos"],
 ["kinni","lahti","siin","seal"],["üleval","all","ees","taga"],["julge","arg","aus","lahke"]
]
const similar = [
 ["rõõmus","lõbus","kurb","unine"],["ilus","kaunis","kiire","katki"],["kiiresti","ruttu","tasa","koos"],
 ["pisike","väike","suur","kare"],["kõndima","jalutama","magama","jooma"],["kõnelema","rääkima","kuulama","joonistama"],
 ["suur","hiiglaslik","õhuke","vaikne"],["maitsev","hõrk","kõva","külm"],["nutikas","taibukas","väsinud","pikk"],
 ["hõikama","hüüdma","joonistama","lugema"],["hirm","kartus","rõõm","julgus"],["vaikselt","tasa","kõvasti","kiiresti"],
 ["laps","mudilane","vanaisa","õpetaja"],["kodu","eluase","toit","aeg"],["kurb","õnnetu","tugev","kiire"]
]
const groups = [
 ["puuvili","õun","pirn","ploom","porgand"],["lind","vares","pääsuke","tihane","siil"],
 ["puu","kask","kuusk","mänd","tulp"],["värv","sinine","punane","roheline","kolmnurk"],
 ["nädalapäev","teisipäev","reede","pühapäev","juuli"],["aastaaeg","kevad","suvi","talv","mai"],
 ["riideese","särk","kleit","seelik","kahvel"],["mööbliese","tool","laud","voodi","õun"],
 ["tööriist","saag","haamer","kirves","maasikas"],["putukas","sipelgas","mesilane","liblikas","ämblik"],
 ["lill","roos","tulp","võilill","tamm"],["sõiduk","auto","rong","buss","sild"],
 ["kehaosa","käsi","jalg","nina","kinnas"],["loom","karu","orav","rebane","kask"],
 ["muusikariist","viiul","trumm","klaver","pliiats"]
]
const compounds = [
 ["lume","memm","Lumest tehtud kuju, millel on sageli porgandist nina."],
 ["vihma","vari","Seda hoiad vihma käes pea kohal."],
 ["raamatu","kogu","Sealt saad raamatuid laenata."],
 ["kooli","kott","Sellega viid õpikud kooli."],
 ["linnu","pesa","Seal kasvavad linnupojad."],
 ["hamba","hari","Sellega puhastad hambaid."],
 ["käe","kell","Seda kannad randmel, et vaadata aega."],
 ["sünni","päev","Sel päeval saad aasta vanemaks."],
 ["liiva","kast","Seal saad liivast losse ehitada."],
 ["õuna","puu","Selle okstel kasvavad õunad."],
 ["jalg","pall","Selles mängus lüüakse pall jalaga väravasse."],
 ["laste","aed","Seal käivad paljud lapsed enne kooli."],
 ["piima","klaas","Sellest jood piima."],
 ["metsa","tee","Seda mööda saad läbi metsa kõndida."],
 ["pildi","raam","See ümbritseb seinale riputatud pilti."]
]

// Sõna tähendus olukorras. Õige vastus on esimene.
const usage = {
  külm:["Mis on tavaliselt külm?","Jääkuubik","Põlev küünal","Keev vesi"],
  madal:["Milline takistus on kõige madalam?","Äärekivi","Kahe meetri kõrgune aed","Majasein"],
  kerge:["Mis on neist kõige kergem?","Üks sulg","Telliskivi","Jalgratas"],
  valge:["Millal on Eestis õues kõige valgem?","Suvel keskpäeval","Talvel südaööl","Talvel enne päikesetõusu"],
  aeglane:["Kes liigub neist kõige aeglasemalt?","Roomav tigu","Jooksev hobune","Lendav pääsuke"],
  lühike:["Kelle teekond kooli on kõige lühem?","Anu kõnnib kooli ühe minuti.","Mia kõnnib sama kiiresti kümme minutit.","Jüri kõnnib sama kiiresti pool tundi"],
  kuiv:["Millise rätikuga saad end kõige paremini kuivatada?","Päikese käes kuivanud rätikuga","Äsja vette kastetud rätikuga","Läbimärja rätikuga"],
  kitsas:["Milline tee on kõige kitsam?","Rada, kuhu mahub üks kõndija","Tee, kuhu mahub kaks autot kõrvuti","Tee, kuhu mahub kolm bussi kõrvuti"],
  must:["Millal on käed kõige mustemad?","Pärast mudas mängimist","Pärast seebiga pesemist","Pärast puhta rätikuga kuivatamist"],
  tühi:["Igas korvis olid ainult õunad. Kelle korv on nüüd tühi?","Mari võttis kõik õunad välja.","Jüri pani korvi pirni.","Kati jättis korvi ühe õuna."],
  lähedal:["Kes on koolile kõige lähemal?","Anu seisab kooli ukse ees.","Jüri on koolist kilomeetri kaugusel.","Mari on koolist kümne kilomeetri kaugusel."],
  pärast:["Mida teed pärast hammaste pesemist?","Loputan hambaharja.","Panen harjale hambapastat.","Võtan enne pesemist harja topsist."],
  lahti:["Millise ukse kaudu saab kohe sisse astuda?","Uks on pärani.","Uks on lukus.","Uks on naeltega kinni löödud."],
  all:["Raamat on laual. Kus on laud raamatu suhtes?","Raamatu all","Raamatu peal","Raamatu kõrval"],
  arg:["Kes käitub kartlikult?","Jänes peidab end ehmunult.","Koer tormab julgelt edasi.","Kass magab rahulikult."],
  lõbus:["Kellel on lõbus?","Lapsed naeravad nalja peale.","Lapsed nutavad kurbusest.","Lapsed magavad sügavalt."],
  kaunis:["Millise sõnaga kiidad pildi ilu?","Imeilus","Kandiline","Väike"],
  ruttu:["Kes tegutseb ruttu?","Mia kiirustab bussi peale.","Oskar jalutab aeglaselt.","Kati seisab paigal."],
  väike:["Mis on kõige väiksem?","Liivatera","Õun","Arbuus"],
  jalutama:["Kes läks jalutama?","Mia kõnnib rahulikult pargis.","Jüri ujub basseinis.","Anu sõidab rattaga."],
  rääkima:["Kes räägib?","Isa jutustab loo.","Ema kuulab vaikides.","Laps loeb mõttes."],
  hiiglaslik:["Mis on sipelga kõrval hiiglaslik?","Elevant","Liivatera","Mooniseeme"],
  hõrk:["Mida kiidame sõnaga „hõrk“?","Koogi maitset","Laua kõrgust","Taldriku kuju"],
  taibukas:["Kes näitas üles nutikust?","Anu leidis keerulisele ülesandele lahenduse.","Kati pani mütsi pähe.","Mari istus pingile."],
  hüüdma:["Kuidas annad endast eemal olevale sõbrale häälega märku?","Hüüan tema nime.","Sosistan vaikselt.","Lehvitan talle."],
  kartus:["Kes tunneb hirmu?","Laps kardab äikest.","Laps rõõmustab kingi üle.","Laps ootab põnevusega pidu."],
  tasa:["Kuidas räägid, et magaja ei ärkaks?","Sosistan.","Hüüan üle toa.","Räägin valju häälega."],
  mudilane:["Kes on mudilane?","Kolmeaastane laps","Keskkooliõpilane","Vanaisa"],
  eluase:["Mis võib olla pere eluase?","Korter","Koolikott","Jalgratas"],
  õnnetu:["Kes tunneb kurbust?","Mia igatseb oma kadunud koera.","Anu naerab nalja peale.","Jüri rõõmustab võidu üle."]
}
