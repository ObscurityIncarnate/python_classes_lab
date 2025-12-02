class Game():
    def __init__(self, turn, tie=False, winner=None):
        self.turn = turn
        self.tie = tie
        self.winner = winner
        self.board = {
            'a1': None, 'b1': None, 'c1': None,
            'a2': None, 'b2': None, 'c2': None,
            'a3': None, 'b3': None, 'c3': None,
            }
    def play_game(self):
        print('Ready to play some tic tac toe')
        while(True):
            self.show_board()
            if self.check_tie() or self.check_winner():
                break
            print(f"It is {self.turn}'s turn")
            self.play_turn()
            if self.turn == "x": self.turn = "o"
            elif self.turn == "o": self.turn = "x"        
        self.announce_winner()
    def announce_winner(self):
        if(self.tie):
            print("Congratulations on a hard fought draw")
        elif(self.winner):
            print(f"Congraulations to {self.winner}, it never looked in doubt")
    def play_turn(self):
        while True:
            location = input(f"Please enter the location youd {self.turn} like to play: ") 
            if not(location in ["a1", "a2", "a3", "b1", "b2", "b3", "c1", "c2", "c3"]) or self.board[location]:
                print("Invalid move")
                continue
            self.board[location] = self.turn
            break
        
    def check_tie(self):
        for key, val in self.board.items():
            if not val:
                return False
        return True
    def check_winner(self):
       if self.check_rows() or self.check_cols() or self.check_diags():
           return True
       return False
    def check_cols(self):
        if self.board["a1"] and self.board["a1"] ==self.board["a2"]  and self.board["a2"] ==self.board["a3"]:
            self.winner = self.board["a1"]
            return True
        elif self.board["b1"] and self.board["b1"] ==self.board["b2"]  and self.board["b2"] ==self.board["b3"]:  
            self.winner = self.board["b1"]
            return True  
        elif self.board["c1"] and self.board["c1"] ==self.board["c2"]  and self.board["c2"] ==self.board["c3"]:  
            self.winner = self.board["c1"]
            return True  
        return False
    def check_rows(self):
        if self.board["a1"] and self.board["a1"] ==self.board["b1"]  and self.board["b1"] ==self.board["c1"]:
            self.winner = self.board["a1"]
            return True
        elif self.board["a2"] and self.board["a2"] ==self.board["b2"]  and self.board["b2"] ==self.board["c2"]:  
            self.winner = self.board["b2"]
            return True  
        elif self.board["a3"]  and self.board["a3"] ==self.board["b3"]  and self.board["b3"] ==self.board["c3"]:  
            self.winner = self.board["c3"]
            return True  
    def check_diags(self):
        if self.board["a1"] and self.board["a1"] == self.board["b2"] and self.board["b2"] == self.board["c3"]:
            self.winner = self.board["a1"]
            return True
        if self.board["a3"] and self.board["a3"] == self.board["b2"] and self.board["b2"] == self.board["c1"]:
            self.winner = self.board["c1"]
            return True
    def show_board(self):
        print('\n' \
        '    A        B        C' \
        '\n' \
        f'    {self.board['a1'] or ""}    |    {self.board['b1'] or ""}    |     {self.board['c1'] or ""}     (1\n'
        '---------------------------\n'
        f'    {self.board['a2'] or ""}    |     {self.board['b2'] or ""}    |     {self.board['c2'] or ""}     (2\n'
        '---------------------------\n'
        f'    {self.board['a3'] or ""}    |     {self.board['b3'] or ""}    |     {self.board['c3'] or ""}     (3\n'
        '\n')
tictac = Game('x');
tictac.play_game()