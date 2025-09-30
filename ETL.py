import pandas as pd
import numpy as np
from sqlalchemy import create_engine

# Read

def read(path):

    df = pd.read_excel(path)

    return df

# Transform

def transform(df):

    colunas_dropar = ['Supplier ticket number', 'Id #1', 'Customer country name', 'Owner group', 'Internal escalation level', 'Proc. priority']

    colunas_renomear = {
        'Ticket number': 'ticket_number',
        'Description': 'description',
        'Group action in progress': 'action_in_progress',
        'Active group resp. tech': 'agent',
        'Company name': 'customer_name',	
        'Supplier name': 'carrier_name',
        'Start date': 'start_date',
    }

    df = (df.rename(colunas_renomear, axis = 1)
            .drop(colunas_dropar, axis = 1)
            .dropna(subset=['action_in_progress', 'agent']))

    df['start_date'] = pd.to_datetime(df['start_date'], utc = True, dayfirst=True)

    df['agent'] = df['agent'].apply(lambda x: ' '.join(x.split()))

    filtro_TO = df['action_in_progress'].str.contains('FU TO|TO', case=False, na=False)
    filtro_RFO = df['action_in_progress'].str.contains('FU PTT - RFO|RFO|UP', case=False, na=False)
   
    conditions = [filtro_TO, filtro_RFO, ~filtro_TO | ~filtro_RFO]

    choices =  ['TO', 'RFO', 'ACTION']
    
    df['category'] = np.select(conditions, choices, default='NOT MAPPED')

    return df

# Load
def load(df):
    engine = create_engine('sqlite:///db/im_report.db')
    df.to_sql(name='ticket', con=engine, if_exists='replace', index = False)

def auto(path):
    df = read(path)
    df_transform = transform(df)
    load(df_transform)
