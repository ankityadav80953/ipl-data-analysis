import pandas as pd
from sqlalchemy import create_engine
import matplotlib.pyplot as plt
import seaborn as sns

# Load the csv file into a pandas  DataFrame
df=pd.read_csv("Match_info.csv")

# Map and replace 'Deccan Chargers' with 'Sunrisers Hydrabad'
df['team1']=df['team1'].replace('Deccan Chargers','Sunrisers Hydrabad')
df['team2']=df['team2'].replace('Deccan Chargers','Sunrisers Hydrabad')

# also fix the 'winner' column if your dataset has one
if 'winner' in df.columns:
    df['winner']=df['winner'].replace('Deccan Chargers','Sunrisers Hydrabad')

# data cleaning
print("Task 1- Missing value cleaning")
print('-'*60)
    
df['winner']=df['winner'].fillna("No result")
df['city']=df['city'].fillna("None")
df['eliminator']=df['eliminator'].fillna("playoffs")
print(df.isnull().sum())
print('-'*60)
    
# save the cleaned data into a new csv file
df.to_csv("ipl_clean_data.csv",index=False)
    
# connecting to mysql Database
try:
    Database_url=("mysql+mysqlconnector://root:Password@localhost/ipl_matches")
    engine=create_engine(Database_url)

    df.to_sql(name='ipl_table',con=engine,if_exists='replace',index=False)
    print("successfully connected to mysql")

    # Reading data from mysql
    print('-'*60)

    print("Tast 2- Reading data from mysql")
    print('-'*60)
    df=pd.read_sql("SELECT * FROM ipl_table",con=engine)
    pd.set_option('display.max_colwidth',15)
    print(df)
    print('-'*60)

    # Team wins by city(groupby)
    print("Task 3- Team Dominane by city")
    print('-'*60)
    dominance=df.groupby(['city','winner']).size().sort_values(ascending=False)
    print(dominance)
    print("-"*60)

    # Total Toss wins by Teams
    print("Task 4- Tatal Toss wins by Teams")
    print("-"*60)
    win_toss=df.groupby(['team1','team2'])['toss_winner'].count().sort_values(ascending=False)
    print(win_toss)
    print('-'*60)
    
    
    print("Visualization using Matplotlib and seaborn")
    print('-'*60)

    print("Tast 5-  Top 10 players of the match")
    sns.set_theme(style='darkgrid')
    plt.figure(figsize=(10,6))

    top_players=df['player_of_match'].value_counts().head(10)
    sns.barplot(x=top_players.index,y=top_players.values,palette="Blues_r")
    plt.title("Top 10 players of the match")
    plt.xlabel("player Name")
    plt.ylabel("Number of Awards")

    plt.tight_layout()
    

    print('-'*60)

    print("Task 6- Ipl Most wins categorized by Toss Decision")
    print('-'*60)
    sns.set_theme(style="dark")
    new=df['winner'].value_counts().index

    plt.figure(figsize=(10,5))
    sns.countplot(x=df['winner'],data=df,hue='toss_decision',palette='Accent',order=new)
    plt.title("Ipl Teams wins categorized by Toss Decision")
    plt.xlabel('Winning Team')
    plt.ylabel('Number of wins')
    plt.xticks(rotation=70,fontsize=8)
    plt.tight_layout()
    plt.show()
    print("-"*60)

    # export clean data to excel
    print("Task 7- Exporting cleaned Data to Excel")
    print("-"*60)

    df.to_excel("ipl_project.xlsx",index=False)
    print("Successfully  file save in excel")
    print('-'*60)

except Exception as e:
    print(f"Error occur{e}")




