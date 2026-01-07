from random import *
from tkinter import *
import requests
import html

# Initialize main application window
root = Tk()
root.title("Trivia Quiz Simulator")

# Create and configure main menu frame
menu_root = Frame(root, bg="#16161d")
menu_root.pack(fill="both", expand=True)
menu_root.columnconfigure(0, weight=1)
menu_root.rowconfigure(0, weight=1)
menu_root.columnconfigure(2, weight=1)
menu_root.rowconfigure(2, weight=1)

# Welcome text label
welcome_text = Label(menu_root, font=("fixedsys", 20, "normal"), 
                     text="Welcome to the Trivia Quiz Simulator",
                     anchor="center", justify="center",
                     fg="#d3d3d3", bg="#16161d")
welcome_text.grid(row=0, column=1, pady=10, padx=10)

# Start screen with play and quit options
start_frame = Frame(menu_root,highlightthickness=3,
                    highlightbackground="#d3d3d3",bg="#16161d")
start_frame.grid(row=1, column=1, pady=10, padx=50)

play_question_label = Label(start_frame,font=("fixedsys", 20, "normal"),
                            text="Would you like to play?",fg="#d3d3d3",bg="#16161d")
play_question_label.grid(row=0, column=0, padx=10, pady=10)


# Show difficulty selection menu
def open_menu():
    start_frame.grid_remove()
    menu_frame.grid()


# Play and quit buttons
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
all_questions = []  # Stores all 10 questions
current_question_index = 0  # Current question position
current_question_text = ""
current_correct_answer = ""
current_options = []
current_score = 0
current_life = ""
question_count = 1
current_diff = ""
loading_label = None  # Loading label

# Show loading message
def show_loading():
    global loading_label
    if loading_label:
        loading_label.destroy()
    loading_label = Label(game_frame, text="Loading questions...", 
                         font=("fixedsys", 16), fg="#d3d3d3", bg="#16161d")
    loading_label.grid(row=2, column=0, columnspan=2, pady=20)
    root.update()

# Remove loading message
def hide_loading():
    global loading_label
    if loading_label:
        loading_label.destroy()
        loading_label = None


def diff_button(diff):
    # Start game with selected difficulty
    menu_root.pack_forget()
    game_root.pack(fill="both", expand=True)
    global current_diff, current_life, all_questions, current_question_index, question_count
    
    current_diff = diff
    current_life = "full"
    current_question_index = 0
    question_count = 1
    
    # Show loading while fetching questions
    show_loading()
    
    # Fetch all 10 questions from API
    all_questions = fetch_all_questions()
    
    hide_loading()
    
    if all_questions:
        display_current_question()
    else:
        go_back()  # Return to menu if API fails

# Fetch 10 questions from Open Trivia API
def fetch_all_questions():
    try:
        # Map difficulty to API format
        diff_map = {"easy": "easy", "medium": "medium", "advanced": "hard"}
        api_difficulty = diff_map.get(current_diff, "medium")
        
        # API request for 10 multiple choice questions
        url = f"https://opentdb.com/api.php?amount=10&difficulty={api_difficulty}&type=multiple"
        response = requests.get(url, timeout=10)
        data = response.json()
        
        if data["response_code"] == 0 and data["results"]:
            processed_questions = []
            for q in data["results"]:
                # Decode HTML entities in questions and answers
                question_text = html.unescape(q["question"])
                correct_answer = html.unescape(q["correct_answer"])
                incorrect_answers = [html.unescape(ans) for ans in q["incorrect_answers"]]
                
                processed_questions.append({
                    "text": question_text,
                    "correct": correct_answer,
                    "incorrect": incorrect_answers
                })
            return processed_questions
        else:
            raise Exception("API returned no questions")
            
    except Exception as e:
        # Fallback questions if API fails
        print(f"API Error: {e}. Using fallback questions.")
        fallback_questions = []
        for i in range(10):
            fallback_questions.append({
                "text": f"Fallback question {i+1}: What is {i+1} + {i+1}?",
                "correct": str((i+1)*2),
                "incorrect": [str((i+1)*2 - 1), str((i+1)*2 + 1), str((i+1)*3)]
            })
        return fallback_questions


def display_current_question():
    # Display current question and answer options
    global current_question_text, current_correct_answer, current_options
    
    if current_question_index >= len(all_questions):
        end_game("win" if current_life != "dead" else "lose")
        return
    
    # Get current question data
    question_data = all_questions[current_question_index]
    current_question_text = question_data["text"]
    current_correct_answer = question_data["correct"]
    
    # Shuffle answer options
    current_options = question_data["incorrect"] + [current_correct_answer]
    shuffle(current_options)
    
    # Update display labels
    chosen_diff_label.config(text=f"Difficulty: {current_diff.capitalize()}")
    given_question_label.config(text=current_question_text)
    
    # Clear old answer buttons
    for widget in options_frame.winfo_children():
        widget.destroy()
    
    # Create 4 answer buttons
    for i, option in enumerate(current_options):
        btn = Button(options_frame, font=("fixedsys", 14, "normal"),
                     text=option, fg="#d3d3d3", bg="#16161d",
                     highlightthickness=2, highlightbackground="#d3d3d3",
                     command=lambda opt=option: check_answer(opt),
                     width=25, wraplength=200,
                     justify="center")
        btn.grid(row=i, column=0, padx=10, pady=8, sticky="ew")
    
    progress_update()

