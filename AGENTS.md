# Numbrilennu arendamine

Suhtle õpetajaga lihtsas eesti keeles. Selgita, mida laps pärast muudatust näeb ja kuidas õpetaja saab seda tunnis proovida.

## Õppimise eesmärk ja kujundus
- Kasuta kogu lapsele nähtavas rakenduses suurtähti, sealhulgas nuppudel, dialoogides ja tagasisides.

- Aita lapsel seostada arvu, arvsõna ja järkude kaupa rühmitatud täppe. Kümme ühelist moodustavad ühe kümnelise. Hoia kõik kolm esitust kooskõlas.
- Säilita loendamine 1–1000, algarvu valimine, paus, käsitsi sammud ja viie juhusliku ülesandega ennustusmäng valitavas vahemikus, kui kasutaja pole palunud neid muuta.
- Kasuta suuri puutetundlikke nuppe, selgeid eestikeelseid juhiseid ja julgustavat tagasisidet. Ära edasta vastuse õigsust ainult värviga. Kontrolli klaviatuuriga kasutamist.
- Hoia arv, järgukaardid, tagasiside ja juhtnupud korraga nähtaval ilma kerimiseta. Kontrolli mõlemat režiimi ka pärast ekraani pööramist. Ära peida üleulatuvat sisu.
- Hoia rakendus failis `index.html` ja kasutatav internetita. Ära kogu laste isikuandmeid. Kasutusviisi muutudes uuenda ka `README.md`.

## Töö ja kontroll

1. Kontrolli töökausta olekut ja värskenda infot käsuga `git fetch origin main`. Alusta uut tööd värskeimast põhiharust. Säilita pooleliolev töö ja mõlema kaastöötaja muudatused. Konflikti korral selgita valikuid.
2. Käivita hoidla juurkaustas `python tests/check.py`. Vajadusel kasuta Python 3.12 virtuaalkeskkonda ja käske `python -m pip install playwright==1.56.0` ning `python -m playwright install chromium`. Olemasoleva Chromiumiga sobib ka `CHROMIUM_PATH=/usr/bin/chromium python tests/check.py`.
3. Lisa uuele funktsioonile kontroll. Uuri nurjumise põhjust ja paranda see. Kujunduse muutmisel vaata üle nii telefoni kui arvuti vaade. Paku enne avaldamist eelvaadet ja kirjelda kontrollide tulemusi.
4. Kui kasutaja on avaldamise heaks kiitnud ja õigused lubavad, saada kontrollitud muudatused otse harusse `main`. Ära kirjuta ajalugu jõuga üle. Kui vaja, loo eraldi harust ühendamistaotlus (Pull Request) ja anna õpetajale link. Oota enne ühendamist rohelist kontrolli.
5. GitHub Actions kontrollib põhiharusse suunatud ühendamistaotlusi ja muudatusi pärast põhiharusse saatmist. Otse saatmisel ei peata kontroll avaldamist. GitHub Pages avaldab põhiharu juurkausta aadressil https://apelisaar-netizen.github.io/numbriteloendur/ . Kontrolli pärast avaldamist muudetud funktsiooni veebis ja ütle, kui see jäi kinnitamata.
