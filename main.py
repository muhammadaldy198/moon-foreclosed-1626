import os

# Front page for the final trading day: the moon dream is repossessed.
HEADLINE = "Crypto Ends; Moon Foreclosed, Last Trader Finally Touches Grass"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(HEADLINE)


if __name__ == "__main__":
    main()
