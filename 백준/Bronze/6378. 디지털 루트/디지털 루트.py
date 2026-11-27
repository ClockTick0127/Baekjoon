n = 1

while n > 0:
    line = input()
    if not line: break # 빈 입력 처리
    n = int(line)
    
    if n == 0: # 0 입력 시 종료
        break
        
    i = n
    while i >= 10: # i가 두 자릿수 이상인 동안 반복
        # 현재 n(또는 i)의 각 자릿수를 더하는 과정
        n_1000 = i // 1000
        n_100 = (i % 1000) // 100
        n_10 = (i % 100) // 10
        n_1 = i % 10
        
        i = n_1000 + n_100 + n_10 + n_1
        # 여기서 계산된 합(i)을 다음 계산의 대상으로 삼음
        
    print(i) # 출력문을 첫 번째 while 안으로 이동