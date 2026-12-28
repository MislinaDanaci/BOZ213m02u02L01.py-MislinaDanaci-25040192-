digits = [
    "1111110",  # 0
    "0110000",  # 1
    "1101101",  # 2
    "1111001",  # 3
    "0110011",  # 4
    "1011011",  # 5
    "1011111",  # 6
    "1110000",  # 7
    "1111111",  # 8
    "1111011",  # 9
]

# Her segment (a, b, c, d, e, f, g) icin 5 satir x 3 sutun ASCII kalibi
SEGMENTS = {
    "a": [
        "###",
        "   ",
        "   ",
        "   ",
        "   ",
    ],
    "b": [
        "  #",
        "  #",
        "  #",
        "   ",
        "   ",
    ],
    "c": [
        "   ",
        "   ",
        "  #",
        "  #",
        "  #",
    ],
    "d": [
        "   ",
        "   ",
        "   ",
        "   ",
        "###",
    ],
    "e": [
        "   ",
        "   ",
        "#  ",
        "#  ",
        "#  ",
    ],
    "f": [
        "#  ",
        "#  ",
        "#  ",
        "   ",
        "   ",
    ],
    "g": [
        "   ",
        "   ",
        "###",
        "   ",
        "   ",
    ],
}

SEGMENT_ORDER = ["a", "b", "c", "d", "e", "f", "g"]


def render_digit(digit_char: str) -> list[str]:
    pattern = digits[int(digit_char)]
    rows = ["   ", "   ", "   ", "   ", "   "]

    for bit, seg_name in zip(pattern, SEGMENT_ORDER):
        if bit == "1":
            seg_rows = SEGMENTS[seg_name]
            for r in range(5):
                merged = ""
                for c in range(3):
                    merged += "#" if (rows[r][c] == "#" or seg_rows[r][c] == "#") else " "
                rows[r] = merged
    return rows


def print_number(num: int) -> None:
    if num < 0:
        raise ValueError("Negatif olmayan bir tamsayi girin.")

    num_str = str(num)
    rendered_digits = [render_digit(ch) for ch in num_str]

    for r in range(5):
        line = " ".join(d[r] for d in rendered_digits)
        print(line)


if __name__ == "__main__":
    print_number(int(input("Enter the number you wish to display: ")))
