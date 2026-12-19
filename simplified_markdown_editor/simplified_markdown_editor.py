FORMATTERS = [
    "plain",
    "bold",
    "italic",
    "header",
    "link",
    "inline-code",
    "ordered-list",
    "unordered-list",
    "new-line",
]
SPECIAL_COMMANDS = ["!help", "!done"]


def print_help():
    print(f"Available formatters: {' '.join(FORMATTERS)}")
    print(f"Special commands: {' '.join(SPECIAL_COMMANDS)}")


def format_header():
    while True:
        level_str = input("Level: ")
        if level_str.isdigit() and 1 <= int(level_str) <= 6:
            level = int(level_str)
            break
        print("The level should be within the range of 1 to 6")
    text = input("Text: ")
    return f"{'#' * level} {text}\n"


def format_link():
    label = input("Label: ")
    url = input("URL: ")
    return f"[{label}]({url})"


def format_list(ordered):
    while True:
        raw = input("Number of rows: ")
        try:
            rows = int(raw)
            if rows > 0:
                break
        except ValueError:
            pass
        print("The number of rows should be greater than zero")

    lines = []
    for i in range(1, rows + 1):
        row_text = input(f"Row #{i}: ")
        prefix = f"{i}. " if ordered else "* "
        lines.append(f"{prefix}{row_text}\n")
    return "".join(lines)


result = ""

while True:
    choice = input("Choose a formatter: ")
    if choice == "!help":
        print_help()
        continue
    if choice == "!done":
        with open("output.md", "w", encoding="utf-8") as file:
            file.write(result)
        break
    if choice not in FORMATTERS:
        print("Unknown formatting type or command")
        continue

    if choice == "plain":
        result += input("Text: ")
    elif choice == "bold":
        result += f"**{input('Text: ')}**"
    elif choice == "italic":
        result += f"*{input('Text: ')}*"
    elif choice == "inline-code":
        result += f"`{input('Text: ')}`"
    elif choice == "header":
        result += format_header()
    elif choice == "link":
        result += format_link()
    elif choice == "new-line":
        result += "\n"
    elif choice == "ordered-list":
        result += format_list(ordered=True)
    elif choice == "unordered-list":
        result += format_list(ordered=False)

    print(result)