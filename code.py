import tkinter as Tk
from tkinter import font
import random
import pygame
import os
import json

root = Tk.Tk()
root.state("zoomed")
root.title("Multiplication hackathon")
root.config(bg="#000000")

music_base = os.path.dirname(os.path.abspath(__file__))
bg_music = os.path.join(music_base, "tkgamemusic.wav")
#music)

time_left = 30 #Amount of time in seconds the player gets for the timed mode

#region All my classes
top_nonstopplayers = []

top_timedplayers = []

class App_Frame(Tk.Frame):
    def __init__(self, **kwargs):
        super().__init__(master = root, bg="#000000")

class Gameplay_Button(Tk.Button):
    def __init__(self, master, text, command, **kwargs):
        super().__init__(master, text=text, command=command)

        #Default style
        self['fg'] = "#00ff44"
        self['bg'] = '#000000'
        self['activebackground'] = '#00ff44'
        self['activeforeground'] = '#000000'
        self['font'] = 'Helvetica,20'
        self.place(relwidth=0.11)
        self.place(relheight=0.06)

class Gamemode_Selection_Button(Gameplay_Button):
    def __init__(self, master, text, command, **kwargs):
        super().__init__(master, text, command, **kwargs)

        self.place(relwidth=0.25)
        self.place(relheight=0.15)

class Input_Box(Tk.Entry):
    def __init__(self, master,**kwargs):
        super().__init__(master)
        self.place(relwidth=0.25)
        self.place(relheight=0.05)
        self['fg'] = '#00ff44'
        self['bg'] = '#000000'
        self.place(relx=0.5, rely=0.5, anchor="center")
        self['font'] = 'Helvetica, 20'
        self.focus_set()
#endregion

def HomePage(): #Menu Screen 
    HomePage = App_Frame()
    HomePage.pack(fill='both', expand=True)

    title = Tk.Label(HomePage, text = "Multiplication hackathon")
    title.config(fg = "#00FF44", bg = "#000000")
    title.config(font = ("Helvetica",20))
    title.place(relx=0.5, rely=0.4, anchor="center")

    def Startgame_button():
        HomePage.pack_forget()
        StoryScreen()
        #Starts up game
    
    startgame = Gameplay_Button(HomePage, text = "Start Game",command=Startgame_button) #Starts up the story screen
    startgame.place(relx=0.5, rely=0.5, anchor="center")

    def leaderboard_button():
        HomePage.pack_forget()
        Leaderboard_page()
        #Starts up leaderboard        

    leaderboard = Gameplay_Button(HomePage,text='Leaderboard',command=leaderboard_button)
    leaderboard.place(relx=0.5, rely=0.6, anchor="center",relwidth=0.11, relheight=0.06)

    exit_button = Gameplay_Button(HomePage,text='Exit',command=root.destroy)
    exit_button.place(relx=0.5, rely=0.7, anchor="center",relwidth=0.11, relheight=0.06)
    #Closes the window completely (Destroys the root)

