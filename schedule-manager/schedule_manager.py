from pathlib import Path

SCHEDULE_PATH = Path(__file__).parent / '일정.txt'


def is_leap(year):
    return year % 4 == 0 and year % 100 != 0 or year % 400 == 0


def year_last_day(year, month):
    last_day = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
    if is_leap(year):
        last_day[1] = 29
    return last_day[month - 1]


def total_day(year, month, day):
    """1년 1월 1일부터 지난 날짜 수를 구한다."""
    y = year - 1
    total = y * 365 + y // 4 - y // 100 + y // 400
    for m in range(1, month):
        total += year_last_day(year, m)
    return total + day


def week(year, month, day):
    """요일을 구한다. (0: 일요일 ~ 6: 토요일)"""
    return total_day(year, month, day) % 7


def load_schedule():
    """일정을 {(연, 월, 일): 내용} 형태로 불러온다."""
    schedule = {}
    try:
        with open(SCHEDULE_PATH, 'r', encoding='utf-8') as file:
            for line in file:
                line = line.strip()
                if not line:
                    continue
                try:
                    date, title = line.split(':', 1)
                    year, month, day = map(int, date.split('-'))
                except ValueError:
                    # 그대로 진행하면 저장할 때 이 줄이 사라지므로 중단한다.
                    raise SystemExit(f'일정.txt의 형식이 잘못되었습니다(ex. 2023-05-17:공부): {line}')
                schedule[(year, month, day)] = title
    except FileNotFoundError:
        print('일정 파일이 없어 새로 만듭니다.')
    return schedule


def save_schedule(schedule):
    with open(SCHEDULE_PATH, 'w', encoding='utf-8') as file:
        for (year, month, day), title in sorted(schedule.items()):
            file.write(f'{year:04d}-{month:02d}-{day:02d}:{title}\n')


def month_schedule(schedule, year, month):
    """해당 달의 일정만 {일: 내용} 형태로 날짜순으로 돌려준다."""
    return {d: title for (y, m, d), title in sorted(schedule.items()) if (y, m) == (year, month)}


def input_year_month():
    while True:
        try:
            year, month = map(int, input('달력을 출력할 연도와 달을 입력하세요(ex. 2023.5): ').split('.'))
        except ValueError:
            print('2023.5와 같은 형식으로 입력해주세요.')
            continue
        if year >= 1 and 1 <= month <= 12:
            return year, month
        print('올바른 연도와 달을 입력해주세요.')


def input_day(message, last_day):
    while True:
        try:
            day = int(input(message))
        except ValueError:
            print('숫자를 입력해주세요.')
            continue
        if 1 <= day <= last_day:
            return day
        print(f'1 ~ {last_day} 사이의 날짜를 입력해주세요.')


def edit_schedule(schedule, year, month):
    last_day = year_last_day(year, month)
    while True:
        n = input('일정을 추가(1), 변경(2), 제거(3), 종료(0) 중 선택해주십시오.(일정을 먼저 확인해 주세요): ').strip()
        if n == '0':
            break
        elif n == '1':
            key = (year, month, input_day('날짜를 입력하세요(ex. 17): ', last_day))
            if key in schedule:
                print('이미 일정이 있습니다. 변경(2)을 선택해주세요.')
                continue
            schedule[key] = input('일정을 입력하세요: ')
            print('일정이 입력되었습니다.')
        elif n == '2':
            key = (year, month, input_day('수정할 일정의 날짜를 선택하세요(ex. 17): ', last_day))
            if key not in schedule:
                print('해당 날짜에 일정이 없습니다.')
                continue
            schedule[key] = input('일정을 입력하세요: ')
            print('일정이 수정되었습니다.')
        elif n == '3':
            key = (year, month, input_day('제거할 일정의 날짜를 선택하세요(ex. 17): ', last_day))
            if key not in schedule:
                print('해당 날짜에 일정이 없습니다.')
                continue
            del schedule[key]
            print('일정이 제거되었습니다.')
        else:
            print('0 ~ 3 중에서 선택해주세요.')


def print_calendar(year, month, days):
    last_day = year_last_day(year, month)

    print('-' * 28)
    print(f'{" " * 9}{year}년 {month}월')
    print('-' * 28)
    print('  일  월  화  수  목  금  토 ')
    print('-' * 28)

    print('    ' * week(year, month, 1), end='')
    for day in range(1, last_day + 1):
        print(f'{day:>3}', end='*' if day in days else ' ')
        if week(year, month, day) == 6 and day != last_day:
            print()

    print('\n' + '-' * 28)

    print('[일정]은 *표시입니다.')
    for day, title in days.items():
        print(f'{day}일: {title}')


def main():
    year, month = input_year_month()
    schedule = load_schedule()
    print(f'초기 일정: {month_schedule(schedule, year, month)}')

    edit_schedule(schedule, year, month)
    save_schedule(schedule)

    print_calendar(year, month, month_schedule(schedule, year, month))


if __name__ == '__main__':
    main()
