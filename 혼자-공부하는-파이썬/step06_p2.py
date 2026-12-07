# [튜터의 따뜻한 응원 한마디 🌱]
# 처음이어도 괜찮아요! 차근차근 코드를 채워 멋진 결과물을 확인해 봐요.
# 1) 제한 시간과 작업 개수를 읽어 보세요.
limit = int(input())
count = int(input())
# 2) 작업 시간을 차례로 읽어 목록에 담아 보세요.
durations = [int(input()) for _ in range(count)]
count2 = 0
limit2 = 0
if limit == 0 :
    limit = 0
    count = 0
else:
    for i in range(len(durations)):
        limit2 += durations[i]
        if limit2 >= limit:
            limit2 -= durations[i]
            break
        elif durations[i] > 0:
            count2 += 1
# 3) 반복하며 구할 결과를 이 자리에 준비해 보세요.
# TODO: 누적 시간과 완료한 작업 수를 구하세요.
result = f"경과 시간: {limit2}초\n완료한 작업: {count2}개"
# 4) 문제에서 정한 두 줄 형식으로 결과를 출력해 보세요.
print(result)
