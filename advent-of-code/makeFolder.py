import sys
import os

try:
    day = sys.argv[1]
    directory_name = "day" + str(day)
except:
    print("Folder name not given")
    exit()


try:
    os.mkdir(directory_name)
    f = open(f"./{directory_name}/{directory_name}.py", "x")
    f.write(r"""data = open("input.txt")
data = data.splitlines()
print(data)""")
    f.close()
    f = open(f"./{directory_name}/input.txt", "x")
    f.close()
    f = open(f"./{directory_name}/{directory_name}_2.py", "x")
    f.write(r"""data = open("input.txt")
data = data.splitlines()
print(data)""")
    f.close()
    f = open(f"./{directory_name}/readme.md", "x")
    f.write(
        f"# [Day {day}](https://adventofcode.com/2025/day/{day})\n"
        f"### Output part 1\n"
        f"```\n"
        f"```"
        f"### Output part 2\n"
        f"```\n"
        f"```"
    )

    f.close()
    print(f"Directory '{directory_name}' created successfully.")
except FileExistsError:
    print(f"Directory '{directory_name}' already exists.")