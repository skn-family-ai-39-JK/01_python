# [튜터의 따뜻한 응원 한마디 🌱]
# 처음이어도 괜찮아요! 차근차근 코드를 채워 멋진 결과물을 확인해 봐요.
# 1) 요일, 시각, 회원 여부를 차례로 읽습니다.
weekday = int(input())
hour = int(input())
member = int(input())
# 2) 운영 시간과 요금에 맞는 결과를 정해 보세요.
# TODO: 운영 여부와 할인 조건을 확인하세요.
result = ""
if weekday <=5:
    if hour < 9 or hour >20:
        result = "운영 종료"
    elif hour < 12:
        if member == 1:
            result = "요금: 7000원"
        else:
            result = "요금: 9000원"
    else:
        if member == 1:
            result = "요금: 8000원"
        else:
            result = "요금: 10000원"
else:
    if hour < 10 or hour > 17:
        result = "운영 종료"
    elif hour < 12:
        if member == 1:
            result = "요금: 9000원"
        else:
            result = "요금: 11000원"
    else:
        if member == 1:
            result = "요금: 10000원"
        else:
            result = "요금: 12000원"    

# 3) 요금 또는 운영 결과를 출력합니다.
print(result)
