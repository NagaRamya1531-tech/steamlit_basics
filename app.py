import streamlit as st
import pandas as pd
import time
##text utility
st.title('Startup Dashboard')
st.header('Iam learning streamlt')
st.subheader('And I am loving it')

st.write('This is a normal text')

st.markdown("""
### My favorite  movies
- Race3
- Humshakals
- Housefull
""")

st.code("""
def foo(input):
    return foo**2
x=foo(2)
""")

st.latex('x^2+y^2+2=0')

## Display Elements
df=pd.DataFrame({
    'name':['Nitish','Ankith','Anupam'],
    'marks':[50,60,70],
    'package':[10,12,14]
})

st.dataframe(df)

st.metric('Revenue','Rs 3L','3%')
st.json({
    'name':['Nitish','Ankith','Anupam'],
    'marks':[50,60,70],
    'package':[10,12,14]
})

## Displaying Media audio/video
st.image('unnamed.jpg')
st.video('Task12.m4v')

##creating layouts
st.sidebar.title('Sidebar Title')
col1,col2,col3=st.columns(3)
with col1:
    st.image('unnamed.jpg')
with col2:
    st.image('unnamed.jpg') 
with col3:
    st.image('unnamed.jpg') 

## showing status

st.error('Login Failed')
st.success('Login Successful')
st.info('Login Successful')
st.warning ('Login Successful')

bar=st.progress(0)
for i in range(1,101):
    time.sleep(0.1)
    bar.progress(i)


## Taking user input
email=st.text_input("enter email")
number=st.number_input("enter number")
st.date_input("enter date")

email=st.text_input('Enter email')
password=st.text_input("Enter password")
gender=st.selectbox('select gender',['male','female','others'])

btn=st.button('Login')
if btn:
    if email=='nitish@gmail.com' and password=='1234':
        #st.success('Login Successful')
        st.ballons()
        st.write(gender )
    else:
        st.error('Login Failed ')