def Leaderboard_page():
    #Allows players to see the top five players from each category
    def Back_button_command():
        Leaderboard.pack_forget()
        HomePage()
        #Takes player back to home page

    def Nonstop_leaderboard():
            #Leaderboard for nonstop gamemode
            Leaderboard.pack_forget()
            
            def Back_button_command():
                ns_leaderboard.pack_forget()
                Leaderboard_page()

            Data_file = "top_nonstop.json"
            #gets file for all nonstop players - this is separate to the file with all timed players
            if os.path.exists(Data_file):
                with open(Data_file, "r") as file:
                    top_nonstopplayers = json.load(file)
                    #Loads data in JSON file into list
    
            sorted_players = sorted(top_nonstopplayers, key=lambda x: x["Score"], reverse=True)
            #Sorts all players in the nonstopplayers list into decreasing order based on score

            ns_leaderboard = App_Frame()
            ns_leaderboard.pack(fill='both', expand=True)
    
            Back_button = Gameplay_Button(ns_leaderboard, text = "Back",command=Back_button_command) #Starts up the story screen
            Back_button.place(relx=0.15, rely=0.85,anchor='center')
    
            decor_text = Tk.Label(ns_leaderboard, text = 'Top Players - Nonstop')
            decor_text.place(relx=0.2, rely=0.1, anchor="center")
            decor_text.config(fg = "#00FF44", bg = "#000000", font = ("Helvetica",20))

            if len(sorted_players) >= 1: 
                First_place = Tk.Label(ns_leaderboard, text = (f"1. {sorted_players[0]["Name"]} - {sorted_players[0]["Score"]}"))
                First_place.place(relx=0.1, rely=0.2,anchor='w')
                First_place.config(fg = "#00FF44", bg = "#000000", font = ("Helvetica",20))
                #Checks if there is at least one players in the sorted players (i.e at least one person has played this gamemode)
                #if yes, takes the first person in list (Highest score, position 0) and displays their name and score
    
            if len(sorted_players) >= 2:
                First_place = Tk.Label(ns_leaderboard, text = (f"2. {sorted_players[1]["Name"]} - {sorted_players[1]["Score"]}"))
                First_place.place(relx=0.1, rely=0.3,anchor='w')
                First_place.config(fg = "#00FF44", bg = "#000000", font = ("Helvetica",20))
                #Checks if there is are least two players in the sorted players (i.e at least two people has played this gamemode)
                #if yes, takes the top 2 people in list (Positions 0,1) and displays their names and scores
    
            if len(sorted_players) >= 3:
                First_place = Tk.Label(ns_leaderboard, text = (f"3. {sorted_players[2]["Name"]} - {sorted_players[2]["Score"]}"))
                First_place.place(relx=0.1, rely=0.4,anchor='w')
                First_place.config(fg = "#00FF44", bg = "#000000", font = ("Helvetica",20))
                #Checks if there is are least three players in the sorted players (i.e at least three people has played this gamemode)
                #if yes, takes the top 3 people in list (Positions 0,1,2) and displays their names and scores
    
            if len(sorted_players) >= 4:
                First_place = Tk.Label(ns_leaderboard, text = (f"4. {sorted_players[3]["Name"]} - {sorted_players[3]["Score"]}"))
                First_place.place(relx=0.1, rely=0.5,anchor='w')
                First_place.config(fg = "#00FF44", bg = "#000000", font = ("Helvetica",20))
                #Checks if there is are least four players in the sorted players (i.e at least four people has played this gamemode)
                #if yes, takes the top 4 people in list (Positions 0,1,2,3) and displays their names and scores
    
            if len(sorted_players) >= 5:
                First_place = Tk.Label(ns_leaderboard, text = (f"5. {sorted_players[4]["Name"]} - {sorted_players[4]["Score"]}"))
                First_place.place(relx=0.1, rely=0.6,anchor='w')
                First_place.config(fg = "#00FF44", bg = "#000000", font = ("Helvetica",20))
                #Checks if there is are least five players in the sorted players (i.e at least five people has played this gamemode)
                #if yes, takes the top 5 people in list (Positions 0,1,2,3,4) and displays their names and scores

    def Timed_leaderboard():
        Leaderboard.pack_forget()
        
        def Back_button_command():
            t_leaderboard.pack_forget()
            Leaderboard_page()

        def Back_button_command():
            t_leaderboard.pack_forget()
            Leaderboard_page()

        Data_file = "top_timed.json"
        #gets file for all timed players - this is separate to the file with all nonstop players
        if os.path.exists(Data_file):
            with open(Data_file, "r") as file:
                top_timedplayers = json.load(file)
                #Loads data in JSON file into list

        sorted_players = sorted(top_timedplayers, key=lambda x: x["Score"], reverse=True)

        t_leaderboard = App_Frame()
        t_leaderboard.pack(fill='both', expand=True)

        Back_button = Gameplay_Button(t_leaderboard, text = "Back",command=Back_button_command) #Starts up the story screen
        Back_button.place(relx=0.15, rely=0.85,anchor='center')

        decor_text = Tk.Label(t_leaderboard, text = 'Top Players - Timed')
        decor_text.place(relx=0.2, rely=0.1, anchor="center")
        decor_text.config(fg = "#00FF44", bg = "#000000", font = ("Helvetica",20))

        if len(sorted_players) >= 1:
            First_place = Tk.Label(t_leaderboard, text = (f"1. {sorted_players[0]["Name"]} - {sorted_players[0]["Score"]}"))
            First_place.place(relx=0.1, rely=0.2,anchor='w')
            First_place.config(fg = "#00FF44", bg = "#000000", font = ("Helvetica",20))
            #Checks if there is at least one players in the sorted players (i.e at least one person has played this gamemode)
            #if yes, takes the first person in list (Highest score, position 0) and displays their name and score
    
        if len(sorted_players) >= 2:
            First_place = Tk.Label(t_leaderboard, text = (f"2. {sorted_players[1]["Name"]} - {sorted_players[1]["Score"]}"))
            First_place.place(relx=0.1, rely=0.3,anchor='w')
            First_place.config(fg = "#00FF44", bg = "#000000", font = ("Helvetica",20))
            #Checks if there is are least two players in the sorted players (i.e at least two people has played this gamemode)
            #if yes, takes the top 2 people in list (Positions 0,1) and displays their names and scores

        if len(sorted_players) >= 3:
            First_place = Tk.Label(t_leaderboard, text = (f"3. {sorted_players[2]["Name"]} - {sorted_players[2]["Score"]}"))
            First_place.place(relx=0.1, rely=0.4,anchor='w')
            First_place.config(fg = "#00FF44", bg = "#000000", font = ("Helvetica",20))
            #Checks if there is are least three players in the sorted players (i.e at least three people has played this gamemode)
            #if yes, takes the top 3 people in list (Positions 0,1,2) and displays their names and scores

        if len(sorted_players) >= 4:
            First_place = Tk.Label(t_leaderboard, text = (f"4. {sorted_players[3]["Name"]} - {sorted_players[3]["Score"]}"))
            First_place.place(relx=0.1, rely=0.5,anchor='w')
            First_place.config(fg = "#00FF44", bg = "#000000", font = ("Helvetica",20))
            #Checks if there is are least four players in the sorted players (i.e at least four people has played this gamemode)
            #if yes, takes the top 4 people in list (Positions 0,1,2,3) and displays their names and scores

        if len(sorted_players) >= 5:
            First_place = Tk.Label(t_leaderboard, text = (f"5. {sorted_players[4]["Name"]} - {sorted_players[4]["Score"]}"))
            First_place.place(relx=0.1, rely=0.6,anchor='w')
            First_place.config(fg = "#00FF44", bg = "#000000", font = ("Helvetica",20))
                #Checks if there is are least five players in the sorted players (i.e at least five people has played this gamemode)
                #if yes, takes the top 5 people in list (Positions 0,1,2,3,4) and displays their names and scores

    Leaderboard = App_Frame()
    Leaderboard.pack(fill='both', expand=True)

    nonstop_button = Gamemode_Selection_Button(Leaderboard, text = "Nonstop",command=Nonstop_leaderboard)
    nonstop_button.place(relx=0.3, rely=0.5, anchor="center")

    timed_button = Gamemode_Selection_Button(Leaderboard, text = "Timed", command=Timed_leaderboard)
    timed_button.place(relx=0.7, rely=0.5, anchor="center")

    Back_button = Gameplay_Button(Leaderboard, text = "Back",command=Back_button_command) #Starts up the story screen
    Back_button.place(relx=0.15, rely=0.85,anchor='center')

