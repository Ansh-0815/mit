import streamlit as st

st.title("kindly add city and age ")
age=st.slider("select your age",1,100,20)
city=st.selectbox("select your city",["delhi","meerut","mumbai","bangalore"])
if st.button("Submit"):
    st.write("age ", age)
    st.write("city ", city)