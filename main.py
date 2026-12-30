import os
import sys


def count_fields(line):
    if 34 not in line:
        return line.count(44) + 1
    fields = 1
    in_quotes = False
    i = 0
    n = len(line)
    while i < n:
        c = line[i]
        if c == 34:  # double-quote
            if in_quotes and i + 1 < n and line[i + 1] == 34:
                i += 2
                continue
            in_quotes = not in_quotes
        elif c == 44 and not in_quotes:  # comma outside quotes
            fields += 1
        i += 1
    return fields


def main():
    names = os.listdir("/input")
    name = names[0]
    with open(os.path.join("/input", name), "rb") as f:
        data = f.read()
    lines = data.split(b"\n")
    if lines and lines[-1] == b"":
        lines.pop()
    out = "\n".join(str(count_fields(line)) for line in lines)
    if out:
        out += "\n"
    stem = name[:-3] if name.endswith(".in") else name
    os.makedirs("/output", exist_ok=True)
    with open(os.path.join("/output", stem + ".out"), "w", encoding="ascii", newline="\n") as f:
        f.write(out)


if __name__ == "__main__":
    main()
