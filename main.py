
import streamlit as st

isim=st.text_input("İsminizi Giriniz")

if st.button("Tıkla"):
    st.balloons()
    st.write(isim,"final haftan mübareq")
