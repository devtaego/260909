import random

accounts = {'id':"admin", 'password':"1234"}

save_remaining = []

words = {
    "easy": [
        "apple",
        "bread",
        "chair",
        "dream",
        "earth",
        "house",
        "light",
        "money",
        "plant",
        "water"
    ],

    "normal": [
        "animal",
        "castle",
        "coffee",
        "family",
        "flower",
        "forest",
        "island",
        "market",
        "school",
        "travel"
    ],

    "hard": [
        "adventure",
        "computer",
        "elephant",
        "language",
        "mountain",
        "rainbow",
        "treasure",
        "universe",
        "vacation",
        "whistle"
    ]
}

succeed = [
"""
╔════════════════════════════════╗
║                                ║
║      ★  Y O U  W I N !  ★     ║
║                                ║
║          \\  ^_^  //            ║
║           \\ | | //             ║
║             | |                ║
║            /   \\               ║
║                                ║
║      🎉 WORD GUESSED! 🎉       ║
║                                ║
╚════════════════════════════════╝
"""
]

stages = [
"""
╔════════════════════════╗
║      H A N G M A N     ║
╠════════════════════════╣
║                        ║
║       ┌───────┐        ║
║       │       │        ║
║               │        ║
║               │        ║
║               │        ║
║               │        ║
║════════════════════════║
""",

"""
╔════════════════════════╗
║      H A N G M A N     ║
╠════════════════════════╣
║                        ║
║       ┌───────┐        ║
║       │       │        ║
║       O       │        ║
║               │        ║
║               │        ║
║               │        ║
║════════════════════════║
""",

"""
╔════════════════════════╗
║      H A N G M A N     ║
╠════════════════════════╣
║                        ║
║       ┌───────┐        ║
║       │       │        ║
║       O       │        ║
║       │       │        ║
║               │        ║
║               │        ║
║════════════════════════║
""",

"""
╔════════════════════════╗
║      H A N G M A N     ║
╠════════════════════════╣
║                        ║
║       ┌───────┐        ║
║       │       │        ║
║       O       │        ║
║      /│       │        ║
║               │        ║
║               │        ║
║════════════════════════║
""",

"""
╔════════════════════════╗
║      H A N G M A N     ║
╠════════════════════════╣
║                        ║
║       ┌───────┐        ║
║       │       │        ║
║       O       │        ║
║      /│\\      │        ║
║               │        ║
║               │        ║
║════════════════════════║
""",

"""
╔════════════════════════╗
║      H A N G M A N     ║
╠════════════════════════╣
║                        ║
║       ┌───────┐        ║
║       │       │        ║
║       😭      │        ║
║      /│\\      │        ║
║      /        │        ║
║               │        ║
║════════════════════════║
""",

"""
╔════════════════════════╗
║    G A M E  O V E R    ║ 
╠════════════════════════╣
║                        ║
║       ┌───────┐        ║
║       │       │        ║
║      💀       │        ║
║      /│\\      │        ║
║      / \\      │        ║
║               │        ║
║════════════════════════║
║                        ║
║       ☠ YOU LOST ☠    ║
╚════════════════════════╝
"""
]

def go_to_save(remaining_chance):
    print()
    save_remaining.append(remaining_chance)
    print(save_remaining)
    menu_load()

def full_answer():
    print()

