from bs4 import BeautifulSoup
import requests
import numpy as np  
import pandas as pd
from pathlib import Path

#initialize df
roles = ['TOP', 'JG', 'MID', "AD", "SP"]

cols = (
    [f"B{role}" for role in roles] +
    [f"R{role}" for role in roles] +
    [f"B{role}player" for role in roles] +
    [f"R{role}player" for role in roles] +
    ["BWIN", "RWIN"]
)

df = pd.DataFrame(columns=cols)

#iterate through each game
url1 = 'https://gol.gg/game/stats/'
url2 = '/page-game/'
for x in range(62978, 72649):
    game = {}
    urlgame = str(x)

    url = url1 + urlgame + url2
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                      "AppleWebKit/537.36 (KHTML, like Gecko) "
                      "Chrome/120.0.0.0 Safari/537.36",
        "Accept-Language": "en-US,en;q=0.9",
        "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8"
    }

    site = requests.get(url, headers = headers)

    soup = BeautifulSoup(site.text,'html.parser')

    #find the table for each side, if nothing just skip
    picks_tables = soup.find_all('table', class_ = "playersInfosLine footable toggle-square-filled")
    if len(picks_tables) < 2:
        print(f"skipping game {x}")
        continue
    picks_blue = picks_tables[0]
    picks_red = picks_tables[1]

    #find the winning side
    side_divs = soup.find_all("div", class_ = ["red-line-header", "blue-line-header"])
    for div in side_divs:
        text = div.get_text(strip = True)
        if "WIN" in text:
            if "red-line-header" in div["class"]:
                game["BWIN"] = 0
                game["RWIN"] = 1
            else:
                game["BWIN"] = 1
                game["RWIN"] = 0

    #make a list of picked champs and players for each side
    champs_list_blue = []
    champs_list_red = []
    players_list_blue = []
    players_list_red = []
    rows_blue = picks_blue.find_all('a')
    for row in rows_blue:
        if row.get("class") == ["link-blanc"]:
            players_list_blue.append(row.text.strip())
        champ_imgs = row.find_all("img", class_ = "champion_icon rounded-circle")
        for champ_img in champ_imgs:
            champion = champ_img["alt"]
            champs_list_blue.append(champion)
    rows_red = picks_red.find_all('a')
    for row in rows_red:
        if row.get("class") == ["link-blanc"]:
            players_list_red.append(row.text.strip())
        champ_imgs = row.find_all("img", class_ = "champion_icon rounded-circle")
        for champ_img in champ_imgs:
            champion = champ_img["alt"]
            champs_list_red.append(champion)

    #check for index errors 
    if len(champs_list_blue) < 5 or len(champs_list_red) < 5 or len(players_list_blue) <5 or len(players_list_red) <5:
        print(f"skipping game {x}")
        continue
    #make a row for the match
    for i, role in enumerate(roles):
        game[f"B{role}"] = champs_list_blue[i]
        game[f"R{role}"] = champs_list_red[i]
        game[f"B{role}player"] = players_list_blue[i]
        game[f"R{role}player"] = players_list_red[i]
    #add it to the dataframe
    match_df = pd.DataFrame([game])
    df = pd.concat([df, match_df], ignore_index= True)
#turn it to a csv file
filepath = Path('/home/hibikk1/lol-learn/data/data.csv')
filepath.parent.mkdir(parents=True, exist_ok=True) 
df.to_csv(filepath)