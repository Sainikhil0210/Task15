import pandas as pd
import configparser
from sqlalchemy import create_engine
from urllib.parse import quote_plus
 
def connect_to_sql():
    config=configparser.ConfigParser()
    config.read(r'C:\Users\hampa\Downloads\TEST 2\TEST\config.config')

    DRIVER = quote_plus(config['ssms']['DRIVER'])
    SERVER = config['ssms']['SERVER']
    DATABASE = config['ssms']['DATABASE']
    UID = quote_plus(config['ssms']['UID'])
    PWD = quote_plus(config['ssms']['PWD'])

    connect_str=f'mssql+pyodbc://{UID}:{PWD}@{SERVER}/{DATABASE}?driver={DRIVER}'
    return create_engine(connect_str)
  
def insert_data(sql_engine, df, table_name):
    df.to_sql(name=table_name, con=sql_engine, if_exists='replace', index=False)
    print(f"✅ Data inserted into table '{table_name}'")