# Modelis no sistēmas datiem

Šis projekts sagatavo AI4I 2020 rūpniecisko iekārtu datus un apmāca Random Forest modeli, kas prognozē, vai ierīce piedzīvos atteici.

## Projekta struktūra

- `dati/ai4i2020.csv` — neapstrādātā datu kopas kopija.
- `dati/AVOTS.txt` — avota saite, lejupielādes datums un licence.
- `tirisana.py` — sākotnējo datu sagatavošana un `tirs.csv` izveide.
- `modelis.py` — treniņa/testa sadale, bāzes līnija un Random Forest apmācība.
- `tirs.csv` — pēc sagatavošanas izveidotie dati.
- `rezultati.md` — rezultātu interpretācija un lēmumi.

## Instalēšana un palaišana

Nepieciešams Python 3.10 vai jaunāks.

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt

python tirisana.py
python modelis.py
```

## Python bibliotēkas

- `pandas` — CSV lasīšana, datu sagatavošana un saglabāšana.
- `scikit-learn` — datu sadale, bāzes līnija un Random Forest modelis.
