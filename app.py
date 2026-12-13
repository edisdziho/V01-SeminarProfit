import streamlit as st
from decimal import Decimal

st.set_page_config(page_title='SeminarProfit | V01', page_icon='📊', layout='wide')
st.title('📊 SeminarProfit')
st.caption('V01 — Kalkulator isplativosti seminara')
st.write('Unesite podatke o seminaru i procijenite njegovu finansijsku isplativost.')
left, right = st.columns(2)
with left:
    n = st.number_input('Broj učesnika (osoba)', min_value=1, value=20, step=1)
    p = st.number_input('Kotizacija po učesniku (KM)', min_value=0.01, value=25.0, step=1.0, format='%.2f')
with right:
    f = st.number_input('Fiksni troškovi (KM)', min_value=0.0, value=180.0, step=1.0, format='%.2f')
    v = st.number_input('Varijabilni trošak po učesniku (KM)', min_value=0.0, value=12.0, step=1.0, format='%.2f')
st.divider()
if n is None or p is None or f is None or v is None or n < 1 or p <= 0 or f < 0 or v < 0:
    st.error('Unesite pozitivan broj učesnika i kotizaciju te nenegativne troškove.')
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
with st.expander('Formule obračuna'):
    st.markdown('Prihod = broj učesnika × kotizacija\n\nRashodi = fiksni troškovi + broj učesnika × varijabilni trošak\n\nRezultat = prihod − rashodi\n\nMarža = rezultat / prihod × 100')
st.divider()
GITHUB_URL = 'https://github.com/edisdziho/V01-SeminarProfit'
st.markdown(f'[Izvorni kod na GitHubu]({GITHUB_URL})')
