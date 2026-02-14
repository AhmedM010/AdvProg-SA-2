from random import *
from tkinter import *

# Initialize main application window
root = Tk()
root.title("Math Quiz Simulator")

# Create and configure main menu frame
menu_root = Frame(root, bg="#16161d")
menu_root.pack(fill="both", expand=True)
menu_root.columnconfigure(0, weight=1)
menu_root.rowconfigure(0, weight=1)
menu_root.columnconfigure(2, weight=1)
menu_root.rowconfigure(2, weight=1)

# Welcome text label
welcome_text = Label(menu_root, font=("fixedsys", 20, "normal"), 
                     text="Welcome to the Math Quiz Simulator",
                     anchor="center", justify="center",
                     fg="#d3d3d3", bg="#16161d")
welcome_text.grid(row=0, column=1, pady=10, padx=10)

# Initial start frame with play/quit options
start_frame = Frame(menu_root,highlightthickness=3,
                    highlightbackground="#d3d3d3",bg="#16161d")
start_frame.grid(row=1, column=1, pady=10, padx=50)

play_question_label = Label(start_frame,font=("fixedsys", 20, "normal"),
                            text="Would you like to play?",fg="#d3d3d3",bg="#16161d")
play_question_label.grid(row=0, column=0, padx=10, pady=10)


def open_menu():
    # Switch from start screen to difficulty selection menu
    start_frame.grid_remove()
    menu_frame.grid()


# Frame containing play and quit buttons
choices_frame = Frame(start_frame,highlightthickness=3,
                      highlightbackground="#d3d3d3")
choices_frame.grid(row=1, column=0, padx=10, pady=10)
choices_frame.columnconfigure(0, weight=1)

play_button = Button(choices_frame,font=("fixedsys", 20, "normal"),
                     text="Play",fg="#d3d3d3",bg="#16161d",
                     command=open_menu)
play_button.grid(row=0, column=0, sticky="ew")

quit_button = Button(choices_frame,font=("fixedsys", 20, "normal"),
                     text="Quit",fg="#d3d3d3",bg="#16161d",command=quit)
quit_button.grid(row=1, column=0, sticky="ew")

# Game state variables
current_sign = ""
current_num1 = 0
display_num1 = ""
current_num2 = 0
display_num2 = ""
current_score = 0
current_life = ""
question_count = 1
current_diff = ""
answer = 0


def diff_button(diff):
    # Start game with selected difficulty
    menu_root.pack_forget()
    game_root.pack(fill="both", expand=True)
    global current_diff, current_life
    current_diff = diff
    current_life = "full"
    generate_question()
    display_question()


def display_question():
    # Update the question display and clear answer entry
    given_question_label.config(text=f"{display_num1} {current_sign} {display_num2}=")
    chosen_diff_label.config(text=f"Difficulty: {current_diff.capitalize()}")
    answer_entry.delete(0, END)


def generate_question():
    # Generate random numbers and operator for new question
    global current_num1, current_num2, current_sign, display_num1, display_num2
    current_num1 = rng(current_diff)
    current_num2 = rng(current_diff)
    current_sign = choice(["+", "-"])
    # Format negative numbers with parentheses
    display_num1 = f"({current_num1})" if current_num1 < 0 else str(current_num1)
    display_num2 = f"({current_num2})" if current_num2 < 0 else str(current_num2)


def rng(difficulty):
    # Generate random number based on difficulty level
    if difficulty == "easy":
        return randint(-9, 9)
    elif difficulty == "medium":
        return choice([randint(-99, -10), randint(10, 99)])
    else:
        return choice([randint(-9999, -100), randint(100, 9999)])

def life_update(status):
    # Update life indicator based on player's status
    global current_life
    current_life = status
    if status == "full": life_label.config(text="████ 100%")
    elif status == "damaged": life_label.config(text="██░░ 50%")
    else:
        life_label.config(text="░░░░ 0%")
        end_game("lose")


