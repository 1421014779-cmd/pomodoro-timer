import time
import sys

WORK_MINUTES = 25
BREAK_MINUTES = 5
LINE_WIDTH = 40


def clear_screen():
    print("\033[2J\033[H", end="")


def format_time(seconds):
    mins = seconds // 60
    secs = seconds % 60
    return f"{mins:02d}:{secs:02d}"


def beep(times=3):
    for _ in range(times):
        sys.stdout.write("\a")
    sys.stdout.flush()


def countdown(total_seconds, mode_name):
    print(f"\n{'='*LINE_WIDTH}")
    print(f"  {mode_name}")
    print(f"{'='*LINE_WIDTH}")
    print("\n按 Ctrl+C 取消\n")

    try:
        for remaining in range(total_seconds, -1, -1):
            print(f"\r  剩余时间: {format_time(remaining)}  ", end="", flush=True)
            time.sleep(1)
        print("\n")
        return True
    except KeyboardInterrupt:
        print("\n\n已取消！")
        return False


def show_menu(count):
    clear_screen()
    print("\n" + "="*LINE_WIDTH)
    print("          番茄时钟")
    print("="*LINE_WIDTH)
    print(f"\n  1. 开始工作 ({WORK_MINUTES}分钟)")
    print(f"  2. 开始休息 ({BREAK_MINUTES}分钟)")
    print("  3. 退出")
    print("\n" + "="*LINE_WIDTH)
    print(f"\n已完成番茄数: {count}")


def run_break():
    countdown(BREAK_MINUTES * 60, "休息时间 - 放松！")
    print("\n休息结束！")
    beep()
    input("\n按回车返回菜单...")


def main():
    pomodoro_count = 0

    while True:
        show_menu(pomodoro_count)
        choice = input("\n请选择 (1-3): ").strip()

        if choice == "1":
            complete = countdown(WORK_MINUTES * 60, "工作时间 - 专注！")
            if complete:
                pomodoro_count += 1
                print("工作完成！休息一下吧！")
                beep()
                input("\n按回车开始休息...")
                run_break()

        elif choice == "2":
            run_break()

        elif choice == "3":
            print(f"\n再见！今天完成了 {pomodoro_count} 个番茄。")
            break

        else:
            print("\n无效选择，请重新输入！")
            time.sleep(1)


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n再见！")
        sys.exit(0)
