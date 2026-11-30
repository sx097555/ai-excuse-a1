import os

EXCUSE = "I outsourced the work to a sub-agent, who outsourced it to another sub-agent, who is currently negotiating an extension with a fourth one."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(EXCUSE)

if __name__ == "__main__":
    main()
