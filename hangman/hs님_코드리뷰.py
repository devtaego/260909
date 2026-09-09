
##### 업앤다운 게임 클래스화
import random
import time

class LoginManager:

    def __init__(self, correct_id, correct_pw, max_attempts, players):
        self.correct_id = correct_id
        self.correct_pw = correct_pw
        self.max_attempts = max_attempts
        self.players = players

    def ask_new_login(self):
        while True:
            try:
                are_you_new = int(input("회원가입(1) 또는 로그인(2)을 선택해주세요: "))
                return are_you_new
            except ValueError:
                print("1 또는 2만 입력해주세요.")

    def new_login(self):
        print()
        print("-----------------------------------------")
        while True:
            id = input("사용할 아이디를 입력해주세요: ")
            if id in self.players:
                print("이미 사용중인 아이디입니다.")
                continue
            else:
                pw = input("사용할 비밀번호를 입력해주세요: ")
                self.players.append(id)
                print("계정이 생성되었습니다.")
                break
        return(id, pw, self.players)

    def login(self):
        print()
        print("-----------------------------------------")
        for count in range(self.max_attempts):
            id = input("ID를 입력해주세요: ")
            pw = input("PASSWORD를 입력하세요: ")
            if id == self.correct_id and pw == self.correct_pw:
                print("로그인 되었습니다.")
                return True
            else:
                print("아이디 또는 비밀번호가 틀렸습니다.")
                print(f"로그인 {self.max_attempts}회 실패로 프로그램을 종료합니다.")
                return False

    def final_login(self):
        are_you_new = self.ask_new_login()
        if are_you_new == 1:
            self.correct_id, self.correct_pw, self.players = self.new_login()
        else:
            pass
        self.login()


        
             




class RankingBoard:
    def __init__(self, cut):
        self.history = []
        self.cut = cut

    def add_record(self, id, count, time):
        result = {
            "id": id,
            "횟수": count,
            "시간": time
        }
        self.history.append(result)

    def print_result(history, j):
        print(f"{j+1}등   {history[j]["id"]}   {history[j]["횟수"]}회   {history[j]["시간"]:.4f}초")

    def up_and_down_ranking(self):
        print("-----------------------------------------" + "\n랭킹보기")
        history_sorted = sorted(self.history, key=lambda x: (x["횟수"], x["시간"]))
        # 상위 cut명의 결과를 등수, id, 횟수, 걸린 시간 형태로 출력하기 
        while True:
            if len(history_sorted) < self.cut :
                for st in range(len(history_sorted)):
                    self.print_result(history=history_sorted, j=st)   # 따로 정의된 함수 사용할 때에는 class도 불러와주기
                                                                      # 같은 클래스 내부면 self, 다른 class면 그 class 이름
                break
            else : 
                # 10등까지만 출력
                for st in range(self.cut):
                    self.print_result(history=history_sorted, j=st)
                break



class PlayUpDownGame:

    def __init__(self, start_num, max_num):
        self.start_num = start_num
        self.max_num = max_num
        self.target = random.randint(start_num, max_num)
        self.count = 0

    def input_number(self):
        while True:
            try:
                number = int(input("숫자를 입력하세요: "))
                return number
            except ValueError:
                print("숫자만 입력해주세요.")

    def give_hint(self, guess):
        if guess < self.target:
            print("더 높게 입력하세요." + "\n" + "-------------------")
        elif guess > self.target:
            print("더 작게 입력하세요." + "\n" + "-------------------")

    def play_game(self):
        print()
        print("========== 게임시작 ==========")
        print(f"{self.start_num}부터 {self.max_num} 사이의 숫자를 맞혀보세요!")
        start_time = time.time()                   # 시작 시간 계산

        while True:
            guess = self.input_number()
            self.count += 1

            if guess == self.target:
                print(f"정답입니다! {self.count}회만에 정답을 맞추었습니다." + "\n" + "-------------------")
                id = LoginManager.players[-1]
                end_time = time.time()             # 끝나는 시간 계산
                time_used = end_time - start_time  # 걸린 시간
                return id, self.count, time_used

            self.give_hint(guess=guess)



class App:

    def __init__(self):
        self.login_manager = LoginManager.final_login()
        self.ranking_board = RankingBoard()

    def print_menu(self):
        print()
        print("========== 메뉴 ==========")
        print("1. 게임 시작")
        print("2. 랭킹 보기")
        print("3. 게임 종료")

    def input_menu(self):
        while True:
            try:
                menu = int(input("메뉴를 선택하세요: "))
                return menu
            except ValueError:
                print("숫자만 입력해주세요.")

    def run(self):
        if not self.login_manager.final_login():
            return

        while True:
            self.print_menu()
            menu = self.input_menu()

            if menu == 1:
                game = PlayUpDownGame(start_num=1, max_num=100)
                id, count, time_used = game.play_game()
                self.ranking_board.add_record(id=id, count=count, time=time_used)

            elif menu == 2:
                self.ranking_board.up_and_down_ranking()

            elif menu == 3:
                print("프로그램을 종료합니다.")
                break

            else:
                print("1, 2, 3 중 입력해주세요.")

    





app = App()
app.run()
