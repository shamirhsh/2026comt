# 세 자리 이진수를 십진수로 변환
num1 = list(input('세 자리 이진수를 입력하시오: '))
num2 = int(num1[0]) * 2**2 + int(num1[1]) * 2**1 + int(num1[2]) * 2**0
print(num2)

# 소수점 세 자리와 소수점 아래 두 자리 이진수를 십진수로 변환
num1 = list(input('소수점 세 자리와 소수점 아래 두 자리를 이진수로 입력하시오: '))
num2 = int(num1[0]) * 2**2 + int(num1[1]) * 2**1 + int(num1[2]) * 2**0
num3 = int(num1[4]) * 2**1 + int(num1[5]) * 2**0
num3 = num3 * 0.25
print(num2 + num3)

# N X N X N 크기의 정육면체의 보이는 면에 붙이기 위해 필요한 스티커의 개수 추정
n = int(input('정육면체의 한 변의 길이를 입력하시오: '))
piece = n**3
face = piece*6
hidden_face = face - (n**2)*6
sticker = (n**2)*6

print('%d X %d X %d로 구성된 큐브의 전체 조각의 개수는 %d개입니다.' % (n, n, n, piece))
print('%d X %d X %d로 구성된 큐브의 전체 조각의 면의 개수는 %d개입니다.' % (n, n, n, face))
print('%d X %d X %d로 구성된 큐브의 숨겨진 면의 개수는 %d개입니다.' % (n, n, n, hidden_face))
print('%d X %d X %d로 구성된 큐브의 보이는 면에 붙이기 위해 필요한 스티커의 개수는 %d개입니다.' % (n, n, n, sticker))
