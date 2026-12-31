# NumPy와 Matplotlib만 사용
import numpy as np
import time
import matplotlib.pyplot as plt

################################################################

# 문제 1 — 벡터화 속도 비교
print("<문제 1>")

# 난수 100만개 두 개의 벡터 생성
# rand: 0 이상 1 미만의 난수 배열 생성
a = np.random.rand(1000000) 
b = np.random.rand(1000000) 

# for 루프로 한 원소씩 곱해 더하기
result1 = 0
start1 = time.time()

for i in range(1000000):
    result1 += a[i]*b[i]
end1 = time.time()

time1 = (end1 - start1)*1000


# NumPy로 계산한기
# np.dot: 벡터의 내적 및 행렬 곱셈
start2 = time.time()
result2 = np.dot(a,b) 
end2 = time.time()
time2 = (end2 - start2)*1000


# 결과 출력
# round: 지정한 소수점 자릿수까지 반올림
print("for문 결과 : ", result1)
print("NumPy결과 : ", result2)

print("for문 쇼요 시간 : ", round(time1,3), "ms") 
print("NumPy 쇼요 시간 : ", round(time2,3), "ms")

print("속도 차이 :", (time1/time2), "배")

################################################################

# 문제 2 — 브로드캐스팅
print("\n<문제 2>")

# (3, 4) 행렬 생성
A = np.array([[1, 2, 3, 4],
              [5, 6, 7, 8],
              [9, 10, 11, 12]])

# 각 열을 해당 열의 합으로 나누기
# sum(axis=0): 각 열의 합 계산
# sum(axis=1): 각 행의 합 계산
B = A / A.sum(axis=0)

# 결과 출력
print("기존 행렬")
print(A)

print("연산 결과")
print(B)

# 각 열의 합 확인
print("각 열의 합")
print(np.sum(B, axis=0))

# 질문
# 각 행렬 형태 확인하기
# shape: 배열의 차원별 크기 확인
# reshape: 배열의 형태 변경
print("기존 행렬 shape :", A.shape)
print("각 열의 합 shape :", A.sum(axis=0).shape)
print("각 행의 합 shape :", A.sum(axis=1).shape)
print("변환된 행의 합 shape :", A.sum(axis=1).reshape(3, 1).shape)

################################################################

# 문제 3 — rank-1 배열의 함정
print("\n<문제 3>")

a = np.random.randn(5) # rank-1 배열
b = np.random.randn(5, 1) # 열벡터

# 배열의 shape 확인
print("a.shape : ", a.shape)
print("b.shape : ", b.shape, "\n")

# 전치 후 shape 확인
# T: 배열의 축을 전치
print("a.T.shape : ", a.T.shape)
print("b.T.shape : ", b.T.shape, "\n")

# 내적 및 행렬 곱셈 결과 확인
print("np.dot(a, a.T) : ")
print(np.dot(a, a.T)) # 벡터의 내적을 수행


print("np.dot(b, b.T) : ")
print( np.dot(b, b.T), "\n") # 행렬 곱셈을 수행

#질문
print(b-b.T)
print("b-b.T shape : ", (b-b.T).shape)

################################################################

# 문제 4 — ReLU로 곡선 만들기
print("\n<문제 4>")

# ReLU 함수 정의
def relu(x):
    return np.maximum(0,x)

# x축 데이터 생성
x = np.linspace(-5, 5, 200)

# ReLU 연산
y = relu(x)

# 1번 - 그래프 출력
plt.plot(x, y, color="blue", label="ReLU(x)")
plt.legend()
plt.grid(True)
plt.show()

# 2번 - w, b 를 다르게 준 ReLU 세 개
plt.plot(x, relu(1*x + 2), color="orange", label="w=1, b=2")
plt.plot(x, relu(1*x - 1), color="green", label="w=1, b=-1")
plt.plot(x, relu(-2*x + 3), color="red", label="w=-2, b=3")

plt.legend()
plt.grid(True)
plt.show()

# 3번 - ReLU 함수 3개 합성
c1 = -1
c2 = 3
c3 = 2

y = c1*relu(x+2) + c2*relu(x-1) + c3*relu(-2*x+3)

plt.plot(x, y, color="blue")
plt.grid(True)
plt.show()

# 4번-1 - ReLU 함수 10개 합성
n = 10

# 가중치, 편향, 계수 난수 생성
w = np.random.randn(n, 1)
b = np.random.randn(n, 1)
c = np.random.randn(n, 1)

# ReLU 연산 및 합산
y = np.sum(c * relu(w*x + b), axis=0)

# 그래프 출력
plt.plot(x, y, color="blue", label="ReLU 10")
plt.legend()
plt.grid(True)
plt.show()

# 4번-2- ReLU 함수 50개 합성
n = 50

# 가중치, 편향, 계수 난수 생성
w = np.random.randn(n, 1)
b = np.random.randn(n, 1)
c = np.random.randn(n, 1)

# ReLU 연산 및 합산
y = np.sum(c * relu(w*x + b), axis=0)

# 그래프 출력
plt.plot(x, y, color="blue", label="ReLU 50")
plt.legend()
plt.grid(True)
plt.show()


# 5번 - ReLU 제거
y = np.sum(c * (w*x + b), axis=0)

plt.plot(x, y, color="red", label="Without ReLU")
plt.legend()
plt.grid(True)
plt.show()

################################################################