from escape_puzzle import EscapePuzzle

class CipherPuzzle(EscapePuzzle):
    def __init__(self, puzzle_name, answer):
        super().__init__(puzzle_name, answer)

    def display_puzzle(self):
        print("===== CIPHER TERMINAL =====")
        print("Decode the encrypted message:")
        print("QJTBZ")
        print("Hint: Move each letter one position")
        print("backward in the alphabet.\n")

    def check_answer(self, user_answer):
        attempt = self.get_attempts()
        if self.get_status() == False:
            user_answer = user_answer.replace(" ", "").upper()
            if self.is_correct(user_answer):
                self.mark_solved()
                return True
            else:
                self.record_attempt()
                return False
        else:
            print("Puzzle already solved. No further attempts allowed.") 

        