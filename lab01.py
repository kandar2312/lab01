# Вход:  commands: list[str] - команды "N", "S", "E", "W" (может быть пустым)
# Выход: tuple[int, int] - позиция (x, y)
# Структура: две переменные x и y для позиции, if/elif для 4 команд.
# Алгоритм:
#   1. x = 0, y = 0.
#   2. Перебрать команды в цикле.
#   3. N/S меняют y на +1/-1, E/W меняют x на +1/-1.
#   4. Вернуть (x, y).

def final_position(commands):
    x = 0
    y = 0
    for command in commands:
        if command == "N":
            y += 1
        elif command == "S":
            y -= 1
        elif command == "E":
            x += 1
        elif command == "W":
            x -= 1
    return (x,y)

x, y =(final_position(["N", "E", "E", "S"]))
print("x=",x, ", y=",y)
x,y = (final_position([]))
print("x=",x, ", y=",y)
x,y= (final_position(["S", "S", "W", "N"]))
print("x=",x, ", y=",y)