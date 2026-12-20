import streamlit as st
from decimal import Decimal
from supabase import create_client

st.set_page_config(page_title='SeminarProfit | V01', page_icon='📊', layout='wide')
@st.cache_resource
def get_db():
    return create_client(st.secrets['SUPABASE_URL'], st.secrets['SUPABASE_KEY'])

st.title('📊 SeminarProfit')
st.caption('V01 — Kalkulator isplativosti seminara')
st.write('Unesite podatke o seminaru i procijenite njegovu finansijsku isplativost.')
left, right = st.columns(2)
with left:
    n = st.number_input('Broj učesnika (osoba)', value=20, step=1)
    p = st.number_input('Kotizacija po učesniku (KM)', value=25.0, step=1.0, format='%.2f')
with right:
    f = st.number_input('Fiksni troškovi (KM)', value=180.0, step=1.0, format='%.2f')
    v = st.number_input('Varijabilni trošak po učesniku (KM)', value=12.0, step=1.0, format='%.2f')
st.divider()
if n is None or p is None or f is None or v is None or n < 1 or p <= 0 or f < 0 or v < 0:
    st.error('Unesite pozitivan broj učesnika i kotizaciju te nenegativne troškove.')
    st.button('Sačuvaj obračun', type='primary', disabled=True)
else:
    prihod = n * Decimal(str(p))
    rashodi = Decimal(str(f)) + n * Decimal(str(v))
    rezultat = prihod - rashodi
    marza = rezultat / prihod * 100
    def fmt(x):
        return f'{x:,.2f}'.replace(',', 'X').replace('.', ',').replace('X', '.')
    st.subheader('Rezultati obračuna')
    a,b,c,d = st.columns(4)
    a.metric('Prihod', fmt(prihod)+' KM')
    b.metric('Rashodi', fmt(rashodi)+' KM')
    c.metric('Finansijski rezultat', fmt(rezultat)+' KM')
    d.metric('Marža', fmt(marza)+' %')
    if marza < 20:
        st.warning('Upozorenje: marža je ispod 20%.')
    else:
        st.success('Marža iznosi najmanje 20%.')
    if rezultat < 0:
        st.error('Seminar ostvaruje gubitak.')
    st.bar_chart({'Prihod': [float(prihod)], 'Rashodi': [float(rashodi)]}, stack=False)
    if st.button('Sačuvaj obračun', type='primary'):
        try:
            get_db().table('obracuni').insert({
                'varijanta': 'V01',
                'ulazi': {'ucesnici': int(n), 'kotizacija': float(p), 'fiksni_troskovi': float(f), 'varijabilni_trosak': float(v)},
                'rezultati': {'prihod': float(prihod), 'rashodi': float(rashodi), 'rezultat': float(rezultat), 'marza': float(marza)}
            }).execute()
            st.success('Obračun je sačuvan.')
        except Exception:
            st.error('Spremanje nije uspjelo. Provjerite konekciju s bazom.')

st.divider()
st.subheader('Historija obračuna')
st.caption('Posljednjih 20 obračuna. Koristite isključivo izmišljene testne podatke.')
try:
    zapisi = get_db().table('obracuni').select('*').eq('varijanta', 'V01').order('created_at', desc=True).order('id', desc=True).limit(20).execute().data
    redovi = []
    for zapis in zapisi:
        u, r = zapis['ulazi'], zapis['rezultati']
        redovi.append({'Vrijeme (UTC)': zapis['created_at'], 'Učesnici': u['ucesnici'], 'Kotizacija (KM)': u['kotizacija'], 'Fiksni troškovi (KM)': u['fiksni_troskovi'], 'Var. trošak (KM)': u['varijabilni_trosak'], 'Prihod (KM)': r['prihod'], 'Rashodi (KM)': r['rashodi'], 'Rezultat (KM)': r['rezultat'], 'Marža (%)': round(r['marza'], 2)})
    if redovi:
        st.dataframe(redovi, use_container_width=True, hide_index=True)
    else:
        st.info('Još nema sačuvanih obračuna.')
except Exception:
    st.error('Historija trenutno nije dostupna.')

with st.expander('Formule obračuna'):
    st.markdown('Prihod = broj učesnika × kotizacija\n\nRashodi = fiksni troškovi + broj učesnika × varijabilni trošak\n\nRezultat = prihod − rashodi\n\nMarža = rezultat / prihod × 100')
st.divider()
GITHUB_URL = 'https://github.com/edisdziho/V01-SeminarProfit'
st.markdown(f'[Izvorni kod na GitHubu]({GITHUB_URL})')
