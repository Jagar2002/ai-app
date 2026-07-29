import streamlit as st
from google import genai

client = genai.Client(api_key=st.secrets["GEMINI_API_KEY"])

st.title("🤖 زیرەکی دەستکردی من")
st.write("سڵاو! من لێرەم بۆ یارمەتیدانت، پرسیارەکەت لێرە بنووسە:")

user_query = st.text_input("پرسیارەکەت:")

if st.button("ناردن"):
    if user_query:
        with st.spinner("چاوەڕێ بە..."):
            response = client.models.generate_content(
                model="gemini-2.5-flash",
                contents=user_query,
            )
            st.success("وەڵام:")
            st.write(response.text)
    else:
        st.warning("تکایە پرسیارێک بنووسە!")
