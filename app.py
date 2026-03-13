import streamlit as st
import pickle 
import pandas as pd
model=pickle.load(open('tips_model.pkl','rb'))
st.title("tip prediction App")
total_bill = st.number_input("total bill")
size = st.number_input("Size")
sex = st.selectbox("Sex",['Male','Female'])
smoker = st.selectbox("Smoker",['Yes','No'])
day = st.selectbox("day",['Thur','Fri','Sat','Sun'])
time = st.selectbox("time",['Lunch','dinner'])
input_data = pd.DataFrame({
    'total_bill':[total_bill],
    'size':[size],
    'smoker':[smoker],
    'day':[day],
     'time':[time],
     'sex':[sex] 
})
if st.button("Predict tip"):
    prediction = model.predict(input_data)
    st.success(f"predicted Tip:{prediction[0]:.2f}")

