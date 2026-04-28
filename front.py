import streamlit as st
import requests

st.title('PREDICT TITNIC')


api_url = 'http://127.0.0.1:8000/predict'


p_class = st.number_input('CLass: ', value=0)
gender = st.selectbox('Gender:', ['female', 'male'])
age = st.number_input('Age: ', value=0)
sib_sp = st.number_input('Quantity relatives: ', value=0)
parch = st.number_input('Quantity parents: ', value=0)
fare = st.number_input('Cost ticker?: ')
embarked = st.selectbox("Port: ", ['C', 'S', 'Q'])

data = {
    "p_class": p_class,
    "gender": gender,
    "age": age,
    "sib_sp": sib_sp,
    "parch": parch,
    "fare": fare,
    "embarked": embarked
}



if st.button('Проверка'):

    try:
        answer = requests.post(api_url, json=data, timeout=10)
        if answer.status_code == 200:
            result = answer.json()
            st.success(f"Результат: {result.get('result')}")
            #st.json(result)
        else:
            st.error(f'Oшибка: {answer.status_code}')
    except requests.exceptions.RequestException:
        st.error(f'Не удалось подключиться к API')