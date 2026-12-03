# [튜터의 따뜻한 응원 한마디 🌱]
# 처음이어도 괜찮아요! 차근차근 코드를 채워 멋진 결과물을 확인해 봐요.
# 1) 표의 행과 열의 수를 읽어 보세요.
row_count = int(input())
column_count = int(input())
# 2) 표에 들어갈 정수들을 한 줄에서 읽어 보세요.
values = list(map(int,input().split()))
cnt = 0
row = []
for n in range(row_count):
    col = []
    for m in range(column_count):
        col.append(values[cnt])
        cnt +=1
    row.append(col)

# print(len(row))
# print(row)

result = []
for n in range(len(row)):
    col_sum = 0
    for m in row[n]:
        col_sum += m
    result.append(col_sum)
    
# total = sum(result)
# result2 = print(*result)

# 3) 표를 만들고 전체 및 행별 합계를 준비해 보세요.
# TODO: 값을 표로 정리하고 합계들을 구하세요.

# 4) 정해진 형식으로 결과를 출력해 보세요.
print("전체 합계:", sum(result))
print("행별 합계:", *result)
