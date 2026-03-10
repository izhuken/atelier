def excel_like_formatter(number: int | float) -> str:
    if not isinstance(number, (int, float)):
        return number

    if isinstance(number, float) and not number.is_integer():
        formatted_integer = f"{int(number):,}".replace(",", " ")
        return f"{formatted_integer}.{str(number).split('.')[1]}"

    return f"{int(number):,}".replace(",", " ")
