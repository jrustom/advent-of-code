import sys

input = """[9] [bksp] [*9] [/2] [*5] [oct] [1->9] [0->2] [3]"""

# Extract buttons into their categories (can help lower possibilities)
buttons = {
    "normal": [],
    "multiplication": [],
    "division": [],
    "replacement": [], # (each element is a tuple)
    "octal": False,
    "backspace": False
}


for button in input.split(" "):
    button = button.strip("[]")

    if button == "bksp":
        buttons["backspace"] = True
    elif button == "oct":
        buttons["octal"] = True
    else:
        if len(button) == 1: # Normal button
            buttons["normal"].append(button)
        elif len(button) == 2: # division or multiplication
            if button[0] == '*':
                buttons["multiplication"].append(button[1])
            elif button[0] == '/':
                buttons["division"].append(button[1])
            else:
                raise ValueError("Should not be here")
        elif len(button) == 4 and button[1:3] == "->": # replacement
            buttons["replacement"].append((button[0], button[3]))
        else:
            raise ValueError("Should not be here")

possible_numbers = set()


# this will be a tree so we can do it through recursion
def apply_button_part1(current_num: str, buttons_applied: int):
    if buttons_applied == 3:
        possible_numbers.add(int(current_num))
        return
    
    # Apply all possible buttons
    for val in buttons["normal"]:
        apply_button_part1(current_num + val, buttons_applied + 1)

    for old, new in buttons["replacement"]:
        new_num = current_num.replace(old, new)
        apply_button_part1(new_num, buttons_applied + 1)
    
    if current_num != "0":
        for val in buttons["multiplication"]:
            apply_button_part1(str(int(current_num) * int(val)), buttons_applied + 1)
        for val in buttons["division"]:
            apply_button_part1(str(int(current_num) // int(val)), buttons_applied + 1)
        if buttons["octal"]:
            apply_button_part1(format(int(current_num), "o"), buttons_applied + 1)
        if buttons["backspace"]:
            if len(current_num) == 1:
                apply_button_part1("0", buttons_applied + 1)
            else:
                apply_button_part1(current_num[:-1], buttons_applied + 1)


# the loop ends when we no longer call apply_button
def apply_button_part2(current_num: str): 
    # Apply all possible buttons
    if len(current_num) < 4:
        for val in buttons["normal"]:
            new_num = current_num + val
            if int(new_num) in possible_numbers:
                continue
            possible_numbers.add(int(new_num))
            apply_button_part2(new_num)

    for old, new in buttons["replacement"]:
        new_num = current_num.replace(old, new)
        if int(new_num) in possible_numbers:
            continue
        possible_numbers.add(int(new_num))
        apply_button_part2(new_num)
    
    if current_num != "0":
        for val in buttons["multiplication"]:
            new_num = str(int(current_num) * int(val))
            if len(new_num) > 4 or int(new_num) in possible_numbers:
                continue
            possible_numbers.add(int(new_num))
            apply_button_part2(new_num)
        for val in buttons["division"]:
            new_num = str(int(current_num) // int(val))
            if int(new_num) in possible_numbers:
                continue
            possible_numbers.add(int(new_num))
            apply_button_part2(new_num)
        if buttons["octal"]:
            new_num = format(int(current_num), "o")
            if len(new_num) > 4 or int(new_num) in possible_numbers:
                return
            possible_numbers.add(int(new_num))
            apply_button_part2(new_num)
        if buttons["backspace"]:
            if len(current_num) == 1:
                new_num = "0"
            else:
                new_num = current_num[:-1]
            if int(new_num) in possible_numbers:
                return
            possible_numbers.add(int(new_num))
            apply_button_part2(new_num)


sys.setrecursionlimit(10000)

# Try all initial buttons
if len(sys.argv) > 1 and sys.argv[1] == "true":
    apply_button_part2("0")
else:
    apply_button_part1("0", 0)

# print(possible_numbers)
print(sum(possible_numbers))
