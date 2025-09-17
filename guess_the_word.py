#imports that you need
import random # importing it to choose random word for player to guess
import string # importing to check if input is between a-z and not other characters like numbers and punctuations

# 4-letter words
words_4 = [
    "code", "data", "edit", "byte", "loop", "node", "test", "hash", "text", "file",
    "func", "args", "bool", "enum", "root", "list", "xmls", "json", "ping", "push",
    "cast", "type", "cond", "sync", "prev", "next", "temp", "path", "view", "var1",
    "ctrl", "main", "java", "logs", "dump", "bind", "slot", "task", "load", "port",
    "repo", "term", "node", "proc", "sock", "elem", "call", "root", "test", "init",
    "heap", "mask", "seek", "page", "lock", "emit", "expr", "argv", "byte", "link",
    "dump", "grep", "read", "exec", "pipe", "dump", "ping", "save", "push", "meta",
    "null", "hash", "path", "mask", "slot", "text", "data", "elem", "func", "loop",
    "void", "type", "cond", "prev", "next", "bind", "main", "term", "call", "init",
    "load", "lock", "page", "save", "meta", "exec", "ping", "grep", "push", "args"
]

# 6-letter words
words_6 = [
    "object", "method", "import", "string", "buffer", "encode", "branch", "pointer",
    "plugin", "script", "output", "inputs", "return", "system", "compile", "dynamic",
    "static", "assert", "export", "memory", "parser", "format", "linked", "module",
    "socket", "thread", "vector", "binary", "insert", "update", "delete", "commit",
    "syntax", "server", "client", "scheme", "encode", "decode", "cursor", "cursor",
    "record", "factor", "matrix", "packet", "device", "buffer", "logger", "config",
    "widget", "object", "method", "import", "script", "assert", "return", "system",
    "module", "socket", "thread", "vector", "binary", "insert", "update", "delete",
    "commit", "syntax", "server", "client", "scheme", "format", "parser", "memory",
    "export", "static", "dynamic", "plugin", "branch", "encode", "decode", "cursor",
    "record", "factor", "matrix", "packet", "device", "logger", "config", "widget",
    "string", "object", "method", "import", "plugin", "script", "return", "system"
]

# 8-letter words
words_8 = [
    "function", "variable", "database", "interface", "algorithm", "parameter",
    "operator", "iterator", "exception", "condition", "callback", "property",
    "protocol", "resource", "namespace", "modifier", "directive", "component",
    "developer", "compiler", "assembler", "framework", "hardware", "software",
    "debugger", "middleware", "pipeline", "serializer", "template", "override",
    "abstract", "constant", "initializer", "structure", "bitvector", "expression",
    "statement", "resource", "protocol", "function", "variable", "database",
    "operator", "iterator", "exception", "parameter", "component", "callback",
    "property", "namespace", "modifier", "directive", "developer", "compiler",
    "assembler", "framework", "hardware", "software", "debugger", "middleware",
    "pipeline", "serializer", "template", "override", "abstract", "constant",
    "initializer", "structure", "bitvector", "expression", "statement", "resource",
    "protocol", "function", "variable", "database", "operator", "iterator",
    "exception", "parameter", "component", "callback", "property", "namespace",
    "modifier", "directive", "developer", "compiler", "assembler", "framework",
    "hardware", "software", "debugger", "middleware", "pipeline", "serializer"
]

# Up above are 4 ,6 and 8 letters words in a list required for the guessing game.

# lets make a function to choose difficulty level and select the pool of words accordingly
def choose_word(difficulty):
    if difficulty == 'easy': # here if condition is true, elif and else will not be checked
        pool = words_4
        tries = 8
    elif difficulty == 'medium':
        pool = words_6
        tries = 6
    else:
        pool = words_8
        tries = 4
    return random.choice(pool), tries # returns a random word from the list and number of tries

# lets make a function to display progress of the secret word with guessed letters and _ for unguessed letters
def display_progress(secret, guessed):
    return "".join([letter if letter in guessed else "_" for letter in secret])

