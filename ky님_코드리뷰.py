# 1.메뉴
# 1번을 누르면 모드 선택
# 1번 누르면 로또번호 추출기 2번 업앤다운
# 2번 누르면 랭킹 보기 / 1번 과거이력, 2번 랭킹보기
# 3번 누르면 게임종료
# 업앤다운 게임 시도횟수, 난이도 (쉬움, 중간, 어려움)
# 난이도는 스스로 기획해보기 > 기능으로 추가
# 랭킹보기
# 시도횟수가 가장 낮은 사람이 1등!
# 1등 닉네임 3회
# 2등 김병철 4회
# 3등 김찬영 4회  # 동등할 경우 이름순 sort 숫자만 정렬 X, 알파벳, 한글 ㄱㄴㄷ [[김병철,3][김찬영,5]]


import random


def input_number(prompt, minimum, maximum):
    while True:
        try:
            number = int(input(prompt))
            if minimum <= number <= maximum:
                return number
            print(f"{minimum}~{maximum} 사이의 숫자를 입력해주세요.")
        except ValueError:
            print("숫자만 입력해주세요.")


class LottoGame:
    def __init__(self):
        self.history = []

    def add_target(self, target):
        self.history.append(target)

    def draw_automatic(self):
        print("자동추첨")
        target = random.sample(range(1, 46), 6)
        target.sort()
        self.add_target(target)
        print(target)

    def draw_manual(self):
        print("수동추첨")
        target = []
        while len(target) < 6:
            number = input_number("1~45번 중에 로또번호를 입력하세요 : ", 1, 45)
            if number in target:
                print("값이 중복되었습니다")
                continue
            target.append(number)
        target.sort()
        self.add_target(target)
        print(target)

    def draw_semi_automatic(self):
        print("반자동 추첨")
        target = []
        while len(target) < 6:
            number = input_number("1~45번 중에 로또번호를 입력해주세요(자동추첨을 원할경우 0을 입력해주세요) : ", 0, 45)
            if number in target:
                print("값이 중복되었습니다.")
                continue
            if number != 0:
                target.append(number)
                continue
            while len(target) < 6:
                number = random.randint(1, 45)
                if number not in target:
                    target.append(number)
        target.sort()
        self.add_target(target)
        print(target)

    def show_history(self):
        print("이력보기")
        if len(self.history) < 5:
            print("이력이 충분하지 않습니다.")
            return
        for count, target in enumerate(reversed(self.history[-5:]), start=len(self.history)):
            print(f"{count} 회 :", *target)

    def play(self):
        while True:
            choice = input_number("로또번호 추첨기: 숫자를 입력하세요(1.자동 2.수동 3.반자동 ,4.종료하기 중에)", 1, 4)
            if choice == 1:
                self.draw_automatic()
            elif choice == 2:
                #djkfjdsakfsdjfkfdsa
                self.draw_manual()
            elif choice == 3:
                self.draw_semi_automatic()
            elif choice == 4:
                print("종료하기")
                break


class UpDownGame:
    def __init__(self, users):
        self.users = users

    def play(self, username, attempts, maximum, score):
        target = random.randint(1, maximum)
        trial = 0
        for count in range(1, attempts + 1):
            number = input_number(f"1~{maximum}사이의 숫자를 입력하세요 :", 1, maximum)
            if count == attempts:
                print("게임종료")
                break
            if target == number:
                print("정답입니다!")
                trial += 1
                for user in self.users:
                    if user["name"] == username:
                        user["score"] += score
                break
            print("UP" if target > number else "DOWN")
            trial += 1
        print(trial)

    def play_by_difficulty(self):
        settings = {
            "상": (7, 100, 3),
            "중": (7, 50, 2),
            "하": (6, 25, 1),
        }
        while True:
            username = input("사용자 이름을 입력하세요 : ")
            difficulty = input("설정할 난이도를 입력하세요 (상, 중, 하), 종료를 원하시면 0을 입력해주세요 : ")
            if difficulty == "0":
                break
            if difficulty in settings:
                self.play(username, *settings[difficulty])

    def show_ranking(self):
        ranking = sorted(self.users, key=lambda user: (-user["score"], user["name"]))
        for index, user in enumerate(ranking, start=1):
            print(f"{index}등 : {user['name']} 점수 : {user['score']}")


class Game:
    def __init__(self, users):
        self.lotto = LottoGame()
        self.updown = UpDownGame(users)

    def play(self):
        while True:
            choice = input_number("게임을 시작합니다.실행하고 싶은 숫자를 선택하세요 1. 모드선택 2. 과거이력 혹은 랭킹보기 3. 게임종료", 1, 3)
            if choice == 1:
                print("모드선택")
                mode = input_number("게임모드를 선택하세요 1.로또번호추출기 2.업앤다운 ", 1, 2)
                if mode == 1:
                    print("로또번호추출기")
                    self.lotto.play()
                elif mode == 2:
                    self.updown.play_by_difficulty()
            elif choice == 2:
                print("과거이력 혹은 랭킹 보기")
                option = input_number("보고싶은 옵션을 선택하세요 1. 로또 과거 이력 2. 업앤다운 랭킹", 1, 2)
                if option == 1:
                    self.lotto.show_history()
                elif option == 2:
                    self.updown.show_ranking()
            elif choice == 3:
                print("게임종료")
                break


if __name__ == "__main__":
    users = [{'name': '김병철', 'score': 0},
             {'name': '김찬영', 'score': 0},
             {'name': '이희창', 'score': 0}]
    Game(users).play()

# 로또와 업앤다운으로 크게 나눠보기
#