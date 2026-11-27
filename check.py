def fib(delta):
    x = 0
    y = 1
    total_way = []
    total_way.append(x)
    for i in range(delta):
        y_old = y
        y = x + y
        x = y_old
        total_way.append(x)
    return {"x" : x , "y" : y , "array":total_way}


def check_fibonacci():
    assert fib(0)["x"] == 0, f"Ошибка на 0: вернулось {fib(0)["x"]}"
    assert fib(1)["x"] == 1, f"Ошибка на 1: вернулось {fib(1)["x"]}"
    assert fib(2)["x"] == 1, f"Ошибка на 2: вернулось {fib(2)["x"]}"
    assert fib(5)["x"] == 5, f"Ошибка на 5: вернулось {fib(5)["x"]}"
    assert fib(10)["x"] == 55, f"Ошибка на 10: вернулось {fib(10)["x"]}"

    print("Все проверки успешно пройдены!")


if __name__ == "__main__":
    check_fibonacci()