import streamlit as st
st.title('addition application')
a = st.number_input('Enter a num :',min_value=0)
b = st.number_input('Enter b num :',min_value=0)
is_clicked = st.button ('add',type='primary',use_container_width=True)
if is_clicked:
    st.write(int(a)+int(b))