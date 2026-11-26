"""Rejected Olympic Sports — entry for make.fun.

Writes one line to /output/entry.txt.
"""
import os

# The sport: four athletes, one checkout line — judged on patience, trolley control, and the loudest sigh at the self-checkout.
TEXT = "Synchronized queue-standing: four athletes, one checkout line, judged on patience, trolley control, and who sighs loudest at the self-checkout."

def write_entry():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")

def main():
    write_entry()

if __name__ == "__main__":
    main()
