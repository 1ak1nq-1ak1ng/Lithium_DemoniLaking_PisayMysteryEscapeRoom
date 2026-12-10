from escape_puzzle import EscapePuzzle
    
class CodeVault(EscapePuzzle):
    def __init__(self, puzzle_name, answer):
        super().__init__(puzzle_name, answer)

    def display_puzzle(self):    
        print("==== FINAL SECURITY LOCK ===== \n1. Number of letters in the decoded message from Puzzle 1\n2. Original security code from Puzzle 2 \n3. Number of puzzles before this vault\nEnter the final four-digit code")

    def check_answer(self, user_answer):
        attempt = self.get_attempts()
        if self.get_status() == False:
            user_answer = user_answer.replace(" ", "").upper()
            if user_answer is self.is_correct(user_answer):
                self.mark_solved() == True
                return True
            else:
                attempt += 1
                return False
        else:
            print("Puzzle already solved. No further attempts allowed.") 
        return