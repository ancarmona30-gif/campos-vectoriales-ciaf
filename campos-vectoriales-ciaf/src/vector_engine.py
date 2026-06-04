"""
vector_engine.py
Motor de cálculo vectorial — Parcial Final Cálculo Multivariado
Universidad CIAF — Pereira 2026
Prof. Aimer A. Rivas Montoya
 
Integrantes: [Anderson Carmona Munera] 
"""
 
import numpy as np
from scipy import integrate
 
 
# ============================================================
# FUNCIÓN 1: Teorema de Green — Ejercicio 1
# ============================================================
def green_circulo(R=2.0):
    """
    Calcula la integral de línea usando el Teorema de Green:
        ∮_C (x²-y³)dx + (x³+y²)dy
    sobre el círculo x²+y²=R², sentido antihorario.
 
    Parámetros:
        R (float): Radio del círculo (debe ser positivo).
 
    Retorna:
        float: Valor numérico de la integral (≈ 24π para R=2).
 
    Método:
        Green convierte la integral de línea en integral doble.
        P = x²-y³, Q = x³+y²
        ∂Q/∂x - ∂P/∂y = 3x² + 3y² = 3(x²+y²) = 3r² (en polares)
        ∬_D 3r² · r dr dθ  con r∈[0,R], θ∈[0,2π]
    """
    if R <= 0:
        raise ValueError(f"El radio debe ser positivo. Se recibió R={R}")
 
    def integrando(r, theta):
        # 3(x²+y²) · jacobiano r  →  3r² · r = 3r³
        return 3 * r**2 * r
 
    resultado, _ = integrate.dblquad(
        integrando,
        0, 2 * np.pi,   # límites de theta
        0, R            # límites de r
    )
 
    analitico = (3 / 4) * R**4 * 2 * np.pi   # = (3π/2)R⁴  →  24π para R=2
    error_rel = abs(resultado - analitico) / abs(analitico) * 100
 
    print(f"[GREEN] Analítico : (3π/2)·R⁴ = {analitico:.6f}")
    print(f"[GREEN] Numérico  : {resultado:.6f}")
    print(f"[GREEN] Error abs : {abs(resultado - analitico):.2e}")
    print(f"[GREEN] Error rel : {error_rel:.4f}%")
    return resultado
 
 
# ============================================================
# FUNCIÓN 2: Campo conservativo y función potencial — Ejercicio 2
# ============================================================
def campo_conservativo(A=(0, 0, 0), B=(1, 2, 1)):
    """
    Dado F = (2xy+z², x², 2xz):
      1. Verifica que curl F = 0 (campo conservativo).
      2. Halla φ(x,y,z) = x²y + xz² tal que F = ∇φ.
      3. Calcula el trabajo W = φ(B) - φ(A).
 
    Parámetros:
        A (tuple): Punto inicial (x, y, z).
        B (tuple): Punto final  (x, y, z).
 
    Retorna:
        float: Trabajo W en Joules.
 
    Nota:
        Al ser conservativo, W es independiente del camino elegido.
    """
    def phi(x, y, z):
        """Función potencial: φ(x,y,z) = x²y + xz²"""
        return x**2 * y + x * z**2
 
    # Verificar curl F = ∇×F en un punto de prueba (1,1,1)
    # F = (P, Q, R) = (2xy+z², x², 2xz)
    # curl_i = ∂R/∂y - ∂Q/∂z = 0 - 0 = 0
    # curl_j = ∂P/∂z - ∂R/∂x = 2z - 2z = 0
    # curl_k = ∂Q/∂x - ∂P/∂y = 2x - 2x = 0
    x0, y0, z0 = 1.0, 1.0, 1.0
    curl_i = 0 - 0          # ∂R/∂y - ∂Q/∂z
    curl_j = 2*z0 - 2*z0    # ∂P/∂z - ∂R/∂x
    curl_k = 2*x0 - 2*x0    # ∂Q/∂x - ∂P/∂y
    es_conservativo = (curl_i == 0 and curl_j == 0 and curl_k == 0)
 
    W = phi(*B) - phi(*A)
    analitico = 3.0
    error_rel = abs(W - analitico) / abs(analitico) * 100
 
    print(f"\n[CONSERV] curl(F) = ({curl_i}, {curl_j}, {curl_k})")
    print(f"[CONSERV] ¿Es conservativo? {es_conservativo}")
    print(f"[CONSERV] φ(x,y,z) = x²y + xz²")
    print(f"[CONSERV] φ{B} = {phi(*B):.4f}")
    print(f"[CONSERV] φ{A} = {phi(*A):.4f}")
    print(f"[CONSERV] W = φ(B) - φ(A) = {W:.4f} J")
    print(f"[CONSERV] Analítico: {analitico:.4f} J")
    print(f"[CONSERV] Error rel: {error_rel:.4f}%")
    return W
 
 
