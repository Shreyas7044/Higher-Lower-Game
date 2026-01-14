import random
from game_data import data
from art import logo, vs

# Optional clear support
try:
    from replit import clear
except:
    def clear():
        print("\n" * 50)

def assign():
    return random.choice(data)

def compare(p1, p2, user_input):
    sum1 = p1['follower_count']
    sum2 = p2['follower_count']
    
    max_account = ""
    if sum1 > sum2:
        max_account = p1['name']
    else:
        max_account = p2['name']
        
    return max_account == user_input

def play_higher_lower():
    playing_game = True
    
    while playing_game:
        score = 0
        still_guessing = True
        
        person1 = assign()
        person2 = assign()
        
        while still_guessing:
            clear()
            print(logo)
            
            if score > 0:
                person1 = person2
                person2 = assign()
                while person1 == person2:
                    person2 = assign()
            
            print(f"Name: {person1['name']}, Desc: {person1['description']}")
            print(vs)
            print(f"Name: {person2['name']}, Desc: {person2['description']}")
            
            print("--------------------------------")
            print(f"Your current score is: {score}")
            print("--------------------------------")
            
            guess = input("Enter name of person with Higher Followers: ")
            
            if compare(person1, person2, guess):
                score += 1
            else:
                still_guessing = False
        
        play_again = input("Want to Play Again? (y/n): ").lower()
        if play_again != 'y':
            playing_game = False
            clear()
            print("Game Exited Successfully")

want_to_play = input("Do you want to play Higher Lower? (y/n): ").lower()
if want_to_play == 'y':
    clear()
    play_higher_lower()
else:
    print("Program Exit Successful.")