from escape_puzzle import EscapePuzzle

class CipherPuzzle(EscapePuzzle):
    def __init__(self, puzzle_name, answer, attempts):
        super().__init__(puzzle_name, answer, attempts)
        self.puzzle_name = "Cipher Terminal"
        self.answer = "PISAY"

    def display_puzzle(self):
        print("===== CIPHER TERMINAL =====")
        print("Decode the encrypted message:")
        print("QJTBZ")
        print("Hint: Move each letter one position")
        print("backward in the alphabet.")

    def check_answer(user_answer):
        if self.get_status() == False:
            user_answer = user_answer.replace(" ", "").upper()
            if user_answer == self.__answer:
                self.__solved = True
                self.mark_solved()
            else:
                self.__attempts += 1

        else:
            print("Puzzle already solved. No further attempts allowed.") 
        
