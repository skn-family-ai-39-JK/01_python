# [튜터의 따뜻한 응원 한마디 🌱]
# 처음이어도 괜찮아요! 차근차근 코드를 채워 멋진 결과물을 확인해 봐요.
# 1) 첫 줄에서 숫자 개수를 읽어요.
n = int(input())
# 2) 숫자들을 목록으로 읽어요.
values = []
for i in range(n):
    values.append(int(input()))
# 3) 필요한 결과를 만드는 부분을 채워 봐요.
# TODO: 목록을 요약하고 요청된 두 역순 목록을 준비하세요.
val2 =[]
val_for =[]
if n >0:
    val_sum = sum(values)
    # print(val_sum)
    val_min = min(values)
    # print(val_min)
    val_max = max(values)
    # print(val_max)
    for i in range(n):
        if i % 2 == 0:
            val2.append(values[i])
    # print(val2)
    val_rever = list(reversed(values))
    # print(val_rever)
    for i in range(n):
        val_for.append(values[-i-1])
else :
    val_sum = 0
    val_min = "없음"
    val_max = "없음"
    val_rever = []
# print(val_for)
result = f"합계: {val_sum}\n최솟값: {val_min}\n최댓값: {val_max}\n짝수 위치 값: {val2}\n역순(범위): {val_for}\n역순(reversed): {val_rever}"
# 4) 완성한 결과를 출력해요.
print(result)
