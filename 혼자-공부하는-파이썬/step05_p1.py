# [튜터의 따뜻한 응원 한마디 🌱]
# 처음이어도 괜찮아요! 차근차근 코드를 채워 멋진 결과물을 확인해 봐요.
# 1) 초기 물건 수와 목록을 읽어 보세요.
n = int(input())
arr = [None] * n

items = input().split()
arr = list(map(int, items))

# 2) 추가, 삽입, 제거, 확인에 필요한 값을 읽어 보세요.
append_value = int(input())
arr.append(append_value)

insert_index, insert_value = map(int, input().split())
arr.insert(insert_index, insert_value)

remove_value = int(input())
if remove_value in arr:
    arr.remove(remove_value)

query_value = int(input())
ans = "있음" if query_value in arr else "없음"
sumarr = sum(arr)

# 3) 목록을 바꾸고 확인 결과와 합계를 준비해 보세요.
# TODO: 목록을 바꾸고, 포함 여부와 합계를 담으세요.
result = f"목록: {arr}\n포함 여부: {ans}\n합계: {sumarr}"
# 4) 정해진 형식으로 결과를 출력해 보세요.
print(result)
