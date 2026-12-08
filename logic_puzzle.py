from escape_puzzle import EscapePuzzle

class LogicPuzzle(EscapePuzzle):
    def __init__(self, puzzle_name, answer, attempts):
            super().__init__(puzzle_name, answer, attempts)
            self.puzzle_name = "Logic Console"
            self.answer = 15

    def display_puzzle(self):
        print("===== LOGIC CONSOLE =====")
        print("A security code is multiplied by 3,")
        print("then increased by 12.")
        print("The result is 57.")
        print("What is the original security code?")

    def check_answer(user_answer):
        if self.get_status() == False:
            try: 
                user_answer = int(user_answer)
                if user_answer == self.__answer:
                    self.mark_solved()
                else:
                    self.__attempts += 1
                
            except ValueError:
                self.__attempts += 1