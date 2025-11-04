# Files: 9.1 - 9.3
import os

def emails_semicolon():
    fname = input("File with emails (one per line): ")
    with open(fname, "r") as f:
        emails = [line.strip() for line in f if line.strip()]
    print(";".join(emails))

def temps_convert():
    src = "temps.txt"
    dst = "ftemps.txt"
    if not os.path.exists(src):
        print(f"{src} not found")
        return
    with open(src) as f, open(dst, "w") as out:
        for line in f:
            try:
                c = float(line.strip())
                out.write(f"{(c * 9/5) + 32}\n")
            except:
                out.write("NaN\n")
    print(f"Wrote {dst}")

def char_frequency():
    fname = input("File to analyze: ")
    from collections import Counter
    with open(fname, "r", encoding="utf-8", errors="ignore") as f:
        cnt = Counter(f.read())
    for ch, num in cnt.most_common():
        print(repr(ch), num)

if __name__ == "__main__":
    print("1)Emails 2)Temps 3)Char freq")
    c = input("Choose 1-3: ").strip()
    if c == "1": emails_semicolon()
    elif c == "2": temps_convert()
    else: char_frequency()
