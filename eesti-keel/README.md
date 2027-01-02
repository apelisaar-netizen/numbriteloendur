# Nutilend · Eesti keel

Ava `eesti-keel/index.html`. Numbrilend asub endiselt repositooriumi juurkaustas. Mängimiseks pole vaja kontot ega internetiühendust. Piltidena kasutatakse seadme enda piktogramme, mis võivad eri seadmetes välja näha erinevad.

## Esimene tund

Vali õpetaja seadetes kolm ülesannet ja käsitsi edasiliikumine. Ava „Loe ja tegutse“. Vajuta koos lapsega „Näide“ ja arutage, mida tähendab sõna „siis“. Laps saab valida „Proovin ise“ ja täita juhise oma tempos. Nupp „Mängud“ viib tagasi keelemängude valikusse.

* **Sõnavara.** Vastandsõnad, sarnase tähendusega sõnad, „Mis ei sobi ritta?“ ja sõnadetektiiv. Vali sõna, mis vastab küsimusele. Rühmitamisel on tunnus küsimuses kirjas.
* **Tähed ja sõnad.** Puuduv täht, tähesalat, silbipusle, liitsõnad ja sõnarägastik. Pusles saad valitud osa puudutades tagasi võtta. Ruudustikus vali sõna tähed järjest vastavalt juhisele.
* **Laused ja lood.** Lausepusle, „Leia viga“, „Loe ja vasta“, sündmuste järjekord ning „Loe ja tegutse“. Lausepusles harjutatakse etteantud sõnajärge. Keskmisel ja keerulisel tasemel lisandub ajamäärus. Sõnajärg võib eesti keeles olla ka teistsugune. Vigast tegusõnavormi kasutatakse teadlikult ainult vea leidmise mängus ja selle näites.

Vastamiseks puuduta valikut või liigu tabeldusklahviga ning vajuta sisestusklahvi. Vigase vastuse korral saab uuesti proovida. Vooru lõpus näeb laps, mitu ülesannet ta esimesel katsel õigesti lahendas. Näite või vihje vaatamist veaks ei loeta.

## Kui laps loeb juba iseseisvalt

Alusta keskmisest tasemest ja vali kolmelauselised lood. Sõnapaari leidmise järel vastab laps küsimusele sõna tähenduse kohta. Tähesalatis, silbipusles ja liitsõnamängus jääb osa valikuid üle. „Leia viga“ nõuab ka sobiva sõnavormi valimist. Mängus „Loe ja vasta“ tuleb ühe loo kohta vastata kahele küsimusele. Kõik osad kokku annavad ühe tähe. Kui mõni vastus oli vale, ei lähe ülesanne esimesel katsel lahendatute hulka.

Keerulisel tasemel koostab laps ka eitavaid lauseid, järgib juhiseid, milles tegevusi ei nimetata sooritamise järjekorras, ning vastab kolmelauselise loo kohta kolmele küsimusele. Kirjutamise harjutamiseks vali õpetaja seadetes „Kirjutamine“. See valik kehtib puuduva tähe, tähesalati, silbipusle ja liitsõnade puhul.

## Õpetaja valikud

Vali 3, 5, 10 või 15 ülesannet. Väikese sõnavaliku korral võib sõna pikemas voorus korduda. Raskusaste muudab olenevalt mängust valikute arvu, sõnade pikkust, juhise sammude arvu või ruudustikku. Teema piirab pildiga sõnamängude sõnavara. „Loe ja vasta“ pakub ühe kuni kolme lause pikkusi tekste. Sündmuste järjestamiseks kasutatakse kõiki kolme lauset.

Vaikimisi kasutatakse suurtähti. Tavakirjas on lause alguses ja nimedes suur algustäht. Väiketähtede valik näitab ka sõnarägastiku tähti väiketähtedena. Kirjutamisel sobivad nii suur- kui ka väiketähed. Klaviatuuri kõrval saab kasutada õ, ä, ö ja ü nuppe.

Õige lahendus jääb nähtavale kuni järgmise nupuvajutuseni või õpetaja valitud ajaks. Seaded jäävad võimaluse korral kasutatava brauseri kohalikku mällu. Laste nimesid ega tulemusi ei salvestata. „Kuula“ loeb ette juhise ja olemasolu korral teksti, kui seadmes on kohalik eestikeelne kõnesünteesi hääl ja õpetaja on ette lugeda lubanud.

## Sisu täiendamine

Sõnad ja pildid asuvad failis `andmed/sonad.js`, laused, jutud, mõistatused ja näited failis `andmed/lood.js`. Lisa uued kirjed olemasolevate eeskujul. Ühe- ja kahelauselise lugemisteksti küsimus peab olema vastatav esimese lause põhjal. Valikvastustega kirjetes on õige vastus esimene, mäng segab valikuid. Lisa uue sõnapaari vastussõnale jätkuküsimus tabelisse `usage` ja uue loo juurde samale kohale küsimus loendisse `connections`.

Keelekontrolli abivahendid on [EKI teatmik](https://eki.ee/teatmik/) ja [Sõnaveeb](https://sonaveeb.ee/). Silbitamist tuleb eristada poolitamisest. Näiteks sõna „orav“ silbid on „o“ ja „rav“, kuigi üksikut tähte rea lõppu ei jäeta.

Käivita hoidla juurkaustas `CHROMIUM_PATH=/usr/bin/chromium python tests/keel.py`.
