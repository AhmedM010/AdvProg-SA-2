from random import *

def load_jokes(filename):
    # Take jokes and turn them into (setup,puchline)tuples
    jokes = []
    try:
        with open(filename, 'r', encoding='utf-8') as file:
            for line in file:
                line = line.strip() # Remove whitespace 
                #looks for ? in the jokes and split it from that point
                if '?' in line:
                    setup, punchline = line.split('?', 1)
                    jokes.append((setup.strip() + '?', punchline.strip()))
    except FileNotFoundError:
        print(f"Error: Could not find {filename}")
        return []
    return jokes

def tell_joke(jokes):
    # Pick a random joke then pause for punchline
    if not jokes:
        print("No jokes available!")
        return
     
    setup, punchline = choice(jokes)
    print(f"\n{setup}")
    input("Press Enter to see the punchline... ") #pause
    print(f"{punchline}\n")

def main():
    # Readies the raw text
    jokes = load_jokes('jokes.txt')
    
    if not jokes:
        return
    
    print("Alexa Joke Teller activated!")
    print("Say 'Alexa tell me a Joke' to hear a joke or 'quit' to exit.\n")

    while True:
        user_input = input("You: ").strip().lower() #remove whitespace and lowarecases for standard strings
        
        if user_input == "alexa tell me a joke":
            tell_joke(jokes)
        elif user_input == "quit":
            print("Thanks for laughing! Goodbye!")
            break
        else:
            print('Please say "Alexa tell me a Joke" or "quit"')

main()