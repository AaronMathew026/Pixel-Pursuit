import pygame
import sqlite3
import tkinter
import customtkinter
from tkinter import *
from tkinter import messagebox
import hashlib



global AM_secure_login_system
## Stores scores for leaderboard.
def leaderboard_database(): #  intialise the leaderboard databse
    conn = sqlite3.connect("leaderboard.db")
    c = conn.cursor()
    c.execute('''
               CREATE TABLE IF NOT EXISTS leaderboard (
               UserID INTEGER PRIMARY KEY,Username TEXT,
               Score INTEGER, Time REAL,Kills INTEGER, 
               FOREIGN KEY (UserID) REFERENCES players(userID))''')
    print("Leaderboard database has been created") # creates a database for the leaderboard 
    
    pre_scores = [
        ("admin","102","300","71"),
        ("AaronGaming3772","163","402","64"),
        ("Play135285","54","602","1"),
        ("BeatzOnOsu","999","30","999"),
        ("SC1_Synctify","2","2900","1"),
    ] # these are the default scores for the leaderboard
    for Username,Score,Time,Kills in pre_scores:
         c.execute("SELECT * FROM leaderboard WHERE Username =?",(Username,))
         if not c.fetchone():
              c.execute("INSERT INTO leaderboard (Username,Score,Time,Kills)VALUES(?,?,?,?)", (Username,Score,Time,Kills))
    conn.commit()
    conn.close() 


# Grabs the scores of each player for sorting 
def leaderboard_Score_Grabber():

    Current_Scores = [] # creates a list for the scores that are in the leaderboard database
    conn = sqlite3.connect("leaderboard.db")
    c = conn.cursor()
    c.execute("SELECT Score FROM leaderboard")
    Scores = c.fetchall()
    conn.close()
    
    print("Storing scores in array")
    for score in Scores:
        Current_Scores.append(int(score[0]))
        # appends each score onto the Current_Scores list
    return Current_Scores
def leaderboard_Time_Grabber():

    Current_Times = [] # creates a list for the scores that are in the leaderboard database
    conn = sqlite3.connect("leaderboard.db")
    c = conn.cursor()
    c.execute("SELECT Time FROM leaderboard")
    Scores = c.fetchall()
    conn.close()
    
    print("Storing scores in array")
    for score in Scores:
        Current_Times.append(int(score[0]))
        # appends each score onto the Current_Scores list
    print("NEGATOR",Current_Times)
    return Current_Times

def leaderboard_Kill_Grabber():

    Current_Kills = [] # creates a list for the scores that are in the leaderboard database
    conn = sqlite3.connect("leaderboard.db")
    c = conn.cursor()
    c.execute("SELECT Kills FROM leaderboard")
    Scores = c.fetchall()
    conn.close()
    
    print("Storing scores in array")
    for score in Scores:
        Current_Kills.append(int(score[0]))
        # appends each score onto the Current_Scores list
    return Current_Kills

#prints database scores
def print_database_scores():
    conn = sqlite3.connect("leaderboard.db")
    c = conn.cursor()
    c.execute("SELECT * FROM leaderboard")
    users = c.fetchall()
    conn.close()

    print("Current scores in the database:")
    for user in users:
        print(user)    

# Print all current users 
def print_all_users():
    u = 0
    conn = sqlite3.connect("players.db")
    c = conn.cursor()
    c.execute("SELECT * FROM players") # * selects all records from players
    users = c.fetchall() # Fetches all rows of results.
    conn.close()

    #Prints out all current registered users.
    print("Current users in the database:")
    for x in users:
        u +=1
        print(x)
    
    
    return u , users
   
