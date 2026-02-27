import pandas as pd
import numpy as np
from pathlib import Path

#recent years data matter more
def weighted_avg(df, col):
    weights = {
        2025:1.0,
        2024:0.8,
        2023:0.6,
        2022:0.5,
        2021:0.3,
        2020:0.1
    }

    weight = df["year"].map(weights)
    return (df[col]*weight).sum() / weight.sum()    

#combine past 6 years
files = ["/home/hibikk1/lol-learn/data/2020 player stats.csv",
         "/home/hibikk1/lol-learn/data/2021 player stats.csv",
         "/home/hibikk1/lol-learn/data/2022 player stats.csv",
         "/home/hibikk1/lol-learn/data/2023 player stats.csv",
         "/home/hibikk1/lol-learn/data/2024 player stats.csv",
         "/home/hibikk1/lol-learn/data/2025 player stats.csv"]

dfs = [pd.read_csv(file) for file in files]
player_stats = pd.concat(dfs,ignore_index=True)

#remove %
percentage_cols = ["winrate", "kp%"]

for col in percentage_cols:
    player_stats[col]=(
        player_stats[col].str.replace('%', '').astype(float)/100
    )

#remove - 
player_stats.replace('-', np.nan, inplace=True)
player_stats.fillna(0, inplace=True)

#change columns with type objects
columns_w_objs = ["kda", "gpm", "dmg%", "dpm", "vspm", "gd@15", "csd@15", "xpd@15"]
for col in columns_w_objs:
    player_stats[col] = pd.to_numeric(player_stats[col])

#merge    
merged_stats = player_stats.groupby("PLAYER").apply(
    lambda x: pd.Series({
        "games": x["games"].sum(),
        "winrate": weighted_avg(x,"winrate"),
        "kda": weighted_avg(x,"kda"),
        "avgkills": weighted_avg(x,"avgkills"),
        "avgdeath": weighted_avg(x,"avgdeath"),
        "avgast": weighted_avg(x,"avgast"),
        "csm": weighted_avg(x,"csm"),
        "gpm": weighted_avg(x,"gpm"),
        "kp%": weighted_avg(x,"kp%"),
        "dmg%": weighted_avg(x,"dmg%"),
        "dpm": weighted_avg(x,"dpm"),
        "vspm": weighted_avg(x,"vspm"),
        "gd@15": weighted_avg(x,"gd@15"),
        "csd@15": weighted_avg(x,"csd@15"),
        "xpd@15": weighted_avg(x,"xpd@15"),
    })
)

filepath = Path('/home/hibikk1/lol-learn/data/player_data.csv')
filepath.parent.mkdir(parents=True, exist_ok=True) 
merged_stats.to_csv(filepath)