# модуль для привітання з користувачем


def greet(name: str) -> None:
    print(f"Hello, {name}")


def greet_guests(guests: list[str]) -> None:
    for guest in guests:
        print(f"Hello, {guest}")


if __name__ == "__main__":
    greet("Zhenya")
    greet("Alex")
