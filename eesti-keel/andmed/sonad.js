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
    ["jalg-ra-tas","🚲","Sellega sõites väntad pedaale. Sõna algab silbiga „jalg“."]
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
