"""Resuelve ecuaciones cuadráticas completando el cuadrado.

Ejecuta el archivo y escribe una ecuación como ``2x^2-3x+1=0``.
El programa la normaliza a la forma ``ax^2+bx+c=0`` con fracciones exactas,
expone los pasos para completar el cuadrado y muestra las soluciones.
"""
from __future__ import annotations

import re
from dataclasses import dataclass
from fractions import Fraction
from math import isqrt
from typing import List, Sequence


@dataclass
class Solution:
    exact: str
    numeric: complex


def format_fraction(value: Fraction) -> str:
    return str(value.numerator) if value.denominator == 1 else f"{value.numerator}/{value.denominator}"


def format_equation(a: Fraction, b: Fraction, c: Fraction) -> str:
    parts: List[str] = []
    if a:
        parts.append(_format_term(a, "x^2", leading=True))
    if b:
        parts.append(_format_term(b, "x" if abs(b) != 1 else "x", leading=not parts))
    if c or not parts:
        parts.append(_format_term(c, "", leading=not parts))
    return " ".join(parts)


def _format_term(coefficient: Fraction, suffix: str, leading: bool) -> str:
    sign = "" if (leading and coefficient >= 0) else ("-" if coefficient < 0 else "+")
    abs_coeff = abs(coefficient)
    if suffix and abs_coeff == 1:
        number = "" if not isinstance(abs_coeff, Fraction) else ""
    else:
        number = format_fraction(abs_coeff)
    return f"{sign}{number}{suffix}"


def parse_equation(raw: str) -> tuple[Fraction, Fraction, Fraction]:
    if "=" not in raw:
        raise ValueError("La ecuación debe contener un signo '='.")
    left, right = raw.split("=", 1)
    a_left, b_left, c_left = _parse_expression(left)
    a_right, b_right, c_right = _parse_expression(right)
    return a_left - a_right, b_left - b_right, c_left - c_right


def _parse_expression(expr: str) -> tuple[Fraction, Fraction, Fraction]:
    cleaned = expr.replace(" ", "")
    if not cleaned:
        raise ValueError("Expresión vacía.")
    if cleaned[0] not in "+-":
        cleaned = "+" + cleaned
    terms = re.findall(r"[+-][^+-]+", cleaned)
    a = b = c = Fraction(0)
    for term in terms:
        sign = -1 if term.startswith("-") else 1
        body = term[1:]
        if "x^2" in body:
            coefficient = _parse_coefficient(body.replace("x^2", ""))
            a += sign * coefficient
        elif "x" in body:
            coefficient = _parse_coefficient(body.replace("x", ""))
            b += sign * coefficient
        else:
            coefficient = _parse_coefficient(body)
            c += sign * coefficient
    return a, b, c


def _parse_coefficient(raw: str) -> Fraction:
    if raw in ("", "+"):
        return Fraction(1)
    if raw == "-":
        return Fraction(-1)
    return Fraction(raw)


def sqrt_fraction(value: Fraction) -> tuple[Fraction, bool]:
    if value < 0:
        raise ValueError("El valor debe ser no negativo para sqrt_fraction.")
    num_root = isqrt(value.numerator)
    den_root = isqrt(value.denominator)
    if num_root * num_root == value.numerator and den_root * den_root == value.denominator:
        return Fraction(num_root, den_root), True
    return Fraction(num_root, den_root), False