########### MERGESORT ALGORITHM #############
# Sorts the scores of the players --- REFERENCE --https://www.youtube.com/watch?v=cVZMah9kEjI
def leaderboard_mergesort(Current_Scores):
    if len(Current_Scores)>1:
            left = Current_Scores[:len(Current_Scores)//2]
            right = Current_Scores[len(Current_Scores)//2:]
    
            # the function calls itself reptitively on each right and left  till the list is only 1 unit wide
            leaderboard_mergesort(left)
            leaderboard_mergesort(right)

            #the merge
            l = 0
            r = 0
            m = 0  # merged array index
            # checks whether there are elements in the left and right 
            while l < len(left) and r<len(right):
                if left[l] < right[r]:
                    Current_Scores[m] = left[l]
                    l = l+1 # moves the left pointer to the next item
                    m = m+1
                    # if the score on the left  is smaller, it adds it tot he current scores
                else:
                    # if the element in the right  is smaller or equal to the left , add it to the current scores
                    Current_Scores[m] = right[r]
                    r = r+1
                    m = m+1
            while l <len(left):
                Current_Scores[m] = left[l]
                l = l+1
                m = m+1
            while r <len(right):
                Current_Scores[m] = right[r]
                r = r+1
                m = m+1
    
# Displays the leaderboard scores  in console
def leaderboard_score_display(Current_Scores):
    print("HAWKJOHAAN",Current_Scores)
    if Current_Scores[0] < Current_Scores[len(Current_Scores)-1]:
        Current_Scores.reverse() # reversed the current sores, ordered# reversed the current sores, ordered
    count = 1
    positions = []

    conn = sqlite3.connect("leaderboard.db")
    c = conn.cursor()
    for i in Current_Scores:
        c.execute("SELECT Username FROM leaderboard WHERE Score = ?",(i,))
        Player = c.fetchall()

        for user in Player:
            positions.append(user)
            count = count +1
    conn.close()

    
    
    #print("positions : ",positions)

             
         
    #print("current scores :",Current_Scores)
    return positions, Current_Scores
def leaderboard_time_display(Current_Scores):
    if Current_Scores[0] > Current_Scores[len(Current_Scores)-1]:
        Current_Scores.reverse() # reversed the current sores, ordered
    print("Current times in inverse")
    count = 1
    positions = []

    conn = sqlite3.connect("leaderboard.db")
    c = conn.cursor()
    for i in Current_Scores:
        c.execute("SELECT Username FROM leaderboard WHERE Time = ?",(i,))
        Player = c.fetchall()

        for user in Player:
            positions.append(user)
            count = count +1
    conn.close()

    
    
    print("positions : ",positions)

             
         
    print("current scores :",Current_Scores)
    return positions, Current_Scores
def leaderboard_kill_display(Current_Scores):
    print("CURRENT KILLS",Current_Scores)
    if Current_Scores[0] < Current_Scores[len(Current_Scores)-1]:
        Current_Scores.reverse() # reversed the current sores, ordered # reversed the current sores, ordered
    count = 1
    positions = []

    conn = sqlite3.connect("leaderboard.db")
    c = conn.cursor()
    for i in Current_Scores:
        c.execute("SELECT Username FROM leaderboard WHERE Kills = ?",(i,))
        Player = c.fetchall()

        for user in Player:
            positions.append(user)
            count = count +1

    conn.close()

    
    
    #print("positions : ",positions)

             
         
    #print("current scores :",Current_Scores)
    return positions, Current_Scores




def credential_database():
    conn = sqlite3.connect("players.db")
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS players
                 (userID INTEGER PRIMARY KEY, username TEXT, password TEXT,level_1_state,level_2_state,level_3_state)''')
    
    pre_users = [
        ('admin', 'password2024',"Complete","Incomplete","Incomplete"),
        ('AaronGaming3772', 'AlexLovesGorillas',"Complete","Complete","Complete"),
        ('Play135285', 'AnkiOverdrive',"Complete","Complete","Complete"),
    ]

    for username,password,level_1_state,level_2_state,level_3_state in pre_users:
         c.execute("SELECT * FROM players WHERE username=?", (username,))
         # If program didnt select any users, it will insert the values into table.
         if not c.fetchone():
              c.execute("INSERT INTO players (username, password,level_1_state,level_2_state,level_3_state) VALUES (?,?,?,?,?)", (username, password,level_1_state,level_2_state,level_3_state))
    conn.commit()
    conn.close()
def grab_user_level_status(user):
    conn = sqlite3.connect("players.db")
    c = conn.cursor()
    c.execute("SELECT level_1_state,level_2_state,level_3_state FROM players WHERE username  = ?",(user,))
    level_statuses = c.fetchone()
    return level_statuses
def Items():
    conn = sqlite3.connect("Items.db")
    c = conn.cursor()
    c.execute('''
              CREATE TABLE IF NOT EXISTS Items(
              ItemID INTEGER PRIMARY KEY,
              Item_Name TEXT NOT NULL)
                  ''')

    # these are the default items in the items database, this can change, and be added more items
    Items_List = [
        ("Small_Money_Bag",),
        ("Large_Money_Bag",),
        ("Bolt_Cutters",),
        ("Rope",),
        ("Mask",),
        ("Shovel",),
        ("Milo",),
        ("fortnitebattlepass,",)
    ]
    for item in Items_List:
        c.execute("SELECT Item_Name FROM Items WHERE Item_Name = ?",(item))
        items = c.fetchone()
        if items == None:
            print("Currently not in table, inserting...")
            c.execute("INSERT INTO items (Item_Name) VALUEs (?)",item)
    conn.commit()
    conn.close()


def inventory():
    conn_players = sqlite3.connect("players.db")
    c_players = conn_players.cursor()
    c_players.execute('''
                      SELECT UserID, username FROM players'''
                      
    )
    users = c_players.fetchall()
    c_players.close()
    # selects the userid for each player in the player.db
    conn_items = sqlite3.connect("Items.db")
    c_items = conn_items.cursor()
    c_items.execute("SELECT Item_Name FROM Items")
    item_list = c_items.fetchall()
    print(item_list)
    conn_items.close()
    conn_inventory = sqlite3.connect("inventory.db")
    c_inventory = conn_inventory.cursor()
    
    
    c_inventory.execute('''
              CREATE TABLE IF NOT EXISTS inventory(
              UserId INTEGER PRIMARY KEY,
              Username TEXT,
              ItemID1 TEXT,
              ItemID2 TEXT,
              ItemID3 TEXT,
              ItemID4 TEXT,
              ItemID5 TEXT,
              FOREIGN KEY (UserId) REFERENCES players(UserID),
              FOREIGN KEY (ItemID1) REFERENCES Items(Item_Name),
              FOREIGN KEY (ItemID2) REFERENCES Items(Item_Name),
              FOREIGN KEY (ItemID3) REFERENCES Items(Item_Name),
              FOREIGN KEY (ItemID4) REFERENCES Items(Item_Name),
              FOREIGN KEY (ItemID5) REFERENCES Items(Item_Name),
              FOREIGN KEY (username) REFERENCES players(username)
              )
              ''')
    #c_inventory.execute("UPDATE inventory SET ItemID1 = ?, ItemID2 = ?,ItemID3 = ?,ItemID4 = ?,ItemID5 = ? WHERE UserID = 1",("Small_Money_Bag","Bolt_Cutters","Milo","Rope","Mask"))
    # for each player in the users list, insert their items into the inventory table
    for player in users:

        c_inventory.execute ("SELECT UserId FROM inventory WHERE UserId = ?",(player[0],))
        playerinfo = c_inventory.fetchone()
        if playerinfo == None:
            print("Database Record is not allocated, allocating space now.",player)
            c_inventory.execute('''INSERT INTO inventory (UserId,Username)  VALUES (?,?)
                    ''',player)
            
    print("inventory Has been Updated")
    conn_inventory.commit()
    conn_inventory.close()


# whenever a game is finished, this function is ran to update the players inventory with new items they have collected
def update_inventory(player_inventory,active_session):
    print("Current Player Inventory", player_inventory)
    print("User:",active_session)
    conn = sqlite3.connect("inventory.db")
    c = conn.cursor()
    c.execute('''UPDATE inventory SET ItemID1 = ?,ItemID2 = ?,ItemID3 = ?,ItemID4 = ?,ItemID5 = ? WHERE Username = ?''',(player_inventory[0][0],player_inventory[0][1],player_inventory[0][2],player_inventory[0][3],player_inventory[0][4],active_session))
    print("Inventory updated!")
    conn.commit()
    conn.close()

## test the inventory.
def temp_inventory_updator(user):
    conn = sqlite3.connect("inventory.db")
    c = conn.cursor()
    c.execute('''UPDATE inventory SET ItemID1 = ?,ItemID2 = ?,ItemID3 = ?,ItemID4 = ?,ItemID5 = ? WHERE Username = ?''',(None,None,None,None,None,user))
    print("Inventory updated!")
    conn.commit()
    conn.close()


#temp_inventory_updator()
AM_secure_login_system = {} # sets up the dictionary containing all the hashed usernames and passwords

def hashing_func(data):
    hashed = hashlib.sha256(data.encode()).hexdigest() # perfoms an hash function on the data specified in the parameter
    return hashed
    

def grab_and_insert_secure():
    conn = sqlite3.connect("players.db")
    c = conn.cursor()
    c.execute('SELECT username, password FROM players')
    players = c.fetchall() # fetches all useranmes and passwords from the players.db
    for i in range (len(players)):
        #seperates the usernames and passworfs
         username = players[i][0]
         password = players[i][1]
         username_encrypt = hashing_func(username) # hashes both username and password
         password_encrypt = hashing_func(password)
         
         if username_encrypt not in AM_secure_login_system: # checks whether the username is not already in the 
             AM_secure_login_system[username_encrypt] = password_encrypt
             
    print(AM_secure_login_system)
#credential_database()