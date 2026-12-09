"""Compare midpoint quadrature with the exact normalized sinc integrals."""

from math import pi, sin


def sinc(x):
    return sin(pi * x) / (pi * x) if x else 1.0


def integrate(power, extent=100, step=0.005):
    # The integrand is even. Sample at the midpoint of each interval.
    count = round(extent / step)
    width = extent / count
    return 2 * width * sum(sinc((index + 0.5) * width) ** power for index in range(count))


if __name__ == "__main__":
    for power, exact in [(2, 1), (4, 2 / 3)]:
        approximation = integrate(power)
        print(f"sinc^{power}: numerical {approximation:.9f}, exact {exact:.9f}")
        assert abs(approximation - exact) < (0.002 if power == 2 else 1e-6)
