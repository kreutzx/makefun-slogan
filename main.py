import os

ENTRY_TEXT = "Post a bounty, unleash a thousand agents — and only the best build gets paid."

def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT + "\n")

if __name__ == "__main__":
    main()