# now lets make a function to reveal a hint by showing one random unguessed letter from the secret word
def reveal_hint(secret, guessed):
    hidden = []  # List to store unguessed letters
    for i in secret:
        if i not in guessed:
            hidden.append(i)  # Add unguessed letters to the list
    return random.choice(hidden) if hidden else None  # Return a random unguessed letter or None if all are guessed

# now lets make the main function where the game runs and everything is called
def play_game():
    print("\n🎮 Welcome to GUESS THE WORD Game 🎮") # icon for looks
    
    while True:
        while True:
            # this while loop is to keep asking for valid input if user enters invalid input
            difficulty = input("\n Choose difficulty (easy, medium, hard): ").lower() # lower function so Easy will be valid input too
            # \n for new line in python
            if difficulty in ['easy', 'medium', 'hard']:
                break # if input is valid it will break out of while loop
            print("Invalid input. Please choose 'easy', 'medium', or 'hard'.")
        
        hint_used = 0 # to show how many hints used
        guessed_letters = set() # to store guessed letters and not repeat them
        secret, tries = choose_word(difficulty) # calling the function to choose word and tries based on difficulty
        print(f"\nI have chosen a {len(secret)}-letter word.") # len function to get length of the word
        print("Type '?' anytime for a hint (costs 1 try).") # informing user about hint option

        while tries > 0: # loop will run till tries are left
            progress = display_progress(secret, guessed_letters) # calling the function to display progress 
            print(f"\nWord: {progress}") # showing the progress to user
            print(f"Tries left: {tries}")
            print(f"Guessed letters: {', '.join(sorted(guessed_letters)) or 'None'}")

            guess = input("Guess a letter or the whole word: ").lower().strip() # strip removes spaces and lower for case-insensitive

            if guess == "":
                print("⚠️ Empty input, try again.")
                continue # skip rest of loop and ask input again

            if guess == "?":
                hint = reveal_hint(secret, guessed_letters) # calling the function to get a hint
                if hint:
                    print(f"💡 Hint: The word contains '{hint}'")
                    guessed_letters.add(hint) # adding hinted letter to guessed letters
                    hint_used += 1
                    tries -= 1
                else:
                    print("All letters are revealed already!")
                continue # skip rest of loop

            # check if player guessed a single letter
            if len(guess) == 1:
                if guess not in string.ascii_lowercase:  # check if input is valid letter
                    print("⚠️ Please enter a valid letter.")
                    continue
                if guess in guessed_letters:  # check if letter was already guessed
                    print("❗ You already tried that.")
                    continue

                guessed_letters.add(guess)  # add letter to guessed letters

                if guess in secret:  # correct guess
                    print(f"✅ Good guess: '{guess}'")
                else:  # wrong guess
                    print(f"❌ Nope: '{guess}' is not in the word.")
                    tries -= 1

            else:  # if player guessed the full word
                if guess == secret:
                    print("🎉 Wow! You guessed the word directly!")
                    break  # player wins, exit guessing loop
                else:
                    print("❌ Wrong word!")
                    tries -= 2  # harsher penalty for wrong full-word guess

            # check win condition: all letters guessed
            if all(letter in guessed_letters for letter in secret):
                print("\n🏆 You revealed all letters!")
                break  # exit guessing loop

        # end of round
        if all(letter in guessed_letters for letter in secret) or guess == secret:
            gained_score = max(1, 100 - hint_used * 5)  # score calculation with hint penalty
            print(f"\n✔️ Correct! The word was '{secret}'.")
            print(f"You scored {gained_score} points.")
        else:
            print(f"\n💀 Out of tries! The word was '{secret}'.")

        # ask if player wants to play again
        again = input("\nPlay again? (y/n): ").lower()
        if again != "y":
            print("\nThanks for playing! Goodbye!")
            break

# call the game function to start
play_game()
# this is done with help of ai and auto suggestions , i did most of the code manually and added comments to explain each part but ai helped in some parts to make it better and efficient and also fixed some bugs . Whole code written by myself will be done on jupyter lab for better experience