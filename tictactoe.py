def game():
    global elements , player0 , playerX 
    
    elements = {}
    for i in range(1,10):
        elements[i] = str(i)

    print("HELLO! \nWelcome to tic tac toe \nPress 0 to stop at any point of the game")
    playerX = input("Enter name of Player (X): ") or "Player (X)"
    player0 = input("Enter name of Player (0): ") or "Player (0)"
    print(f"{playerX} is playing as Player X and {player0} is playing as  Player 0 ")
    board()

    count = 0
    input_history = []
    continue_game = True
    
    while continue_game:

        count += 1
        if count > 9 :
            winner = False
            break

        if count % 2 != 0 :
            player_turn = playerX
            symbol = "X"
        else:
            player_turn = player0
            symbol = "0"

        while True: #getting input from user 
            try:
                user_input = int(input(f"{player_turn}, enter a number between 0-9: "))
                if ( 1 <= user_input  <= 9 ) and user_input not in input_history:
                    input_history.append(user_input)
                    elements[user_input] = symbol
                    break
                elif user_input == 0 :
                    print(f"{player_turn} entered 0 \nGame Stopped.")
                    continue_game = False
                elif user_input in input_history:
                    print(f"{user_input} has been entered before.\n{player_turn}, Enter a new number which hasn\'t been entered before ")
                else: 
                    print(f"{player_turn}, enter a number between 0-9")
            except ValueError:
                print(f"{player_turn}, enter a number between 0-9 ")

        board()

        winner , continue_game = check_winner()


    if winner:
        print(f"Game ended \n{winner} is the winner")                    
    else:
        print("Draw")

def board():
    print("+---+---+---+")
    print(f"| {elements[1]} | {elements[2]} | {elements[3]} |")
    print("+---+---+---+")
    print(f"| {elements[4]} | {elements[5]} | {elements[6]} |")
    print("+---+---+---+")
    print(f"| {elements[7]} | {elements[8]} | {elements[9]} |")
    print("+---+---+---+")

def check_winner():
    win_condition = [[1,5,9],[3,5,7]]
    for i in range(1,8,3):
        win_condition.append([i,i+1,i+2])
    for i in range(1,4):
        win_condition.append([i,i+3,i+6])
    for condition in win_condition:
        a,b,c = condition
        if elements[a] == elements[b] == elements[c]:
            if elements[a] == "X" :
                return playerX , False
            else:
                return player0 , False
        else:
            continue
    else:
        return None , True
game()


"""


def game():
    global elements
    elements = {}
    for i in range(1,10):
        elements[i] = str(i)

    print("HELLO! \n welcome to tic tac toe \n press 0 to stop at any point of the game")
    playerX = input("Enter name of Player (X): ") or "Player (X)"
    player0 = input("Enter name of Player (0): ") or "Player (0)"
    print(f"{playerX} is playing as Player X and {player0} is playing as  Player 0 ")
    board()

    count = 0
    input_history = []
    game_run = True
    
    while game_run:
        count += 1

        if count > 9 :
            winner = False
            break

        if count % 2 != 0 :
            player_turn = playerX
            symbol = "X"
        else:
            player_turn = player0
            symbol = "0"

        while True: #getting input from user 
            try:
                user_input = int(input(f"{player_turn}, enter your count: "))
                if ( 1 <= user_input  <= 9 ) and user_input not in input_history:
                    break
                elif (user_input == 0 ):
                    print(f"{player_turn} entered 0 \n Game Stopped. ")
                    game_run = False


                elif user_input in input_history:
                    print(f"{user_input} has been entered before.\n{player_turn}, Enter a new number which hasn\'t been entered before ")
                else: 
                    print(f"{player_turn}, enter a number between 0 - 9")
            except ValueError:
                print(f"{player_turn}, enter a number between 0 - 9 ")
        
        input_history.append(user_input)
        elements[user_input] = symbol

        board()

        row_wise1 = set()
        row_wise2 = set()
        row_wise3 = set()
        column_wise1 = set()
        column_wise2 = set()
        column_wise3 = set()
        diagonal_wise = set()
        anti_diagonal_wise = set()
            
        for num in range(1,4): 
            row_wise1.add(elements[num])
            row_wise2.add(elements[num+3])
            row_wise3.add(elements[num+6])
        for num in range(1,8,3):
            column_wise1.add(elements[num])
            column_wise2.add(elements[num+1])
            column_wise3.add(elements[num+2])
        for num in range(1,10,4):
            diagonal_wise.add(elements[num])
        for num in range(3,9,2):
            anti_diagonal_wise.add(elements[num])

        if len(row_wise1) == 1:
            if "X" in row_wise1:
                winner = playerX
            else:
                winner = player0
            break
        elif len(row_wise2) == 1:
            if "X" in row_wise2:
                winner = playerX
            else:
                winner = player0
            break
        elif len(row_wise3) == 1:
            if "X" in row_wise3:
                winner = playerX
            else:
                winner = player0
            break
        elif len(column_wise1) == 1:
            if "X" in column_wise1:
                winner = playerX
            else:
                winner = player0
            break
        elif len(column_wise2) == 1:
            if "X" in column_wise2:
                winner = playerX
            else:
                winner = player0
            break
        elif len(column_wise3) == 1:
            if "X" in column_wise3:
                winner = playerX
            else:
                winner = player0
            break
        elif len(diagonal_wise) == 1:
            if "X" in diagonal_wise:
                winner = playerX
            else:
                winner = player0
            break
        elif len(anti_diagonal_wise) == 1:
            if "X" in anti_diagonal_wise:
                winner = playerX
            else:
                winner = player0
            break
        else:
            continue
    if winner:
        print(f"Game ended \n{winner} is the winner")                    
    else:
        print("Draw")

def board():
    print("+---+---+---+")
    print(f"| {elements[1]} | {elements[2]} | {elements[3]} |")
    print("+---+---+---+")
    print(f"| {elements[4]} | {elements[5]} | {elements[6]} |")
    print("+---+---+---+")
    print(f"| {elements[7]} | {elements[8]} | {elements[9]} |")
    print("+---+---+---+")



game()


"""