# SeminarProfit — V01
Mini SaaS aplikacija za obračun isplativosti seminara u Pythonu i Streamlitu.

## Pokretanje lokalno
`pip install -r requirements.txt`

`streamlit run app.py`

## Formule
Prihod = broj učesnika × kotizacija.
Rashodi = fiksni troškovi + broj učesnika × varijabilni trošak.
Rezultat = prihod − rashodi.
Marža = rezultat / prihod × 100.
Upozorenje se prikazuje kada je marža ispod 20%.

## Testni primjeri (očekivani rezultati)
| Podatak | Test 1 | Test 2 — granica |
|---|---:|---:|
| Broj učesnika | 20 | 20 |
| Kotizacija (KM) | 25 | 25 |
| Fiksni trošak (KM) | 180 | 160 |
| Varijabilni trošak (KM/osoba) | 12 | 12 |
| Prihod (KM) | 500 | 500 |
| Rashodi (KM) | 420 | 400 |
| Rezultat (KM) | 80 | 100 |
| Marža | 16% | 20% |
| Upozorenje | Da | Ne |

Nevažeći unos: negativni troškovi, nula učesnika ili nulta kotizacija nisu dozvoljeni. Pozitivna kotizacija sprečava dijeljenje nulom.
