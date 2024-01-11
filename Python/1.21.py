#1.21

lines = []

try:
    while True:
        lines.append(input())
except EOFError:
    # Reached end of input
    reversed_lines = reversed(lines)
    for reversed_line in reversed_lines:
        print(reversed_line)