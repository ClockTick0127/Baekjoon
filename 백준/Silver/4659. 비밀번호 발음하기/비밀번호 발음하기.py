vowels = "aeiou"

while True:
    pw = input().strip()
    if pw == "end":
        break

    has_vowel = False
    is_valid = True
    v_cnt = 0
    c_cnt = 0

    for i in range(len(pw)):
        ch = pw[i]

        if ch in vowels:
            has_vowel = True
            v_cnt += 1
            c_cnt = 0
        else:
            c_cnt += 1
            v_cnt = 0

        if v_cnt == 3 or c_cnt == 3:
            is_valid = False
            break

        if i > 0 and pw[i] == pw[i - 1]:
            if ch != "e" and ch != "o":
                is_valid = False
                break

    if has_vowel and is_valid:
        print(f"<{pw}> is acceptable.")
    else:
        print(f"<{pw}> is not acceptable.")