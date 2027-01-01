# 🎈 Numbrilend

**[Ava Numbrilend veebis](https://numbrilend.vivaciousacorn1.chatgpt.site/)**

Numbrilend on eestikeelne veebirakendus, millega eelkooliealine laps saab harjutada loendamist **ühest saja tuhandeni**. Laps näeb sama arvu numbrite, sõnade ja värviliste täppidena. Iga järgu kaardil on kümme kohta. Kui kõik kohad täituvad, saab kümnest täpist üks täpp järgmise järgu kaardil.

## Kuidas kasutada rakendust internetita?

1. Vali [GitHubi projekti avalehel](https://github.com/apelisaar-netizen/numbriteloendur) **Code → Download ZIP**.
2. Paki ZIP-fail lahti.
3. Ava **[index.html](./index.html)** topeltklõpsuga veebibrauseris.

Pärast allalaadimist töötab rakendus ka internetita. Kasutamiseks pole vaja kontot ega lisaprogramme.

## Esimene harjutus lapsega

1. Vajutage **Vali arv** ja valige **9**. Palu lapsel loendada üheliste kaardil olevad täpid.
2. Küsige koos, mitu tühja kohta on veel alles. Las laps vajutab **+1**.
3. Jälgige, kuidas kümnest ühelisest saab üks kümneline. Millisele kaardile ilmus täpp?
4. Valige nüüd **99**. Enne **+1** vajutamist palu lapsel ennustada, mis juhtub mõlemal täis saaval kaardil.

Ülekannete jälgimiseks sobib kõige paremini nupp **+1**. Suurel kiirusel ei jõua kõik vahepealsed arvud ekraanile.

## Juhtnupud

| Nupp | Mida see teeb? |
| --- | --- |
| **Alusta / Paus** | Käivitab või peatab loendamise. |
| **Gaasikang** | Muudab kiirust ühest arvust kahe sekundi jooksul kuni 1000 arvuni sekundis. |
| **−1 / +1** | Peatab automaatse loendamise ja liigub ühe arvu võrra tagasi või edasi. |
| **↺** | Viib loenduri tagasi arvule 1. |
| **Vali arv** | Lubab sisestada arvu või valida otse 9, 99, 999, 9 999 või 99 999. |

Arvul **100 000** peatub loendur automaatselt. Nupp **Uuesti** alustab uut loendamist ühest.

## Kaastöö

Kogu rakendus on failis `index.html`. HTML määrab lehe struktuuri, CSS kujunduse ja JavaScript loendamise loogika. Rakenduse käivitamiseks pole vaja serverit ega ehitusetappi.

1. Klooni hoidla oma arvutisse. Kui sul on juba kohalik koopia, uuenda enne tööd `main`-haru.
2. Loo muudatuse jaoks eraldi haru, näiteks `harjutused`.
3. Muuda faili `index.html` ja proovi tulemust brauseris.
4. Salvesta muudatused (**Commit**) ja saada haru GitHubi (**Push**).
5. Vali GitHubis **Compare & pull request**. Kirjelda, mida muutsid ja kuidas seda kontrollisid. Palu teisel kaastöötajal muudatus üle vaadata.

### Kontroll enne ühendamist

- [ ] Arvud 9 → 10, 99 → 100 ja 99 999 → 100 000 kuvatakse õigesti nii numbrite kui ka sõnadega.
- [ ] Pärast ülekannet vastab täppide arv igal kaardil selle järgu numbrile.
- [ ] Gaasikang muudab loendamise ajal kiirust ning paus ja lähtestamine töötavad.
- [ ] Kitsal ekraanil on kõik järkude nimetused loetavad ja nupud kasutatavad.

GitHubi muudatused ei jõua automaatselt ChatGPT Sitesi versiooni. Seda tuleb eraldi uuendada.
