# T익스프레스
height = int(input())
if height >= 135:
    print("탑승할 수 있습니다.")
else:
    print("탑승할 수 없습니다.")

# 홀수, 짝수 판별
num = int(input())
if num % 2 == 1:
    print("홀수입니다.")
else:
    print("짝수입니다.")

# 구구단
num2 = 1
num1 = int(input())
while num2 < 10:
    num3 = num1 * num2
    print(str(num1) + " 곱하기 " + str(num2) + " 은(는) " + str(num3))
    num2 = num2 + 1

# 누적합
num = 1
while num < 100:
    num = num + 1
print(num)

# 1부터 n까지의 홀수 출력하기
num1 = int(input())
for num2 in range(1, num1 + 1, 1):
    num3 = num2 % 2
    if num3 == 1:
        print(num2)

# 1부터 정수 n까지 중 정수 k의 배수의 개수 출력
n = int(input())
k = int(input())
count = 0
for i in range(1, n + 1):
    if i % k == 0:
        count = count + 1
print(count)
