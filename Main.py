import moviepy
import re
import json
from moviepy import *
from Sprites import *
from Settings import *
from Databases import *
import pygame 
from pygame.locals import QUIT
import sys 
import sqlite3
import customtkinter
import tkinter
from tkinter import *
from tkinter import messagebox
from sys import exit
import math
import pytmx
from Map_Loader_CS import load_tilemap
import random
from pygame.sprite import Group
import time
from pygame import mixer
mixer.init()
pygame.init() # Initialise Program
                            ############# SETTING SCREEN UP ################
Screen = pygame.display.set_mode((ScreenWidth, ScreenHeight)) 
pygame_icon = pygame.image.load(r"Images\General\inventory\milo.png")

                                    ######### LOADING IMAGES ##########
pygame.display.set_icon(pygame_icon)  
three_lives = pygame.image.load(r"Images\General\three_lives.png").convert_alpha()
three_lives = pygame.transform.scale(three_lives, (three_lives.get_width()//4, three_lives.get_height()//4))
two_lives = pygame.image.load(r"Images\General\two_lives.png").convert_alpha()
two_lives = pygame.transform.scale(two_lives,(two_lives.get_width()//4,two_lives.get_height()//4))
one_life = pygame.image.load(r"Images\General\one_life.png").convert_alpha()
one_life = pygame.transform.scale(one_life, (one_life.get_width()//4, one_life.get_height()//4))
no_lives = pygame.image.load(r"Images\General\no_lives.png").convert_alpha()
no_lives = pygame.transform.scale(no_lives, (no_lives.get_width()//4, no_lives.get_height()//4))
pygame.display.set_caption("Pixel Pursuit Demo") 

background = pygame.image.load(r"Images\Splash Screen\Splash_Screen_Background.png").convert_alpha()
background = pygame.transform.scale(background, (ScreenWidth, ScreenHeight))

pygame.mouse.set_visible(False)
mouse_cursor = pygame.image.load(r"Images\Cursor.png")
Login_Background = pygame.image.load(r"Images\Login Menu\Login_Background.jpg").convert_alpha()
Login_Background = pygame.transform.scale(Login_Background, (ScreenWidth, ScreenHeight))
Login_Popup = pygame.image.load(r"Images\Login Menu\Login_pop_up_Rect.png").convert_alpha()
Login_Popup = pygame.transform.scale(Login_Popup, (ScreenWidth / 1.2, ScreenHeight / 1.2))
Utextbox = pygame.image.load(r"Images\General\Text_Box.png").convert_alpha()
Ptextbox = pygame.image.load(r"Images\General\Text_Box.png").convert_alpha()

User_Display = pygame.image.load(r"Images\Databases\Untitled-1.png").convert_alpha()
User_Display = pygame.transform.scale(User_Display, (ScreenWidth / 1.2, ScreenHeight / 1.2))

                                ########## SETTING UP FONTS ##########
Titlefont = pygame.font.Font(r"Fonts\FFFFORWA.TTF", 100)
font_size = 50  # Smaller font size
font = pygame.font.Font(r"Fonts\FFFFORWA.TTF", font_size) 
Subfont = pygame.font.Font(r"Fonts\FFFFORWA.TTF", 65)
Player_Health_Font = pygame.font.Font(r"Fonts\FFFFORWA.TTF", 20)
Positions_font = pygame.font.Font(r"Fonts\FFFFORWA.TTF", 20)
input_font = pygame.font.Font(r"Fonts\FFFFORWA.TTF", 20)
timer_font = pygame.font.Font(r"Fonts\FFFFORWA.TTF", 30)
pygame.mixer.init()


Leaderboard_bg = pygame.image.load(r"Images\Login Menu\Login_Background.jpg").convert_alpha()
Leaderboard_bg = pygame.transform.scale(Leaderboard_bg, (ScreenWidth, ScreenHeight))
leaderboard_table = pygame.image.load(r"Images\Leaderboard\Leaderboard _Table.png").convert_alpha()
level_selector_bg = pygame.image.load(r"Images\Level Selector\level_Selector_BG.jpg").convert()
Corner_Shop_bg = pygame.transform.scale(pygame.image.load(r"Images\Level_1\C_S_Background.jpg").convert_alpha(), (ScreenWidth, ScreenHeight))

CHRSEL_B = pygame.image.load(r"Images\Character Selector\Character_Selector_BASE.jpg").convert_alpha()
CHRSEL_M = pygame.image.load(r"Images\Character Selector\Character_Selector_M.jpg").convert_alpha()
CHRSEL_F = pygame.image.load(r"Images\Character Selector\Character_Selector_F.jpg")

bullet_image = pygame.image.load(r"Images\General\Weapons\Bullet.png").convert_alpha()

# Colors
normal_color = (255, 255, 255)
hover_color = (169, 169, 169)

white = (255, 255, 255)
black = (0, 0, 0)

# Default Active Session will be "admin" user
active_session = "admin"

                            ########## ITEM IMAGES AND HOTBAR ##########
hotbar_image = pygame.image.load(r"Images\General\hotbar.png").convert_alpha()
Small_Money_Bag = pygame.image.load(r"Images\General\inventory\Small_Money_Bag.png").convert_alpha()
Large_Money_Bag = pygame.image.load(r"Images\General\inventory\large_money_bag.png").convert_alpha()
Bolt_Cutters = pygame.image.load(r"Images\General\inventory\bolt_cutters.png").convert_alpha()
Rope = pygame.image.load(r"Images\General\inventory\Rope.png").convert_alpha()
Mask = pygame.image.load(r"Images\General\inventory\Mask.png").convert_alpha()
Homeless_Man_Shovel = pygame.image.load(r"Images\General\inventory\Shovel.png").convert_alpha()
dog = pygame.image.load(r"Images\General\inventory\milo.png")
battlepass = pygame.image.load(r"Images\General\inventory\battlepass.png")

                        ########## SETTING UP THE ITEM IMAGES DICTIONARY ##########
# Setting up dictionary for item images, allows it to be called by name
item_images = {
    "Small_Money_Bag": Small_Money_Bag,
    "Bolt_Cutters": Bolt_Cutters,
    "Large_Money_Bag": Large_Money_Bag,
    "Rope": Rope,
    "Mask": Mask,
    "Shovel": Homeless_Man_Shovel,
    "Milo": dog,
    "battlepass":battlepass,

}
# this class handles all the functions related to the items
class Item_Functions():
    # passing through the player allows me to control the instance of the player and its attributes
    def __init__(self,player,inventory):
        self.inventory = inventory
        self.player = player
        self.item_selected = None
        self.item_selected_index = None
        self.Small_Money_Bag_selected = False
        self.Large_Money_Bag_selected = False
        self.Rope_selected = False
        self.Milo_selected = False
        self.Shovel_selected = False
        self.Mask_selected = False
        self.Bolt_cutters = False
        self.key_pressed = False
        self.battlepass_selected = False
        self.item_selected = None
        
    # This allows me to check what is in the playes hand, and the index of where in the inventory this item is
    def check_for_item_selected(self): 
        # grabs the item selected from the players inventory
        self.item_selected = self.player.in_hand
    def use_item(self):
        # cycles through each item in the variable item_selected and runs its functions
        # if the item the player is currently holding is detected, it will load that specfic method only when the player clicks the use item button
        if self.item_selected == "Small_Money_Bag":
            print("Small Money Bag Selected")
            self.Small_Money_Bag_Functions()
        if self.item_selected == "Large_Money_Bag":
            print("Large Money Bag Selected")
            self.Large_Money_Bag_Functions()
        if self.item_selected == "Bolt_Cutters":
            print("Bolt Cutters Selected")
            self.Bolt_Cutters_Functions()
        if self.item_selected == "Rope":
            print("Rope Selected")
            self.Rope_Functions()
        if self.item_selected == "Milo":
            print("Milo Selected")
            self.Milo_Functions()
        if self.item_selected == "Mask":
            print("Mask Selected")
            self.Mask_Functions()
        if self.item_selected == "Shovel":
            print("Shovel Selected")
            self.Shovel_Functions()
        if self.item_selected == "battlepass":
            self.battlepass_functions()
        
    def battlepass_functions(self):
        mixer.music.load(r"Audios\are-you-serious-right-neow-bro.mp3")
        mixer.music.play() 
        if self.key_pressed == True:
            self.player.current_health = self.player.current_health + 100   
            inventory_list = list(self.player.inventory[0])
            inventory_list[self.player.inventory_index] = None
            # Update players inventory back into a tuple, 
            self.player.inventory = [tuple(inventory_list)]
            # makes sure that the item isnt being continuesly used.
            self.key_pressed = False
    def Small_Money_Bag_Functions(self):
        # The small money bag has the ability to increase the players score
        if self.key_pressed == True:
            # small money bag adds 50 to the players score
            self.player.score += 50
            inventory_list = list(self.player.inventory[0])
            inventory_list[self.player.inventory_index] = None
            # Update players inventory back into a tuple, 
            self.player.inventory = [tuple(inventory_list)]
            # makes sure that the item isnt being continuesly used.
            self.key_pressed = False
    
    def Large_Money_Bag_Functions(self):
        # This works in the same way as the small money bag, instead increasing the score by 100
        if self.key_pressed == True:
            # large money bag adds 100 to the players score
            self.player.score += 100
            # Convert  tuple to list for modification
            inventory_list = list(self.player.inventory[0])
            inventory_list[self.player.inventory_index] = None
            # Update players inventory
            self.player.inventory = [tuple(inventory_list)]
            self.key_pressed = False
            
    def Bolt_Cutters_Functions(self):
        # Bolt cutters works differently compared to the money bag, doesnt perform anything directly onto the player.
        if self.key_pressed == True:
            # sets players bolt cutters used to true.
            self.player.Bolt_cutters_used = True
            inventory_list = list(self.player.inventory[0])
            inventory_list[self.player.inventory_index] = None
            # Update players inventory 
            self.player.inventory = [tuple(inventory_list)]
            self.key_pressed = False
            #
    def Milo_Functions(self):
        # Milo works for the enemy instance, which is passed through the player  which is also linked with the enemy class.
        
        if self.key_pressed == True:
            mixer.music.load(r"Audios\ishowspeed-barks-at-his-sheets.mp3")
            mixer.music.play()  
            # Apply milo_selected to all enemies in the list
            for enemy in self.player.enemy:
                enemy.milo_selected = True
                # Sets the time in which the button has been clicked, so that it can calculate how long the effects of milo should last
                enemy.last_interaction_time = pygame.time.get_ticks()
            
            # Update inventory
            inventory_list = list(self.player.inventory[0])
            inventory_list[self.player.inventory_index] = None
            self.player.inventory = [tuple(inventory_list)]
            self.key_pressed = False
        
        
def MouseTrack():
        # Gets the position of the mouse
        x,y = pygame.mouse.get_pos()
        # default mouse position will be the centre of screen
        x -= mouse_cursor.get_width()/2
        y -= mouse_cursor.get_height()/2
        Screen.blit(mouse_cursor,(x,y))


    
leaderboard_database()
print_database_scores()

# user functions class allows for handling the users data.
class user_functions():
    def __init__(self,username,player):
        self.username = username
        self.session = active_session
        self.player = player
        self.score = 0
        self.time = 0
        self.player_kills = 0
        self.total_score = 0
    def update_user_completion(self,level):
        conn = sqlite3.connect("players.db")
        c = conn.cursor()
        if level == 1:
            print("Player can now move onto the next level")
            c.execute("UPDATE players SET level_2_state = 'Complete' WHERE username = ? ",(self.username,))
        
            conn.commit()
            conn.close()
        elif level == 2:
            c.execute("UPDATE players SET level_3_state = 'Complete' WHERE username = ? ",(self.username,))
            conn.commit()
            conn.close()
            
        
    def calculate_total_score(self):
        ENEMY_MULTIPLIER = 10  # Points per enemy killed
        TIME_PENALTY = 2       # Points deducted per second 
            
         # Total score calculation
        total_score = self.score + (self.player_kills * ENEMY_MULTIPLIER) - (self.time * TIME_PENALTY)
        self.total_score = math.trunc(total_score)
    
    #adds the score to the players score
    def addscore(self):
        self.time = int(self.time)
        conn = sqlite3.connect("leaderboard.db")
        c = conn.cursor()
        
        # Check if the user already exists in the database
        c.execute("SELECT Score FROM leaderboard WHERE Username = ?", (self.username,))
        result = c.fetchone()
        print("PREVIOUS SCORE",result)
        
        if result is not None:
            # Extract the score from the tuple
            score = result[0]
            print("OLD SCORE",score)
            print("NEW SCORE",self.total_score)
            
            if self.total_score > score:
                print("new score is higher than old score")
                c.execute("UPDATE leaderboard SET Score = ?, Time = ?,Kills = ? WHERE Username = ?", 
                          (self.total_score, self.time,self.player_kills ,self.username))
                print("Leaderboard updated")
            else:
                print("Current score is not higher")
        else:
            # User does not exist, insert a new record
            c.execute("INSERT INTO leaderboard (Username, Score, Time,Kills) VALUES (?, ?, ?,?)", 
                      (self.username, self.total_score, self.time,self.player_kills))
            print("New user added to the leaderboard!")
        
        conn.commit()
        conn.close()
        print("Leaderboard updated!")
        
        pass
                        ########### SQL SORT ###############
def SQL_sort_usernames():
    conn = sqlite3.connect("leaderboard.db")
    c = conn.cursor()
    c.execute("SELECT Username FROM leaderboard ORDER BY Username ASC")
    users = [row[0] for row in c.fetchall()]
    return users

# for the leaderboard, this class allows for the user to search for a username and display their data
class display_user_search():
    # When initalising, passing through the player to be searched username into the class.
    def __init__(self,search_user):
        self.search_user = search_user
        
    
    # this function grabs only the usernames of all current users  to prepare for a bubble sort
    def grab_users(self):
        conn = sqlite3.connect("leaderboard.db")
        c = conn.cursor()
        c.execute("SELECT Username FROM leaderboard")  
        users = c.fetchall()
        # sets a seperate list for the usernames, as tuples are painful to work with
        usernames_list = []
        for user in users: # cycles through each user in the list
            # adds each username to the list created above
            usernames_list.append(user[0])
        # sorts the list
        usernames_list = SQL_sort_usernames() # sorts the list using the bubble sort algorithm
        # searches for the username in the list
        user_found = self.binary_search(usernames_list,self.search_user)
        return user_found    
    ########## BINARY SEARCH ALGORITHM ##########
    # this function searches for the username in the list
    def binary_search(self, usernames_list, search_user):
        # sets the low and high variables
        low = 0
        high = len(usernames_list) - 1
        found = False
        print("Searching for:", search_user)
        print("total length of list:", len(usernames_list))
        print("low:", low, "high:", high)
        # while the low value is less than or equal to the high value
        while low <= high:
            # sets the midpoint to the average of the low and high values
            midpoint = (low + high) // 2
            print("Current midpoint:", midpoint, "user at midpoint:", usernames_list[midpoint])
            # if the user is found at the midpoint
            if usernames_list[midpoint] == search_user:
                print("User found! at index:", midpoint)
                return usernames_list[midpoint]
            # if the user is less than the midpoint
            elif usernames_list[midpoint] > search_user:
                print("User is less than midpoint, searching left half") 
                high = midpoint - 1
            # if the user is greater than the midpoint
            else:
                print("User is greater than midpoint, searching right half")
                low = midpoint + 1
        # if the user is not found, return none
        print("User not found")
        return None
    
    
    
    # this functions grabs the specific user from database
    def grab_user(self,user):
        conn = sqlite3.connect("leaderboard.db")
        c = conn.cursor()
        c.execute("SELECT * FROM leaderboard WHERE Username=?",(user,))
        # fetches one user from the database SQL result
        username_data = c.fetchone()
        return username_data
    
    
    
    
    # this function displays the user data on screen
    def display_search(self, user_data):
        Screen.blit(User_Display, (100, 50))
        
        if user_data is None:
            username_text = "None"
            score_text = "None"
            time_text = "None"
        else:
            # Sets the username to uppercase, when displaying the Username
            username_text = (str(user_data[1])).upper()
            score_text = str(user_data[2])
            time_text = str(user_data[3])
        
        username_text = Positions_font.render(username_text, True, (normal_color))
        username_text_rect = username_text.get_rect(center=(ScreenWidth // 2 + 10, ScreenHeight // 2 - 100))
        Screen.blit(username_text, username_text_rect)
        
        score_text = Positions_font.render(score_text, True, (normal_color))
        score_text_rect = score_text.get_rect(center=(ScreenWidth // 2 + 100, ScreenHeight // 2 - 25))
        Screen.blit(score_text, score_text_rect)
        
        time_text = Positions_font.render(time_text, True, (normal_color))
        time_text_rect = time_text.get_rect(center=(ScreenWidth // 2 + 100, ScreenHeight // 2 + 50))
        Screen.blit(time_text, time_text_rect)
        
        
        
        
        
        
        
        
# Hop on Minecraft by: PranaavOMG
                                                    
                                                    
                                                    
# Displays the leaderboard menu screen
def Leaderboard():
    leaderboard_to_display = "s"
    leaderboard_s_bg = pygame.image.load(r"Images\Leaderboard\Leaderboard _Score_Table.png")
    leaderboard_t_bg = pygame.image.load(r"Images\Leaderboard\Leaderboard _Time_Table.png")
    leaderboard_k_bg = pygame.image.load(r"Images\Leaderboard\Leaderboard _Kills_Table.png")
    # Creates an instance of the display_user_search class for searching users
    user_search = display_user_search(search_user = None)

    search_user = ""

    input_active = False
    can_display_user = False
    # these set of functions run everytime Leaderboard() is ran,grabs, sorts and displays scores
    print("Leaderboard function loaded")
    scores = leaderboard_Score_Grabber()
    print("UNSORTED", scores)
    leaderboard_mergesort(scores)
    print("SORTED SCORES", scores)
    
    times = leaderboard_Time_Grabber()
    leaderboard_mergesort(times)
    print("sorted times",times)
    
    kills = leaderboard_Kill_Grabber()
    leaderboard_mergesort(kills)
    positions, Scores = leaderboard_score_display(scores)
    while True:
            Screen.blit(Leaderboard_bg,(0,0))
            for event in pygame.event.get():
                if event.type == QUIT:
                    exit()
                # if the mouse button is pressed   
                if event.type == pygame.MOUSEBUTTONDOWN:
                    # if the back button is pressed
                    if back_rect.collidepoint(event.pos):
                        print("Back button pressed")
                        Main_Menu(active_session)  
                    if score_rect.collidepoint(event.pos):
                        print("sorting by score")  
                        positions, Scores = leaderboard_score_display(scores)
                        leaderboard_to_display = "s"
                    if time_rect.collidepoint(event.pos):
                        positions, Scores = leaderboard_time_display(times)
                        leaderboard_to_display = "t"
                    if kill_rect.collidepoint(event.pos):
                        positions, Scores = leaderboard_kill_display(kills)
                        leaderboard_to_display = "k"
                    # if the username input box is selected
                    if input_box_U.collidepoint(event.pos):
                        print("Username box has been selected, input text..")
                        input_active = "username"
                        print(input_active)
                    # if the username input box is not selected
                    else:
                        input_active = None
            
                        can_display_user = False #  This makes sure when the player clicks off]
                        search_user = "" # Sets the variable to blank 
                        print(input_active)
                # if a key is pressed
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_RETURN:
                        print("RETURN key pressed")
                        user_search.search_user = search_user
                        # grabs all users, which then loads up the bubble and binary search sequentially.
                        username = user_search.grab_users()
                        print("Username:",username)
                        can_display_user = True
                        search_user = ""
                        
                    # if the backspace key is pressed
                    elif event.key == pygame.K_BACKSPACE:
                            search_user = search_user[:-1]
                            print("backspace pressed")
                    # if a text is entered
                    else:
                        search_user += event.unicode
                        print("text entered")
            Screen.blit(Leaderboard_bg,(0,0))       
            if leaderboard_to_display == "s":
                Screen.blit(leaderboard_s_bg,(250,140))  
            elif leaderboard_to_display == "t":
                Screen.blit(leaderboard_t_bg,(250,140))
            elif leaderboard_to_display == "k":
                Screen.blit(leaderboard_k_bg,(250,140))
                                       

            MM_Mouse_POS = pygame.mouse.get_pos()                       
            
            # First Position
            First_pos = str(positions[0])
            First_Score = str(Scores[0])
            
            First = Positions_font.render(First_pos,True,(normal_color))
            First_rect = First.get_rect(center=(ScreenWidth // 2 -150, ScreenHeight // 2  -120))
            Screen.blit(First,First_rect)
            
            FirstScore = Positions_font.render(First_Score,True,(normal_color))
            FirstScore_rect = FirstScore.get_rect(center=(ScreenWidth // 2 + 70, ScreenHeight // 2  -120))
            Screen.blit(FirstScore,FirstScore_rect)

            # Second Position
            Second_pos = str(positions[1])
            Second_Score = str(Scores[1])
            
            Second = Positions_font.render(Second_pos,True,(normal_color))
            Second_rect = Second.get_rect(center=(ScreenWidth // 2 -150, ScreenHeight // 2 - 30))
            Screen.blit(Second,Second_rect)
            
            SecondScore = Positions_font.render(Second_Score,True,(normal_color))
            SecondScore_rect = SecondScore.get_rect(center=(ScreenWidth // 2 + 70, ScreenHeight // 2 - 30))
            Screen.blit(SecondScore,SecondScore_rect)

            # Third Position
            Third_pos = str(positions[2])
            Third_Score = str(Scores[2])
            
            Third = Positions_font.render(Third_pos,True,(normal_color))
            Third_rect = Third.get_rect(center=(ScreenWidth // 2 -150, ScreenHeight // 2 + 60))
            Screen.blit(Third,Third_rect)
            
            ThirdScore = Positions_font.render(Third_Score,True,(normal_color))
            ThirdScore_rect = ThirdScore.get_rect(center=(ScreenWidth // 2 + 70, ScreenHeight // 2 + 60))
            Screen.blit(ThirdScore,ThirdScore_rect)
            if can_display_user == True:
                user_data = user_search.grab_user(username)
                #print("User data:",user_data)
                user_search.display_search(user_data)

########### USER SEARCH FUNCTIONALITY ###########
            # displays the username input box
            Screen.blit(Utextbox,(0,-280))
            search_text = input_font.render("Search User",True,(normal_color))
            search_text_rect = search_text.get_rect(center=(ScreenWidth // 2 - 320, ScreenHeight // 2 - 250))
            Screen.blit(search_text,search_text_rect)
            # displays the text entered in the username input box
            input_box_U = pygame.draw.rect(Screen, "white", (425, 90, 300,30))
            textDisplay_U = input_font.render(search_user, True, "black")
            Screen.blit(textDisplay_U, (input_box_U.x + 5, input_box_U.y + 5))
           
           
           
           ## renders in the back button   ---- NEEDS TO BE CLASS
            back_select = font.render("BACK",True,(normal_color))   
            back_rect = back_select.get_rect(center=(ScreenWidth // 2 -530, ScreenHeight // 2  -290))
            if back_rect.collidepoint(MM_Mouse_POS):
                back_select = font.render("BACK", True, (hover_color))
            else:
                back_select = font.render("BACK", True, normal_color)
            Screen.blit(back_select, back_rect)
            
            
            score_select = input_font.render("SORT BY SCORE",True,(normal_color))   
            score_rect = score_select.get_rect(center=(ScreenWidth // 2 + 400, ScreenHeight // 2  -320))
            if score_rect.collidepoint(MM_Mouse_POS):
                score_select = input_font.render("SORT BY SCORE", True, (hover_color))
            else:
                score_select = input_font.render("SORT BY SCORE", True, normal_color)
            Screen.blit(score_select, score_rect)
            
            
            time_select = input_font.render("SORT BY TIME",True,(normal_color))   
            time_rect = time_select.get_rect(center=(ScreenWidth // 2 +400, ScreenHeight // 2  -280))
            if time_rect.collidepoint(MM_Mouse_POS):
                time_select = input_font.render("SORT BY TIME", True, (hover_color))
            else:
                time_select = input_font.render("SORT BY TIME", True, normal_color)
            Screen.blit(time_select, time_rect)
            
            kill_select = input_font.render("SORT BY KILLS",True,(normal_color))   
            kill_rect = kill_select.get_rect(center=(ScreenWidth // 2 +400, ScreenHeight // 2  -240))
            if kill_rect.collidepoint(MM_Mouse_POS):
                kill_select = input_font.render("SORT BY KILLS", True, (hover_color))
            else:
                kill_select = input_font.render("SORT BY KILLS", True, normal_color)
            Screen.blit(kill_select, kill_rect)
            MouseTrack()                  
            
            pygame.display.update()
            
            
            
# this class allows for the objectives to be displayed on screen
class objectives_list():
    def __init__(self,player_session,player,obj1,obj2,obj3,obj4):
        # Sets the string for each objective, which can be changes when initialising the objectives list class
        self.obj1 = obj1    
        self.obj2 = obj2
        self.obj3 = obj3
        self.obj4 = obj4
        
        # Checks whether an objective has been complete
        self.obj1_complete = False
        self.obj2_complete = False
        self.obj3_complete = False
        self.obj4_complete = False
        self.player = player
        self.player_session = player_session
        self.can_display_obj = self.player.can_display_obj
        
    
    # This checks whether the objectives have been completed
    
    def check_obj(self):
        # sets the can_display objective to the player's can_display objective
        self.can_display_obj = self.player.can_display_obj
        if self.obj1_complete == True:
            print("Objective 1 complete")
        if self.obj2_complete == True:
            print("Objective 2 complete")
        if self.obj3_complete == True:
            print("Objective 3 complete")
        if self.obj4_complete == True:
            print("Objective 4 complete")
    # this function displays the objectives on screen
    
    
    # This method displays the actual objectives onto the screen
    def display_obj(self):
        if self.player.can_display_obj == True:
            # Create purple box around objectives list
            objectives_box = pygame.Surface((600, 400))
            objectives_box.fill((123, 48, 116))  # Purple color
            objectives_box.set_alpha(100)  # Make semi-transparent
            objectives_box_rect = objectives_box.get_rect(center=(ScreenWidth // 2 - 380, ScreenHeight // 2 + 40))
            Screen.blit(objectives_box, objectives_box_rect)
            #Checks whether the objective is complete or not, and displays it on screen
            if self.obj1_complete != True and self.obj1 != None:
                print("Objective 1:",self.obj1)
                obj1 = Positions_font.render(self.obj1,True,(normal_color))
                obj1_rect = obj1.get_rect(center=(ScreenWidth // 2 - 380, ScreenHeight // 2  -80))
                Screen.blit(obj1,obj1_rect)
            if self.obj2_complete != True and self.obj2 != None:
                obj2 = Positions_font.render(self.obj2,True,(normal_color))
                obj2_rect = obj2.get_rect(center=(ScreenWidth // 2 - 380, ScreenHeight // 2))
                Screen.blit(obj2,obj2_rect)
            if self.obj3_complete != True and self.obj3 != None:
                obj3 = Positions_font.render(self.obj3,True,(normal_color))
                obj3_rect = obj3.get_rect(center=(ScreenWidth // 2 - 380, ScreenHeight // 2 + 80))
                Screen.blit(obj3,obj3_rect)
            if self.obj4_complete != True and self.obj4 != None:
                obj4 = Positions_font.render(self.obj4,True,(normal_color))
                obj4_rect = obj4.get_rect(center=(ScreenWidth // 2 - 380, ScreenHeight // 2 + 160))   
                Screen.blit(obj4,obj4_rect)
        # if player selects L, the objectives will not be displayed
        if self.can_display_obj == False:
            obj1_rect = None
            obj2_rect = None
            obj3_rect = None
            obj4_rect = None
            
            
#this class initialises the items that are on the floor at the start of the game
class item_drops():
    def __init__(self, player, item1, item2, item3, item1_coords, item2_coords, item3_coords,tilemap):
        self.player = player
        self.tilemap = tilemap
        self.items = item_images #made global and passed through the items drops class
        self.item1 = item1
        self.item2 = item2
        self.item3 = item3
        tiles = self.tilemap.grab_map_layout()
        self.item1_coords = tuple(coord * 32 for coord in grab_random_position_coords(tiles)) 
        self.item2_coords = tuple(coord * 32 for coord in grab_random_position_coords(tiles))
        self.item3_coords = tuple(coord * 32 for coord in grab_random_position_coords(tiles))
        self.endless = False 
        # selectively set the visibility of the items
        self.item1_rect = None
        self.item2_rect = None
        self.item3_rect = None
        self.item1_pickable =  None
        self.item1_visible = True
        self.item2_pickable = None
        self.item2_visible = True
        self.item3_pickable = None
        self.item3_visible = True
        
    
    
    # this function displays the items on the floor
    def display_items(self):
        # If the item is visible, the it will only be able to display the item
        
        if self.item1_visible  and self.item1 is not None:
            self.item1_rect = item_images.get(self.item1).get_rect(center=self.item1_coords)
            Screen.blit(item_images.get(self.item1), self.item1_rect)
        if self.item2_visible and self.item2 is not None:
            self.item2_rect = item_images.get(self.item2).get_rect(center=self.item2_coords)
            Screen.blit(item_images.get(self.item2), self.item2_rect)
        if self.item3_visible and self.item3 is not None:
            self.item3_rect = item_images.get(self.item3).get_rect(center=self.item3_coords)
            Screen.blit(item_images.get(self.item3), self.item3_rect)        
    
    
    ########### INVENTORY UPDATE ALGORITHM ##############
    
    
    # this function updates the inventory when an item is picked up
    def update_inventory(self,inventory,in_hand,on_player,in_hand_index):
        print("On floor:", on_player)
        print("In Hand:", in_hand)
        print("Inhand_index:", in_hand_index)
        print("inventory:",inventory)
        
        # If the item is already in the playerd inventory, or there is nothing on the floor, the player will not be able to pick up the item.
        if on_player in self.player.inventory[0] or on_player == None:
            print("item is already in inventory, cannot add or nothing is on floor")
            return
        
        # converted the tuple into a list temporarily
        self.player.inventory = list(self.player.inventory[0])
        
        # This checks whether the players current in_hand item is none, if none, it will update the inventory with that item, and delete the item, not replace.
        if self.player.inventory[in_hand_index] == None:
            # Sets the inventory item to the item on the floor
            
            self.player.inventory[in_hand_index] = on_player
            # Remove item from floor
            # This set of selection statements check what item the player was on, and blits that one off the floot.
            if on_player == self.item1:
                print("item1 is being removed")
                self.item1_visible = False
                self.item1_rect = None
                self.item1 = None
            elif on_player == self.item2:
                print("item2 is being removed") 
                self.item2_visible = False
                self.item2_rect = None
                self.item2 = None
            elif on_player == self.item3:
                print("item3 is being removed")
                self.item3_visible = False
                self.item3_rect = None
                self.item3 = None
        
        # This runs when there IS an item on the floor, if there is, they will swap places.
        else:
            # Handle item swapping
            old_item = self.player.inventory[in_hand_index]
            self.player.inventory[in_hand_index] = on_player
            
            # Update floor item with old inventory item
            if on_player == self.item1:
                self.item1 = old_item
            elif on_player == self.item2:
                self.item2 = old_item
            elif on_player == self.item3:
                self.item3 = old_item
                
        self.player.inventory = [tuple(self.player.inventory)]
        # Update player's in_hand item to match new inventory item
        self.player.in_hand = self.player.inventory[0][in_hand_index]
        
        
        
                                    #############  PLAYER CLASS ###########
# This is the class for the player, which contains all the variables and functions for the player

#### https://www.youtube.com/@JCode777 ---->
class BasePlayer(pygame.sprite.Sprite,):
    # As the player interacts with the tilemap, it must be passed through for things like collision detection.
    # Enemy is passed through in both classes, so that the player can be able to shoot the enemy
    # item drops and function classes are both passed through as the player interacts with the items.
    def __init__(self,tiled_map,enemy,inventory,item_drops,item_functions,start_pos):
        self.hover_tiles = tiled_map.grab_hover_tiles()
        self.can_display_obj = False # Checks whether the player has enabled the objectives to be displayed
        self.previous_mov = None
        self.item_functions = item_functions
        self.item_drops = item_drops
        self.inventory = inventory  
        self.health = 1000
        self.bullet_hit = None
        # allows for the tiled map to be passed through when the instance is made to check for collisions
        self.tiled_map = tiled_map
        super().__init__()
        self.pos = pygame.math.Vector2(start_pos[0],start_pos[1])
        self.idle_P_image = pygame.transform.rotozoom(pygame.image.load(r"Images\Level_1\Male_Sationary_1.jpg").convert_alpha(), 0,0.7)
        self.base_P_image = self.idle_P_image
        self.shoot_cooldown = 0
        self.user = active_session
        self.hitbox_rect = self.base_P_image.get_rect(center = self.pos)
        # creates an enlarged hitbox  around player for enemy detection
        self.hitbox_rect.width = self.hitbox_rect.width * 4
        self.hitbox_rect.height = self.hitbox_rect.height * 3
        self.rect = self.hitbox_rect.copy()
        self.collide_box = self.base_P_image.get_rect(center = self.pos)
        self.collide_box.width = self.collide_box.width //2
        self.collide_box.height = self.collide_box.height //2
        print("COLLIDE BOX :",self.collide_box)
        # sets a base speed for the base player class
        self.speed = 1
        # Creates a Queue for bullets
        self.bullets = []
        # Sets up the current weapons for each character that they can use
        self.guns = {
            "Glock": weapons("Pistol", damage=10, speed=500, capacity=12),
            "Curry Shooter": weapons("Rifle", damage=20, speed=130, capacity=30),
            "Tactical Shotgun": weapons("Shotgun", damage=50, speed=1000, capacity=8)
        }
        self.current_gun = self.guns["Glock"]
        # Sets the current damage as the current weapon damage
        self.current_damage = self.current_gun.damage
        self.shooting = False
        self.reloading = False
        self.testing = False
        self.can_move = True
        self.enemy = enemy
        # this will be used to check whether the player is dead or not
        self.dead = False
        # Sets up the Player Health
        self.max_health = 100
        self.current_health = self.max_health
        # calculates the players score everytime the player class is initialised
        self.score = 0
        # Check if inventory is empty  as would crash if it tried to load an empty inventory
        if inventory and inventory[0]:  
            self.in_hand = inventory[0][0]
        else:
            self.in_hand = None  # or set to a default item if needed
        # These check whether the player is hovering over an item on the floor
        self.item1_hover = False
        self.item2_hover = False
        self.item3_hover = False
        # This checks whether an item is on the floor
        self.item_on_player = None
        # This is the cooldown duration for the player to interact with an item
        self.cooldown_duration = 1000  # Cooldown duration in milliseconds
        # This is the last time the player interacted with an item
        self.last_interaction_time = 0  # Initialize last interaction time
        # This is the index of the item in the inventory
        self.inventory_index = 1
        # These check whether the player has selected the items
        self.bolt_cutters_selected = False
        self.Rope_selected = False
        self.Milo_selected = False
        self.Bolt_cutters_used = False
        self.cont = False
        # Add this attribute in the __init__ method of the BasePlayer class
        self.ignore_collision = False  # Flag to ignore collision temporarily
        self.can_continue = False
        self.accuracy = 0.5
    
    def print_user(self):
        #print(self.rect.x//32,self.rect.y//32)
        pass
    def tile_hover(self,):
        if [self.rect.x//32,self.rect.y//32] in self.hover_tiles:
           self.can_continue = True
        else: self.can_continue = False
        
        pass    
    #Sets up the health bar for the player
    def draw_bar(self,Display):
        #print(self.pos)
        ## Draws the health bar text indicating the players halth
        global Player_Health_Font, normal_color , Screen
        healthbar_txt = Player_Health_Font.render("PLAYER HEALTH",True,(normal_color))
        healthbar_txt_rect = healthbar_txt.get_rect(center=(ScreenWidth//2 - 400,ScreenHeight // 2 + 270 ))
        Screen.blit(healthbar_txt,healthbar_txt_rect)
        
        
        # Creates a ratio for the health, relative to the max health of the player
        health_ratio = self.current_health / self.max_health
        pygame.draw.rect(Display,"red",(100,650,300,40))
        pygame.draw.rect(Display,"green",(100,650,300 * health_ratio,40))
    
            
    # the variable (amount) will change depending on the enemies class
    def take_damage(self,amount):
        
        self.current_health -= (amount)
        # checks whether the player's health has reached zero
        if self.current_health <= 0:
            self.current_health = 0
            self.dead = True
            print("YOUR DEAD")
            
    # this function displays the hotbar on screen, so the user  can see what weapons or items they have available
    def hotbar(self,):
        Screen.blit(hotbar_image,(125,40))
        # Checks whether the player has anything in their inventory slot, if not, the conditions for selection statement will not be met and it wont be displayed
        # Check if inventory is not empty and has at least one item
        if self.inventory and self.inventory[0]:
            if self.inventory[0][0] != None:
                Screen.blit(item_images.get(self.inventory[0][0]),(535,635))
            if self.inventory[0][1] != None:
                Screen.blit(item_images.get(self.inventory[0][1]),(600,635))
            if self.inventory[0][2] != None:
                Screen.blit(item_images.get(self.inventory[0][2]),(660,635))
            if self.inventory[0][3] != None:
                Screen.blit(item_images.get(self.inventory[0][3]),(735,635))
            if self.inventory[0][4] != None:
                Screen.blit(item_images.get(self.inventory[0][4]),(795,635))
        else:
            print("Inventory is empty or not properly initialized.")
    def edit_score(self,score):
        # this function edits the players score, whenever they use an item or kill an enemy
        self.score += score
        
        print("score has increased")
    # this function displays the players score on screen
    def ScoreBoard(self,):
        
        # converts the score to a string to be displayed as text
        score = str(self.score)
        # displays the score on screen
        ShowScore = timer_font.render(score,True,(normal_color))
        ShowScore_rect = ShowScore.get_rect(center=(ScreenWidth // 2 - 600, ScreenHeight // 2 - 320))
        Screen.blit(ShowScore,ShowScore_rect)
    
    # this function checks whether the player is colliding with an item on the floor
    def check_item_collisions(self):
        # Creates a local copy of the item drops name
        self.item1_name = self.item_drops.item1
        self.item2_name = self.item_drops.item2
        self.item3_name = self.item_drops.item3
        # sets the images rect locally
        item1 = self.item_drops.item1_rect
        item2 = self.item_drops.item2_rect
        item3 = self.item_drops.item3_rect
        
        # Reset item_on_player and hover states at start of each check
        self.item_on_player = None
        self.item1_hover = False
        self.item2_hover = False
        self.item3_hover = False
        if self.inventory:
            if item1 and self.item1_name not in self.inventory[0]:
                if self.hitbox_rect.colliderect(item1):
                    self.item_on_player = self.item1_name
                    self.item1_hover = True
                    
            if item2 and self.item2_name not in self.inventory[0]:
                if self.hitbox_rect.colliderect(item2):
                    self.item_on_player = self.item2_name
                    self.item2_hover = True
                    
            if item3 and self.item3_name not in self.inventory[0]:
                if self.hitbox_rect.colliderect(item3):
                    self.item_on_player = self.item3_name
                    self.item3_hover = True
    # this function shoots the player's bullet
    def shoot(self):
        self.damage = self.current_gun.damage
        # checks whether the gun is alreadys shooting and cooldown has reached 0
        if self.shooting == True and self.shoot_cooldown == 0:
            if self.current_gun.firing(): #checks whether firing method is being run
                # if the gun is firing, it set the cooldown back to 10, so the player cannot spam the shoot button
                self.shot_cooldown = 10
                spawn_bullet_pos = self.pos
                # as we can have multiple enemies, these cycles through them all so that it can  check which is getting shot.#
                if self.enemy != None:
                    for enemies in self.enemy:
                        bullet = projectile(spawn_bullet_pos[0],spawn_bullet_pos[1], self.angle,enemies,origin = "player",damage = self.damage,tiled_map = self.tiled_map,accuracy=0.5)
                        bullet_group.add(bullet)
                        all_sprites.add(bullet)

    # this function reloads the player's gun
    def reload(self):
        if self.reloading == True:
            self.current_gun.reloading()
    # this function switches the player's weapon
    def switchwep(self,weaponname):
        if weaponname in self.guns:
            self.current_gun = self.guns[weaponname]
            print(f"player has switched to {weaponname}")

    # this function rotates the player's sprite relative to the mouse position
    def P_rotation(self):
        # The Character needs to be positions relative to the position of the mouse
        self.mouse_crds = pygame.mouse.get_pos()
        pygame.mouse.set_visible(True)
        pygame.event.set_grab(True)
        # finds the change in players mouse position, and moves the hitbox relative to that change
        self.x_player_mouse_change = (self.mouse_crds[0]- self.hitbox_rect.centerx)
        self.y_player_mouse_change = (self.mouse_crds[1]- self.hitbox_rect.centery)
        #uses the math function to  store an angle that the player needs to rotate
        self.angle = math.degrees(math.atan2(self.y_player_mouse_change , self.x_player_mouse_change)) +90
        self.image = pygame.transform.rotate(self.base_P_image ,-self.angle)
        self.rect = self.image.get_rect(center = self.pos)
        self.can_move = True
    # this function checks whether the player has pressed the mouse button down or released it
    def input_mouse(self, event):

        if event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 1:  
                self.shooting = True
                self.shoot()
        if event.type == pygame.MOUSEBUTTONUP:
            if event.button == 1: 
                self.shooting = False   
    # this function checks whether the player has pressed a key
    def input(self):
        keys = pygame.key.get_pressed()
        self.velocity_x = 0
        self.velocity_y = 0

        if keys[pygame.K_w]:
            self.previous_mov = "UP"
            self.velocity_y = -self.speed
        elif keys[pygame.K_a]:
            self.previous_mov = "LEFT"
            self.velocity_x = -self.speed
        elif keys[pygame.K_s]:
            self.previous_mov = "DOWN"
            self.velocity_y = self.speed
        elif keys[pygame.K_d]:
            self.previous_mov = "RIGHT"
            self.velocity_x = self.speed
        if keys[pygame.K_p]:
            self.cont = True
        if keys[pygame.K_o]:
            self.can_display_obj = True
        if keys[pygame.K_l]:
            self.can_display_obj = False
        
        if keys[pygame.K_1]:
            self.switchwep("Glock")
        if keys[pygame.K_2]:
            self.switchwep("Curry Shooter")
        if keys[pygame.K_3]:
            self.switchwep("Tactical Shotgun")
        if keys[pygame.K_f]:
            current_time = pygame.time.get_ticks()

            # Check if enough time has passed since the last interaction
            if current_time - self.last_interaction_time >= self.cooldown_duration:
                # Update the last interaction time
                self.last_interaction_time = current_time
                if self.in_hand != None: # checks whether the player has an item in their hand
                    print("Collecting Floor Loot")
                    print(self.in_hand)
                    try: # attempts to find the index of the item in the inventory
                        # Try to find the index, but handle case where item is no longer in inventory
                        self.inventory_index = self.inventory[0].index(str(self.in_hand))
                        self.item_drops.update_inventory(self.inventory, self.in_hand, self.item_on_player, self.inventory_index)
                        self.item_placeholder = self.in_hand
                        # if the item is not None, it updates the players in_hand item to the item on the floor
                        if self.item_on_player != None:
                            self.in_hand = self.item_on_player
                        if self.item_drops.item1 == self.item_on_player and self.item1_hover == True:
                            self.item_drops.item1 = self.item_placeholder
                        if self.item_drops.item2 == self.item_on_player and self.item2_hover == True:
                            self.item_drops.item2 = self.item_placeholder
                        if self.item_drops.item3 == self.item_on_player and self.item3_hover == True:
                            self.item_drops.item3 = self.item_placeholder
                        self.item_on_player = self.in_hand
                    except ValueError: # if the item is not in the inventory, it will find the first empty slot and insert the item
                        if self.item_on_player != None:
                            # attempts to find the index of the first empty slot in the inventory
                            try:
                                self.inventory_index = self.inventory[0].index(None)
                                self.item_drops.update_inventory(self.inventory, None, self.item_on_player, self.inventory_index)
                                self.in_hand = self.item_on_player
                            except ValueError: # if there is no empty slot, it prints that the inventory is full
                                print("Inventory full")
                else:
                    self.item_drops.update_inventory(self.inventory, self.in_hand, self.item_on_player, self.inventory_index)
                    print("No item in hand")
            else:
                print("Button cooling down")
        # this checks whether the player has pressed a key to select an item in the hotbar
        if keys[pygame.K_4]:
            print(self.inventory[0][0])
            self.in_hand = self.inventory[0][0]
            self.inventory_index = 0    
        if keys[pygame.K_5]:
            print(self.inventory[0][1])
            self.in_hand = self.inventory[0][1]
            self.inventory_index = 1
        if keys[pygame.K_6]:
            print(self.inventory[0][2])
            self.in_hand = self.inventory[0][2]
            self.inventory_index = 2
        if keys[pygame.K_7]:
            print(self.inventory[0][3])
            self.in_hand = self.inventory[0][3]
            self.inventory_index = 3
        if keys[pygame.K_8]:
            print(self.inventory[0][4])
            self.in_hand = self.inventory[0][4]
            self.inventory_index = 4
        if keys[pygame.K_e]:
            current_time = pygame.time.get_ticks()  # Get current time in milliseconds

            # Check if enough time has passed since the last interaction
            if current_time - self.last_interaction_time >= self.cooldown_duration:
                self.item_functions.key_pressed = True
                self.item_functions.use_item()
                # Update the last interaction time after successful use
                self.last_interaction_time = current_time
            else:
                print("Button cooling down")
        if pygame.mouse.get_pressed()[0]: 
            self.shoot()
        if keys[pygame.K_r]: 
            self.reloading = True
            self.reload()
    
    def movement(self):
        # creates a variable of the position at the moment the function is called in update
        previous_pos = self.pos.copy()
        
        if self.can_move:
            self.pos += pygame.math.Vector2(self.velocity_x,self.velocity_y)
        
        if self.player_collide() and self.ignore_collision == False:
            self.pos = previous_pos
            # Adjust position based on previous movement
            if self.previous_mov == "UP":
                self.pos.y += 5  # Blit player 10 spaces down
            elif self.previous_mov == "DOWN":
                self.pos.y -= 5  # Blit player 10 spaces up
            elif self.previous_mov == "LEFT":
                self.pos.x += 5  # Blit player 10 spaces right
            elif self.previous_mov == "RIGHT":
                self.pos.x -= 5  # Blit player 10 spaces left

        # Reset the ignore variable after the adjustment
        if self.ignore_collision:
            self.ignore_collision = False
        # updates the hitbox and rect to the new position   
        self.hitbox_rect.center = self.pos
        self.rect.center = self.hitbox_rect.center
        self.collide_box.center = self.pos
        
    # this function monitors the players movement, for debugging
    def movement_monitor(self):
        print(self.hitbox_rect.center)
    
    # this function checks whether the player is colliding with a wall
    def player_collide(self,):
        #grabs the current coordinates of the player to pass through the collision check
        intx, inty = int(self.pos.x), int(self.pos.y)
              
        player_rect = pygame.Rect(intx, inty, (self.rect.width), (self.rect.height))
        gid = self.tiled_map.P_collision_check(self.collide_box,"collision")  # checks whether the player is colliding with a wall
        if gid == True:
            return True
        return False
    def update(self):
        if self.current_health > 100:
            self.current_health = 100
        self.print_user()
        self.tile_hover()
        self.ScoreBoard()
        self.hotbar()
        self.input()
        self.movement()
        self.P_rotation()
        self.current_gun.ammo_counter()
        self.check_item_collisions()
#        self.movement_monitor()
        if self.shoot_cooldown >0:
            self.shoot_cooldown -= 1
        self.draw_bar(Screen)
        self.player_collide()
# this class initialises the player character Vincent
class Vincent(BasePlayer):
    def __init__(self, tiled_map, enemy, inventory, item_drops, item_functions,start_pos):
        super().__init__(tiled_map, enemy, inventory, item_drops, item_functions,start_pos)
        self.idle_P_image = pygame.transform.rotozoom(pygame.image.load(r"Images\Level_1\Male_Sationary_1.png").convert_alpha(),0,0.7)
        self.base_P_image = self.idle_P_image
        self.speed = 1.4
        self.max_health = 100
        
           

        
# this class initialises the player character Leona
class Leona(BasePlayer):
    def __init__(self, tiled_map, enemy, inventory, item_drops, item_functions,start_pos):
        super().__init__(tiled_map, enemy, inventory, item_drops, item_functions,start_pos)
        self.idle_P_image = pygame.transform.rotozoom(pygame.image.load(r"Images\Level_1\Female_Sationary_1.png").convert_alpha(),0,0.7)
        self.base_P_image = self.idle_P_image
        self.speed = 1.4
        self.max_health = 100
        
           
#https://www.youtube.com/watch?v=paItMJuKwwM
# this class initialises the weapons that the playeror the enemy can use
class weapons:
    def __init__(self,weaponname,damage,speed,capacity):
        # all the different attributes a weapon should have
        self.weaponname = weaponname
        self.damage = damage
        self.speed = speed
        self.capacity = capacity
        self.current_ammo = capacity
        self.last_shot_time = 0
    # if the weapon is firing, it will check whether the time inbetween shots is greater than the speed, and if it is, it will shoot a bullet
    def firing(self):  
        time = pygame.time.get_ticks()
        #selection statement checks whether the gun has enough amo and the time inbetween shots is greater than the speed 
        if self.current_ammo > 0  and time - self.last_shot_time > self.speed:        
#            mixer.music.play()  
            self.current_ammo = self.current_ammo - 1
            self.last_shot_time = time
#            print(f"shooting bullets with {self.weaponname}. ammo left is {self.current_ammo}")
            return True
        elif self.current_ammo == 0:
            return False
    def reloading(self):
        # sets the current ammo to the total capacity
        self.current_ammo = self.capacity
#        print(f"ammo from gun {self.weaponname} has been reloaded to {self.current_ammo}")
    def ammo_counter(self):
        #Displays the current ammo relative to the total ammo in the bottom right of the screen
        global font, normal_color , Screen
        display_current_ammo = str(self.current_ammo)
        current_ammo_GUI = font.render(display_current_ammo,True,normal_color)
        current_ammo_GUI_rect = current_ammo_GUI.get_rect(center=(ScreenWidth // 2 +430, ScreenHeight // 2  + 300))
        
        
        Screen.blit(current_ammo_GUI,current_ammo_GUI_rect)
        display_base_ammo = str(self.capacity)
        display_base_ammo_GUI = font.render("/ " + display_base_ammo,True,normal_color)
        display_base_ammo_GUI_rect = display_base_ammo_GUI.get_rect(center=(ScreenWidth // 2 +550, ScreenHeight // 2  +300))
        
        Screen.blit(display_base_ammo_GUI,display_base_ammo_GUI_rect)

# this class initialises the total lives  for the player
class life_counter:
    def __init__(self,lives):
        #print("INitialising licves")
        self.total_lives = lives
        self.current_lives = lives
    # depending on the number of lives the player has, it will display the correct number of lives on screen
    def display_lives(self):
        #print(self.current_lives)
        #print("displaying lives")
        if self.current_lives == 3:
            Screen.blit(three_lives,(ScreenWidth // 2 -410, ScreenHeight // 2  -370))
        if self.current_lives == 2:
            Screen.blit(two_lives,(ScreenWidth // 2 -410, ScreenHeight // 2  -370))
        if self.current_lives == 1:
            Screen.blit(one_life,(ScreenWidth // 2 -410, ScreenHeight // 2  -370))
        if self.current_lives == 0:
            Screen.blit(no_lives,(ScreenWidth // 2 -410, ScreenHeight // 2  -370))
class projectile(pygame.sprite.Sprite):
    # target and origin can change in the EnemyBase and PlayerBase  projectile instance, depending on who shot who
    def __init__(self, x, y, angle,target,origin,damage,tiled_map,accuracy):
        super().__init__()
        self.accuracy = accuracy
        self.tiled_map = tiled_map
        # allows the bullet to deal damage to the target relative to what enemy is firing or what weapon the player is using.
        self.damage = damage
        self.image = pygame.image.load("Images/General/Weapons/Bullet.png").convert_alpha()
        self.image = pygame.transform.rotozoom(self.image,0,2)
        self.rect = self.image.get_rect()
        self.rect.center = (x,y)
        self.x = x
        self.y = y 
        # adjusts the position of the character so that mouse is aligned with front of sprite.
        temp_adjust = angle - 90
        self.angle = math.radians(temp_adjust)
        self.x_velocity = (math.cos(self.angle ) * 5)  #5 is the speed
        self.y_velocity = math.sin(self.angle ) * 5  
        self.bullet_TTL = Bullet_TTL
        self.time = pygame.time.get_ticks() # Gets Time the bullet was created
        self.target = target
        self.origin = origin
    def calculate_shot_hit(self):
        self.hit = random.random() < self.accuracy
        print(self.hit)
        return self.hit
        
        
    def movement(self):
        self.x  += self.x_velocity // 1.2
        self.y  += self.y_velocity // 1.2

        self.rect.x = int(self.x)
        self.rect.y = int(self.y)
       # to reduce lag, bullets are deleted after a certain amount of time after being shot.
        if pygame.time.get_ticks() - self.time > self.bullet_TTL:
            self.kill()
    
    def collision_check(self):
        # grabs the current coordinates of the bullet
        intx, inty = int(self.x), int(self.y)
        # creates a rectangle based on the bullet's coordinates and dimensions
        bullet_rect = pygame.Rect(intx, inty, self.rect.width, self.rect.height)
        gid = self.tiled_map.P_collision_check(bullet_rect,"collision")
        if gid:
            self.kill()
            
    def update(self):
        self.movement()
        self.collision_check()
        # these selection statements  check whether the enemy or the player shot a bullet
        if self.target and self.target.rect:
            if  self.origin == "enemy" and self.rect.colliderect(self.target.rect):
                if self.calculate_shot_hit() == False:
                    print("hit!")
                    self.target.take_damage(self.damage)
                    self.kill()
            if self.origin == "player":   
                if self.rect.colliderect(self.target.rect):
                    if self.calculate_shot_hit() == False:
                        print("Hit!")
                        self.target.take_damage(self.damage)
                        self.kill()



bullet_group = pygame.sprite.Group()

all_sprites = pygame.sprite.Group()


enemy_sprites = pygame.sprite.Group()



# this class initialises the base enemy class, which is the parent class for all enemies such as foot_soldier and boss_soldier_1
class BaseEnemy(pygame.sprite.Sprite):
    def __init__(self,position,tiled_map,player,x1,x2,y1,y2):
        super().__init__()
        #
        # passes through the tiled_map instance to check for collisions 
        self.tiled_map = tiled_map
        start_positions = self.tiled_map.grab_start_position()
        map_layout = self.tiled_map.grab_map_layout()
        coordinates = grab_random_position_coords(start_positions)
        coordinates = [coordinates[0]*32,coordinates[1]*32]
        # creates a vector2 of the enemy's position
        self.movement_tiles = self.tiled_map.grab_moveable_tiles() # grabs the list of moveable tiles
        self.num_of_tiles = len(self.movement_tiles)
        self.unmoveable_tiles = self.tiled_map.grab_unmoveable_tiles() # grabs the list of unmoveable tiles
        print("tiles",self.num_of_tiles)
        self.pos = pygame.math.Vector2(coordinates) # creates a vector2 of the enemy's position    
        self.base_image = pygame.transform.rotozoom(pygame.image.load(r"Images\Enemies\Enemy_Base_Image.png").convert_alpha(),0,0.2)
        self.image = self.base_image
        # creates a rectangle based on the enemy image dimensions
        self.rect = self.image.get_rect()

        self.rect.center = self.pos

        self.hitbox_rect = self.base_image.get_rect(center = self.pos)        
        self.accuracy = 0.5
        self.direct = pygame.math.Vector2()
      
        self.velocity = pygame.math.Vector2()
        self.speed = 0.5 ## can be set in settings
        self.can_move = True
        # This allows me to set the region that the enemy can move in, which is used for the random movement
        self.x1 = x1
        self.x2 = x2
        self.y1 = y1
        self.y2 = y2
        # passes through the player instance to check for player detection to chase and kill
        self.player = player
        # sets the cooldown for the enemy's gun
        self.shot_cooldown = 0 
        # creates a rectangle based on the enemy image dimensions for player detetion
        self.enemy_viewsight = self.base_image.get_rect(center = self.pos)
        # increases the height and width of the rectangle to allow for a larger detection range
        self.enemy_viewsight.height = self.enemy_viewsight.height * 1.2
        self.enemy_viewsight.width = self.enemy_viewsight.width * 1.2
        self.can_generate = True
        coordinates_pos = grab_random_position_coords(start_positions)
        self.position = coordinates_pos
        self.movement_vector =  pygame.math.Vector2(self.position[0] * 32, self.position[1] * 32)
        self.player_detected = False
        # sets the movement to random when instance is created, can change the "chase" when player is detected or shot at
        self.state_movement   = "random"
        self.max_health = 100
        self.current_health = self.max_health
        self.score = 0
        self.guns = {
            "Glock": weapons("Pistol", damage=5, speed=500, capacity=12),
            "Curry Shooter": weapons("Rifle", damage=7, speed=200, capacity=30),
            "Tactical Shotgun": weapons("Shotgun", damage=10, speed=1000, capacity=8),
            "Tensa_Zangetsu": weapons("Sniper", damage=8, speed=100, capacity=10), # boss 1 weapon
            "Boss2Gun": weapons("Rifle", damage=9, speed=150, capacity=10), # boss 2 weapon
            "endless_gun": weapons("Rifle", damage=5, speed=150, capacity=10) # boss 2 weapon
            
        }    
        # sets the current gun to the Glock
        self.current_gun = self.guns["Glock"]
        # sets the damage to the current gun's damage
        self.damage = self.current_gun.damage
        # checks whether the enemy is shooting or not
        self.shooting = False
        # checks whether the enemy is reloading or not
        self.reloading = False
        # checks whether the enemy has been shot or not
        self.been_shot = False
        self.killed = False
        self.max_health = 100
        self.current_health = self.max_health    
        self.last_interaction_time = 0
        self.milo_selected = False
        self.last_position = self.pos.copy()
        self.last_update_time = 0
        self.enemy_vector = pygame.math.Vector2(self.rect.center)
        self.kill_score = 20
        self.bullet_hit = None
    def take_damage(self,amount):
        self.been_shot = True
        self.state_movement = "chase"
        self.current_health -= (amount)
        if self.current_health <= 0:
            self.current_health = 0
            self.player.edit_score(self.kill_score)
            self.killed = True
            self.rect = None
            self.hitbox_rect = None
            self.rect = None
            self.kill()
                   
    def  MURDER_PLAYER_DETECTION(self):
        #checks whether the player has collided with the enemies field of view or that the enemy has been shot at 
        if self.player.hitbox_rect.colliderect(self.enemy_viewsight) or self.been_shot == True:
            self.shooting = True
            # enables the enemy to chase player
            self.state_movement = "chase"   
    def shoot(self):
        self.damage = self.current_gun.damage
        # checks whether the gun is alreadys shooting and cooldown has reached 0
        if self.shooting == True and self.shot_cooldown == 0 and self.milo_selected is not True:
            player_vector = pygame.math.Vector2(self.player.hitbox_rect.center)
            direction_vector = (player_vector - self.pos).normalize()
            self.angle = math.degrees(math.atan2(direction_vector.y,direction_vector.x))
            if self.current_gun.firing(): #checks whether firing method is being run
                print("bullet is being shot")
                spawn_bullet_pos = self.pos
                bullet = projectile(spawn_bullet_pos[0],spawn_bullet_pos[1], self.angle + 90,self.player,origin="enemy",damage = self.damage,tiled_map = self.tiled_map,accuracy= 0.5)
                bullet_group.add(bullet)
                all_sprites.add(bullet)
    # if the enemy has been hit with the devastating milo attack, it will stop moving    
    def stop_movement(self):
        # grabs current time
        current_time = pygame.time.get_ticks()
        # checks whether the time inbetween interactions is less than 10 seconds    
        if current_time - self.last_interaction_time <= 10000:  # During 10 second duration
            self.speed = 0
            self.milo_selected = True
        else:
            self.speed = 0.5  # Reset to original speed
            self.milo_selected = False
     ################ PATH GENERATION FUNCTION #################
    # this function allows the enemy to move randomly within the region that the enemy is within
    def path_generator(self):
        if self.can_generate:
            
            # Ensure valid random number for position selection
            self.random_num = random.randint(0, self.num_of_tiles - 1)  
            self.rand_x = self.movement_tiles[self.random_num][0]
            self.rand_y = self.movement_tiles[self.random_num][1]
            
            #print("RANDOM COORDINATES", (self.rand_x, self.rand_y)) 
            
            # Ensure the generated coordinates are valid
            if [self.rand_x, self.rand_y] in self.movement_tiles:
                self.can_generate = True
            else:
                return
            
            # Generate path 
            self.movement_positions = self.tiled_map.Aaron_Star_PathFinding(self.enemy_vector, [self.rand_x, self.rand_y])
            self.can_generate = False
            #print("movement_positions", self.movement_positions)

        self.moving = True

    def random_movement(self):
        if self.moving:
            # If there are no positions left, stop moving
            if len(self.movement_positions) == 0:
                #print("FINISHED PATH MOVEMENT")
                self.can_generate = True  # allow generating a new path
                self.moving = False  # Stop moving since path is finished
                return
            
            previous_pos = self.pos.copy()
            self.enemy_vector = pygame.math.Vector2(self.rect.center)

            # calculate distance to the target position
            distance = self.get_distance(self.movement_vector, self.enemy_vector)
            #print("REMAINING DISTANCE",distance)
            # Update position once the enemy is near the target
            if distance == 0: 
                #print("Reached target position, allocating next position")
                # grabs the tilemap position based on the movement vector
                self.position = [self.movement_vector.x // 32, self.movement_vector.y // 32]
                
                # If there are still positions left, pop the next one
                if len(self.movement_positions) > 0:
                    self.position = self.movement_positions.pop()
                    self.movement_vector = pygame.math.Vector2(self.position[0] * 32, self.position[1] * 32)
                else:
                    #print("No more positions left")
                    self.moving = False  # Stop moving if no more positions
                
                return 

            # move towards the target position
            direction = self.movement_vector - self.enemy_vector
            self.direction = direction.normalize()
            self.velocity = self.direction * self.speed

            # Adjust position based on velocity
            self.pos += self.velocity

            # Update angle and rotation
            self.angle = math.degrees(math.atan2(self.direction.y, self.direction.x))
            self.image = pygame.transform.rotate(self.base_image, -self.angle)
            self.rect = self.image.get_rect(center=self.pos)

            # Update hitbox and viewsight
            self.hitbox_rect.center = self.pos
            self.enemy_viewsight.center = self.pos
        
    def collision_check(self,):
        # grabs the current coordinates of the
        intx, inty = int(self.pos.x), int(self.pos.y)
        
        enemy_rect = pygame.Rect(intx, inty, self.hitbox_rect.width, self.hitbox_rect.height)
        #uses the same method as used in BasePlayer to check for collisions within the Map_Loader
        gid = self.tiled_map.E_collision_check(enemy_rect)  # Get the GID of the tile the player is on
        if gid in [2]:
            return True
        return False  
    def chase_player(self):  
            self.shoot()
            previous_pos = self.pos.copy()

            # Get player and enemy vectors
            player_vector = pygame.math.Vector2(self.player.hitbox_rect.center)
            enemy_vector = pygame.math.Vector2(self.rect.center)

            # Get distance between enemy and player
            distance = self.get_distance(player_vector, enemy_vector)

            # Stop distance
            stop_distance = self.hitbox_rect.width / 2 + self.player.hitbox_rect.width / 2

            # Calculate direction 
            direction_vector = player_vector - enemy_vector
            if direction_vector.length() != 0:
                self.direction = direction_vector.normalize()
            else:
                self.direction = pygame.math.Vector2(0, 0)

            # Chase if far enough
            if distance > stop_distance:
                self.velocity = self.direction * self.speed
                self.state_movement = "random"
            else:
                self.velocity = pygame.math.Vector2(0, 0)

            # Check if enemy should switch movement state
            if self.enemy_viewsight.colliderect(self.player.hitbox_rect):  
                self.state_movement = "random"

        
            self.pos += self.velocity

            # Collision handling
            if self.collision_check():
                self.pos = previous_pos
                self.velocity = pygame.math.Vector2(0, 0)  

            # Rotate sprite based on direction
            if self.direction.length() != 0:
                angle = math.degrees(math.atan2(self.direction.y, self.direction.x))
                self.image = pygame.transform.rotate(self.base_image, -angle)

            # Update rect positions
            self.rect = self.image.get_rect(center=self.pos)
            self.hitbox_rect.center = self.pos
            self.enemy_viewsight.center = self.pos
    
    def get_distance(self,P_vector,E_vector):
        return(P_vector - E_vector).magnitude()
    
    def check_reload(self,):
        if self.current_gun.current_ammo == 0:
            self.current_gun.reloading()
    
            
        
    def update(self):
        self.check_reload()
        self.path_generator()
        self.collision_check()
        #print(self.milo_selected)
        if self.milo_selected == True:
            print("THE WORLD IS STOPPED")
            current_time = pygame.time.get_ticks()
            if current_time - self.last_interaction_time >= 5000: # 5 second timer
                self.speed = 0.5
                self.milo_selected = False
            else:
                self.speed = 0
        #continuously checks whether the enemies movement has been changed to "random" or "chase"
        if self.milo_selected == False:
            if self.state_movement == "random":
                self.random_movement()
        if self.state_movement == "chase":
            self.chase_player()
        # This function is always ran as it continuously checks whether the player is within the enemies range of detection    
        self.MURDER_PLAYER_DETECTION()
        if self.shot_cooldown > 0:
            self.shot_cooldown -= 1


# initialised different inherited enemy classes
class foot_soldier(BaseEnemy):
    def __init__(self,position,tiled_map,player,x1,x2,y1,y2):
        super().__init__(position,tiled_map,player,x1,x2,y1,y2)
        self.speed = 0.2

class foot_soldier_2(BaseEnemy):
    def __init__(self,position,tiled_map,player,x1,x2,y1,y2):
        super().__init__(position,tiled_map,player,x1,x2,y1,y2)
        self.speed = 0.2

class EM_foot_soldier_2(BaseEnemy):
    def __init__(self,position,tiled_map,player,x1,x2,y1,y2):
        super().__init__(position,tiled_map,player,x1,x2,y1,y2)
        self.speed = 0.2
        self.current_gun = self.guns["endless_gun"]
        self.max_health = 50
    
    def increase_difficulty(self,):
        
        pass



class boss_soldier_1(BaseEnemy):
    def __init__(self,position,tiled_map,player,x1,x2,y1,y2):
        super().__init__(position,tiled_map,player,x1,x2,y1,y2)
        self.speed = 0.5
        self.base_image = pygame.transform.rotozoom(pygame.image.load(r"Images\Enemies\Boss_Joe_Aaron.png").convert_alpha(),0,0.2)
        self.current_gun = self.guns["Tensa_Zangetsu"]
        self.max_health = 100
        self.current_health = self.max_health
        
class boss_soldier_1P2(BaseEnemy):
    def __init__(self,position,tiled_map,player,x1,x2,y1,y2):
        super().__init__(position,tiled_map,player,x1,x2,y1,y2)
        self.speed = 0.5
        self.base_image = pygame.transform.rotozoom(pygame.image.load(r"Images\Enemies\Boss_Joe_Aaron.png").convert_alpha(),0,0.2)
        self.current_gun = self.guns["Tensa_Zangetsu"]
        self.max_health = 100
        self.current_health = self.max_health
    
    def accuracy(self,):
        pass
        
class boss_soldier_2(BaseEnemy):
    def __init__(self,position,tiled_map,player,x1,x2,y1,y2):
        super().__init__(position,tiled_map,player,x1,x2,y1,y2)
        self.speed = 0.7
        self.base_image = pygame.transform.rotozoom(pygame.image.load(r"Images\Enemies\Boss_felix_2.png").convert_alpha(),0,0.2)
        self.current_gun = self.guns["Boss2Gun"]
        self.max_health = 250
        self.current_health = self.max_health
    
credential_database()
grab_and_insert_secure()
Items()
inventory()
# this class initialises the timer,=sed for the countdown within game
class timer:
    
    def __init__(self,time_allocated):
        # this sets the duration
        self.duration = time_allocated
        self.time_started = time.time()
        self.time_remaining = time_allocated
    
    def countdown(self):
        self.time_elapsed= time.time() - self.time_started
        self.time_remaining = self.duration - self.time_elapsed
        #print(self.time_elapsed)
        if self.time_remaining < 0:
            self.time_remaining = 0 
    
    def display_timer(self):
        # displays the timer on the screen
        remaining = str(math.trunc(self.time_remaining)) # truncates the time to an integer
        show_time_remaining = timer_font.render(remaining,True,(normal_color)) # displays the time on the screen
        show_time_remaining_rect = show_time_remaining.get_rect(center=(ScreenWidth // 2 + 600, ScreenHeight // 2 -320)) # sets the rect to the center of the screen
        Screen.blit(show_time_remaining,show_time_remaining_rect)
        pass 
    def return_time_taken(self):
        time_taken = self.time_elapsed # returns the time taken
        return time_taken
    def display_time_taken(self):
    # displays the timer on the screen
        remaining = str(math.trunc(self.time_elapsed)) # truncates the time to an integer
        show_time_remaining = timer_font.render(remaining,True,(normal_color)) # displays the time on the screen
        show_time_remaining_rect = show_time_remaining.get_rect(center=(ScreenWidth // 2 + 600, ScreenHeight // 2 -320)) # sets the rect to the center of the screen
        Screen.blit(show_time_remaining,show_time_remaining_rect)
        pass 



def win_screen(score):
    
    print("retry screen function loaded")
    while True:
        for event in pygame.event.get():
            if event.type == QUIT:
                pygame.mixer.music.stop()
                print("GAME EXIT")
                exit()
            elif event.type == pygame.MOUSEBUTTONDOWN:
                if back_rect.collidepoint(event.pos):
                    pygame.mixer.music.stop()
                    print("Back button pressed")
                    TitleScreen()
                elif continue_rect.collidepoint(event.pos):
                    pygame.mixer.music.stop()
                    print("Continue button pressed")
                    Main_Menu(active_session)
                    return True
        death_rect = Login_Popup.get_rect(center=(Screen.get_width() // 2, (Screen.get_height() // 2)))
        Screen.blit(Leaderboard_bg,(0,0))
        Screen.blit(Login_Popup,(100,0))



        LM_MOUSE_POS = pygame.mouse.get_pos() # LM means Login Menu Mouse pos
        



        WIN_TEXT = Subfont.render("YOU WIN", True,(255, 255, 255))
        WIN_rect = WIN_TEXT.get_rect(center=(Screen.get_width() // 2, (Screen.get_height() // 2)-200))
        Screen.blit(WIN_TEXT, WIN_rect)

        #Create back button
        back_select = font.render("BACK",True,(normal_color))
        back_rect = back_select.get_rect(center=(ScreenWidth // 2 -530, ScreenHeight // 2  -290))
        if back_rect.collidepoint(LM_MOUSE_POS):
                back_select = font.render("BACK", True, (hover_color))
        else:
                back_select = font.render("BACK", True, normal_color)

        Screen.blit(back_select, back_rect)
        
        continue_select = font.render("CONTINUE",True,(normal_color))
        continue_rect = continue_select.get_rect(center=(ScreenWidth // 2, ScreenHeight // 2  -90))
        if continue_rect.collidepoint(LM_MOUSE_POS):
                continue_select = font.render("CONTINUE", True, (hover_color))
        else:
                continue_select = font.render("CONTINUE", True, normal_color)

        Screen.blit(continue_select, continue_rect)
        
        cont_select = font.render(score,True,(normal_color))
        cont_rect = cont_select.get_rect(center=(ScreenWidth // 2, ScreenHeight // 2  ))

        Screen.blit(cont_select, cont_rect)
        MouseTrack()  
        pygame.display.update()

def playersel():
    P_select = ""
    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                  pygame.quit()
                  exit()
            if event.type == pygame.MOUSEBUTTONDOWN:
                if back_rect.collidepoint(event.pos):
                    Main_Menu(active_session)
                if chr_m_rect.collidepoint(event.pos):
                    print("Male Character Selected")
                    P_select = "M"
                if chr_f_rect.collidepoint(event.pos):
                    print("Female Character Selected")
                    P_select = "F"

 
                if Next_Button_rect.collidepoint(event.pos):
                    if P_select != "":
                        print("NEXT SELECTEd")
                        Level_SEL(P_select)
                        return P_select
                    elif P_select == "":
                
                        messagebox.showinfo(title="Sigma",message = "Select a Character")
        # checks whether the player selected Vincent or Leona
        if P_select == "":
            Screen.blit(CHRSEL_B,(0,0))
        elif P_select == "M":
            Screen.blit(CHRSEL_M,(0,0))
        elif P_select == "F":
            Screen.blit(CHRSEL_F,(0,0))
       
        MM_Mouse_POS = pygame.mouse.get_pos()   

        
        chr_m_select = font.render("SELECT",True,(normal_color)) ## Allows for the  Character selection to change colour
        chr_m_rect = chr_m_select.get_rect(center=(ScreenWidth // 2 -405, ScreenHeight // 2 + 200))
        if chr_m_rect.collidepoint(MM_Mouse_POS):
            chr_m_select = font.render("SELECT", True, (hover_color))
        else:
            chr_m_select = font.render("SELECT", True, (normal_color))
        
        Screen.blit(chr_m_select, chr_m_rect)               
        
        chr_f_select = font.render("SELECT",True,(normal_color)) ## Allows for the Character selection to change colour
        chr_f_rect = chr_f_select.get_rect(center=(ScreenWidth // 2 + 360, ScreenHeight // 2 + 200))
        if chr_f_rect.collidepoint(MM_Mouse_POS):
            chr_f_select = font.render("SELECT", True, (hover_color))
        else:
            chr_f_select = font.render("SELECT", True, (normal_color))
        
        Screen.blit(chr_f_select, chr_f_rect)               
        
        
        
        Next_Button = font.render("NEXT",True,(normal_color))
        Next_Button_rect = Next_Button.get_rect(center=(ScreenWidth // 2 + 490, ScreenHeight // 2 -290))
        if Next_Button_rect.collidepoint(MM_Mouse_POS):
            Next_Button = font.render("NEXT",True,(hover_color))
        else:
            Next_Button = font.render("NEXT",True,(normal_color))
        
        Screen.blit(Next_Button,Next_Button_rect) 
        
               
        back_select = font.render("BACK",True,(normal_color)) ## Allows for the Back button to change color.
        back_rect = back_select.get_rect(center=(ScreenWidth // 2 -530, ScreenHeight // 2  -290))
        if back_rect.collidepoint(MM_Mouse_POS):
            back_select = font.render("BACK", True, (hover_color))
        else:
            back_select = font.render("BACK", True, normal_color)
        
        Screen.blit(back_select, back_rect)        
        
        MouseTrack()
        pygame.display.update()

def CREDCHECK(username, password):
    #Functions checks the credentials passed through within the login() function against the SQL database
    print(f"Username: {username}")
    print(f"Password: {password}")
    
    usernames_hash_local = hashing_func(username) # runs the hashing function on the username
    password_hash_local = hashing_func(password) # runs the hashing function on the password
    print("CHECK,",usernames_hash_local)
    Result = None
    if username == False or password == False:
        messagebox.showinfo(title="Sigma",message = "Login Invalid!") # displays a messagebox to the user
        return
        
    if usernames_hash_local in AM_secure_login_system: # checks whether the username is in the database
        if AM_secure_login_system[usernames_hash_local] == password_hash_local: # checks whether the password is correct
            messagebox.showinfo(title="Sigma",message = "Login Successful!") # displays a messagebox to the user
            Result = True
            
        else:
            Result = False
            messagebox.showinfo(title="infosys",message = "Incorrect Password, Try again") 
            print("WRONG")
    if Result:
        # If result comes back True meaning username and password has been found, login successefully
        print("login successful")
        
        #Sets the current session as the players username for future reference within game
        global active_session
        active_session = username # sets the active session to the username
        Main_Menu(active_session) # loads the main menu
        return
        

    
    else:
        messagebox.showinfo(title="infosys",message = "Incorrect Password, Try again") 
        print("WRONG")



def CORNER_LVL_P2(player_chosen):
    clicked = True
    player_chosen_Local = player_chosen
    is_paused = False
    mixer.music.load(r"Audios\GTA Online_ Diamond Casino Heist Original Score — Casino Heist Two [Casino Heist Finale].mp3")
    mixer.music.set_volume(0.7) 
    
    # Start playing the song 
    #mixer.music.play() 
    global session
    Timer = timer(100)
    inventory = fetch_user_inventory(active_session)
    #print("AHHHHH",inventory[0][1])
    # loads up tilemap from file directory into class
    tiled_map = load_tilemap(r"Level 1 - P2\LVL_P2_1.tmx")
    # creates the surface of the tilemap onto the Screen
    map_surface = tiled_map.create_map()
    # creates the single instance of the enemy and stores in into a list
    enemy1 = boss_soldier_1((576,288), tiled_map = tiled_map, player = None,x1=404,x2=1256,y1=256,y2=689)

    enemies = [enemy1] # creates a list of enemies  
    if player_chosen == "F":
        player  =  Leona(tiled_map,enemy = enemies,inventory = inventory,item_drops= None, item_functions = None,start_pos = (200,200))
    if player_chosen == "M":
        player  =  Vincent(tiled_map,enemy = enemies,inventory = inventory,item_drops= None, item_functions = None,start_pos = (200,200))
    itemdrops = item_drops(player= player,item1="Large_Money_Bag",item2= "Small_Money_Bag",item3= "Large_Money_Bag",item1_coords = (200,500),item2_coords = (350,300),item3_coords = (400,500),tilemap=tiled_map)
    player.item_drops = itemdrops
    item_functions = Item_Functions(player = player, inventory= inventory)
    player.item_functions = item_functions
    objectives = objectives_list(active_session,player,"Kill the boss","Enter the bank","Find the money",None)
    #sets the enemy's player attribute to the player instance
    enemy1.player = player
    all_sprites.add(player)
    all_sprites.add(enemy1)
    while True:
        keys = pygame.key.get_pressed()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                exit()
                
            if event.type == pygame.KEYDOWN:
                        
                if event.key == pygame.K_m and is_paused:
                    Main_Menu(active_session)
                    return
                    
                if event.key == pygame.K_t and clicked == True:
                    print("Test button clicked")
                    tiled_map.grab_map_layout()
                    clicked = False
            if is_paused == False:
                player.input_mouse(event)
                
            # checks whether the enemy instance has been killed
            if enemy1.killed == True and player.can_continue == True and player.Bolt_cutters_used == True:
                session.player_kills +=1
                session.score += player.score
                session.time += Timer.time_elapsed
                session.calculate_total_score()
                session.addscore()
                print("level 2 score",player.score)
                print("session score",session.score)
                print(Timer.time_elapsed)
                print(player.inventory)
                update_inventory(player.inventory,active_session=active_session)
                print("Stage 2 complete")
                player.kill()
                session = None
                CORNER_LVL_P3(player_chosen_Local)
                      
                
            if player.dead == True:
                life_tracker.current_lives -=1
                player.kill()
                enemy1.kill()
                if life_tracker.current_lives == 0:
                    game_over(str(session.score))
                    pass
                else:
                    retry_screen(3,"corner_2",player_chosen)
                
                
        # This runs only when the game is not paused
        objectives.check_obj()
        Timer.countdown()
        item_functions.check_for_item_selected()
        all_sprites.update()
        
        # this always runs, regardless of the game state
        Screen.blit(map_surface,(0,0))
        itemdrops.display_items()
        Timer.display_timer()   
        all_sprites.draw(Screen)
        objectives.display_obj()
        player.hotbar()  
        player.ScoreBoard()
        player.draw_bar(Screen)
        life_tracker.display_lives()
        # Draws all the collision boxes for debugging.
        pygame.draw.rect(Screen,"red",player.hitbox_rect,width = 3)
        
        pygame.draw.rect(Screen,"pink",player.rect,width = 3)
        pygame.draw.rect(Screen,"blue",player.collide_box,width = 3)

        pygame.display.update()


def Level_SEL(Selected_character):
    level_statuses = grab_user_level_status(active_session)
    level_1 = level_statuses[0]
    level_2 = level_statuses[1]
    level_3 = level_statuses[2]
    print("Level Selector")
    character = Selected_character
    # collision detection for each level rectangle
    Corner_Shop_Select_Rect = pygame.Rect(730, 290, 30, 30)
    ALM_Select_Rect = pygame.Rect(600, 210, 30, 30)
    UNITED_Select_Rect = pygame.Rect(445, 232, 30, 30)
    locked_1 = False
    locked_2 = False
    locked_3 = False
    if level_1 == "Complete":
        locked_1 = False
    else:
        locked_1 = True
    
    if level_2 == "Complete":
        locked_2 = False
    else:
        locked_2 = True

    if level_3 == "Complete":
        locked_3 = False
    else:
        locked_3 = True
    print("Level1",locked_1)
    print("Level2",locked_2)
    print("Level3",locked_3)
    while True:
        for event in pygame.event.get():
            if event.type == QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.MOUSEBUTTONDOWN:
                if back_rect.collidepoint(event.pos):
                    print("Back button pressed")
                    playersel()
                if ALM_Select_Rect.collidepoint(event.pos) and locked_2 == True:
                    messagebox.showinfo(title="Sigma",message = "2 Level Locked")
                    continue 
                if ALM_Select_Rect.collidepoint(event.pos):
                    global life_tracker
                    life_tracker = life_counter(3)
                    First_level_loading("bank",character)
                    pass
                if UNITED_Select_Rect.collidepoint(event.pos) and locked_3 == True:
                    messagebox.showinfo(title="Sigma",message = "3 Level Locked")
                    continue 
                if UNITED_Select_Rect.collidepoint(event.pos) :
                    life_tracker = life_counter(3)
                    First_level_loading("endless",character)
                if Corner_Shop_Select_Rect.collidepoint(event.pos) and locked_1 == True:
                    messagebox.showinfo(title="Sigma",message = "1 Level Locked")
                    continue 
                if Corner_Shop_Select_Rect.collidepoint(event.pos):
                    life_tracker = life_counter(3)
                    First_level_loading("corner",character)

        MM_Mouse_POS = pygame.mouse.get_pos()
        Screen.blit(level_selector_bg, (0, 0))

        # Create the transparent boxes using the SRCALPHA 
        Corner_Shop_Select = pygame.Surface((30, 30), pygame.SRCALPHA)
        Corner_Shop_Select.fill((255, 255, 255, 60))
        Screen.blit(Corner_Shop_Select, Corner_Shop_Select_Rect)
        
        ALM_Select = pygame.Surface((30, 30), pygame.SRCALPHA)
        ALM_Select.fill((255, 255, 255, 60)) 
        Screen.blit(ALM_Select, ALM_Select_Rect)
         
        UNITED_Select = pygame.Surface((30, 30), pygame.SRCALPHA)
        UNITED_Select.fill((255, 255, 255, 60)) 
        Screen.blit(UNITED_Select, UNITED_Select_Rect)                   
        
        MouseTrack()

        back_select = font.render("BACK",True,(normal_color)) ## Allows for the Back button to change color.
        back_rect = back_select.get_rect(center=(ScreenWidth // 2 -530, ScreenHeight // 2  -290))
        if back_rect.collidepoint(MM_Mouse_POS):
            back_select = font.render("BACK", True, (hover_color))
        else:
            back_select = font.render("BACK", True, normal_color)

        Screen.blit(back_select, back_rect)


        pygame.display.update()

def Main_Menu(session):
    print("Main Menu Function Loaded")
    
    print("welcome,",session)
    while True:
        for event in pygame.event.get():
            if event.type == QUIT:
                exit()
            if event.type == pygame.MOUSEBUTTONDOWN:
                if Play_rect.collidepoint(event.pos):
                    mixer.music.load(r"Audios\8-bit-game-sfx-sound-6-269965.mp3")
                    mixer.music.play()
                    playersel()
                if Leaderboard_rect.collidepoint(event.pos):
                    mixer.music.load(r"Audios\8-bit-game-sfx-sound-6-269965.mp3")
                    mixer.music.play()
                    Leaderboard()

        Screen.blit(background,(0,0))
        
        MM_Mouse_POS = pygame.mouse.get_pos()
        TITLE_TEXT = Titlefont.render("PIXEL PURSUIT", True,(255, 255, 255))
        title_rect = TITLE_TEXT.get_rect(center=(Screen.get_width() // 2, (Screen.get_height() // 2)-150))
        Screen.blit(TITLE_TEXT,title_rect)

        current_user= font.render(active_session,True,(normal_color)) ## Allows for the  Character selection to change colour
        current_user_rect = current_user.get_rect(center=(ScreenWidth // 2 -405, ScreenHeight // 2 + 200))
        
        Screen.blit(current_user, current_user_rect)         



#################
        # Define the Play button text and its rectangle
        PLAY_select = font.render("PLAY", True, normal_color)
        Play_rect = PLAY_select.get_rect(center=(ScreenWidth // 2, ScreenHeight // 2 + 40))

        # Check if the mouse is over the play button and update the color if it is
        if Play_rect.collidepoint(MM_Mouse_POS):
            PLAY_select = font.render("PLAY",True, hover_color)

        Screen.blit(PLAY_select, Play_rect)


        # Repeat Same for Leaderboard
        Leaderboard_button = font.render("LEADERBOARD", True, normal_color)
        Leaderboard_rect = Leaderboard_button.get_rect(center=(ScreenWidth // 2, ScreenHeight // 2 + 130))
       
        if  Leaderboard_rect.collidepoint(MM_Mouse_POS):
            Leaderboard_button = font.render("LEADERBOARD", True, hover_color)
        
        Screen.blit(Leaderboard_button, Leaderboard_rect)
####################


        MouseTrack()
        pygame.display.update()



def register():
    
    print("Register function Loaded")
    username_text = ""
    password_text = ""
    while True:
        for event in pygame.event.get():
            if event.type == QUIT:
                print("GAME EXIT")
                exit()
            if event.type == pygame.MOUSEBUTTONDOWN:
                if back_rect.collidepoint(event.pos):
                    mixer.music.load(r"Audios\8-bit-game-sfx-sound-2-269966.mp3")
                    mixer.music.play()
                    print("Back button pressed")
                    TitleScreen()
                
                if input_box_U.collidepoint(event.pos):
                    print("Username  box has been selected, input text..")
                    input_active = "username"
                    print(input_active)
                    
                elif input_box_P.collidepoint(event.pos):
                    print("Password  box has been selected, input text..")
                    input_active = "password"
                    print(input_active)
                else:
                    input_active = None # clicked outsite, nothing selected
                    print(input_active)
                
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_RETURN:
                    mixer.music.load(r"Audios\8-bit-game-sfx-sound-2-269966.mp3")
                    mixer.music.play()
                    PLAYER_ADD(username_text,password_text)
                    grab_and_insert_secure()
                    TitleScreen()
                
                if input_active == "username":
                    if event.key == pygame.K_BACKSPACE:
                            username_text = username_text[:-1]
                            print("backspace pressed")
                    else:
                            username_text += event.unicode
                            print("text entered")
                elif input_active == "password":
                    if event.key == pygame.K_BACKSPACE:
                            password_text = password_text[:-1]
                            print("backspace pressed")
                    else:
                            password_text += event.unicode
                            print("text entered")    

        
        pygame.draw.rect(Screen,"white",(100,100,100,30))
        
        ### using same variable too save space and memory of loading up same image.
        Login_Popup_rect = Login_Popup.get_rect(center=(Screen.get_width() // 2, (Screen.get_height() // 2)))
        Screen.blit(Login_Background,(0,0))

        Screen.blit(Login_Popup,(100,0))

        Screen.blit(Utextbox,(0,-80))
        Screen.blit(Ptextbox,(0,-10))
        
        LM_MOUSE_POS = pygame.mouse.get_pos() # LM means Login Menu Mouse pos
        



        REGISTER_TEXT = Subfont.render("REGISTER", True,(255, 255, 255))
        register_rect = REGISTER_TEXT.get_rect(center=(Screen.get_width() // 2, (Screen.get_height() // 2)-200))
        Screen.blit(REGISTER_TEXT,register_rect)
        

        #Create back button
        back_select = font.render("BACK",True,(normal_color))
        back_rect = back_select.get_rect(center=(ScreenWidth // 2 -530, ScreenHeight // 2  -290))
        if back_rect.collidepoint(LM_MOUSE_POS):
                back_select = font.render("BACK", True, (hover_color))
        else:
                back_select = font.render("BACK", True, normal_color)

        Screen.blit(back_select, back_rect)
        
        # Create text box for user to input username
        input_box_U = pygame.draw.rect(Screen, "white", (425, 290, 300, 30))
        textDisplay_U = input_font.render(username_text, True, "black")
        Screen.blit(textDisplay_U, (input_box_U.x + 5, input_box_U.y + 5))

        # Create text box for user to input password
        input_box_P = pygame.draw.rect(Screen, "white", (425, 360, 300, 30))
        textDisplay_P = input_font.render(password_text, True, "black")
        Screen.blit(textDisplay_P, (input_box_P.x + 5, input_box_P.y + 5))

        
        MouseTrack()

    
        pygame.display.update()

def PLAYER_ADD(username,password):
    conn = sqlite3.connect("players.db")
    c = conn.cursor()
    c.execute("SELECT username FROM players")
    
    current_users = c.fetchall()
    
    if not re.match("^[a-zA-Z0-9_]+$",username):
        messagebox.showinfo(title="infosys",message="Username contains special chaacters, cannot register")
        return
    # These sets of selection statements Prevent any errors occuring when not adding usernames or making it too large
    if len(username) < 1 or len(username) > 20:
        messagebox.showinfo(title="infosys",message = "username too short or too long, re-enter")
        return
    elif len(password) <5:
        messagebox.showinfo(title="infosys",message = "password too short, re-enter")   
        return
       
    else:
        for username_db in current_users:
            username_db = username_db[0]
            print("bruh",username_db)
            if username_db == username:
                messagebox.showinfo(title="infosys",message = "Username already exists")   
                return
                
        #inserts the users information into players.db
        c.execute("INSERT INTO players (username, password,level_1_state,level_2_state,level_3_state) VALUES(?,?,?,?,?)",(username, password,"Complete","Incomplete","Incomplete"))
        conn.commit()
        conn.close()
        inventory()
        
        temp_inventory_updator(username)
        
    print_all_users()

def fetch_user_inventory(active_session):
    # This function fetches th current users inventory for use within the game loops, which will need to be passed through
    conn = sqlite3.connect("inventory.db")
    c = conn.cursor()
    
    c.execute('''SELECT ItemID1,ItemID2,ItemID3,ItemID4,ItemID5 FROM inventory WHERE Username = ? ''',(active_session,))
    player_inventory = c.fetchall()
    print(active_session," inventory",player_inventory)
    return player_inventory

def login():   
    print("login function loaded")
    username_text = ""
    username_text_mask = ""
    password_text_mask = ""
    password_text = ""
    input_active = None #  Tracks whether the input box is active or not
    while True:
        for event in pygame.event.get():
            if event.type == QUIT:
                pygame.mixer.music.stop()
                print("GAME EXIT")
                exit()
            elif event.type == pygame.MOUSEBUTTONDOWN:
                
                if back_rect.collidepoint(event.pos):
                    mixer.music.load(r"Audios\8-bit-game-sfx-sound-2-269966.mp3")
                    mixer.music.play()
                    print("Back button pressed")
                    TitleScreen()
                
                if input_box_U.collidepoint(event.pos):
                    mixer.music.load(r"Audios\8-bit-game-sfx-sound-2-269966.mp3")
                    mixer.music.play()
                    print("Username  box has been selected, input text..")
                    input_active = "username"
                    print(input_active)
                    
                elif input_box_P.collidepoint(event.pos):
                    mixer.music.load(r"Audios\8-bit-game-sfx-sound-2-269966.mp3")
                    mixer.music.play()
                    print("Password  box has been selected, input text..")
                    input_active = "password"
                    print(input_active)
                else:
                    input_active = None # clicked outsite, nothing selected
                    print(input_active)
                
            elif event.type == pygame.KEYDOWN:
                mixer.music.load(r"Audios\8-bit-game-sfx-sound-2-269966.mp3")
                mixer.music.play()
                if event.key == pygame.K_RETURN:
                    current_user = CREDCHECK(username_text,password_text) # checks whether the username and password are correct
                    print("BLACK",current_user)
                
                if input_active == "username":
                    if event.key == pygame.K_BACKSPACE:
                            username_text = username_text[:-1]
                            
                            print("backspace pressed")
                    else:
                            username_text += event.unicode # adds the text to the username
                            
                            print("text entered")
                elif input_active == "password":
                    if event.key == pygame.K_BACKSPACE:
                            password_text = password_text[:-1]
                            password_text_mask = password_text_mask[:-1]
                            print("backspace pressed")
                    else:
                            password_text += event.unicode
                            password_text_mask += "*"
                            print("text entered")
     
                
        
        
        Login_Popup_rect = Login_Popup.get_rect(center=(Screen.get_width() // 2, (Screen.get_height() // 2)))
        Screen.blit(Login_Background,(0,0))

        Screen.blit(Login_Popup,(100,0))

        Screen.blit(Utextbox,(0,-80))
        Screen.blit(Ptextbox,(0,-10))
        
        LM_MOUSE_POS = pygame.mouse.get_pos() # LM means Login Menu Mouse pos
        



        LOGIN_TEXT = Subfont.render("LOGIN", True,(255, 255, 255))
        login_rect = LOGIN_TEXT.get_rect(center=(Screen.get_width() // 2, (Screen.get_height() // 2)-200))
        Screen.blit(LOGIN_TEXT,login_rect)
        

        #Create back button
        back_select = font.render("BACK",True,(normal_color))
        back_rect = back_select.get_rect(center=(ScreenWidth // 2 -530, ScreenHeight // 2  -290))
        if back_rect.collidepoint(LM_MOUSE_POS):
                back_select = font.render("BACK", True, (hover_color))
        else:
                back_select = font.render("BACK", True, normal_color)

        Screen.blit(back_select, back_rect)

        
        # Create text box for user to input username
        input_box_U = pygame.draw.rect(Screen, "white", (425, 290, 300, 30))
        textDisplay_U = input_font.render(username_text, True, "black")
        Screen.blit(textDisplay_U, (input_box_U.x + 5, input_box_U.y + 5))

        # Create text box for user to input password
        input_box_P = pygame.draw.rect(Screen, "white", (425, 360, 300, 30))
        textDisplay_P = input_font.render(password_text_mask, True, "black")
        Screen.blit(textDisplay_P, (input_box_P.x + 5, input_box_P.y + 5))








        MouseTrack()

        pygame.display.update()
def game_over(score):


    print("game over screen function loaded")
    while True:
        for event in pygame.event.get():
            if event.type == QUIT:
                pygame.mixer.music.stop()
                print("GAME EXIT")
                exit()
            elif event.type == pygame.MOUSEBUTTONDOWN:
                

                
                if main_rect.collidepoint(event.pos):
                    Main_Menu(session)        
        death_rect = Login_Popup.get_rect(center=(Screen.get_width() // 2, (Screen.get_height() // 2)))
        Screen.blit(Login_Background,(0,0))
        Screen.blit(Login_Popup,(100,0))


        LM_MOUSE_POS = pygame.mouse.get_pos() # LM means Login Menu Mouse pos
        



        GAME_OVER = Subfont.render("GAME OVER", True,(255, 255, 255))
        game_over_rect = GAME_OVER.get_rect(center=(Screen.get_width() // 2, (Screen.get_height() // 2)-200))
        Screen.blit(GAME_OVER,game_over_rect)
        
        
        main_select = font.render("MAIN MENU",True,(normal_color))
        main_rect = main_select.get_rect(center=(ScreenWidth // 2, ScreenHeight // 2  -100))
        if main_rect.collidepoint(LM_MOUSE_POS):
                main_select = font.render("MAIN MENU", True, (hover_color))
        else:
                main_select = font.render("MAIN MENU", True, normal_color)
        Screen.blit(main_select, main_rect)
        cont_select = font.render(score,True,(normal_color))
        cont_rect = cont_select.get_rect(center=(ScreenWidth // 2, ScreenHeight // 2  ))
        Screen.blit(cont_select, cont_rect)

        #Create back button
        MouseTrack()  
        pygame.display.update()       

def First_level_loading(level,character):
    print("First Level Loading")
    loading_start_time = time.time()
    loading_duration = 10  # seconds
    loading_image = pygame.image.load(r"Images\General Screen\Pixel Pursuit demo.png").convert_alpha()  # Replace with your image path
    
    while True:
        for event in pygame.event.get():
            if event.type == QUIT:
                exit()
                
        current_time = time.time()
        elapsed_time = current_time - loading_start_time
        
        Screen.fill((0,0,0))  # Clear screen with black
        Screen.blit(loading_image, (0,0))

        
        # Display "Press Enter to Continue" text
        continue_text = input_font.render("Press Enter to Continue", True, (0,0,0))
        continue_rect = continue_text.get_rect(center=(ScreenWidth // 2 +320 , ScreenHeight // 2 +320))
        Screen.blit(continue_text, continue_rect)
        
        # Check for Enter key press
        keys = pygame.key.get_pressed()
        if keys[pygame.K_RETURN]:
            if level == "corner":
                CORNER_LVL_P1(character)
            if level == "bank":
                ALM_LVL_P1(character)
            if level == "endless":
                United_Depository(character)
            break
            
        pygame.display.update()
# This will be the first screen in my game, displaying the title and login and register button
def TitleScreen():
    mixer.music.load(r"Audios\rauuuuuughhj-lil_culture-made-with-Voicemod.mp3")
    mixer.music.play()
    #starts the while loop
    while True:
        for event in pygame.event.get():
            # Allows the player to quit out of the game.
            if event.type == QUIT:
                exit()
            if event.type == pygame.MOUSEBUTTONDOWN:
                # Make buttons clickable
                if login_rect.collidepoint(event.pos):
                    mixer.music.load(r"Audios\8-bit-game-sfx-sound-2-269966.mp3")
                    mixer.music.play()
                    login()
                    
                if register_rect.collidepoint(event.pos):
                    mixer.music.load(r"Audios\8-bit-game-sfx-sound-2-269966.mp3")
                    mixer.music.play()

                    register()
                if QUIT_rect.collidepoint(event.pos):
                    exit()
        Screen.blit(background,(0,0))   # blits the background onto the screen
        
        
        
        MM_Mouse_POS = pygame.mouse.get_pos()
        
        TITLE_TEXT = Titlefont.render("PIXEL PURSUIT", True,(255, 255, 255))
        title_rect = TITLE_TEXT.get_rect(center=(Screen.get_width() // 2, (Screen.get_height() // 2)-150))
        Screen.blit(TITLE_TEXT,title_rect)





#################
        # login button text
        login_txt = "Login"
        login_select = font.render(login_txt, True, normal_color)
        login_rect = login_select.get_rect(center=(ScreenWidth // 2, ScreenHeight // 2 + 40))

        # Check if the mouse is over the login button and update the color if it is
        if login_rect.collidepoint(MM_Mouse_POS):
            login_select = font.render(login_txt, True, hover_color)
        else:
            login_select = font.render(login_txt, True, normal_color)

        Screen.blit(login_select, login_rect)


        # Register
        register_txt = "Register"
        register_button = font.render(register_txt, True, normal_color)
        register_rect = register_button.get_rect(center=(ScreenWidth // 2, ScreenHeight // 2 + 130))
        if register_rect.collidepoint(MM_Mouse_POS):
            register_button = font.render(register_txt, True, hover_color)
        Screen.blit(register_button, register_rect)
####################


        QUIT_txt = "QUIT"
        QUIT_select = font.render(QUIT_txt, True, normal_color)
        QUIT_rect = QUIT_select.get_rect(center=(ScreenWidth // 2 -550, ScreenHeight // 2 -300))

        # Check if the mouse is over the login button and update the color if it is
        if QUIT_rect.collidepoint(MM_Mouse_POS):
            QUIT_select = font.render(QUIT_txt, True, hover_color)
        else:
            QUIT_select = font.render(QUIT_txt, True, normal_color)

        Screen.blit(QUIT_select, QUIT_rect)

        MouseTrack()
        pygame.display.update()
# for the retry screen, ill need to pass through my lives to be able to display on the screen
# Ill need to pass in the previous level, so when the player clicks retry, it loads the previous map.
def retry_screen(lives,previous_level,player_chosen):  
    print("retry screen function loaded")
    while True:
        for event in pygame.event.get():
            if event.type == QUIT:
                pygame.mixer.music.stop()
                print("GAME EXIT")
                exit()
            elif event.type == pygame.MOUSEBUTTONDOWN:
                
                if back_rect.collidepoint(event.pos):
                    pygame.mixer.music.stop()
                    print("Back button pressed")
                    TitleScreen()
                
                if retry_rect.collidepoint(event.pos):
                    if previous_level == "corner":
                        CORNER_LVL_P1(player_chosen)
                    if previous_level == "corner_2":
                        CORNER_LVL_P2(player_chosen)
                    if previous_level == "corner_3":
                        CORNER_LVL_P3(player_chosen)
                    if previous_level == "bank1":
                        ALM_LVL_P1(player_chosen)
                    if previous_level == "bank2":
                        ALM_LVL_P2(player_chosen)
                    if previous_level == "bank3":
                        ALM_LVL_P3(player_chosen)
        
        
        
        death_rect = Login_Popup.get_rect(center=(Screen.get_width() // 2, (Screen.get_height() // 2)))

        Screen.blit(Login_Popup,(100,0))


        LM_MOUSE_POS = pygame.mouse.get_pos() # LM means Login Menu Mouse pos
        



        DEATH_TEXT = Subfont.render("YOU DIED", True,(255, 255, 255))
        death_rect = DEATH_TEXT.get_rect(center=(Screen.get_width() // 2, (Screen.get_height() // 2)-200))
        Screen.blit(DEATH_TEXT,death_rect)
        
        
        retry_select = font.render("RETRY",True,(normal_color))
        retry_rect = retry_select.get_rect(center=(ScreenWidth // 2, ScreenHeight // 2  -100))
        if retry_rect.collidepoint(LM_MOUSE_POS):
                retry_select = font.render("RETRY", True, (hover_color))
        else:
                retry_select = font.render("RETRY", True, normal_color)
        Screen.blit(retry_select, retry_rect)

        #Create back button
        back_select = font.render("BACK",True,(normal_color))
        back_rect = back_select.get_rect(center=(ScreenWidth // 2 -530, ScreenHeight // 2  -290))
        if back_rect.collidepoint(LM_MOUSE_POS):
                back_select = font.render("BACK", True, (hover_color))
        else:
                back_select = font.render("BACK", True, normal_color)

        Screen.blit(back_select, back_rect)
        MouseTrack()  
        pygame.display.update()
current_score = str(50)

def ALM_LVL_P1(player_chosen):
    clicked = True
    player_chosen_Local = player_chosen
    is_paused = False
    mixer.music.load(r"Audios\GTA Online_ Diamond Casino Heist Original Score — Casino Heist Two [Casino Heist Finale].mp3")
    mixer.music.set_volume(0.7) 
    
    # Start playing the song 
    #mixer.music.play() 
    global session
    session = user_functions(active_session,player=None)
    Timer = timer(100)
    inventory = fetch_user_inventory(active_session)
    #print("AHHHHH",inventory[0][1])
    # loads up tilemap from file directory into class
    tiled_map = load_tilemap(r"ALM BANK\LVL_2_P1.tmx")
    # creates the surface of the tilemap onto the Screen
    map_surface = tiled_map.create_map()
    # creates four instances of the enemy and stores them into a list
    enemy1 = foot_soldier((576,688), tiled_map = tiled_map, player = None,x1=404,x2=1656,y1=256,y2=689)
    enemy2 = foot_soldier((776,688), tiled_map = tiled_map, player = None,x1=404,x2=1656,y1=256,y2=689)
    enemies = [enemy1,enemy2]
    if player_chosen == "F":
            player  =  Leona(tiled_map,enemy = enemies,inventory = inventory,item_drops= None, item_functions = None,start_pos = (500,100))
    if player_chosen == "M":
        player  =  Vincent(tiled_map,enemy = enemies,inventory = inventory,item_drops= None, item_functions = None,start_pos = (500,100))
    itemdrops = item_drops(player= player,item1="Small_Money_Bag",item2= "Milo",item3= "Bolt_Cutters",item1_coords = (500,500),item2_coords = (450,100),item3_coords = (600,500),tilemap=tiled_map)
    player.item_drops = itemdrops
    session.player = player
    item_functions = Item_Functions(player = player, inventory= inventory)
    player.item_functions = item_functions
    objectives = objectives_list(active_session,player," Find Bolt Cutters","Kill enemies","Enter Bank",None)
    #sets the enemy's player attribute to the player instance
    enemy1.player = player
    enemy2.player = player
#
    all_sprites.add(player)
    all_sprites.add(enemy1)
    all_sprites.add(enemy2)
    while True:
        print(session.score)
        keys = pygame.key.get_pressed()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                exit()
                
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_m and is_paused:
                    Main_Menu(active_session)
                    return
                    
                if event.key == pygame.K_t and clicked == True:
                    print("Test button clicked")
                    tiled_map.grab_map_layout()
                    clicked = False
            if is_paused == False:
                player.input_mouse(event)
                
            # checks whether the enemy instance has been killed
            if enemy1.killed == True and enemy2.killed == True and  player.cont == True:
                session.player_kills += 2
                session.time = Timer.time_elapsed
                print(session.score)
                print(Timer.time_elapsed)
                print(player.inventory)
                session.score += player.score
                update_inventory(player.inventory,active_session=active_session)
                print("current level score",player.score)
                print("current session score",session.score)
                print("Stage 1 complete")
                session.player_kills +=2
                
                player.kill()
                player.cont = False
                ALM_LVL_P2(player_chosen_Local)
                      
                
            if player.dead == True:
                life_tracker.current_lives = life_tracker.current_lives -1
                player.kill()
                enemy1.kill()
                if life_tracker.current_lives == 0:
                    game_over(str(session.score))
                    pass
                else:
                    retry_screen(3,"bank1",player_chosen)
                
                
        # This runs only when the game is not paused
        if is_paused == False:
            objectives.check_obj()
            Timer.countdown()
            item_functions.check_for_item_selected()
            all_sprites.update()
        Screen.blit(map_surface,(0,0))
        itemdrops.display_items()
        life_tracker.display_lives(
            
        )
        Timer.display_timer()  
        player.current_gun.ammo_counter() 
        all_sprites.draw(Screen)
        objectives.display_obj()
        player.hotbar()  
        player.ScoreBoard()
        player.draw_bar(Screen)

        # Draws all the collision boxes for debugging.
        pygame.draw.rect(Screen,"red",player.hitbox_rect,width = 3)
        
        pygame.draw.rect(Screen,"pink",player.rect,width = 3)
        pygame.draw.rect(Screen,"blue",player.collide_box,width = 3)
#        pygame.draw.rect(Screen,"red",enemy1.hitbox_rect,width = 3)
#        pygame.draw.rect(Screen,"pink",enemy1.rect,width = 3)
#        pygame.draw.rect(Screen,"blue",enemy1.enemy_viewsight,width = 3)
        pygame.display.update()

def ALM_LVL_P2(player_chosen):
    clicked = True
    player_chosen_Local = player_chosen
    is_paused = False
    mixer.music.load(r"Audios\GTA Online_ Diamond Casino Heist Original Score — Casino Heist Two [Casino Heist Finale].mp3")
    mixer.music.set_volume(0.7) 
    
    # Start playing the song 
    #mixer.music.play() 
    global session
    Timer = timer(100)
    inventory = fetch_user_inventory(active_session)
    #print("AHHHHH",inventory[0][1])
    # loads up tilemap from file directory into class
    tiled_map = load_tilemap(r"ALM BANK\LVL_2_P2..tmx")
    # creates the surface of the tilemap onto the Screen
    map_surface = tiled_map.create_map()
    # creates four instances of the enemy and stores them into a list
    enemy1 = foot_soldier((576,688), tiled_map = tiled_map, player = None,x1=404,x2=1656,y1=256,y2=689)
    enemy2 = foot_soldier((776,688), tiled_map = tiled_map, player = None,x1=404,x2=1656,y1=256,y2=689)
    enemy3 = foot_soldier((976,688), tiled_map = tiled_map, player = None,x1=404,x2=1656,y1=256,y2=689)
    enemies = [enemy1,enemy2,enemy3]
    if player_chosen == "F":
        player  =  Leona(tiled_map,enemy = enemies,inventory = inventory,item_drops= None, item_functions = None,start_pos = (500,100))
    if player_chosen == "M":
        player  =  Vincent(tiled_map,enemy = enemies,inventory = inventory,item_drops= None, item_functions = None,start_pos = (500,100))
    itemdrops = item_drops(player= player,item1="Small_Money_Bag",item2= "Milo",item3= "Bolt_Cutters",item1_coords=(300,300),item2_coords=(450,100),item3_coords=(600,500),tilemap=tiled_map)
    player.item_drops = itemdrops
    item_functions = Item_Functions(player = player, inventory= inventory)
    player.item_functions = item_functions
    objectives = objectives_list(active_session,player,"Find Bolt Cutters","Kill enemies","Enter Store",None)
    #sets the enemy's player attribute to the player instance
    enemy1.player = player
    enemy2.player = player
    enemy3.player = player
#
    all_sprites.add(player)
    all_sprites.add(enemy1)
    all_sprites.add(enemy2)
    all_sprites.add(enemy3)
    while True:
        print(session.score)
        keys = pygame.key.get_pressed()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                exit()
                
            if event.type == pygame.KEYDOWN:
                        
                if event.key == pygame.K_m and is_paused:
                    Main_Menu(active_session)
                    return
                    
                if event.key == pygame.K_t and clicked == True:
                    print("Test button clicked")
                    tiled_map.grab_map_layout()
                    clicked = False
            if is_paused == False:
                player.input_mouse(event)
                
            # checks whether the enemy instance has been killed
            if enemy1.killed == True and enemy2.killed == True and enemy3.killed == True and player.cont == True and "Bolt_Cutters" in player.inventory[0]:
                session.player_kills +=3
                session.time = Timer.time_elapsed
                print(session.score)
                print(Timer.time_elapsed)
                print(player.inventory)
                session.score += player.score
                update_inventory(player.inventory,active_session=active_session)
                print("current level score",player.score)
                print("current session score",session.score)
                print("Stage 2 complete")
                
                player.kill()
                ALM_LVL_P3(player_chosen_Local)
                      
                
            if player.dead == True:
                life_tracker.current_lives = life_tracker.current_lives -1
                player.kill()
                enemy1.kill()
                if life_tracker.current_lives == 0:
                    game_over(str(session.score))
                    pass
                else:
                    retry_screen(3,"bank2",player_chosen)
                
                
    # This runs only when the game is not paused
        objectives.check_obj()
        Timer.countdown()
        item_functions.check_for_item_selected()
        all_sprites.update()
        Screen.blit(map_surface,(0,0))
        itemdrops.display_items()
        Timer.display_timer()   
        all_sprites.draw(Screen)
        objectives.display_obj()
        player.hotbar()  
        player.ScoreBoard()
        player.draw_bar(Screen)
        player.current_gun.ammo_counter()
        life_tracker.display_lives()

        # Draws all the collision boxes for debugging.
        pygame.draw.rect(Screen,"red",player.hitbox_rect,width = 3)
        
        pygame.draw.rect(Screen,"pink",player.rect,width = 3)
        pygame.draw.rect(Screen,"blue",player.collide_box,width = 3)
#        pygame.draw.rect(Screen,"red",enemy1.hitbox_rect,width = 3)
#        pygame.draw.rect(Screen,"pink",enemy1.rect,width = 3)
#        pygame.draw.rect(Screen,"blue",enemy1.enemy_viewsight,width = 3)
        pygame.display.update()

def ALM_LVL_P3(player_chosen):
    clicked = True
    player_chosen_Local = player_chosen
    is_paused = False
    mixer.music.load(r"Audios\GTA Online_ Diamond Casino Heist Original Score — Casino Heist Two [Casino Heist Finale].mp3")
    mixer.music.set_volume(0.7) 
    
    # Start playing the song 
    #mixer.music.play() 
    global session
    Timer = timer(100)
    inventory = fetch_user_inventory(active_session)
    #print("AHHHHH",inventory[0][1])
    # loads up tilemap from file directory into class
    tiled_map = load_tilemap(r"ALM BANK\LVL_2_P3..tmx")
    # creates the surface of the tilemap onto the Screen
    map_surface = tiled_map.create_map()
    # creates one instance of the enemy and stores it into a list
    enemy1 = boss_soldier_2((576,688), tiled_map = tiled_map, player = None,x1=404,x2=1656,y1=256,y2=689)
    enemies = [enemy1]
    if player_chosen == "F":
        player  =  Leona(tiled_map,enemy = enemies,inventory = inventory,item_drops= None, item_functions = None,start_pos = (500,100))
    if player_chosen == "M":
        player  =  Vincent(tiled_map,enemy = enemies,inventory = inventory,item_drops= None, item_functions = None,start_pos = (500,100))
    itemdrops = item_drops(player= player,item1="Large_Money_Bag",item2= "Large_Money_Bag",item3= "Large_Money_Bag",item1_coords = (500,500),item2_coords = (450,100),item3_coords = (600,500),tilemap=tiled_map)
    player.item_drops = itemdrops
    item_functions = Item_Functions(player = player, inventory= inventory)
    player.item_functions = item_functions
    objectives = objectives_list(active_session,player,"collect the loot","Kill enemies",None,None)
    #sets the enemy's player attribute to the player instance
    enemy1.player = player
#
    all_sprites.add(player)
    all_sprites.add(enemy1)
    while True:
        print(session.score)
        keys = pygame.key.get_pressed()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                exit()
                
            if event.type == pygame.KEYDOWN:
                        
                if event.key == pygame.K_m and is_paused:
                    Main_Menu(active_session)
                    return
                    
                if event.key == pygame.K_t and clicked == True:
                    print("Test button clicked")
                    tiled_map.grab_map_layout()
                    clicked = False
            if is_paused == False:
                player.input_mouse(event)
                
            # checks whether the enemy instance has been killed
            if enemy1.killed == True and player.cont == True and "Bolt_Cutters" in player.inventory[0]:
                session.player_kills +=1
                session.time = Timer.time_elapsed
                print(session.score)
                print(Timer.time_elapsed)
                print(player.inventory)
                
                session.score += player.score
                session.calculate_total_score()
                session.addscore()
                update_inventory(player.inventory,active_session=active_session)
                print("current level score",player.score)
                print("current session score",session.score)
                print("Stage 3 complete")
                player.kill()
                session.update_user_completion(2)
                win_screen(str(session.total_score))
                      
                
            if player.dead == True:
                life_tracker.current_lives = life_tracker.current_lives -1
                player.kill()
                enemy1.kill()
                if life_tracker.current_lives == 0:
                    game_over(str(session.score))
                    pass
                else:
                    retry_screen(3,"bank3",player_chosen)
                
                
    # This runs only when the game is not paused
        objectives.check_obj()
        Timer.countdown()
        item_functions.check_for_item_selected()
        all_sprites.update()
        Screen.blit(map_surface,(0,0))
        itemdrops.display_items()
        Timer.display_timer()   
        all_sprites.draw(Screen)
        objectives.display_obj()
        player.hotbar()  
        player.ScoreBoard()
        player.draw_bar(Screen)
        life_tracker.display_lives()
        player.current_gun.ammo_counter()

        # Draws all the collision boxes for debugging.
        pygame.draw.rect(Screen,"red",player.hitbox_rect,width = 3)
        
        pygame.draw.rect(Screen,"pink",player.rect,width = 3)
        pygame.draw.rect(Screen,"blue",player.collide_box,width = 3)
#        pygame.draw.rect(Screen,"red",enemy1.hitbox_rect,width = 3)
#        pygame.draw.rect(Screen,"pink",enemy1.rect,width = 3)
#        pygame.draw.rect(Screen,"blue",enemy1.enemy_viewsight,width = 3)
        pygame.display.update()

def CORNER_LVL_P1(player_chosen):
    clicked = True
    player_chosen_Local = player_chosen
    is_paused = False
    mixer.music.load(r"Audios\GTA Online_ Diamond Casino Heist Original Score — Casino Heist Two [Casino Heist Finale].mp3")
    mixer.music.set_volume(0.7) 
    
    # Start playing the song 
    #mixer.music.play() 
    global session
    session = user_functions(active_session,player=None)
    Timer = timer(100)
    inventory = fetch_user_inventory(active_session)
    #print("AHHHHH",inventory[0][1])
    # loads up tilemap from file directory into class
    tiled_map = load_tilemap(r"Level_1 UPDATED\TEST_2.tmx")
    # creates the surface of the tilemap onto the Screen
    map_surface = tiled_map.create_map()
    # creates the single instance of the enemy and stores in into a list
    enemy1 = foot_soldier((576,288), tiled_map = tiled_map, player = None,x1=404,x2=1256,y1=256,y2=689)
    enemy2 = foot_soldier((576,288), tiled_map = tiled_map, player = None,x1=404,x2=1256,y1=256,y2=689)
    enemies = [enemy1,enemy2]
    if player_chosen == "F":
        player  =  Leona(tiled_map,enemy = enemies,inventory = inventory,item_drops= None, item_functions = None,start_pos = (100,100))
    if player_chosen == "M":
        player  =  Vincent(tiled_map,enemy = enemies,inventory = inventory,item_drops= None, item_functions = None,start_pos = (100,100))
    itemdrops = item_drops(player= player,item1="Small_Money_Bag",item2= "Bolt_Cutters",item3= "Milo",item1_coords = (500,500),item2_coords = (450,100),item3_coords = (600,500),tilemap=tiled_map)
    player.item_drops = itemdrops
    session.player = player
    item_functions = Item_Functions(player = player, inventory= inventory)
    player.item_functions = item_functions
    objectives = objectives_list(active_session,player,"Find Bolt Cutters","Kill enemies","Enter Store",None)
    #sets the enemy's player attribute to the player instance
    enemy2.player = player
    enemy1.player = player
    all_sprites.add(player)
    all_sprites.add(enemy1)
    all_sprites.add(enemy2)
    while True:
        #print(session.score)
        keys = pygame.key.get_pressed()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                exit()
                
            if event.type == pygame.KEYDOWN:
                        
                if event.key == pygame.K_m and is_paused:
                    Main_Menu(active_session)
                    return
                    
                if event.key == pygame.K_t and clicked == True:
                    print("Test button clicked")
                    tiled_map.grab_map_layout()
                    clicked = False
            if is_paused == False:
                player.input_mouse(event)
                
            # checks whether the enemy instance has been killed
            if enemy1.killed == True and enemy2.killed and player.cont == True and "Bolt_Cutters" in player.inventory[0] and player.can_continue == True:
                session.time += Timer.time_elapsed
                session.player_kills += 2
                print(session.score)
                print(Timer.time_elapsed)
                print(player.inventory)
                session.score += player.score
                update_inventory(player.inventory,active_session=active_session)
                print("current level score",player.score)
                print("current session score",session.score)
                print("Stage 1 complete")
                player.cont = False
                player.kill()
                CORNER_LVL_P2(player_chosen_Local)
                      
                
            if player.dead == True:
                life_tracker.current_lives = life_tracker.current_lives -1
                player.kill()
                enemy1.kill()
                enemy2.kill()
                if life_tracker.current_lives == 0:
                    game_over(str(session.score))
                    pass
                else:
                    retry_screen(3,"corner",player_chosen)
                    
                
        # This runs only when the game is not paused
        if is_paused == False:
            objectives.check_obj()
            Timer.countdown()
            item_functions.check_for_item_selected()
            all_sprites.update()
        Screen.blit(map_surface,(0,0))
        itemdrops.display_items()
        player.current_gun.ammo_counter()  # Display current ammo
        Timer.display_timer()   
        all_sprites.draw(Screen)
        life_tracker.display_lives()
        objectives.display_obj()
        player.hotbar()  
        player.ScoreBoard()
        
        player.draw_bar(Screen)
        # Draws all the collision boxes for debugging.
        pygame.draw.rect(Screen,"red",player.hitbox_rect,width = 3)
        
        pygame.draw.rect(Screen,"pink",player.rect,width = 3)
        pygame.draw.rect(Screen,"blue",player.collide_box,width = 3)
#        pygame.draw.rect(Screen,"red",enemy1.hitbox_rect,width = 3)
#        pygame.draw.rect(Screen,"pink",enemy1.rect,width = 3)
#        pygame.draw.rect(Screen,"blue",enemy1.enemy_viewsight,width = 3)
        pygame.display.update()

def CORNER_LVL_P3(player_chosen):
    clicked = True
    player_chosen_Local = player_chosen
    is_paused = False
    mixer.music.load(r"Audios\GTA Online_ Diamond Casino Heist Original Score — Casino Heist Two [Casino Heist Finale].mp3")
    mixer.music.set_volume(0.7) 
    
    # Start playing the song 
    #mixer.music.play() 
    global session
    session = user_functions(active_session,player=None)
    Timer = timer(100)
    inventory = fetch_user_inventory(active_session)
    #print("AHHHHH",inventory[0][1])
    # loads up tilemap from file directory into class
    tiled_map = load_tilemap(r"Level_1_P3\Drug_hideout.tmx")
    # creates the surface of the tilemap onto the Screen
    map_surface = tiled_map.create_map()
    # creates the single instance of the enemy and stores in into a list
    enemy1 = foot_soldier((576,288), tiled_map = tiled_map, player = None,x1=404,x2=1256,y1=256,y2=689)
    enemy2 = foot_soldier((576,288), tiled_map = tiled_map, player = None,x1=404,x2=1256,y1=256,y2=689)
    enemies = [enemy1,enemy2]
    if player_chosen == "F":
        player  =  Leona(tiled_map,enemy = enemies,inventory = inventory,item_drops= None, item_functions = None,start_pos = (100,100))
    if player_chosen == "M":
        player  =  Vincent(tiled_map,enemy = enemies,inventory = inventory,item_drops= None, item_functions = None,start_pos = (100,100))
    itemdrops = item_drops(player= player,item1="Large_Money_Bag",item2= "Small_Money_Bag",item3= "Small_Money_Bag",item1_coords = (500,500),item2_coords = (450,100),item3_coords = (600,500),tilemap=tiled_map)
    player.item_drops = itemdrops
    session.player = player
    item_functions = Item_Functions(player = player, inventory= inventory)
    player.item_functions = item_functions
    objectives = objectives_list(active_session,player,"Kill enemies","Steal loot","exit (P)",None)
    #sets the enemy's player attribute to the player instance
    enemy2.player = player
    enemy1.player = player
    all_sprites.add(player)
    all_sprites.add(enemy1)
    all_sprites.add(enemy2)
    while True:
        #print(session.score)
        keys = pygame.key.get_pressed()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                exit()
                
            if event.type == pygame.KEYDOWN:
                        
                if event.key == pygame.K_m and is_paused:
                    Main_Menu(active_session)
                    return
                    
                if event.key == pygame.K_t and clicked == True:
                    print("Test button clicked")
                    tiled_map.grab_map_layout()
                    clicked = False
            if is_paused == False:
                player.input_mouse(event)
                
            # checks whether the enemy instance has been killed
            if enemy1.killed == True and enemy2.killed and player.cont == True:
                session.time += Timer.time_elapsed
                session.player_kills += 2
                print(session.score)
                session.score += player.score
                update_inventory(player.inventory,active_session=active_session)
                print("current level score",player.score)
                print("current session score",session.score)
                print("Stage 1 complete")
                session.calculate_total_score()
                session.addscore()
                player.cont = False
                player.kill()
                session.update_user_completion(1)
                win_screen(str(session.total_score))
                return
                      
                
            if player.dead == True:
                life_tracker.current_lives = life_tracker.current_lives -1
                player.kill()
                enemy1.kill()
                enemy2.kill()
                if life_tracker.current_lives == 0:
                    game_over(str(session.score))
                    pass
                else:
                    retry_screen(3,"corner_3",player_chosen)
                    
                
    # This runs only when the game is not paused
        objectives.check_obj()
        Timer.countdown()
        item_functions.check_for_item_selected()
        all_sprites.update()
        Screen.blit(map_surface,(0,0))
        itemdrops.display_items()
        player.current_gun.ammo_counter()  # Display current ammo
        Timer.display_timer()   
        all_sprites.draw(Screen)
        life_tracker.display_lives()
        objectives.display_obj()
        player.hotbar()  
        player.ScoreBoard()
        
        player.draw_bar(Screen)
        # Draws all the collision boxes for debugging.
        pygame.draw.rect(Screen,"red",player.hitbox_rect,width = 3)
        
        pygame.draw.rect(Screen,"pink",player.rect,width = 3)
        pygame.draw.rect(Screen,"blue",player.collide_box,width = 3)
        pygame.display.update()

class endless_mode:
    def __init__(self,tiled_map,player):
        self.total_enemies = 2
        self.tiled_map = tiled_map
        self.player = player
        self.enemies = []
        self.count = 2
        self.boss_enemy = 0
        self.can_spawn_items = False
        

    def endless_spawn(self):
        for i in range(self.count):
            map_layout = self.tiled_map.grab_map_layout()
            coordinates = grab_random_position_coords(map_layout=map_layout)
            enemy = EM_foot_soldier_2((coordinates[0] *32,coordinates[1] *32), tiled_map = self.tiled_map, player = None,x1=404,x2=1256,y1=256,y2=689)
            all_sprites.add(enemy)
            enemy.player = self.player
            self.enemies.append(enemy)
        self.total_enemies = len(self.enemies)
        self.player
        self.player.enemy = self.enemies
        self.can_spawn_items = True
        
        return self.enemies
    def check_dead(self,):
        print(self.total_enemies)
        # Create a filtered list of enemies who are not killed
        self.enemies = [enemy for enemy in self.enemies if not enemy.killed]
        self.total_enemies = len(self.enemies)  # Update the total enemies count

        # If no enemies remain, increase count and spawn more enemies
        if self.total_enemies == 0:
            self.count += 1
            self.endless_spawn()
    def kill_enemies(self,):
        for enemy in self.enemies:
            enemy.kill()          
    def spawn_items(self,):
        item_drop = item_drops(player= self.player,item1="Milo",item2= "Milo",item3= "Milo",item1_coords = (500,500),item2_coords = (450,100),item3_coords = (600,500),tilemap=self.tiled_map)
        return item_drop

def grab_random_position_coords(map_layout):
    total_tiles = len(map_layout)
    random_num = random.randint(0, total_tiles - 1)  
    rand_x = map_layout[random_num][0]
    rand_y = map_layout[random_num][1]
    return [rand_x,rand_y]

        
def United_Depository(player_chosen):

    clicked = True
    player_chosen_Local = player_chosen
    is_paused = False 
    global session
    #session = user_functions(active_session,player=None)
    Timer = timer(100)
    inventory = fetch_user_inventory(active_session)
    #print("AHHHHH",inventory[0][1])
    # loads up tilemap from file directory into class
    tiled_map = load_tilemap(r"Endless_Mode\Endless_Map_test.tmx")

    
    # creates the surface of the tilemap onto the Screen
    map_surface = tiled_map.create_map()
    if player_chosen == "F":
        player  =  Leona(tiled_map,enemy = None,inventory = inventory,item_drops= None, item_functions = None,start_pos = (100,100))
    if player_chosen == "M":
        player  =  Vincent(tiled_map,enemy = None ,inventory = inventory,item_drops= None, item_functions = None,start_pos = (100,100))
    endless = endless_mode(tiled_map,player)
    total_enemies = endless.total_enemies
    enemies = endless.endless_spawn()
    player.enemy = enemies
    itemdrops = endless.spawn_items()
    player.item_drops = itemdrops

    #session.player = player
    item_functions = Item_Functions(player = player, inventory= inventory)
    player.item_functions = item_functions
    objectives = objectives_list(active_session,player,"SURVIVE",None,None,None)

    all_sprites.add(player)

    while True:
        #print(session.score)
        keys = pygame.key.get_pressed()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                exit()
                
            if event.type == pygame.KEYDOWN:
                        
                if event.key == pygame.K_m and is_paused:
                    Main_Menu(active_session)
                    return
                    
                if event.key == pygame.K_t and clicked == True:
                    print("Test button clicked")
                    tiled_map.grab_map_layout()
                    clicked = False
            if is_paused == False:
                player.input_mouse(event)
                
            # checks whether the enemy instance has been killed
            if "Bolt_Cutters" in player.inventory[0]:
                pass
                      
                
            if player.dead == True:
                endless.kill_enemies()
                print("player",player.score)
                #session.score += player.score
                #session.calculate_total_score()
                #session.addscore()
                player.kill()
                game_over(str(session.score))
                
        # This runs only when the game is not paused
        if endless.can_spawn_items == True:
            itemdrops = endless.spawn_items()
            player.item_drops = itemdrops
            endless.can_spawn_items = False
        objectives.check_obj()
        Timer.countdown()
        item_functions.check_for_item_selected()
        all_sprites.update()
        endless.check_dead()
        Screen.blit(map_surface,(0,0))
        itemdrops.display_items()
        player.current_gun.ammo_counter()  # Display current ammo
        Timer.display_time_taken()   
        all_sprites.draw(Screen)
        #life_tracker.display_lives()
        objectives.display_obj()
        player.hotbar()  
        player.ScoreBoard()

        player.draw_bar(Screen)
        # Draws all the collision boxes for debugging.
        pygame.draw.rect(Screen,"red",player.hitbox_rect,width = 3)
        pygame.draw.rect(Screen,"pink",player.rect,width = 3)
        #pygame.draw.rect(Screen,"blue",player.collide_box,width = 3)
        #for enemy in enemies:
        #    pygame.draw.rect(Screen,"blue",enemy.enemy_viewsight,width = 3)
        pygame.display.update()
TitleScreen()