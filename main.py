import os

# Defend Your Weirdest Food Combo in One Line — one line, under 200 chars.
# Pairing: salty instant noodles (Indomie) dunked in sweet iced tea.
# Defense: hot-spicy vs cold-sweet temperature/flavor collision.
LINE = (
    "I dunk salty Indomie noodles in sweet iced tea: the hot-spicy-cold-sweet "
    "collision turns a 30-cent snack into a dare you actually win."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