def StoryScreen():
    #Screen for telling the story to engage the Children
    StoryScreen = App_Frame()
    StoryScreen.pack(fill='both', expand=True)

    Story = Tk.Label(StoryScreen, text = "Welcome, Agent\n\nThere is a dangerous organisation within the country\n\nThey have planned to send out dangerous bots to wreck havoc on the city\n\nHowever, their cyber defences are relatively weak, and can be disabled by answering security questions. \n\nWhen you ready to take on the challenge, press 'Next'.") 
    Story.config(fg = "#00FF44", bg = "#000000", font = ("Helvetica",16), justify="left")
    Story.place(relx=0.1, rely=0.1)

    def Back_button_command():
        StoryScreen.pack_forget()
        HomePage()

    #Buttons to scroll through the story
    Back_button = Gameplay_Button(StoryScreen, text = "Back",command=Back_button_command) #Starts up the story screen
    Back_button.place(relx=0.2, rely=0.9, anchor="center")

    def Backbutton2():
        Story.config(text = "Welcome, Agent\n\nThere is a dangerous organisation within the country\n\nThey have planned to send out dangerous bots to wreck havoc on the city\n\nHowever, their cyber defences are relatively weak, and can be disabled by answering security questions. \n\nWhen you ready to take on the challenge, press 'Next'.") 
        #Story config changes text on screen
        Back_button.config(command=Back_button_command)
        #Button config changes the command when 'Back' button is pressed - takes user to homepage
        Start_button.place_forget()
        Next_button.place(relx=0.8, rely=0.9, anchor="center")

    def Next_button_command():
        Story.config(text="Mission instructions:\n\nFor the Nonstop mission, Answer questions with unlimited time, but the game ends as soon as you get a question \nwrong\n\nFor the Timed mission, Answer as many questions as you can in under 30 seconds; you will get a chance to \nretry questions\nThe timer will be visible in the top left corner\n\nAfter you have understood the instructions, click 'Start'.")
        #Placeholder text will be replaced by instructions for gameplay
        #Which I will add after i have figured out the gameplay
        Next_button.place_forget()
        Back_button.config(command=Backbutton2)
        Start_button = Gameplay_Button(StoryScreen, text = "Start",command=Start_button_command)
        Start_button.place(relx=0.8, rely=0.9, anchor="center")

    Next_button = Gameplay_Button(StoryScreen, text = "Next",command=Next_button_command)
    Next_button.place(relx=0.8, rely=0.9, anchor="center")

    def Start_button_command():
        StoryScreen.pack_forget()
        choose_gamemode_screen()

    Start_button = Gameplay_Button(StoryScreen, text = "Start",command=Start_button_command)
    Start_button.place_forget() #Starts game

