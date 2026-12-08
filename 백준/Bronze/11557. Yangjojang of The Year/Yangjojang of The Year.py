t = int(input())

for _ in range(t):
    n = int(input())
    m_d = -1
    m_s = ""
    
    for _ in range(n):
        s, l = input().split()
        d = int(l)

        if d > m_d:
            m_d = d
            m_s = s
    print(m_s)