# Check if answer is correct
def check_answer(selected_option):
    global current_score
    
    if selected_option == current_correct_answer:
        # Correct answer 
        current_score += 10 if current_life == "full" else 5
        move_to_next_question()
        life_update("full")  # Reset life for next question
    else:
        # Wrong answer
        if current_life == "full": 
            life_update("damaged")
        elif current_life == "damaged":
            life_update("dead")
            end_game("lose")  # Game over 

# Advance to next question
def move_to_next_question():
    global current_question_index, question_count
    
    current_question_index += 1
    question_count += 1
    
    if current_question_index >= len(all_questions):
        end_game("win")  # All questions completed
    else:
        display_current_question()


# Update life display
def life_update(status):
    global current_life
    current_life = status
    if status == "full": 
        life_label.config(text="████ 100%")
    elif status == "damaged": 
        life_label.config(text="██░░ 50%")
    else:
        life_label.config(text="░░░░ 0%")


# Update score and question count
def progress_update():
    score_label.config(text=f"Score:{current_score}")
    question_label.config(text=f"Question: {question_count}/10")

# Show game results screen
def end_game(state):
    game_root.pack_forget()
    result_root.pack(fill="both", expand=True)
    
    if state == "win": 
        ending_text.config(text="Great Job!!!")
    else: 
        ending_text.config(text="You'll get them next time")
    
    # Display final statistics
    stats_score_label.config(text=f"Score: {current_score}")
    stats_diff_label.config(text=f"Difficulty: {current_diff.capitalize()}")
    stats_question_label.config(text=f"Questions: {question_count-1}/10")

# Return to main menu
def go_back():
    result_root.pack_forget()
    menu_root.pack(fill="both", expand=True)
    global current_score, question_count, all_questions, current_question_index
    
    # Reset game state
    current_score = 0
    question_count = 1
    current_question_index = 0
    all_questions = []
    
    # Clear game display
    given_question_label.config(text="")
    chosen_diff_label.config(text="")
    
    # Clear answer buttons
    for widget in options_frame.winfo_children():
        widget.destroy()

    progress_update()
    life_update("full")


# Difficulty selection menu
menu_frame = Frame(menu_root,highlightthickness=3,
                   highlightbackground="#d3d3d3",
                   bg="#16161d")
menu_frame.grid(row=1, column=1, pady=20, padx=50)
menu_frame.grid_remove()

# Difficulty selection label
diff_label = Label(menu_frame,font=("fixedsys", 20, "normal"),
                   text="Select Difficulty",fg="#d3d3d3",bg="#16161d")
diff_label.grid(row=0, column=0, padx=10, pady=10)

# Difficulty buttons frame
diff_frame = Frame(menu_frame,highlightthickness=3,
                   highlightbackground="#d3d3d3")
diff_frame.grid(row=1, column=0, padx=10, pady=10)
diff_frame.columnconfigure(0, weight=1)

# Difficulty buttons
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

# Game screen frame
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

# Difficulty label
chosen_diff_label = Label(game_frame,font=("fixedsys", 20, "normal"),
                          highlightthickness=3,highlightbackground="#d3d3d3",
                          fg="#d3d3d3",bg="#16161d")
chosen_diff_label.grid(row=0, column=0, columnspan=2)

# Question display
given_question_label = Label(game_frame,font=("fixedsys", 18, "normal"),
                             highlightthickness=3,highlightbackground="#d3d3d3",
                             fg="#d3d3d3",bg="#16161d",justify="center",
                             wraplength=500)
given_question_label.grid(row=1, column=0, columnspan=2, padx=20, pady=10)

# Answer options frame
options_frame = Frame(game_frame, bg="#16161d")
options_frame.grid(row=2, column=0, columnspan=2, pady=20)
options_frame.columnconfigure(0, weight=1)

# Results screen
result_root = Frame(root, bg="#16161d")
result_root.pack(fill="both", expand=True)
result_root.pack_forget()
result_root.columnconfigure(0, weight=1)
result_root.rowconfigure(0, weight=1)
result_root.columnconfigure(2, weight=1)
result_root.rowconfigure(2, weight=1)

# Game end message
ending_text = Label(result_root,font=("fixedsys", 20, "normal"),
                    anchor="center",justify="center",
                    fg="#d3d3d3",bg="#16161d")
ending_text.grid(row=0, column=1, pady=10)

# Results frame
result_frame = Frame(result_root, bg="#16161d")
result_frame.grid(row=1, column=1)

# Statistics display frame
stats_frame = Frame(result_frame,highlightthickness=3,
                    highlightbackground="#d3d3d3")
stats_frame.grid(row=0, column=0, padx=10, pady=10)
stats_frame.columnconfigure(0, weight=1)

# Statistics labels
stats_score_label = Label(stats_frame,font=("fixedsys", 20, "normal"),
                          fg="#d3d3d3",bg="#16161d")
stats_score_label.grid(row=0, column=0, sticky="ew")

stats_diff_label = Label(stats_frame,font=("fixedsys", 20, "normal"),
                         fg="#d3d3d3",bg="#16161d")
stats_diff_label.grid(row=1, column=0, sticky="ew")

stats_question_label = Label(stats_frame,font=("fixedsys", 20, "normal"),
                             fg="#d3d3d3",bg="#16161d")
stats_question_label.grid(row=2, column=0, sticky="ew")

# Back to menu button
back_button = Button(result_frame,font=("fixedsys", 20, "normal"),
                     text="Go Back",fg="#d3d3d3",bg="#16161d",
                     command=go_back)
back_button.grid(row=1, column=0, padx=10, pady=10)

# Start application
root.mainloop() 