def complete_square(a: Fraction, b: Fraction, c: Fraction) -> tuple[List[str], List[Solution]]:
    steps: List[str] = []
    if a == 0:
        steps.append(f"Ecuación reducida: {format_equation(a, b, c)} = 0")
        if b == 0:
            if c == 0:
                steps.append("0 = 0, hay infinitas soluciones.")
            else:
                steps.append("No hay solución: la ecuación es inconsistente.")
            return steps, []
        root = Fraction(-c, b)
        steps.append(f"Ecuación lineal: {format_fraction(b)}x + {format_fraction(c)} = 0")
        steps.append(f"x = -c/b = {format_fraction(-c)}/{format_fraction(b)} = {format_fraction(root)}")
        return steps, [Solution(format_fraction(root), complex(root))]

    standard = f"{format_equation(a, b, c)} = 0"
    steps.append(f"Ecuación en forma estándar: {standard}")
    div_a = Fraction(1, 1) / a
    steps.append(
        "Dividimos toda la ecuación por a para normalizar el coeficiente de x^2: "
        f"x^2 + {format_fraction(b * div_a)}x + {format_fraction(c * div_a)} = 0"
    )
    steps.append(f"Movemos el término constante al otro lado: x^2 + {format_fraction(b * div_a)}x = {format_fraction(-c * div_a)}")
    half = Fraction(b, 2 * a)
    half_squared = half * half
    steps.append(
        f"Calculamos (b/2a)^2 = ({format_fraction(b)}/(2*{format_fraction(a)}))^2 = {format_fraction(half_squared)}"
    )
    rhs = -c * div_a + half_squared
    steps.append(f"Sumamos {format_fraction(half_squared)} a ambos lados: x^2 + {format_fraction(b * div_a)}x + {format_fraction(half_squared)} = {format_fraction(rhs)}")
    steps.append(f"Factorizamos: (x + {format_fraction(half)})^2 = {format_fraction(rhs)}")

    discriminant = b * b - 4 * a * c
    denom_square = Fraction(4 * a * a, 1)
    steps.append(f"Reconocemos que el segundo miembro es Δ/(4a^2), donde Δ = {format_fraction(discriminant)} y 4a^2 = {format_fraction(denom_square)}")
    steps.append(f"Entonces (x + {format_fraction(half)})^2 = Δ/(4a^2) = {format_fraction(discriminant)}/{format_fraction(denom_square)}")

    denom = Fraction(2 * a, 1)
    base = Fraction(-b, 2 * a)

    solutions: List[Solution] = []
    if discriminant == 0:
        steps.append(f"Como Δ = 0, ambas raíces son iguales: x = {-b}/(2*{format_fraction(a)}) = {format_fraction(base)}")
        solutions.append(Solution(format_fraction(base), complex(base)))
        return steps, solutions

    if discriminant > 0:
        sqrt_val, perfect = sqrt_fraction(discriminant)
        if perfect:
            steps.append(f"Δ es positivo y cuadrado perfecto: sqrt(Δ) = {format_fraction(sqrt_val)}")
            sol_plus = base + sqrt_val / denom
            sol_minus = base - sqrt_val / denom
            steps.append(
                f"x = {-b} ± {format_fraction(sqrt_val)} / (2*{format_fraction(a)}) => {format_fraction(sol_minus)}, {format_fraction(sol_plus)}"
            )
            solutions.extend(
                [Solution(format_fraction(sol_minus), complex(sol_minus)), Solution(format_fraction(sol_plus), complex(sol_plus))]
            )
        else:
            steps.append(f"Δ es positivo pero no cuadrado perfecto. Dejamos la raíz indicada: sqrt(Δ) = sqrt({format_fraction(discriminant)})")
            exact_base = format_fraction(base)
            radical = f"sqrt({format_fraction(discriminant)})"
            solutions.extend(
                [
                    Solution(f"{exact_base} - {radical}/{format_fraction(denom)}", complex(base - sqrt(discriminant) / denom)),
                    Solution(f"{exact_base} + {radical}/{format_fraction(denom)}", complex(base + sqrt(discriminant) / denom)),
                ]
            )
            steps.append(
                f"x = {-b}/(2*{format_fraction(a)}) ± sqrt(Δ)/(2*{format_fraction(a)}) = {solutions[0].exact} y {solutions[1].exact}"
            )
    else:
        abs_disc = -discriminant
        sqrt_val, perfect = sqrt_fraction(abs_disc)
        radical = format_fraction(sqrt_val) if perfect else f"sqrt({format_fraction(abs_disc)})"
        steps.append(
            f"Δ es negativo, las raíces son complejas. sqrt(|Δ|) = {radical}, luego sqrt(Δ) = {radical}i"
        )
        exact_base = format_fraction(base)
        imag_denom = format_fraction(denom)
        solutions.extend(
            [
                Solution(f"{exact_base} - {radical}i/{imag_denom}", complex(base, -float(sqrt(abs_disc)) / float(denom))),
                Solution(f"{exact_base} + {radical}i/{imag_denom}", complex(base, float(sqrt(abs_disc)) / float(denom))),
            ]
        )
        steps.append(
            f"x = {exact_base} ± (sqrt(|Δ|) i)/(2a) => {solutions[0].exact} y {solutions[1].exact}"
        )

    return steps, solutions


def sqrt(value: Fraction) -> float:
    return (value.numerator / value.denominator) ** 0.5


def solve_equation(raw: str) -> tuple[List[str], List[Solution]]:
    a, b, c = parse_equation(raw)
    return complete_square(a, b, c)


def _print_steps(steps: Sequence[str], solutions: Sequence[Solution]) -> None:
    for step in steps:
        print("- " + step)
    if solutions:
        print("Soluciones exactas:")
        for sol in solutions:
            print(f"  x = {sol.exact}")
        print("Aproximaciones numéricas:")
        for sol in solutions:
            print(f"  x ≈ {sol.numeric:.6g}")


def main() -> None:
    print("Resuelve ax^2+bx+c=0 completando el cuadrado (acepta fracciones como 3/2x^2)")
    user_input = input("Ingresa la ecuación: ")
    steps, solutions = solve_equation(user_input)
    _print_steps(steps, solutions)


if __name__ == "__main__":
    main()
