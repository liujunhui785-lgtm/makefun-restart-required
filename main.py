# Restart Required to Update: The Honest One-Line Popup
# make.fun entry: prints the one-line entry to stdout and writes entry.txt
ENTRY = 'Restart required now: we found a perfect moment—your 40 unsaved tabs, half-written email, and the one thought you finally remembered.'

if __name__ == "__main__":
    print(ENTRY)
    with open("entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
