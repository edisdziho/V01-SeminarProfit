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

## Vježba 5 — Supabase PostgreSQL
Tabela `obracuni` čuva varijantu, ulazne podatke, rezultate i automatski datum/vrijeme. RLS je uključen bez javnih politika. Serverska uloga ima pristup za čitanje i upis. SQL za novu bazu je u `schema.sql`; ne pokretati ponovo ako tabela već postoji.
U Streamlit Secrets postaviti `SUPABASE_URL` i `SUPABASE_KEY` (serverski secret key). Lokalno se mogu postaviti u `.streamlit/secrets.toml`, koji se ne smije objaviti. Koristiti samo izmišljene podatke jer je historija javna u aplikaciji.

## Provjera Vježbe 5
Ponoviti oba testa iz gornje tabele, kliknuti Sačuvaj obračun i provjeriti zapise u historiji i Supabase Table Editoru. Pokušati nevažeći unos: zapis ne smije nastati. Otvoriti aplikaciju u privatnom prozoru i provjeriti trajnost historije. Očekuje se najviše 20 zapisa, od najnovijeg prema najstarijem.
Status: očekivani rezultati obračuna navedeni su iznad; testiranje stvarne cloud konekcije i trajnosti potrebno je izvršiti nakon objave.