def progress_update():
    # Update score and question progress displays
    score_label.config(text=f"Score:{current_score}")
    question_label.config(text=f"Question: {question_count}/10")


def is_correct():
    # Check if player's answer is correct and update game state
    global answer, question_count, current_score
    
    # Calculate correct answer
    if current_sign == "+": answer = current_num1 + current_num2
    else: answer = current_num1 - current_num2
    
    # Get player's answer
    try: user_answer = int(answer_entry.get())
    except: user_answer = None
    
    if user_answer == answer:
        # Check answer and update game state
        current_score += 10 if current_life == "full" else 5
        if question_count == 10: end_game("win")
        else: question_count += 1
        progress_update()
        generate_question()
        display_question()
        life_update("full")
    else: # Handle incorrect answer
        if current_life == "full": 
            life_update("damaged")
            answer_entry.delete(0, END)
        else: life_update("dead")


def end_game(state):
    # End the game and show results
    game_root.pack_forget()
    result_root.pack(fill="both", expand=True)
    
    if state == "win": ending_text.config(text="Great Job!!!")
    else: ending_text.config(text="Youll get them next time")
    
    # Update result statistics
    stats_score_label.config(text=f"Score: {current_score}")
    stats_diff_label.config(text=f"Difficulty: {current_diff.capitalize()}")
    stats_question_label.config(text=f"Question: {question_count}/10")


def go_back():
    # Return to main menu and reset game state
    result_root.pack_forget()
    menu_root.pack(fill="both", expand=True)
    global current_score, question_count
    current_score = 0
    question_count = 1
    progress_update()
    life_update("full")


# Difficulty selection menu (initially hidden)
menu_frame = Frame(menu_root,highlightthickness=3,
                   highlightbackground="#d3d3d3",
                   bg="#16161d")
menu_frame.grid(row=1, column=1, pady=20, padx=50)
menu_frame.grid_remove()

# Difficulty selection buttons
diff_label = Label(menu_frame,font=("fixedsys", 20, "normal"),
                   text="Select Difficulty",fg="#d3d3d3",bg="#16161d")
diff_label.grid(row=0, column=0, padx=10, pady=10)

diff_frame = Frame(menu_frame,highlightthickness=3,
                   highlightbackground="#d3d3d3")
diff_frame.grid(row=1, column=0, padx=10, pady=10)
diff_frame.columnconfigure(0, weight=1)

easy_diff = Button(diff_frame,font=("fixedsys", 20, "normal"),
                   text="Easy",fg="#d3d3d3",bg="#16161d",
                   command=lambda: diff_button("easy"))
easy_diff.grid(row=0, column=0, sticky="ew")

medium_diff = Button(diff_frame,font=("fixedsys", 20, "normal"),
                     text="Medium",fg="#d3d3d3",bg="#16161d",
                     command=lambda: diff_button("medium"))
medium_diff.grid(row=1, column=0, sticky="ew")

advanced_diff = Button(diff_frame,font=("fixedsys", 20, "normal"),
                       text="Advanced",fg="#d3d3d3",bg="#16161d",
                       command=lambda: diff_button("advanced"))
advanced_diff.grid(row=2, column=0, sticky="ew")

# Game interface frame
game_root = Frame(root, bg="#16161d")
game_root.pack(fill="both", expand=True)
game_root.pack_forget()
game_root.columnconfigure(0, weight=1)
game_root.rowconfigure(0, weight=1)
game_root.columnconfigure(1, weight=1)
game_root.rowconfigure(2, weight=2)

# Score display
score_frame = Frame(game_root, bg="#16161d")
score_frame.grid(row=0, column=0, sticky="nw")

score_label = Label(score_frame,font=("fixedsys", 10, "normal"),
                    text="Score: 0",highlightthickness=3,
                    highlightbackground="#d3d3d3",
                    fg="#d3d3d3",bg="#16161d")
score_label.grid(row=1, column=0, sticky="nw")

