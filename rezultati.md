# Rezultāti un interpretācija

## Kas ir šie dati un no kurienes tie nāk?

AI4I 2020 ir 3000 rūpniecisko iekārtu darba ierakstu kopija no Publicātā Predictive Maintenance datu kopas. Dati satur iekārtas veidu, gaisa un procesa temperatūru, rotācijas ātrumu, griezes momentu un instrumenta nodilumu. Mērķa kolonna `Machine failure` norāda, vai ierīcē notika atteice (1) vai ne (0). Datu avots, lejupielādes saite, datums un licence ir norādīti failā `dati/AVOTS.txt`.

## Kas ar datiem bija nepareizi un ko ar tiem izdarīji?

Kopā bija 3000 rindiņas un 14 sākotnējās kolonnas. Kļūdu dēļ trūkstošās vērtības, pilnīgi identiski dublikāti vai nepareizi teksta tipi šajā konkrētajā kopijā netika atrasti. Reālā problēma ir spēcīga mērķa klases nelīdzsvarotība: 2429 ieraksti ir bez atteices un 571 — ar atteici. Modelim tāpēc ir viegli sasniegt augstu precizitāti, vienmēr prognozējot biežāko klasi. Papildus izmetu unikālos identifikatorus `UDI` un `Product ID`, jo tie nepaskaidro atteici, kā arī atteices veida kolonnas `TWF`, `HDF`, `PWF`, `OSF` un `RNF`, jo tās tieši saistītas ar prognozējamo rezultātu un radītu datu noplūdi. `tirisana.py` saglabā sagatavoto failu `tirs.csv`, nemainot `dati/ai4i2020.csv`.

## Ko modelis prognozē un cik labi?

Modelis prognozē bināro notikumu `Machine failure` no iekārtas tipa un darba parametriem. Random Forest testa precizitāte ir **0.9440 jeb 94.40%**, bet biežākās atbildes bāzes līnija ir **0.8093 jeb 80.93%**. Modeļa precizitāte ir par 13.47 procentpunktiem augstāka nekā bāzes līnija, tāpēc tas patiesi izmanto ienākuma pazīmes, ne tikai visas klases līdzsvaru. Traucēkļmatrica testa rezultātā ir [[TN, FP], [FN, TP]] = [[581, 26], [16, 127]], kas nozīmē 581 pareizu drošu, 127 pareizas atteices, 26 nepamatotas trauksmes un 16 nepamanītas atteices.

## Kāds ir konkrēts lēmums reālā sistēmā?

Ja modelis saskaņā ar sensoriem prognozētu atteici, automatizēta sistēma iekārtai uzliktu augstāku uzraudzības statusu un tehniskais speciālists pārvaldītu papildu inspekciju nākamās pārbaužu ietvaros. Iekārtai nav jāapstājas bez papildu pārbaudes: prognoze kalpo par prioritātes signālu, nevis pabeigtu spriedumu.

## Kas notiek, ja modelis kļūdās?

Nepamatota trauksme (FP) izraisa papildu diagnostikas izmaksas, tehniķa laiku, iespējamu ražošanas pauzi un operatora uzticības zudumu. Nepamanīta atteice (FN) ir sliktāka, jo var izraisīt negaidītu iekārtas bojājumu, ražošanas pārtraukumu, materiālus zaudējumus vai drošības risku. Šajā gadījumā sliktāks ir nepamanītas atteices virziens, jo izmaksas parasti ir lielākas un var kļūt par kāda reāla sistēmas darbības pārtraukumu.

## Kam šo modeli nedrīkst izmantot?

Šo modeli nedrīkst izmantot pilnīgai automātiskai ražošanas līnijas atslēgšanai vai drošības sertifikācijai bez papildus sensoriem un cilvēka apstiprinājuma, jo modelis bija apmācīts uz ierobežota, līdzsvarota testa sadalījuma kopas, tas nepārbauda laika atkarību un kļūdas var izraisīt drošības vai ražošanas zaudējumus. Līdz ar to arī 94.40% precizitāte nenozīmē, ka katra prognoze ir droši izmantojama.

## Pašvērtējums

Izdevās izveidot pilnu datu sagatavošanas un modelēšanas ķēdi ar skaidri aprēķinātu bāzes līniju. Neizdevās iegūt pilnu oriģinālo UCI datu kopu tiešā lejupielādē, tāpēc tika izmantota publiska 3000 rindiņu GitHub kopija. Nākamreiz sagatavotu datu sadali pēc laika, iegūtu pilnu kopu un izvērtētu atgūšanas precizitāti papildus kopējai precizitātei.
