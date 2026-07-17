choices = ["Rock", "Paper", "Scissors"]
round_count = 0

while True:
    player_input = input("Enter your move (Rock, Paper, Scissors) or type 'end' to stop: ")
    
    if player_input.lower() == "end":
        print("Game over. Thanks for playing!")
        break
        
    player_choice = player_input.capitalize()
    
    if player_choice not in choices:
        print("Wrong Choice. Please enter Rock, Paper, Scissors, or end.")
        continue
        
    round_count += 1
    computer_index = round_count % 3
    computer_choice = choices[computer_index]
    
    print("Computer chose:", computer_choice)
    
    if player_choice == computer_choice:
        print("It's a tie!")
    elif player_choice == "Rock":
        if computer_choice == "Scissors":
            print("You win! Rock smashes Scissors.")
        else:
            print("You lose! Paper covers Rock.")
    elif player_choice == "Paper":
        if computer_choice == "Rock":
            print("You win! Paper covers Rock.")
        else:
            print("You lose! Scissors cuts Paper.")
    elif user_choice == "Scissors":
        if computer_choice == "Paper":
            print("You win! Scissors cuts Paper.")
        else:
            print("You lose! Rock smashes Scissors.")