# Progress and life display
progress_frame = Frame(game_root, bg="#16161d")
progress_frame.grid(row=0, column=1, sticky="ne")

question_label = Label(progress_frame,font=("fixedsys", 10, "normal"),
                       text="Question: 0/10",highlightthickness=3,
                       highlightbackground="#d3d3d3",fg="#d3d3d3",
                       bg="#16161d",anchor="ne",justify="right")
question_label.grid(row=0, column=0, sticky="ne")

life_label = Label(progress_frame,font=("fixedsys", 10, "normal"),
                   text="████ 100%",highlightthickness=3,
                   highlightbackground="#d3d3d3",fg="#d3d3d3",
                   bg="#16161d",anchor="ne",justify="right")
life_label.grid(row=1, column=0, sticky="ne")

# Main game area
game_frame = Frame(game_root, bg="#16161d")
game_frame.grid(row=1, column=0, columnspan=2, padx=50)

chosen_diff_label = Label(game_frame,font=("fixedsys", 20, "normal"),
                          highlightthickness=3,highlightbackground="#d3d3d3",
                          fg="#d3d3d3",bg="#16161d")
chosen_diff_label.grid(row=0, column=0, columnspan=2)

given_question_label = Label(game_frame,font=("fixedsys", 25, "normal"),
                             highlightthickness=3,highlightbackground="#d3d3d3",
                             fg="#d3d3d3",bg="#16161d",justify="center")
given_question_label.grid(row=1, column=0, padx=20, pady=20)

# Answer input field
answer_entry = Entry(game_frame,font=("fixedsys", 25, "normal"),
                     highlightthickness=3,width="6",highlightbackground="#d3d3d3",
                     fg="#d3d3d3",bg="#16161d",justify="center")
answer_entry.grid(row=1, column=1, padx=20, pady=20)
answer_entry.bind('<Return>', lambda event: is_correct())

submit_answer_button = Button(game_frame,font=("fixedsys", 20, "normal"),
                              text="Submit",fg="#d3d3d3",bg="#16161d",
                              justify="center",command=is_correct)
submit_answer_button.grid(row=2, column=0, columnspan=2, padx=20, pady=20)

# Results screen
result_root = Frame(root, bg="#16161d")
result_root.pack(fill="both", expand=True)
result_root.pack_forget()
result_root.columnconfigure(0, weight=1)
result_root.rowconfigure(0, weight=1)
result_root.columnconfigure(2, weight=1)
result_root.rowconfigure(2, weight=1)

ending_text = Label(result_root,font=("fixedsys", 20, "normal"),
                    anchor="center",justify="center",
                    fg="#d3d3d3",bg="#16161d")
ending_text.grid(row=0, column=1, pady=10)

result_frame = Frame(result_root, bg="#16161d")
result_frame.grid(row=1, column=1)

# Statistics display
stats_frame = Frame(result_frame,highlightthickness=3,
                    highlightbackground="#d3d3d3")
stats_frame.grid(row=0, column=0, padx=10, pady=10)
stats_frame.columnconfigure(0, weight=1)

stats_score_label = Label(stats_frame,font=("fixedsys", 20, "normal"),
                          fg="#d3d3d3",bg="#16161d")
stats_score_label.grid(row=0, column=0, sticky="ew")

stats_diff_label = Label(stats_frame,font=("fixedsys", 20, "normal"),
                         fg="#d3d3d3",bg="#16161d")
stats_diff_label.grid(row=1, column=0, sticky="ew")

stats_question_label = Label(stats_frame,font=("fixedsys", 20, "normal"),
                             fg="#d3d3d3",bg="#16161d")
stats_question_label.grid(row=2, column=0, sticky="ew")

back_button = Button(result_frame,font=("fixedsys", 20, "normal"),
                     text="Go Back",fg="#d3d3d3",bg="#16161d",
                     command=go_back)
back_button.grid(row=1, column=0, padx=10, pady=10)

# Start the application
root.mainloop()