def top_states(df):
    return df.groupby("state")["amount"].sum().sort_values(ascending=False).head(10)

def yearly_growth(df):
    return df.groupby("year")["amount"].sum()