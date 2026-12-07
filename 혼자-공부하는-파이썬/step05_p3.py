# [튜터의 따뜻한 응원 한마디 🌱]
# 처음이어도 괜찮아요! 차근차근 코드를 채워 멋진 결과물을 확인해 봐요.
# 1) 처음 물품 수와 물품 정보를 입력받습니다.
n = int(input())
initial_rows = [input().split() for _ in range(n)]
dict_1 = {}
for i in range(n):
    dict_1[initial_rows[i][0]] = int(initial_rows[i][1])
# print(dict_1)
# print(dict_1)
# print(dict_1)
# 2) 추가할 물품, 제거할 이름, 조회할 이름을 입력받습니다.
add_row = input().split()
# print(add_row[1])
# print(add_row[0])
if add_row[0] in dict_1:
    dict_1[add_row[0]] += int(add_row[1])
else:
    dict_1[add_row[0]] = int(add_row[1])
# print(dict_1)
# print(dict_1)
# dict_1 = dict(initial_rows)
# print(dict_1)

remove_name = input()
if remove_name in dict_1:
    dict_1.pop(remove_name)
# print(dict_1)
# print(dict_1)

query_name = input()

# print(dict_1.get(query_name))
# 3) TODO: 딕셔너리를 만들고 물품 정보를 차례로 처리하세요.
# 4) TODO: 조회 결과, 남은 목록, 종류 수를 result에 준비하세요.
# result = ""
# 5) 준비한 결과를 출력하세요.
# print(result)

if query_name in dict_1:
    print("조회:",query_name, dict_1.get(query_name))
else:
    print("조회: 없음")
print("보유:")
for a, b in dict_1.items():
    print(f"{a} {b}")
print("종류:", len(dict_1))