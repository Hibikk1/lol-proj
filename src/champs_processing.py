import pandas as pd
from pathlib import Path

df = pd.read_csv("/home/hibikk1/lol-learn/data/raw/data.csv", index_col = 0)

champ_columns = [col for col in df.columns if "player" not in col.lower() and "win" not in col.lower()]
def parse_column_name(col):
    col = col.lower()
    if "blue" in col:
        team = "BLUE"
    elif "red" in col:
        team = "RED"
    
    if "top" in col:
        pos = "TOP"
    elif "jg" in col:
        pos = "JG"
    elif "mid" in col:
        pos = "MID"
    elif "ad" in col:
        pos = "AD"
    elif "sp" in col:
        pos = "SP"
    
    return team, pos

encoded = pd.DataFrame(index = df.index)
for col in champ_columns:
    team, role = parse_column_name(col)

    dummies = pd.get_dummies(df[col].str.upper()).astype(int)
    dummies.columns = [f"{champ}_{role}_{team}" for champ in dummies.columns]
    encoded = pd.concat([encoded,dummies], axis=1)

final_df = pd.concat([encoded, df["BWIN"]],axis=1)
filepath = Path('/home/hibikk1/lol-learn/data/encoded_champs.csv')
filepath.parent.mkdir(parents=True, exist_ok=True) 
final_df.to_csv(filepath)