from game_system import view_progress
from game_system import solve_current_puzzle
from game_system import view_attempts

def main():
    menu = 0
    while menu < 4:
        print("====================================\nPISAY MYSTERY ESCAPE ROOM\n====================================\n1. View Puzzle Progress\n2. Solve Current Puzzle\n3. View Incorrect Attempts\n4. Exit Game\n====================================\n")
        menu = int(input("Enter your choice:"))

        if menu == 4:
            print("Goodbye!")
        else:
            if menu == 1:
                view_progress()
            elif menu == 2:
                solve_current_puzzle()
            elif menu == 3:
                view_attempts()
            else:
                print("Invalid Choice.")
                
main()