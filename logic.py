from decimal import Decimal, Context


def calculate(expression):
    text = expression.replace("×", "*").replace("÷", "/")
    pos = 0

    def peek():
        return text[pos] if pos < len(text) else ""

    def take():
        nonlocal pos
        char = peek()
        pos += 1
        return char

    def number():
        if peek() == "-":
            take()
            return -number()
        digits = ""
        while peek() and peek() in "0123456789.":
            digits += take()
        value = Decimal(digits)
        while peek() == "%":
            take()
            value /= 100
        return value

    def term():
        value = number()
        while peek() in ("*", "/"):
            if take() == "*":
                value *= number()
            else:
                divisor = number()
                if divisor == 0:
                    raise ZeroDivisionError
                value /= divisor
        return value

    def total():
        value = term()
        while peek() in ("+", "-"):
            if take() == "+":
                value += term()
            else:
                value -= term()
        return value

    try:
        result = total()
        if pos < len(text):
            return "Error"
        result = Context(prec=12).create_decimal(result)
        if result == 0:
            return "0"
        answer = format(result, "f")
        if "." in answer:
            answer = answer.rstrip("0").rstrip(".")
        return answer
    except ZeroDivisionError:
        return "Can't divide by 0"
    except (ArithmeticError, RecursionError):
        return "Error"
