import random
words=["defence","black","light","parrot","living"]
print("welcome to hangman")
print("rules of the game:")
print("1.you need to guess a word one letter at a time")
print("2.you will get 6 total chanses to guess correctly ")
print("3.once you guess the word you win but guess incorrectlly and you lose")
ch=input("so do you want to play???(Type yes/no)").lower()
if ch == "yes":
    print("lets begin")
    word = random.choice(words)
    guessed_letters = []
    attempts_left = 6
    display_word = ["_"] * len(word)
    while attempts_left > 0 and "_" in display_word:
        print("\nWord: ", " ".join(display_word))
        print("Guessed letters: ", " ".join(guessed_letters))
        guess = input("Enter a letter: ").lower()

        if len(guess) != 1 or not guess.isalpha():
            print("Please enter a single valid letter.")
            continue

        if guess in guessed_letters:
            print("You already guessed that letter.")
            continue

        guessed_letters.append(guess)

        if guess in word:
            print("Good guess!")
            for i in range(len(word)):
                if word[i] == guess:
                 display_word[i] = guess
        else:
            attempts_left -= 1
            print("Wrong guess! Attempts left:", attempts_left)
    if "_" not in display_word:
     print("\nCongratulations! You guessed the word:", word)
    else:
     print("\nGame Over! The word was:", word)
else:
    print("too bad")
    exit

