import random
def hangman_game():
    words=["java","python","computer","keyboard","website"]

    word=random.choice(words)

    guessed_word=["_"]*len(word)

    attempts=6
    print("---------------------------------------------")
    print("-------------WELCOME TO HANGMAN!-------------")
    print("---------------------------------------------")
    print("Guess the word")
    print("One letter at a time.")

    while attempts>0 and "_"in guessed_word:
        print("\nWord:"," ".join(guessed_word))
        print("Attempts left:",attempts)

        guess=input("Enter a letter:").lower()

        if guess in word:
            print("Correct guess!")

            for i in range(len(word)):
                if word[i]==guess:
                    guessed_word[i]=guess

        else:
            print("Wrong guess!")
            attempts-=1
    if "_"not in guessed_word:
        print("\nCongratulations! You guessed the word",word)
    else:
         print("\nGame Over ! The Word was",word)
def main():
    hangman_game()

if __name__=="__main__":
    main()