from escape_puzzle import EscapePuzzle

class LogicPuzzle(EscapePuzzle):
    def __init__(self, puzzle_name, answer):
            super().__init__(puzzle_name, answer)

    def display_puzzle(self):
        print("===== LOGIC CONSOLE =====")
        print("A security code is multiplied by 3,")
        print("then increased by 12.")
        print("The result is 57.")
        print("What is the original security code?\n")

    def check_answer(self, user_answer):
        attempt = self.get_attempts()
        if self.get_status() == False:
            try: 
                user_answer = int(user_answer)
                if user_answer is self.is_correct(user_answer):
                    self.mark_solved()
                else:
                    attempt += 1
                
            except ValueError:
                attempt += 1
        return