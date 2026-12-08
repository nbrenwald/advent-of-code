from pathlib import Path


def solve(text):
    seed = text.splitlines()[0].split(": ")[1]
    password_start = int(text.splitlines()[1].split(": ")[1])
    password_length = int(text.splitlines()[2].split(": ")[1])

    start = 0
    length = 1
    password = seed
    print(f"seed={seed}, password_start={password_start}, password_length={password_length}")

    while len(password) < password_start + password_length:
        n_letters = password[start:start+length]
        print(n_letters)
        password = password + n_letters[::-1]
        start +=1
        length+=1
        print(password)

    return password[password_start-1:password_start-1+password_length]


def solve3(text):
    seed = text.splitlines()[0].split(": ")[1]
    password_start = int(text.splitlines()[1].split(": ")[1])
    password_length = int(text.splitlines()[2].split(": ")[1])

    start = 0
    length = 1
    password = seed
    print(f"seed={seed}, password_start={password_start}, password_length={password_length}")

    while len(password) <= 28284270:
        n_letters = password[start:start+length]
        password = password + n_letters[::-1]
        start +=1
        length+=1
    index = 60+ 100000000000000 - 99999998250185
    print(index)
    password[14142135:28284271][::-1]
    print(password[14142135:28284271][::-1][1749874:1749882])

    #pskfjjscdpskfdgj
    #dpskfjjscdpskfdg

    print(len(password))

def solve4(text):
    seed = text.splitlines()[0].split(": ")[1]
    password_start = int(text.splitlines()[1].split(": ")[1])
    password_length = int(text.splitlines()[2].split(": ")[1])

    start = 0
    length = 1
    password = seed
    print(f"seed={seed}, password_start={password_start}, password_length={password_length}")

    while len(password) <= 28284270:
        n_letters = password[start:start+length]
        password = password + n_letters[::-1]
        start +=1
        length+=1
    index = 1449 + 100000000000000 - 99999998250188
    print(index)
    password[14142135:28284271][::-1]
    print(password[14142135:28284271][::-1][1751260:1751276])

    #pskfjjscdpskfdgj
    #dpskfjjscdpskfdg
    #cdpskfjjscdpskfd
    #psgcdpskfjjscdps

    print(len(password))




def solve2(text):
    n = 2
    start=0
    end=0
    password_start = 8
    password_end=8

    while password_start < 100000000000000:
        start = n-1
        end = start*2
        password_start = password_start + n-1
        password_end = password_end + n
        print(f"step={n}, start={start}, end={end}, password_start={password_start}, password_end={password_end}")
        n+= 1
        print(n)



if __name__ == "__main__":
    folder = Path(__file__).parent
    sample = (folder / "sample.txt").read_text()
    test_data = (folder / "test.txt").read_text()

    expected_part1 = "dceacbed"
    expected_part2 = None

    sample_result = solve(sample)
    if expected_part1 is not None:
        assert sample_result == expected_part1, f"Expected {expected_part1}, got {sample_result}"
    print(f"Part 1 sample: {sample_result}")
    print(f"Part 1 answer: {solve(test_data)}")

    sample_result2 = solve3(sample)
    #if expected_part2 is not None:
        #assert sample_result2 == expected_part2, f"Expected {expected_part2}, got {sample_result2}"
    #print(f"Part 2 sample: {sample_result2}")
    #print(f"Part 2 answer: {solve2(test_data)}")
    print(f"Part 2 answer: {solve4(test_data)}")
