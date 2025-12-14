from fractions import Fraction

import pytest

from quadratic_solver import parse_equation, complete_square, solve_equation


def test_parse_equation_integer_coefficients():
    a, b, c = parse_equation("2x^2-3x+1=0")
    assert (a, b, c) == (Fraction(2), Fraction(-3), Fraction(1))


def test_parse_equation_fractional_coefficients():
    a, b, c = parse_equation("3/2x^2+1/3x-2=5")
    assert (a, b, c) == (Fraction(3, 2), Fraction(1, 3), Fraction(-7))


def test_complete_square_positive_discriminant():
    steps, solutions = solve_equation("x^2-5x+6=0")
    roots = sorted(round(sol.numeric.real, 6) for sol in solutions)
    assert roots == [2.0, 3.0]
    assert any("sqrt(Δ)" in step for step in steps)


def test_complete_square_linear_equation():
    steps, solutions = solve_equation("3x-6=0")
    assert "Ecuación lineal" in steps[1]
    assert solutions[0].exact == "2"


def test_complete_square_complex_roots():
    _, solutions = solve_equation("x^2+4x+13=0")
    assert pytest.approx(solutions[0].numeric.real) == -2
    assert pytest.approx(abs(solutions[0].numeric.imag)) == 3
