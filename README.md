# Resolvedor de ecuaciones cuadráticas

Script en Python 3 que pide una ecuación cuadrática en texto (ej.: `2x^2-3x+1=0`, `x^2-5x+6=0`, `3/2x^2+1/3x-2=5`), la convierte a la forma canónica `ax^2+bx+c=0` conservando fracciones exactas y la resuelve completando el cuadrado, mostrando los pasos algebraicos.

## Uso rápido
```bash
python3 quadratic_solver.py
Ingresa la ecuación: 2x^2-3x+1=0
```

Salida abreviada:
```
- Ecuación en forma estándar: 2x^2 -3x +1 = 0
- Dividimos toda la ecuación por a para normalizar el coeficiente de x^2: x^2 + -3/2x + 1/2 = 0
- Movemos el término constante al otro lado: x^2 + -3/2x = -1/2
- Calculamos (b/2a)^2 = (-3)/(2*2)^2 = 9/16
- Sumamos 9/16 a ambos lados: x^2 + -3/2x + 9/16 = 1/16
- Factorizamos: (x + -3/4)^2 = 1/16
- Reconocemos que el segundo miembro es Δ/(4a^2), donde Δ = 1 y 4a^2 = 16
- Entonces (x + -3/4)^2 = Δ/(4a^2) = 1/16
- Δ es positivo y cuadrado perfecto: sqrt(Δ) = 1
- x = 3 ± 1 / (2*2) => 1/2, 1
Soluciones exactas:
  x = 1/2
  x = 1
Aproximaciones numéricas:
  x ≈ 0.5
  x ≈ 1
```

## Casos cubiertos
- Coeficientes enteros o fraccionarios.
- Caso lineal (`a = 0`) e identificación de ecuación imposible o identidad.
- Discriminante negativo con raíces complejas.

## Tests
Ejecuta las pruebas básicas con:
```bash
python -m pytest
```
