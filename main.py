# ধাপ ১: গেমের লজিক এবং স্কোরিং সেটআপ করা | প্রথমে, আমরা random মডিউলটি ইমপোর্ট করব এবং প্লেয়ার ও কম্পিউটারের জন্য স্কোর ভেরিয়েবল সেট করব।

import random
def play_game():
    player_score = 0
    computer_score = 0
    choices = ['rock', 'paper', 'scissors']
    # rounds = 5
    print("You will be playing against the computer for 5 rounds.")
    
    while True:
        print("\n-------------------------")
        print("Welcome to Rock, Paper, Scissors!")
        print("-------------------------")
        print("Enter Your Choice: Rock, Paper, Scissors, OR Exit The Game!")
        
        player_choice = input("Enter Your Choices: ").lower()
        if player_choice == "exit":
            print("Thank you for playing! Goodbye!")
            break
        if player_choice not in choices:
            print("Wrong Input! Please Enter a valid input(rock, paper, scissors)")
            continue
        computer_choice = random.choice(choices)
        
        print(f"\nEnter Your Choices: {player_choice}")
        print(f"Computer Choices: {computer_choice}")

        # বিজয়ী নির্ধারণ
        winner = determine_winner(player_choice, computer_choice)
        
        if winner == "player":
            player_score += 1
        elif winner == "computer":
            computer_score += 1
            
        print_result(winner)
        print_score(player_score, computer_score)
        
          


# ধাপ ২: গেমের প্রধান লুপ এবং ইনপুট হ্যান্ডলিং | আমরা একটি লুপ তৈরি করব যা পাঁচ রাউন্ডের জন্য চলবে এবং প্লেয়ারের ইনপুট নেবে।|
def determine_winner(player, computer):
    if player == computer:
        return "tie"
    elif (player == "rock" and computer == "scissors") or \
         (player == "scissors" and computer == "paper") or \
         (player == "paper" and computer == "rock"):
        return "player"
    else:
        return "computer"



#ধাপ ৩: ফলাফল এবং স্কোর দেখানোর জন্য ফাংশন তৈরি | সবশেষে, আমরা দুটি ফাংশন তৈরি করব, একটি খেলার ফলাফল দেখানোর জন্য এবং অন্যটি বর্তমান স্কোর দেখানোর জন্য।
def print_result(winner):
    if winner == "tie":
        print("The match is tied!")
    elif winner == "player":
        print("You Win The Game! 🎉")
    else:
        print("Computer Win! 😔")

def print_score(player_score, computer_score):
    print(f"Score: Your - {player_score} | Computer - {computer_score}")

def main():
    play_game()

if __name__ == "__main__":
    main()