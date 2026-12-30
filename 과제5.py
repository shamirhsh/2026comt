# 야간 자전거 대여소
import random

age = int(input('나이를 입력하시오: '))
if age >= 16:
    print('야간 자전거 대여가 가능하며, 보너스 이벤트를 진행합니다.')
    front_back = random.choice(['앞면', '뒷면'])
    print(front_back + '!')
    if front_back == '앞면':
        print('당첨이므로 대여료가 무료입니다.')
    else:
        print('꽝이므로 대여료가 1,000원입니다.')
elif age >= 10:
    isP = input('보호자와 동반하셨습니까? ')
    if isP == 'o':
        print('야간 자전거 대여가 가능합니다.')
    else:
        print('야간 자전거 대여가 불가능합니다.')
else:
    print('야간 자전거 대여가 불가능합니다.')

# 야구 게임
import random

start = int(input('시작하려면 500원을 투입하세요: '))
if start == 500:
    hit = 0
    homerun = 0
    for i in range(1, 6):
        swing = int(input(f'{i}회 스윙 위치(1 ~ 9)를 입력하세요: '))
        while swing < 1 or swing > 9:
            swing = int(input('스윙 위치를 다시 입력하세요.'))
            if 1 <= swing <= 9:
                break
        pitch = random.randint(1, 9)
        print(f'{i}회 투구 위치는 {pitch}이고, {i}회 스윙 위치는 {swing}이다.')
        if swing == pitch + 1 or swing == pitch - 1:
            print('안타이다.\n')
            hit = hit + 1
        elif swing == pitch:
            print('홈런이다.\n')
            hit = hit + 1
            homerun = homerun + 1
        else:
            print('헛스윙이다.\n')
    print(f'게임이 종료되었습니다. 안타는 {hit}개, 홈런은 {homerun}개입니다.')
else:
    print('500원을 투입하지 않아 게임이 시작되지 않습니다.')
