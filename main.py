import os

ENTRY = (
    "I ate the last Christmas cookie to destroy the evidence before Santa's audit; "
    "the crumbs on my sweater are Exhibit A."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
