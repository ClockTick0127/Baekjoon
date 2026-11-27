person, party = map(int,input().split())
num_lst = list(map(int,input().split()))

check = person * party

for i in range(len(num_lst)):
    print( num_lst[i] - check , end = ' ')