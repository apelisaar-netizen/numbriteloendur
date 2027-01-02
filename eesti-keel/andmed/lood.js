// Alus, öeldis ja kohamäärus.
const sentences = [
 ["Kass","magab","diivanil"],["Koer","jookseb","õues"],["Laps","mängib","aias"],
 ["Pääsuke","lendab","taevas"],["Kala","ujub","järves"],["Orav","istub","oksal"],
 ["Konn","hüppab","rohus"],["Lapsed","laulavad","saalis"],["Linnud","sädistavad","puul"],
 ["Jänesed","hüppavad","aasal"],["Poisid","uisutavad","jääl"],["Tüdrukud","tantsivad","laval"],
 ["Liblikad","lendavad","heinamaal"],["Hobused","jooksevad","koplis"],["Pardid","ujuvad","tiigil"]
]
// Vigast tegusõna kasutatakse ainult mängus „Leia viga“.
const mistakes = ["magavad","jooksevad","mängivad","lendavad","ujuvad","istuvad","hüppavad",
 "laulab","sädistab","hüppab","uisutab","tantsib","lendab","jookseb","ujub"]
// Igas loos on kolm järjestikust sündmust. Küsimusele järgneb õige vastus.
const stories = [
 [["Mari korjas metsast mustikaid.","Kodus küpsetas ta marjadest piruka.","Õhtul pakkus Mari pirukat vanaemale."],
  ["Mida Mari metsast korjas?","Mustikaid","Maasikaid","Seeni"],["Kellele pakkus Mari pirukat?","Vanaemale","Vanaisale","Õele"]],
 [["Jüri pani lillepotti seemne.","Ta kastis mulda.","Nädala pärast tärkas väike taim."],
  ["Kuhu pani Jüri seemne?","Lillepotti","Peenrasse","Taskusse"],["Millal taim tärkas?","Nädala pärast","Samal päeval","Kuu pärast"]],
 [["Kati leidis rannast ilusa kivi.","Ta maalis kivile lepatriinu.","Kati kinkis kivi vennale."],
  ["Kust leidis Kati kivi?","Rannast","Metsast","Aiast"],["Mida sai vend kingiks?","Maalitud kivi","Pintsli","Mänguauto"]],
 [["Öösel sadas palju lund.","Hommikul ehitas Oskar lumememme.","Lõunaks sulas lumememm ära."],
  ["Millal sadas lund?","Öösel","Hommikul","Lõuna ajal"],["Mis juhtus lumememmega?","Ta sulas ära.","Ta läks tuppa.","Ta kasvas suuremaks."]],
 [["Liisa lõikas paberist tähe.","Ta värvis tähe kollaseks.","Seejärel riputas ta tähe aknale."],
  ["Millest tegi Liisa tähe?","Paberist","Savist","Puidust"],["Mis värvi täht aknal rippus?","Kollane","Punane","Sinine"]],
 [["Tõnu läks tiigi äärde.","Ta nägi tiigil kolme parti.","Kui koer haukus, lendasid pardid minema."],
  ["Kuhu Tõnu läks?","Tiigi äärde","Poodi","Kooli"],["Mitu parti nägi Tõnu tiigil?","Kolme","Kaht","Nelja"]],
 [["Ema tõi poest jahu.","Isa tegi jahust taina.","Sellest küpsetas ta kukleid."],
  ["Mida ema poest tõi?","Jahu","Leiba","Juustu"],["Kes küpsetas kukleid?","Isa","Ema","Vanaema"]],
 [["Triin laenas raamatukogust raamatu.","Ta luges raamatu läbi.","Siis viis ta selle raamatukokku tagasi."],
  ["Kust Triin raamatu laenas?","Raamatukogust","Sõbralt","Naabrilt"],["Mida tegi Triin enne raamatu tagastamist?","Luges selle läbi.","Müüs selle ära.","Pakkis selle kingituseks."]],
 [["Peeter läks jalgrattaga sõitma.","Teel hakkas vihma sadama.","Peeter otsis bussipeatuses vihma eest varju."],
  ["Millega läks Peeter sõitma?","Jalgrattaga","Autoga","Rongiga"],["Miks peatus Peeter bussipeatuses?","Ta tahtis vihma eest varju.","Ta ootas sõpra.","Ta tahtis bussiga koju sõita."]],
 [["Anu avas akna.","Tuppa lendas liblikas.","Varsti lendas liblikas tagasi aeda."],
  ["Mille Anu avas?","Akna","Ukse","Kapi"],["Kus oli liblikas loo lõpus?","Aias","Toas","Kapis"]]
]
const detectives = [
 ["Mul on neli jalga. Ma nurrun ja mulle meeldib hiiri püüda.","kass","koer","hiir"],
 ["Mul on pikk lont ja suured kõrvad.","elevant","jänes","karu"],
 ["Mul on okkad ja ma võin end kerra tõmmata.","siil","kuusk","madu"],
 ["Mul on kaks ratast, juhtraud ja pedaalid.","jalgratas","auto","rong"],
 ["Mind avatakse vihmaga. Mul on käepide ja ma kaitsen pead vihma eest.","vihmavari","müts","kummikud"],
 ["Mul on numbrid ja osutid. Näitan sulle aega.","kell","raamat","joonlaud"],
 ["Mul on tiivad ja suled. Ma ei lenda, kuid ujun hästi.","pingviin","liblikas","kala"],
 ["Mind pannakse jalga. Olen kummist ja minuga saab lombis kõndida.","kummik","kinnas","sokk"],
 ["Mul on neli jalga ja seljatugi. Minu peal saab istuda.","tool","laud","voodi"],
 ["Ma olen külm. Soojas toas muutun veeks.","jää","kivi","liiv"],
 ["Mul on pikad kõrvad. Hüppan ja söön meelsasti porgandit.","jänes","orav","kana"],
 ["Kasvan maa sees. Olen oranž ja mu pealsed on rohelised.","porgand","apelsin","kurk"],
 ["Mul on lehed ja kaaned. Mind saab lugeda.","raamat","puu","uks"],
 ["Mul on rööpad jalge all. Vean vaguneid.","vedur","buss","laev"],
 ["Olen kollane ja kõver. Enne söömist tuleb mind koorida.","banaan","õun","ploom"]
]
const examples = [
 ["Leia sõna, mis tähendab vastupidist.","suur ↔ väike"],
 ["Leia sõna, mis tähendab peaaegu sama.","tore ≈ vahva"],
 ["Mis ei ole loom?\nKoer, kass või pliiats?","Pliiats ei ole loom."],
 ["Milline täht on puudu?\n🐟  k□la","a → kala"],
 ["Vali tähed õiges järjekorras.\n🐟  a   k   a   l","k → a → l → a\nkala"],
 ["Pane silbid kokku.\n🐟  la   ka","ka + la → kala"],
 ["Leia sõna teine osa.\nKott, kuhu paned pliiatsid.","pliiatsi + kott → pliiatsikott"],
 ["Kes? Mida teeb? Kus?\nõues • mängib • Laps","Laps mängib õues."],
 ["Vali sõna, mis on vales vormis.\nKoerad haugub.","haugub → hauguvad\nKoerad hauguvad."],
 ["Mia sõitis rongiga linna.\nMillega Mia sõitis?","Rongiga."],
 ["Vali kõigepealt see, mis juhtus varem.","1. Panin sokid jalga.\n2. Tõmbasin saapad jalga."],
 ["Puuduta ringi. Siis puuduta tähte.","● → ★"],
 ["Mul on neli jalga. Ma haugun. Kes ma olen?","Koer."],
 ["Leia sõna „kala“. Alusta vasakult ja vali tähed ükshaaval.","k → a → l → a"]
]
