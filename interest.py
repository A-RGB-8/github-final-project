"""Simple and compound interest calculator."""


def simple_interest(principal, rate, years):
    """Interest earned = principal * rate% * years."""
    return principal * rate / 100 * years


def compound_interest(principal, rate, years, times_per_year=12):
    """Interest earned with compounding (default: monthly)."""
    total = principal * (1 + rate / 100 / times_per_year) ** (times_per_year * years)
    return total - principal


if __name__ == "__main__":
    try:
        p = float(input("Principal: "))
        r = float(input("Annual rate (%): "))
        t = float(input("Years: "))
    except ValueError:
        raise SystemExit("Error: please enter numbers only.")
    if p < 0 or r < 0 or t < 0:
        raise SystemExit("Error: values cannot be negative.")

    simple = simple_interest(p, r, t)
    compound = compound_interest(p, r, t)
    print(f"Simple interest:   {simple:.2f} (total {p + simple:.2f})")
    print(f"Compound interest: {compound:.2f} (total {p + compound:.2f}, monthly)")
