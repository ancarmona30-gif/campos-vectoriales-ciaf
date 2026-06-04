"""
test_engine.py
Pruebas unitarias para vector_engine.py
Universidad CIAF — Cálculo Multivariado 2026
"""
 
import sys
import os
import numpy as np
import pytest
 
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))
from vector_engine import green_circulo, campo_conservativo, stokes_circulo
 
 
# ── Ejercicio 1: Green ──────────────────────────────────────
 
def test_green_radio_2():
    """El resultado para R=2 debe ser 24π con error < 0.01"""
    resultado = green_circulo(2.0)
    assert abs(resultado - 24 * np.pi) < 0.01, \
        f"Esperado 24π={24*np.pi:.4f}, obtenido {resultado:.4f}"
 
def test_green_radio_1():
    """Para R=1, el resultado debe ser (3π/2)·1⁴ = 3π/2"""
    resultado = green_circulo(1.0)
    esperado = 3 * np.pi / 2
    assert abs(resultado - esperado) < 0.01, \
        f"Esperado {esperado:.4f}, obtenido {resultado:.4f}"
 
def test_green_radio_negativo():
    """Debe lanzar ValueError para radio negativo"""
    with pytest.raises(ValueError):
        green_circulo(-1.0)
 
 
# ── Ejercicio 2: Campo conservativo ────────────────────────
 
def test_conservativo_trabajo_3():
    """W de (0,0,0) a (1,2,1) debe ser exactamente 3 J"""
    W = campo_conservativo((0, 0, 0), (1, 2, 1))
    assert abs(W - 3.0) < 1e-10, f"Esperado 3.0 J, obtenido {W}"
 
def test_conservativo_trabajo_cero_mismo_punto():
    """W de A a A debe ser 0 (independencia del camino)"""
    W = campo_conservativo((1, 1, 1), (1, 1, 1))
    assert W == 0.0, f"Esperado 0.0, obtenido {W}"
 
def test_conservativo_trabajo_otro_destino():
    """φ(2,1,0) - φ(0,0,0) = 4 + 0 = 4"""
    W = campo_conservativo((0, 0, 0), (2, 1, 0))
    assert abs(W - 4.0) < 1e-10, f"Esperado 4.0, obtenido {W}"
 
 
# ── Ejercicio 3: Stokes ─────────────────────────────────────
 
def test_stokes_radio_2():
    """Resultado para R=2 debe ser 4π con error < 0.01"""
    resultado = stokes_circulo(2.0)
    assert abs(resultado - 4 * np.pi) < 0.01, \
        f"Esperado 4π={4*np.pi:.4f}, obtenido {resultado:.4f}"
 
def test_stokes_radio_1():
    """Para R=1, debe ser π"""
    resultado = stokes_circulo(1.0)
    assert abs(resultado - np.pi) < 0.01, \
        f"Esperado π={np.pi:.4f}, obtenido {resultado:.4f}"
 
def test_stokes_radio_negativo():
    """Debe lanzar ValueError para radio negativo"""
    with pytest.raises(ValueError):
        stokes_circulo(-2.0)