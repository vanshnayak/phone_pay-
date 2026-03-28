from sqlalchemy import create_engine

def get_connection():
    engine = create_engine("mysql+pymysql://root:vansh123@localhost/phonepe")
    return engine
def save_to_db(df, table_name):
    engine = get_connection()
    df.to_sql(table_name, con=engine, if_exists='replace', index=False)
    print(f"✅ Data saved to table: {table_name}")