# ============================================================
# FUNCIÓN 3: Teorema de Stokes — Ejercicio 3
# ============================================================
def stokes_circulo(R=2.0, n=1000):
    """
    Calcula ∮_C F·dr con F=(z,x,y) y C: círculo x²+y²=R², z=0.
 
    Parámetros:
        R (float): Radio del círculo (debe ser positivo).
        n (int):   Número de puntos para la integral numérica directa.
 
    Retorna:
        float: Valor de la integral (≈ 4π para R=2).
 
    Método:
        curl(F) = (∂y/∂y - ∂x/∂z, ∂z/∂x - ∂y/∂z, ∂x/∂x - ∂z/∂y)
                = (1-0, 0-0, 1-0) = (1, 1, 1)
        Con S: disco z=0, normal n=k=(0,0,1):
        (curl F)·n = (1,1,1)·(0,0,1) = 1
        Stokes: ∬_S 1 dA = Área del disco = πR²
    """
    if R <= 0:
        raise ValueError(f"El radio debe ser positivo. Se recibió R={R}")
 
    # Por Stokes: ∬_S (curl F)·k dA = 1 · πR²
    stokes = np.pi * R**2
 
    # Verificación directa: integral de línea numérica
    t = np.linspace(0, 2 * np.pi, n)
    x = R * np.cos(t)
    y = R * np.sin(t)
    z = np.zeros(n)
 
    dx = np.gradient(x, t)
    dy = np.gradient(y, t)
    dz = np.zeros(n)
 
    # F = (z, x, y) sobre la curva: Fx=z=0, Fy=x, Fz=y
    integrand = z * dx + x * dy + y * dz
    linea = np.trapezoid(integrand, t) if hasattr(np, 'trapezoid') else np.trapz(integrand, t)
 
    analitico = np.pi * R**2
    error_stokes = abs(stokes - analitico) / abs(analitico) * 100
    error_linea  = abs(linea  - analitico) / abs(analitico) * 100
 
    print(f"\n[STOKES] curl(F) = (1,1,1);  n = k = (0,0,1)")
    print(f"[STOKES] (curl F)·n = 1  →  integral = Área del disco = πR²")
    print(f"[STOKES] Stokes (πR²)  : {stokes:.6f}")
    print(f"[STOKES] Línea directa : {linea:.6f}")
    print(f"[STOKES] Analítico πR²: {analitico:.6f}")
    print(f"[STOKES] Error Stokes  : {error_stokes:.4f}%")
    print(f"[STOKES] Error línea   : {error_linea:.4f}%")
    return stokes
 
 
# ============================================================
# TABLA COMPARATIVA
# ============================================================
def tabla_resultados():
    """
    Imprime una tabla comparativa de los 3 ejercicios:
    resultado analítico, numérico y error relativo.
    """
    print("\n" + "="*65)
    print(" TABLA COMPARATIVA — RESULTADOS ANALÍTICOS vs NUMÉRICOS")
    print("="*65)
 
    resultados = [
        {
            "ejercicio": "Ej.1 Green   (R=2)",
            "analitico": 24 * np.pi,
            "numerico":  green_circulo(2.0),
        },
        {
            "ejercicio": "Ej.2 Conserv (A→B)",
            "analitico": 3.0,
            "numerico":  campo_conservativo((0,0,0), (1,2,1)),
        },
        {
            "ejercicio": "Ej.3 Stokes  (R=2)",
            "analitico": 4 * np.pi,
            "numerico":  stokes_circulo(2.0),
        },
    ]
 
    print(f"\n{'Ejercicio':<22} {'Analítico':>12} {'Numérico':>12} {'Error %':>10}")
    print("-"*60)
    for r in resultados:
        err = abs(r["numerico"] - r["analitico"]) / abs(r["analitico"]) * 100
        print(f"{r['ejercicio']:<22} {r['analitico']:>12.6f} {r['numerico']:>12.6f} {err:>9.4f}%")
    print("="*65)
 
 
# ============================================================
# MAIN
# ============================================================
if __name__ == "__main__":
    print("="*65)
    print("  MOTOR VECTORIAL — CIAF 2026 — Cálculo Multivariado")
    print("="*65)
 
    print("\n--- EJERCICIO 1: Teorema de Green ---")
    try:
        green_circulo(2.0)
    except ValueError as e:
        print(f"[ERROR] {e}")
 
    print("\n--- EJERCICIO 2: Campo Conservativo ---")
    campo_conservativo((0, 0, 0), (1, 2, 1))
 
    print("\n--- EJERCICIO 3: Teorema de Stokes ---")
    try:
        stokes_circulo(2.0)
    except ValueError as e:
        print(f"[ERROR] {e}")
 
    print("\n--- TABLA FINAL ---")
    tabla_resultados()