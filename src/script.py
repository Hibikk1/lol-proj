import pandas as pd

df = pd.read_csv("/home/hibikk1/lol-learn/data/processed/player_data.csv")
full_data = pd.read_csv("/home/hibikk1/lol-learn/data/final1.csv")

def get_blueteam_player_stats(player_names, stats):
    #given a list of 5 players in role order, return a single row DF with combined stats.
    assert len(player_names)==5
    roles = ["TOP", "JG", "MID", "AD", "SP"]
    features = {}

    for name, role in zip(player_names, roles):
        #get player
        row = stats[stats["PLAYER"]==name]
        if row.empty:
            raise ValueError(f"player {name} not found (case sensitive)")
        
        row = row.iloc[0]
        
        #get stats
        for col in stats.columns:
            if col == "PLAYER":
                continue
            features[f"B{role}_{col.upper()}"] = row[col]

    return pd.DataFrame([features])

def get_redteam_player_stats(player_names, stats):
    #given a list of 5 players in role order, return a single row DF with combined stats.
    assert len(player_names)==5
    roles = ["TOP", "JG", "MID", "AD", "SP"]
    features = {}

    for name, role in zip(player_names, roles):
        #get player
        row = stats[stats["PLAYER"]==name]
        if row.empty:
            raise ValueError(f"player {name} not found (case sensitive)")
        
        row = row.iloc[0]
        
        #get stats
        for col in stats.columns:
            if col == "PLAYER":
                continue
            features[f"R{role}_{col.upper()}"] = row[col]

    return pd.DataFrame([features])

def get_blueteam_champs(champ_names, stats):
    
    champ_cols = [col for col in stats.columns if col.split("_")[-1] == "BLUE"]
    champs = {}

    #set everything to 0
    for col in champ_cols:
        champs[col] = 0


    roles = ["TOP","JG","MID","AD","SP"]

    for i, champ in enumerate(champ_names):
        role = roles[i]
        col = f"{champ.upper()}_{role}_BLUE"

        if col in champs:
            champs[col] = 1
        else:
            print(f"{col} not in the data")

    return pd.DataFrame([champs])

def get_redteam_champs(champ_names, stats):
    
    champ_cols = [col for col in stats.columns if col.split("_")[-1] == "RED"]
    champs = {}

    #set everything to 0
    for col in champ_cols:
        champs[col] = 0


    roles = ["TOP","JG","MID","AD","SP"]

    for i, champ in enumerate(champ_names):
        role = roles[i]
        col = f"{champ.upper()}_{role}_RED"

        if col in champs:
            champs[col] = 1
        else:
            print(f"{col} not in the data")

    return pd.DataFrame([champs])

def get_whole_data(bluechamps,redchamps,blueplayers,redplayers):
    return pd.concat([bluechamps, redchamps,blueplayers,redplayers],axis =1)