def hangman_play():
    answer = random.choice(words['normal'])
    print(answer)
    # answer = "adamin"
    # print(answer) # 단어 확인용
    hidden_answer = answer
    for i in range(len(answer)):
        hidden_answer = hidden_answer.replace(answer[i], '_')
    # print(hidden_answer) # 변환 확인용
    remaining_chance = 0
    print("단어 : " + hidden_answer)
    print("남은 기회 : ",end="")
    print(6-remaining_chance)
    # print("현재까지 입력한 글자 : " )

    inserted_words = []
    while (remaining_chance < 6):
        if (hidden_answer == answer):
            print()
            print(f"축하합니다! {remaining_chance}회 틀리고 맞추셨어요!")
            print(succeed[0])
            go_to_save(remaining_chance)
            return

        print(stages[remaining_chance])

        print("글자를 입력하세요 : ",end="")
        insert_alpha = input()
        print("===================================================================")
        print()
        ## a를 받아서 answer과 순회하면서 비교 , if a가 answer에 있다면 answer 내부의 번호들 기억해서
        ## hidden_answer 부분의 answer인덱스값을 가져와서 다시 수정을 해준다
        ## 맞추면 번호가 추가되면 안됨, 틀릴시만
        if len(insert_alpha) == 0:
            print("글자를 입력해주세요!")
            continue
        elif len(insert_alpha) > 1:
            print("한 글자만 입력해주세요!")
            continue
        elif insert_alpha == "full":
            full_answer()
            print()
        else :
            print("이상한 입력입니다! 다시 시도해주세요~")

        sunsus = []
        if insert_alpha not in inserted_words : # 전에 입력 했는지 아닌지 확인
            if insert_alpha in answer:

                for i in range(len(answer)):
                    if answer[i] == insert_alpha:
                        sunsus.append(i)


                inserted_words.append(insert_alpha)
                inserted_words.sort()
                for i in sunsus:
                    hidden_answer = hidden_answer[:i] + insert_alpha + hidden_answer[i+1:]

                print(f"\"{insert_alpha}\" 는 ....... 옳은 단어에요! 잘하셨습니다!")
                print()
                print(f"단어 : {hidden_answer}")
                print()
                print("현재까지 입력한 글자는 : ",end=" ")
                for i in range(len(inserted_words)):
                    print(inserted_words[i],end="/ ")
                print()

                    # print(inserted_words) # 넣은 문자 확인용
                # remaining_chance += 1 # 횟수 관리용
                # print(remaining_chance) # 남은 횟수 확인용



                # print(answer) # 답 확인용

            elif insert_alpha not in answer:
                inserted_words.append(insert_alpha)
                inserted_words.sort()
                remaining_chance += 1
                if(len(answer)-remaining_chance == 0):
                    break
                print(f"\"{insert_alpha}\" 는 없는 단어 입니다! 주의하세요! (남은기회 {len(answer)-remaining_chance}번 입니다!)")
                print()
                print(f"단어 : {hidden_answer}")
                print()
                print("현재까지 입력한 글자는 : ", end=" ")
                for i in range(len(inserted_words)):
                    print(inserted_words[i], end="/ ")
                print()

        else :
            print("!! CAUTION !! 이미 입력하신 단어입니다! !! CAUTION !! ")
            print()
            print(hidden_answer)
            print()
            print("현재까지 입력한 글자는 : ", end=" ")
            inserted_words.sort()
            for i in range(len(inserted_words)):
                print(inserted_words[i], end="/ ")
            # print(inserted_words)
            # print(6-remaining_chance) # 남은 횟수 확인용
            # print(sunsus)           # 글자 등록 확인용
            continue


    print(stages[remaining_chance])
    print("당신이 무고한 시민 한명을 사망에 이르게 했습니다. GAME OVER")
    print(f"정답은 {answer} 였어요")
    menu_load()

def hall_of_fame():
    print("기록실에 오신것을 환영합니다!")
    print()

    if len(save_remaining) == 0:
        print("****** 기록된 게임이 없어 메인메뉴로 돌아갑니다! ******")
        menu_load()

    save_remaining.sort()

    print(">>>> TOP 3 기록 <<<<")
    for i in range(len(save_remaining)):
        print(f"{i + 1} 위 , 시도 횟수 : {save_remaining[i]}")
        if len(save_remaining) > 3:
            for i in range(3):
                print(f"{i + 1}위, 틀린 횟수 : {save_remaining[i]}회")

    menu_load()




def menu_load () :
    print()
    print("1. 게임 시작")
    print("2. 기록 보기")
    print("3. 게임 종료")
    print()

    print("원하시는 번호를 입력해주세요! ",end="")
    menu_select = int(input())
    print()
    if menu_select == 1:
        hangman_play()
    elif menu_select == 2:
        hall_of_fame()
    elif menu_select == 3:
        print("게임을 종료합니다.")
        return
    else :
        print("잘못 입력하셨습니다! 다시 시도해주세요!")
        menu_load()


def initial_login() :
    while (True):

        login_id = input("ID를 입력하세요 : ")
        if (login_id != accounts['id']):
            print("없는 아이디입니다! 다시 시도해주세요")
            continue

        login_password = input("PASSWORD를 입력하세요 : ")
        if (login_id == accounts['id'] and login_password == accounts['password']):
            print("로그인 되었습니다.")
            break
        else:
            print("틀린 비밀번호입니다! 다시 시도해주세요")

def main():
    initial_login()
    menu_load()



main()

