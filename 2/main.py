from typing import Callable, Iterable, Iterator

def generator_numbers(text: str) -> Iterator[float]:
    def is_number_token(token: str) -> bool:
        if not token:
            return False
        if token.isdigit():
            return True
        parts = token.split(".")
        if len(parts) == 2 and parts[0].isdigit() and parts[1].isdigit():
            return True
        return False

    for token in text.split():
        if is_number_token(token):
            yield float(token)


def sum_profit(text: str, func: Callable[[str], Iterable[float]]) -> float:
    return sum(func(text))


if __name__ == "__main__":
    text = (
        "Загальний дохід працівника складається з декількох частин: "
        "1000.01 як основний дохід, доповнений додатковими надходженнями "
        "27.45 і 324.00 доларів."
    )
    total_income = sum_profit(text, generator_numbers)
    print(f"Загальний дохід: {total_income}")


