import random
from pathlib import Path

import pandas as pd

CSV_PATH = Path(__file__).parent / 'lotto.CSV'
MAX_GAMES = 5


def load_winning_numbers():
    """역대 1등 번호(6개)만 불러온다. 회차와 보너스 번호는 제외한다."""
    csv_lotto = pd.read_csv(CSV_PATH, encoding='cp949')
    return [sorted(nums) for nums in csv_lotto.iloc[:, 1:7].values.tolist()]


def make_lotto(lotto_list):
    """역대 1등 번호와 겹치지 않는 번호 6개를 만든다."""
    while True:
        lotto = sorted(random.sample(range(1, 46), 6))
        if lotto not in lotto_list:
            return lotto


def input_count(message, maximum):
    while True:
        try:
            count = int(input(message))
        except ValueError:
            print('숫자를 입력해주세요.')
            continue
        if 0 <= count <= maximum:
            return count
        print(f'0 ~ {maximum} 사이의 숫자를 입력해주세요.')


def input_numbers():
    while True:
        try:
            nums = list(map(int, input('1 ~ 45번까지 6개의 번호를 적어주세요(ex. 23 14 5 10 43 35): ').split()))
        except ValueError:
            print('숫자만 입력해주세요.')
            continue
        if len(nums) != 6 or len(set(nums)) != 6:
            print('서로 다른 번호 6개를 입력해주세요.')
        elif min(nums) < 1 or max(nums) > 45:
            print('1 ~ 45 사이의 번호를 입력해주세요.')
        else:
            return nums


def buy_lotto(lotto_list):
    """수동과 자동을 합쳐 최대 5개의 로또를 구매한다."""
    games = []

    manual = input_count(f'수동으로 할 개수를 선택하세요.(최대 {MAX_GAMES}개): ', MAX_GAMES)
    for _ in range(manual):
        nums = input_numbers()
        games.append(nums)
        print(nums)

    remain = MAX_GAMES - manual
    if remain > 0:
        auto = input_count(f'자동으로 할 개수를 선택하세요.(최대 {remain}개): ', remain)
        for _ in range(auto):
            lotto = make_lotto(lotto_list)
            games.append(lotto)
            print(lotto)

    return games


def check_result(winning, bonus, nums):
    """당첨 번호와 비교해 등수를 문자열로 돌려준다."""
    count = len(set(winning) & set(nums))
    if count == 6:
        return '1등 당첨입니다~!!!'
    if count == 5 and bonus in nums:
        return '2등 당첨입니다~!!!'
    if count == 5:
        return '3등 당첨입니다~!!!'
    if count == 4:
        return '4등 당첨입니다~!!!'
    if count == 3:
        return '5등 당첨입니다~!!!'
    return '낙첨입니다.'


def main():
    lotto_list = load_winning_numbers()

    print(f'1등 예상 번호 조합은 {make_lotto(lotto_list)}입니다.')

    games = buy_lotto(lotto_list)

    winning = make_lotto(lotto_list)
    bonus = random.choice([n for n in range(1, 46) if n not in winning])
    print(f'1등 번호는 {winning}, 보너스 번호는 {bonus}입니다.')

    for nums in games:
        print(f'{nums} {check_result(winning, bonus, nums)}')


if __name__ == '__main__':
    main()
