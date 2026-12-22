# 주문량 계산기
people = int(input('참석자의 수를 입력하시오: '))
chicken = people*1
beer = people*2
cupcake = people*4
print('치킨의 수:', chicken)
print('맥주의 수:', beer)
print('컵케이크의 수:', cupcake)

# BMI 계산기
weight = float(input('체중(kg)을 입력하시오: '))
height = float(input('신장(cm)을 입력하시오: '))
height = height / 100
BMI = weight / height**2
print('BMI: %.2f' % BMI)

# 종합학습
a = float(input('첫 번째 값을 입력하시오: '))
b = float(input('두 번째 값을 입력하시오: '))
c = float(input('세 번째 값을 입력하시오: '))
Area_Square = a**2
Area_Rectangle = a*b
Area_Triangle = a*b/2
Area_Parallelogram = a*c
Area_Trapezoid = c*(a + b)/2
Area_Rectangularbox = 2*a*b + 2*b*c + 2*a*c
Area_Cube = 6*a**2
Area_Circular_Ring = 3.14*(c**2 - a**2)
print('Square의 한 변의 길이는 %.2f이고, 넓이는 %.2f' % (a, Area_Square))
print('Rectangle의 가로와 세로의 길이는 각각 %.2f, %.2f이고, 넓이는 %.2f' % (a, b, Area_Rectangle))
print('Triangle의 밑변과 높이의 길이는 각각 %.2f, %.2f이고, 넓이는 %.2f' % (a, b, Area_Triangle))
print('Parallelogram의 밑변과 높이의 길이는 각각 %.2f, %.2f이고, 넓이는 %.2f' % (a, c, Area_Parallelogram))
print('Trapezoid의 윗변과 아랫변과 높이의 길이는 각각 %.2f, %.2f, %.2f이고, 넓이는 %.2f' % (a, b, c, Area_Trapezoid))
print('Rectangularbox의 가로와 세로와 높이의 길이는 각각 %.2f, %.2f, %.2f이고, 넓이는 %.2f' % (a, b, c, Area_Rectangularbox))
print('Cube의 한 변의 길이는 %.2f이고, 넓이는 %.2f' % (a, Area_Cube))
print('Circular Ring의 반지름의 길이는 각각 %.2f, %.2f이고, 넓이는 %.2f' % (c, a, Area_Circular_Ring))
