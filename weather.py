import streamlit as st
import requests
import sqlite3
import pandas as pd

def add(city,temp,max_temp,min_temp,main_weather):
    try:
        conn=sqlite3.connect('main.db')
        cursor=conn.cursor()
        query='insert into weather(city,temp,max_temp,min_temp,main_weather) values(?,?,?,?,?)'
        cursor.execute(query,(city,temp,max_temp,min_temp,main_weather))
        conn.commit()
        conn.close()
        st.success('ADDED SUCCESSFUL')
    except:
        st.warning('Added later')

def dele(city):
    conn=sqlite3.connect('main.db')
    cursor=conn.cursor()
    query='delete  from weather where city=?'
    cursor.execute(query,(city,))
    conn.commit()
    conn.close()
    st.success('DELETED SUCCESSFUL')

def weather(cityy):
    url=r'https://api.codebazan.ir/havairan/?unit=metric&city=sari'
    params={
        'unit' : 'metric',
        'city' : cityy
    }
    respones=requests.get(url=url,params=params)
    if respones.status_code !=200:
        st.error('error')
    else:
        try:
            respones=respones.json()
            city=respones["city"]
            temp=respones['temperature']
            max_temp=respones['temperature_max']
            min_temp=respones['temperature_min']
            main_weather=respones['main_weather']
            st.metric(f'{main_weather}' , city , f'{temp}')
            st.button('Add', on_click=lambda:add(city,temp,max_temp,min_temp,main_weather))
        except:
            st.error('INVALID CITY')

ch=st.sidebar.selectbox('ENTER',('Main','View','Delete'))
v=[('city','temp','max_temp','min_temp','main_weather')]
match ch:
    case 'Main':
        st.title('WEATHER APP')
        st.write('Hi you can see weather of cities and add to your  database')
        city=st.text_input('CITY')
        st.button('CONFIRM',on_click=lambda:weather(city))
    case 'View':
        st.title('VIEW')
        conn=sqlite3.connect('main.db')
        cursor=conn.cursor()
        query='select * from weather'
        v+=cursor.execute(query).fetchall()
        conn.close()

        st.write(pd.DataFrame(v))
    case 'Delete':
        st.title('DELETE')
        conn=sqlite3.connect('main.db')
        cursor=conn.cursor()
        query='select city from weather'
        iv=cursor.execute(query).fetchall()
        conn.close()
        c=st.selectbox('SELECT CITY', (i for i in iv))
        st.button('DELETE',on_click=lambda:dele(c))