# %%

import streamlit as st
import pandas as pd
from ETL import auto
from sqlalchemy import create_engine
from charts import tickets_chart, carriers_chart, categories_chart

engine = create_engine('sqlite:///db/im_report.db')

def read_file(path):

    auto(path)

    with open('sql/tickets.sql', 'r') as file:
        df = pd.read_sql_query(file.read(), engine)

    return df

def tickets_per_agent(on):

    if on:
        sql_file = 'sql/tickets_per_agent_filtered.sql'
        agents_filter = st.secrets['AGENTS_FILTER']
        
        with open(sql_file, 'r') as file:
            sql_template = file.read()
        
        agents_sql = ", ".join([f"'{agent}'" for agent in agents_filter])
        sql_content = sql_template.replace('{}', agents_sql)
    
    else:
        sql_file = 'sql/tickets_per_agent.sql'
        
        with open(sql_file, 'r') as file:
            sql_content = file.read()
        
    df = pd.read_sql_query(sql_content, engine)
    
    return df

def division(qtd, on):

    if on:
        sql_file = 'sql/division_filtered.sql'
        agents_filter = st.secrets['AGENTS_FILTER']
        
        with open(sql_file, 'r') as file:
            sql_template = file.read()
        
        agents_sql = ", ".join([f"'{agent}'" for agent in agents_filter])
        sql_content = sql_template.replace('{}', agents_sql)
    
    else:
        sql_file = 'sql/division.sql'
        
        with open(sql_file, 'r') as file:
            sql_content = file.read()
    
    df = pd.read_sql_query(sql_content, engine, params=(qtd,))

    return df

# Página streamlit

st.title('IM Report')
st.set_page_config(layout="wide")

uploaded_file = st.file_uploader("Upload the Active Group File", type = 'xlsx')

if uploaded_file is not None:
    with open('data/uploaded_file.xlsx', 'wb') as f:
        f.write(uploaded_file.getbuffer())

df = read_file('data/uploaded_file.xlsx')
    
tab1, tab2 = st.tabs(['Overview', 'Division'])

with tab1:

    st.plotly_chart(tickets_chart(df))

    col1, col2 = st.columns(2)

    with col1:
        st.plotly_chart(carriers_chart(df))
        
    with col2:
        st.plotly_chart(categories_chart(df))

with tab2:

    col1, col2, col3, col4, col5 = st.columns([1, 1, 3, 1, 1])

    with col3:
        st.text("Welcome to the queue divider! Input the number of agents and press ENTER to divide. " \
        "You can also filter only the agents to get a more accurate result.")

        on = st.toggle("Filter only agents")

        st.subheader("Current queue")

        df = tickets_per_agent(on)
        df_display = df.reset_index(drop=True).set_index('AGENT')

        st.table(df_display)

        qtd = st.text_input("Divide between:")

        if qtd and qtd.isdigit():
            qtd = int(qtd)
                
            df_division = division(qtd, on)
                    
            col_met1, col_met2, col_met3 = st.columns(3)

            with col_met1:
                st.metric("ACTION", f"{df_division['ACTION'].iloc[0]:.1f}")
            with col_met2:
                st.metric("TO", f"{df_division['TO'].iloc[0]:.1f}")
            with col_met3:
                st.metric("RFO", f"{df_division['RFO'].iloc[0]:.1f}")

# %%
