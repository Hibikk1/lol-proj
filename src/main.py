from xgboost import XGBClassifier
import pandas as pd
from script import get_blueteam_champs,get_redteam_champs,get_blueteam_player_stats,get_redteam_player_stats,get_whole_data

loaded_model = XGBClassifier()
loaded_model.load_model("/home/hibikk1/lol-learn/notebooks/lol_win_predictor_baseline2.json")

player_stats = pd.read_csv("/home/hibikk1/lol-learn/data/processed/player_data.csv")
df = pd.read_csv("/home/hibikk1/lol-learn/data/final1.csv")
df = df.drop("BWIN",axis=1)

red_champs = ["ambessa","xin zhao","taliyah","lucian","nami"]
blue_champs = ["gnar","wukong","yone","yunara","lulu"]
red_players = ["Flandre","Tarzan","Shanks","GALA","meiko"]
blue_players = ["Oscarinin","Razork","Zeka","Doublelift","Alvaro"]

data = get_whole_data(
    get_blueteam_champs(blue_champs,df),
    get_redteam_champs(red_champs,df),
    get_blueteam_player_stats(blue_players,player_stats),
    get_redteam_player_stats(red_players, player_stats)
)

train_columns = df.columns
data = data.reindex(columns=train_columns, fill_value=0)

print(loaded_model.predict_proba(data)[:,1])
               