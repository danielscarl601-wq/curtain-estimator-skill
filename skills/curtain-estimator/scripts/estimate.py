"""Single-window, single-layer wide fabric estimate. All lengths in metres."""
import json
import sys
from decimal import Decimal, ROUND_HALF_UP


def number(value, minimum=Decimal("0.000001")):
    if type(value) not in (int, float, Decimal):
        raise ValueError("Expected a JSON number")
    n = Decimal(str(value))
    if not n.is_finite() or not minimum <= n <= 100000 or n.as_tuple().exponent < -6:
        raise ValueError(f"Expected {minimum} to 100000 with up to six decimal places")
    return n


def estimate(data):
    required = {"width_m", "height_m", "usable_height_m", "fullness",
                "extra_width_m", "extra_height_m"}
    if not isinstance(data, dict) or required - data.keys() or data.keys() - required - {"fee"}:
        raise ValueError("Missing or unsupported fields. See SKILL.md")
    width = number(data["width_m"])
    height = number(data["height_m"]) + number(data["extra_height_m"], 0)
    if height > number(data["usable_height_m"]):
        raise ValueError("Required height exceeds usable fabric height")
    flat = width * number(data["fullness"], 1)
    fabric = flat + number(data["extra_width_m"], 0)
    result = {"flat_m": str(flat), "fabric_m": str(fabric),
              "required_height_m": str(height), "fee": None}
    if "fee" in data:
        fee = data["fee"]
        if not isinstance(fee, dict) or set(fee) != {"basis", "rate", "currency"}:
            raise ValueError("Provide basis, rate and currency together")
        units = {"track_m": width, "fabric_m": fabric, "window": Decimal(1)}
        basis, currency = fee["basis"], fee["currency"]
        if not isinstance(basis, str) or basis not in units:
            raise ValueError("Unsupported billing basis")
        if not isinstance(currency, str) or len(currency) != 3 or not (
                currency.isascii() and currency.isalpha() and currency.isupper()):
            raise ValueError("Use a three-letter uppercase currency code")
        total = units[basis] * number(fee["rate"], 0)
        result["fee"] = {"basis": basis, "quantity": str(units[basis]),
                         "currency": currency,
                         "amount": str(total.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP))}
    return result


if __name__ == "__main__":
    try:
        print(json.dumps(estimate(json.load(sys.stdin, parse_float=Decimal))))
    except (ValueError, ArithmeticError) as error:
        sys.exit(str(error))
