#game_system
#step 8
from cipher_puzzle import CipherPuzzle 
from logic_puzzle import LogicPuzzle
from code_vault import CodeVault 

cipher_terminal = CipherPuzzle()
logic_console = LogicPuzzle()
final_vault = CodeVault()

escape_puzzles =[cipher_terminal, logic_console, final_vault]

check = puzzle.check_answer(user_answer)

#step 9
def run_puzzle(puzzle): #call functions that all 3 puzzles have
    puzzle.display_puzzle()
    user_answer = input("Enter an answer.")
    puzzle.check_answer(user_answer)
    if self.__attempts == 3:
            print("Third attempt reached. No further attempts allowed.")
    else: 
        if check == True:
            print("Puzzle Solved!")
        else:
            print("Wrong Answer")
            print(f"{self.__attempts} failed attempts. {3 - self.__attempts} attempts left")

    return check

#step 10
def get_current_puzzle():
    if puzzle in escape_puzzles == self.__mark_solved:
        return puzzle
    else:
        return None

#step 11
def view_progress():
    print("===== PUZZLE PROGRESS =====")
    if puzzle in escape_puzzles == user_answer:
        print(f"{puzzle} -SOLVED")
    elif puzzle in escape_puzzles ==  3- self.__attempts:
        print(f"{puzzle} -AVAILABLE")
    elif puzzle in escape_puzzles == self:
        print(f"{puzzle} -SECURITY LOCKED")
    else:
        print(f"{puzzle} -LOCKED")

    for puzzle in escape_puzzles:
        for i in range(1,4):
            print(i,puzzle)

def view_attempts():
    for puzzle in escape_puzzles:
        print(f"===== INCORRECT ATTEMPTS =====\nCipher Terminal :{CipherPuzzle.self__attempts} \nLogic Console: {LogicPuzzle.self__attempts} \nFinal Security Lock: {CodeVault.self__attempts}\n\n----------------------------\nTotal Incorrect Attempts: {CipherPuzzle.self__attempts + LogicPuzzle.self__attempts + CodeVault.self__attempts}")

    
def solve_current_puzzle():
    current_puzzle = get_current_puzzle()

    if get_current_puzzle() is None:
        print("Escape Success!")
        return
    
    if current_puzzle.is_locked_out():
        print("No further attempts allowed.")
        return

    is_correct = run_puzzle(current_puzzle)
    if is_correct == True:
        next_puzzle = get_current_puzzle()

    if next_puzzle is not None:
        print("Next puzzle is available!")
    else:
        print("All puzzles finished!")