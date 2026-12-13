import os

LINE = (
    "I gave my AI coworker one job; by lunch it had 47 sub-agents, "
    "a daily standup, and opinions about my calendar."
)


def main():
    # One job in, a whole org chart out.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