def choose_gamemode_screen():
    #Allows player to choose between two game modes
    choose_gamemode_screen = App_Frame()

    def nonstop_button_command():
        choose_gamemode_screen.pack_forget()
        nonstop_mode()

    def timed_button_command():
        choose_gamemode_screen.pack_forget()
        timed_mode()

    nonstop_button = Gamemode_Selection_Button(choose_gamemode_screen, text = "Nonstop",command=nonstop_button_command)
    nonstop_button.place(relx=0.3, rely=0.5, anchor="center")

    timed_button = Gamemode_Selection_Button(choose_gamemode_screen, text = "Timed",command=timed_button_command)
    timed_button.place(relx=0.7, rely=0.5, anchor="center")

    choose_gamemode_screen.pack(fill='both', expand=True)

def nonstop_mode():

    Gameplay_score = 0 #Sets score to 0 - this is the score players start with

    def save_2_leaderboard():
        def create_player():
            Data_file = "top_nonstop.json" #Loads JSON Data file
            if os.path.exists(Data_file):
                with open(Data_file, "r") as file:
                    top_nonstopplayers = json.load(file)
                    #Dumps contents of JSON data file into a list
            else:
                top_nonstopplayers = []
                #If there is no content in the data file, a blank list is creates

            playername = namebox.get() #takes player input out of entry box
            if playername: #If the player did input something
                nonlocal Gameplay_score #finds variable outside of the function
                top_nonstopplayers.append({"Name":playername, "Score":Gameplay_score})
                #Adds the new player with their name and score into the list
                with open(Data_file, "w") as file:
                    json.dump(top_nonstopplayers, file, indent=4)
                    #Dumps content of list - including the newly created player - back into JSON file

            player_name_screen.pack_forget()

            return_home = App_Frame()
            return_home.pack(fill='both', expand=True)

            def return_home_command():
                return_home.pack_forget()
                HomePage()

            Home_Button = Gameplay_Button(return_home, text = "Return",command=return_home_command)
            Home_Button.place(relx=0.5, rely=0.5, anchor="center")

        player_name_screen = App_Frame()
        player_name_screen.pack(fill='both', expand=True)

        entername = Tk.Label(player_name_screen, text = 'Enter agent name:')
        entername.place(relx=0.5, rely=0.4, anchor="center")
        entername.config(fg = "#00FF44", bg = "#000000", font = ("Helvetica",20))

        namebox = Input_Box(player_name_screen)

        submitButton = Gameplay_Button(player_name_screen, text = "Enter",command=create_player)
        submitButton.place(relx=0.5, rely=0.65, anchor="center")
    
    def generate_question_nonstop():
        questionframe = App_Frame()

        def correct_answer_frame():
                correct_frame = App_Frame()
                correct_frame.pack(fill='both', expand=True)

                correct_answer_yay = Tk.Label(correct_frame, text = 'Correct')
                correct_answer_yay.place(relx=0.5, rely=0.4, anchor="center")
                correct_answer_yay.config(fg = "#00FF44", bg = "#000000", font = ("Helvetica",20))

                def Correct_followup():
                    correct_frame.pack_forget()
                    generate_question_nonstop()

                Next_button = Gameplay_Button(correct_frame, text = "Next",command=Correct_followup)
                Next_button.place(relx=0.5, rely=0.65, anchor="center")
        
        def incorrect_answer_frame(): #Frame that shows up when you get a question wrong - essentially the "Game over screen"
            incorrect_frame = App_Frame()
            incorrect_frame.pack(fill='both', expand=True)

            game_over = Tk.Label(incorrect_frame, text = 'Game Over')
            game_over.place(relx=0.5, rely=0.4, anchor="center")
            game_over.config(fg = "#00FF44", bg = "#000000", font = ("Helvetica",20))

            score_display = Tk.Label(incorrect_frame, text = f'Score:')
            score_display.place(relx=0.5, rely=0.5, anchor="center")
            score_display.config(fg = "#00FF44", bg = "#000000", font = ("Helvetica",20))

            player_score = Tk.Label(incorrect_frame, text = Gameplay_score) #Variable for player score here
            player_score.place(relx=0.5, rely=0.55, anchor="center")
            player_score.config(fg = "#00FF44", bg = "#000000", font = ("Helvetica",20))

            def Home_command(): #Destroys the game_end_screen and takes the player back to the Homepage
                incorrect_frame.pack_forget()
                HomePage()

            def Save_command():
                incorrect_frame.pack_forget()
                save_2_leaderboard()

            home_button = Gameplay_Button(incorrect_frame, text='Home', command=Home_command)
            home_button.place(relx=0.43, rely=0.7, anchor="center")

            save_lb = Gameplay_Button(incorrect_frame, text='Save', command=Save_command)
            save_lb.place(relx=0.57, rely=0.7, anchor="center")

        def check_answer():
            #Determines whether user answer is correct
            useranswer = answerbox.get()
            if str(useranswer) == correct_answer: #Compares user answer to predetermined answer
                nonlocal Gameplay_score #finds variable outside of the function
                questionframe.pack_forget()
                Gameplay_score = Gameplay_score + 100 #Increases the player score
                correct_answer_frame()
            else:
                questionframe.pack_forget()
                incorrect_answer_frame()
                #Does not increase nor decrease the player score - I'm not mean enough to decrease it

        #region Actual Question
        firstnumber = Tk.Label(questionframe)
        firstnumber.config(fg = "#00FF44", bg = "#000000")
        firstnumber.config(font = ("Helvetica", 20),padx=10)
        firstnumber.place(relx=0.45, rely=0.4, anchor="center")

        timessymbol = Tk.Label(questionframe, text = "x")
        timessymbol.config(fg = "#00FF44", bg = "#000000")
        timessymbol.config(font = ("Helvetica", 20))
        timessymbol.place(relx=0.5, rely=0.4, anchor="center")

        secondnumber = Tk.Label(questionframe)
        secondnumber.config(fg = "#00FF44", bg = "#000000")
        secondnumber.config(font = ("Helvetica", 20),padx=10)
        secondnumber.place(relx=0.55, rely=0.4, anchor="center")

        answerbox = Input_Box(questionframe)

        submitButton = Gameplay_Button(questionframe, text = "Submit",command=check_answer)
        submitButton.place(relx=0.5, rely=0.65, anchor="center")

        num1 = random.randint(2, 12)
        num2 = random.randint(2, 12)
        firstnumber.config(text = num1)
        secondnumber.config(text = num2)

        correct_answer = str(num1*num2) #predetermined answer

        #endregion

        questionframe.pack(fill='both', expand=True)

    generate_question_nonstop()

