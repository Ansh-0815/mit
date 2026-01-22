import streamlit as st

st.title("Basic Calculator")

n1=st.number_input("enter first number")
n2=st.number_input("enter second number")

operation=st.selectbox("choose operation",["add","sub","mul","div"])
if st.button("Calculator"):
    if operation=="add":
        st.write(n1+n2)
    elif operation=="sub":
        st.write(n1-n2)
    elif operation=="mul":
        st.write(n1*n2)
    elif operation=="div":
        st.write(n1//n2)
    else:
        st.write("error")