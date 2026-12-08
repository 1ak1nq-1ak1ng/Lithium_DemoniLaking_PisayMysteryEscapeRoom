from escape_puzzle import EscapePuzzle
    
class CodeVault(EscapePuzzle):
    def __init__(self, puzzle_name, answer):
        super().__init__(puzzle_name, answer)
    puzzle_name = "Final Security Lock"
    correct_answer = 5152

    def display_puzzle(self):    
        print("==== FINAL SECURITY LOCK ===== \n1. Number of letters in the decoded message from Puzzle 1\n2. Original security code from Puzzle 2 \n3. Number of puzzles before this vault\nEnter the final four-digit code")

    def set_check_answer(self, check_answer):
            if check_answer == 5152:
                self.check_answer = check_answer
            else:
                print("Incorrect or Invalid.")
    
    def display_puzzle(self):
            pass
    
def check_answer(user_answer):
    status = get_status()
    solved = mark_solved()
    if status == False:
        user_answer = user_answer.replace(" ", "").upper()
        if user_answer == self.__answer:
            solved = True
            return True
        else:
            self.__attempts += 1
            return False
    else:
        print("Puzzle already solved. No further attempts allowed.") 

