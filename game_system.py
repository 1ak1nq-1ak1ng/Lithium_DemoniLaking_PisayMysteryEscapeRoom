#game_system
#step 8
from cipher_puzzle import CipherPuzzle 
from logic_puzzle import LogicPuzzle
from code_vault import CodeVault 

cipher_terminal = CipherPuzzle("Cipher Terminal", "PISAY")
logic_console = LogicPuzzle("Logic Console", 15)
final_vault = CodeVault("Final Security Lock", 5152)

escape_puzzles =  [cipher_terminal, logic_console, final_vault]

#step 9
def run_puzzle(): #call functions that all 3 puzzles have
    for puzzle in escape_puzzles:
        puzzle.display_puzzle()
        user_answer = input("Enter an answer:\n")
        status = puzzle.check_answer(user_answer)

        if puzzle.get_attempts() == 3:
                print("Third attempt reached. No further attempts allowed.\n")
        elif status == True:
                print("Puzzle Solved!\n")
        else:
                print("Wrong Answer\n")
                puzzle.record_attempt()
                print(f"{puzzle.get_attempts()} failed attempts. {3 - puzzle.get_attempts()} attempts left\n")

    return status

#step 10
def get_current_puzzle():
    for puzzle in escape_puzzles:
        if puzzle.get_status() == False:
            return puzzle
        else:
            return None

#step 11
def view_progress():
    print("===== PUZZLE PROGRESS =====")
    for puzzle in escape_puzzles:
        if puzzle.get_status():
            print(f"{puzzle.puzzle_name} - SOLVED")
        elif 0 < puzzle.get_attempts() < 3:
            print(f"{puzzle.puzzle_name} - AVAILABLE")
        elif puzzle.is_locked_out():
            print(f"{puzzle.puzzle_name} - SECURITY LOCKED")
        else:
            print(f"{puzzle.puzzle_name} - LOCKED")


def view_attempts():
    print(f"===== INCORRECT ATTEMPTS =====\nCipher Terminal :{cipher_terminal.get_attempts()}\nLogic Console: {logic_console.get_attempts()} \nFinal Security Lock: {final_vault.get_attempts()}\n\n----------------------------\nTotal Incorrect Attempts: {cipher_terminal.get_attempts() + logic_console.get_attempts() + final_vault.get_attempts()}\n")

    
def solve_current_puzzle():
    current_puzzle = get_current_puzzle()

    if current_puzzle is None:
        print("Escape Success!")
        return
    
    if current_puzzle.is_locked_out():
        print("No further attempts allowed.")
        return
    
    is_correct = run_puzzle()
    if is_correct == True:
        next_puzzle = get_current_puzzle()

    next_puzzle = get_current_puzzle()
    if next_puzzle is not None:
        print("Next puzzle is available!\n")
    else:
        print("All puzzles finished!\n")
        print("====================================\nESCAPE SUCCESSFUL!\nYou have unlocked the laboratory!\n====================================\n")

    
         