def timed_mode():
    questionframe = App_Frame()
    incorrect_frame = App_Frame()
    correct_frame = App_Frame()
    #creates frames of apps in advance

    Gameplay_score = 0 #Sets score to 0 - this is the score players start with

    def save_2_leaderboard():
        def create_player():
            Data_file = "top_timed.json" #Loads JSON Data file
            if os.path.exists(Data_file):
                with open(Data_file, "r") as file:
                    top_timedplayers = json.load(file)
                    #Dumps contents of JSON data file into a list
            else:
                top_timedplayers = []
                #If there is no content in the data file, a blank list is created

            playername = namebox.get() #takes player input out of entry box
            if playername: #If the player did input something
                nonlocal Gameplay_score #finds variable outside of the function
                top_timedplayers.append({"Name":playername, "Score":Gameplay_score})
                #Adds the new player with their name and score into the list
                with open(Data_file, "w") as file:
                    json.dump(top_timedplayers, file, indent=4)
                    #Dumps content of list - including the newly created player - back into JSON file

            player_name_screen.pack_forget()

            return_home = App_Frame()
            return_home.pack(fill='both', expand=True)

            def return_home_command():
                return_home.pack_forget()
                HomePage()

            Home_Button = Gameplay_Button(return_home, text = "Return",command=return_home_command)
            Home_Button.place(relx=0.5, rely=0.5, anchor="center")

        player_name_screen = App_Frame()
        player_name_screen.pack(fill='both', expand=True)

        entername = Tk.Label(player_name_screen, text = 'Enter agent name:')
        entername.place(relx=0.5, rely=0.4, anchor="center")
        entername.config(fg = "#00FF44", bg = "#000000", font = ("Helvetica",20))

        namebox = Input_Box(player_name_screen)

        submitButton = Gameplay_Button(player_name_screen, text = "Enter",command=create_player)
        submitButton.place(relx=0.5, rely=0.65, anchor="center")    

    def timerfunction(): #It's a function for a timer wow shocking
        timer_display = Tk.Label(root, text=30)
        timer_display.configure(font=("Helvetica", 21), bg='#000000',fg='#00ff44')
        timer_display.place(relx=0.1, rely=0.1, anchor="center")

        def update_timer():
            global time_left #Global - finds variable outside of the function 
            if time_left > 0: #If there is still time left, Loop for timer
                timer_display.config(text=time_left) #Update display to show mhow much time is left
                time_left = time_left - 1 #Decrease time left by 1
                root.after(1000, update_timer) #Recursion of function after every second
            else:
                questionframe.pack_forget()
                correct_frame.pack_forget()
                incorrect_frame.pack_forget()
                game_end_screen()
                #Hides the question screens and shows an alternative screen, effectively ending the game
                time_left = 30 #Resets timer, for if the player decides to play again

        update_timer()

    def generate_question_timed():

        def correct_answer_frame():
            
            correct_frame.pack(fill='both', expand=True)

            correct_answer_yay = Tk.Label(correct_frame, text = 'Correct')
            correct_answer_yay.place(relx=0.5, rely=0.4, anchor="center")
            correct_answer_yay.config(fg = "#00FF44", bg = "#000000", font = ("Helvetica",20))

            def Correct_followup():
                correct_frame.pack_forget()
                generate_question_timed()

            Next_button = Gameplay_Button(correct_frame, text = "Next",command=Correct_followup)
            Next_button.place(relx=0.5, rely=0.65, anchor="center")
        
        def incorrect_answer_frame():
            
            incorrect_frame.pack(fill='both', expand=True)

            def retry_question():
                questionframe.pack(fill='both', expand=True)
                answerbox.delete(0,Tk.END)
                incorrect_frame.pack_forget()

            incorrect_answer_yay = Tk.Label(incorrect_frame, text = 'Wrong Answer')
            incorrect_answer_yay.place(relx=0.5, rely=0.4, anchor="center")
            incorrect_answer_yay.config(fg = "#00FF44", bg = "#000000", font = ("Helvetica",20))

            Next_button = Gameplay_Button(incorrect_frame, text = "Retry",command=retry_question)
            Next_button.place(relx=0.5, rely=0.65, anchor="center")

        def check_answer():
            #Determines whether user answer is correct
            useranswer = answerbox.get()
            if str(useranswer) == correct_answer:
                nonlocal Gameplay_score #finds variable outside of the function
                questionframe.pack_forget()
                correct_answer_frame()
                Gameplay_score = Gameplay_score + 100 #Increases score by set amount
            else:
                questionframe.pack_forget()
                incorrect_answer_frame()

        #region Actual Question
        firstnumber = Tk.Label(questionframe)
        firstnumber.config(fg = "#00FF44", bg = "#000000")
        firstnumber.config(font = ("Helvetica", 20), padx=10)
        firstnumber.place(relx=0.45, rely=0.4, anchor="center")

        timessymbol = Tk.Label(questionframe, text = "x")
        timessymbol.config(fg = "#00FF44", bg = "#000000")
        timessymbol.config(font = ("Helvetica", 20))
        timessymbol.place(relx=0.5, rely=0.4, anchor="center")

        secondnumber = Tk.Label(questionframe)
        secondnumber.config(fg = "#00FF44", bg = "#000000")
        secondnumber.config(font = ("Helvetica", 20),padx=10)
        secondnumber.place(relx=0.55, rely=0.4, anchor="center")

        answerbox = Input_Box(questionframe)

        submitButton = Gameplay_Button(questionframe, text = "Submit",command=check_answer)
        submitButton.place(relx=0.5, rely=0.65, anchor="center")

        num1 = random.randint(2, 12)
        num2 = random.randint(2, 12)
        firstnumber.config(text = num1)
        secondnumber.config(text = num2)

        correct_answer = str(num1*num2) #predetermined answer
        #endregion

        questionframe.pack(fill='both', expand=True)

    def game_end_screen():
        game_end_frame = App_Frame()
        game_end_frame.pack(fill='both', expand=True)

        game_over = Tk.Label(game_end_frame, text = 'Game Over')
        game_over.place(relx=0.5, rely=0.4, anchor="center")
        game_over.config(fg = "#00FF44", bg = "#000000", font = ("Helvetica",20))

        score_display = Tk.Label(game_end_frame, text = f'Score:')
        score_display.place(relx=0.5, rely=0.5, anchor="center")
        score_display.config(fg = "#00FF44", bg = "#000000", font = ("Helvetica",20))

        player_score = Tk.Label(game_end_frame, text = Gameplay_score) #Add variable for player score here
        player_score.place(relx=0.5, rely=0.55, anchor="center")
        player_score.config(fg = "#00FF44", bg = "#000000", font = ("Helvetica",20))

        def Home_command(): #Destroys the game_end_screen and takes the player back to the Homepage
            game_end_frame.pack_forget()
            HomePage()

        def Save_command():
            game_end_frame.pack_forget()
            save_2_leaderboard()

        home_button = Gameplay_Button(game_end_frame, text='Home', command=Home_command)
        home_button.place(relx=0.43, rely=0.7, anchor="center")

        save_lb = Gameplay_Button(game_end_frame, text='Save', command=Save_command)
        save_lb.place(relx=0.57, rely=0.7, anchor="center")

    generate_question_timed()
    timerfunction()

pygame.mixer.init()
try:
    pygame.mixer.music.load(bg_music)
    pygame.mixer.music.play(loops=-1)
    pygame.mixer.music.set_volume(0.4)
except Exception as e:
    print(f"Failed to load audio: {e}")

HomePage()

root.mainloop()
