import os
import sys

class OmokGame:
    def __init__(self):
        self.board_size = 15
        self.board = [['.' for _ in range(self.board_size)] for _ in range(self.board_size)]
        self.current_player = 'O'  # O: 흑돌, X: 백돌
        self.game_over = False
        self.winner = None
        
    def print_board(self):
        """게임 보드를 출력합니다."""
        os.system('cls' if os.name == 'nt' else 'clear')  # 화면 클리어
        
        print("   ", end="")
        for i in range(self.board_size):
            print(f"{i:2}", end="")
        print()
        
        for i in range(self.board_size):
            print(f"{i:2} ", end="")
            for j in range(self.board_size):
                print(f"{self.board[i][j]:2}", end="")
            print()
        print()
    
    def is_valid_move(self, row, col):
        """유효한 수인지 확인합니다."""
        if (0 <= row < self.board_size and 
            0 <= col < self.board_size and 
            self.board[row][col] == '.'):
            return True
        return False
    
    def make_move(self, row, col):
        """돌을 놓습니다."""
        if self.is_valid_move(row, col):
            self.board[row][col] = self.current_player
            return True
        return False
    
    def check_winner(self, row, col):
        """승리 조건을 확인합니다 (5개 연속)."""
        directions = [
            (0, 1),   # 가로
            (1, 0),   # 세로
            (1, 1),   # 대각선 \
            (1, -1)   # 대각선 /
        ]
        
        for dr, dc in directions:
            count = 1  # 현재 돌 포함
            
            # 한 방향으로 확인
            r, c = row + dr, col + dc
            while (0 <= r < self.board_size and 
                   0 <= c < self.board_size and 
                   self.board[r][c] == self.current_player):
                count += 1
                r, c = r + dr, c + dc
            
            # 반대 방향으로 확인
            r, c = row - dr, col - dc
            while (0 <= r < self.board_size and 
                   0 <= c < self.board_size and 
                   self.board[r][c] == self.current_player):
                count += 1
                r, c = r - dr, c - dc
            
            if count >= 5:
                return True
        
        return False
    
    def switch_player(self):
        """플레이어를 바꿉니다."""
        self.current_player = 'X' if self.current_player == 'O' else 'O'
    
    def play_game(self):
        """게임을 실행합니다."""
        print("=== 오목게임 ===")
        print("흑돌(O)과 백돌(X)이 번갈아가며 돌을 놓습니다.")
        print("5개가 연속으로 놓이면 승리합니다!")
        print("좌표는 (행, 열) 형태로 입력하세요. (예: 7 7)")
        print("게임을 종료하려면 'quit'을 입력하세요.")
        print()
        
        while not self.game_over:
            self.print_board()
            
            if self.current_player == 'O':
                print("흑돌(O) 차례입니다.")
            else:
                print("백돌(X) 차례입니다.")
            
            try:
                user_input = input("좌표를 입력하세요 (행 열): ").strip()
                
                if user_input.lower() == 'quit':
                    print("게임을 종료합니다.")
                    return
                
                coords = user_input.split()
                if len(coords) != 2:
                    print("잘못된 입력입니다. 행과 열을 공백으로 구분해서 입력하세요.")
                    input("계속하려면 Enter를 누르세요...")
                    continue
                
                row, col = int(coords[0]), int(coords[1])
                
                if self.make_move(row, col):
                    if self.check_winner(row, col):
                        self.game_over = True
                        self.winner = self.current_player
                    else:
                        self.switch_player()
                else:
                    print("잘못된 위치입니다. 다시 입력하세요.")
                    input("계속하려면 Enter를 누르세요...")
                    
            except ValueError:
                print("숫자를 입력하세요.")
                input("계속하려면 Enter를 누르세요...")
            except KeyboardInterrupt:
                print("\n게임을 종료합니다.")
                return
        
        # 게임 종료
        self.print_board()
        if self.winner == 'O':
            print("🎉 흑돌(O)이 승리했습니다!")
        else:
            print("🎉 백돌(X)이 승리했습니다!")
        
        # 재시작 여부 확인
        while True:
            restart = input("다시 게임하시겠습니까? (y/n): ").strip().lower()
            if restart in ['y', 'yes', '예', 'ㅇ']:
                self.__init__()  # 게임 초기화
                self.play_game()
                break
            elif restart in ['n', 'no', '아니오', 'ㄴ']:
                print("게임을 종료합니다. 감사합니다!")
                break
            else:
                print("y 또는 n을 입력하세요.")

def main():
    """메인 함수"""
    game = OmokGame()
    game.play_game()

if __name__ == "__main__":
    main()
    