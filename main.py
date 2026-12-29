# One excuse line for a Monday morning disaster, 160 characters max.
import os

LINE = (
    "Sorry I'm late: my alarm snoozed itself, my keys are in witness "
    "protection, and Monday just served me a cease-and-desist for trying "
    "to be a person."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
