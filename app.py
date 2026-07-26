import streamlit as st
import pandas as pd
import plotly.express as px
from streamlit_option_menu import option_menu

st.set_page_config(layout="wide")
st.title("cric info app")

df=pd.read_csv("new_data.csv")

# st.dataframe(df)

select= option_menu(
    menu_title=None,
    options=["Home","Player Analysis","country insights","comparison","Data Explorer","About"],
    icons=["house","person","globe","bar-chart","table","line"],
    orientation="horizontal"


)

##______________Home_________________
if select=="Home":
    st.title("Cricket Analysis Dashboard")

    col1, col2, col3, col4 = st.columns(4)

    col1. metric("Total Player", df ["player"].nunique())

    col2.metric("Total RunS", df["Runs"].sum())

    col3.metric("Country", df["country"].nunique())

    col4.metric("Total Matches", df["matches"].sum())

    st.dataframe(df.head(10))


elif select=="Player Analysis":
    st.title("Player Analysis Stats")

    player = st.selectbox("select player",df['player'].unique())

    pdata = df[df["player"]==player]

    df2= pdata[["matches","Inns","avg","strike_rate","100","50","4s","6s"]]
    df3=df2.T.reset_index()
    st.dataframe(df3)

    fig=px.bar(df3,x='index',y=df3.columns[1],color="index")
    


    df_pie=pdata[["100","50","6s","4s"]]
    pie1=df_pie.T.reset_index()
    fig_pie=px.pie(pie1,names="index",values=pie1.columns[1])

    col1,col2 = st.columns(2)



    with col1:
        st.plotly_chart(fig,use_container_width=True)
    with col2:
        st.plotly_chart(fig_pie,use_container_width=True)


    #st.dataframe(df2)


elif select=="country insights":
    st.title("country Wise Cricket Analysis")

    scountry=st.selectbox("select country", df["country"].unique())

    col1,col2,col3,col4 = st.columns(4)

    cdata=df[df["country"]==scountry]

    

    players=cdata["player"].nunique()
    total_runs=cdata["Runs"].sum()
    total_matches=cdata["matches"].sum()
    total_innings=cdata["Inns"].sum()

    col1.metric("Total Player", players)

    col2.metric("Total runs",total_runs)

    col3.metric("Total matches", total_matches)

    col4.metric("Total innings", total_innings)

    df2 = cdata[["player","Runs"]]
    df3 = cdata[["player", "Runs","matches", "100","6s"]]
    df4 = ["Runs","matches", "100","6s"]

    fig=px.pie(df2,names="player",values="Runs")

    selectc=st.selectbox("select choice",df4)

    fig2=px.bar(df3,x="player",y=selectc,color="player")

    st.plotly_chart(fig2,use_container_width=True)


#_______Player comparision_______

elif select== "comparison":
    

    st.title("Player comparison")

    players = st.multiselect("Compare Player",df["player"],default=df["player"].head(3))

    compare = df[df["player"].isin(players)]

    fig= px.scatter(compare,x="strike_rate",y="avg" ,size="Runs", color="country",hover_name="player")


    st.plotly_chart(fig,use_container_width=True)


elif select=="Data Explorer":
    st.title("Data Explorer")
    st.dataframe(df)

elif select=="About":
    st.info("About this Project")
    st.text("Prject Created by: TALHA ABBASI")
    st.success("end to end Streamlit data analysis Dashboar using python on cricinfo data for Circket Analysis")

    
   

    col1,col2,col3 , col4= st.columns(4)

    with col1:
        url1 = "https://www.linkedin.com/in/talha-abbasi-7b1648403?utm_source=share_via&utm_content=profile&utm_medium=member_android"
        
        st.link_button("linkedin",url1)
    with col2:

        url2 = "https://github.com/talhaabbasi537"
        st.link_button("github",url2)


    
    
