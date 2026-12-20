# Interest Calculator

A tiny Python script that calculates simple and compound interest.

## Usage

```
python3 interest.py
```

Enter the principal, annual rate (%) and number of years. Example:

```
Principal: 1000
Annual rate (%): 5
Years: 2
Simple interest:   100.00 (total 1100.00)
Compound interest: 104.94 (total 1104.94, monthly)
```

## Bash version

```
./simple-interest.sh
```

Prompts for principal, rate of interest and time period, then prints the simple interest and total.

## Formulas

- Simple: `P * r * t`
- Compound: `P * (1 + r/n)^(n*t) - P` (n = 12, monthly)

No dependencies, just Python 3.

## License

Apache License 2.0. See [LICENSE](LICENSE).

## Code of Conduct

See [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md).

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md).
