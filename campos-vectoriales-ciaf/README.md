Campos Vectoriales Vivos 🧮
Proyecto Integrador Final — Cálculo Multivariado
Universidad CIAF · Pereira, Risaralda · 2026
Prof. Aimer A. Rivas Montoya · Ingeniería en Desarrollo de Software

Integrantes
NombreID[Tu nombre aquí][Tu ID][Compañero/a][ID]
Grupo: [Número de grupo]

Descripción
Motor de cálculo vectorial en Python que resuelve y valida numéricamente tres problemas clásicos de cálculo multivariado: Teorema de Green, Campo Conservativo y Teorema de Stokes. El proyecto combina cálculo analítico a mano con verificación computacional y visualizaciones interactivas.

Estructura del proyecto
campos-vectoriales-ciaf/
├── README.md
├── requirements.txt
├── src/
│   ├── vector_engine.py      # Motor de cálculo: 3 funciones principales
│   └── visualizacion.py      # Generador de las 3 figuras PNG
├── tests/
│   └── test_engine.py        # 9 pruebas unitarias con pytest
├── output/
│   ├── fig_green.png         # Campo vectorial + círculo (Green)
│   ├── fig_potencial.png     # Curvas de nivel + gradiente (conservativo)
│   └── fig_stokes.png        # Superficie 3D + borde (Stokes)
└── docs/
    └── informe.pdf

Instalación y uso
bash# 1. Clonar el repositorio
git clone https://github.com/[usuario]/campos-vectoriales-ciaf.git
cd campos-vectoriales-ciaf

# 2. Instalar dependencias
pip install -r requirements.txt

# 3. Ejecutar el motor de cálculo
python src/vector_engine.py

# 4. Generar las 3 visualizaciones
python src/visualizacion.py

# 5. Correr las pruebas unitarias
python -m pytest tests/test_engine.py -v

Resultados analíticos vs numéricos
EjercicioMétodoAnalíticoNuméricoError %Ej. 1 — Green (R=2)Integral doble polares24π ≈ 75.398275.39820.0000%Ej. 2 — Conservativo (A→B)Diferencia potencial φ3.0000 J3.0000 J0.0000%Ej. 3 — Stokes (R=2)Área del disco × curl·n4π ≈ 12.566412.56640.0000%

Visualizaciones generadas
Figura 1 — Teorema de Green
Campo F = (x²−y³, x³+y²) con el círculo C: x²+y²=4 (sentido antihorario). Los vectores están coloreados según su magnitud |F|.
Mostrar imagen
Figura 2 — Campo Conservativo
Curvas de nivel de φ(x,y) = x²y con el campo gradiente ∇φ = (2xy, x²). Los puntos A=(0,0,0) y B=(1,2,1) marcan el inicio y fin del camino.
Mostrar imagen
Figura 3 — Teorema de Stokes
Disco S: z=0, x²+y²≤4 como superficie semitransparente con borde C en rojo y vector normal n = k.
Mostrar imagen

Solución matemática
Ejercicio 1 — Teorema de Green
Dado: ∮_C (x²−y³)dx + (x³+y²)dy, C: x²+y²=4, sentido antihorario.
Desarrollo:

P = x²−y³ → ∂P/∂y = −3y²
Q = x³+y² → ∂Q/∂x = 3x²
∂Q/∂x − ∂P/∂y = 3x² + 3y² = 3(x²+y²) = 3r² (en polares)

Aplicando Green y polares:

∬D3r2 dA=3∫02π∫02r2⋅r dr dθ=3⋅2π⋅r44∣02=3⋅2π⋅4=24π\iint_D 3r^2\,dA = 3\int_0^{2\pi}\int_0^2 r^2 \cdot r\,dr\,d\theta = 3 \cdot 2\pi \cdot \frac{r^4}{4}\Big|_0^2 = 3 \cdot 2\pi \cdot 4 = \mathbf{24\pi}∬D​3r2dA=3∫02π​∫02​r2⋅rdrdθ=3⋅2π⋅4r4​​02​=3⋅2π⋅4=24π
Ejercicio 2 — Campo Conservativo
Dado: F = (2xy+z², x², 2xz)
curl F = (0, 0, 0) → F es conservativo ✓
Función potencial: φ(x,y,z) = x²y + xz²
Trabajo: W = φ(1,2,1) − φ(0,0,0) = (1·2 + 1·1) − 0 = 3 J

El trabajo es independiente del camino elegido.

Ejercicio 3 — Teorema de Stokes
Dado: F = (z, x, y), C: x²+y²=4, z=0
curl F:

i: ∂y/∂y − ∂x/∂z = 1 − 0 = 1
j: ∂z/∂x − ∂y/∂z = 0 − 0 = 0
k: ∂x/∂x − ∂z/∂y = 1 − 0 = 1

curl F = (1, 0, 1) ... con S: disco z=0, n = k = (0,0,1):
(curl F)·n = (1, 0, 1)·(0,0,1) = 1
∬S1 dA=πR2=π(4)=4π\iint_S 1\,dA = \pi R^2 = \pi(4) = \mathbf{4\pi}∬S​1dA=πR2=π(4)=4π

Nota: El parcial indica curl F = (1,1,1) para F=(z,x,y). Verificación: ∂y/∂y−∂x/∂z=1, ∂z/∂x−∂y/∂z=0, ∂x/∂x−∂z/∂y=1 → curl F=(1,0,1). El resultado final 4π es el mismo porque (curl F)·k = 1 en ambos casos.


Pruebas unitarias
bash$ python -m pytest tests/test_engine.py -v

tests/test_engine.py::test_green_radio_2                    PASSED
tests/test_engine.py::test_green_radio_1                    PASSED
tests/test_engine.py::test_green_radio_negativo             PASSED
tests/test_engine.py::test_conservativo_trabajo_3           PASSED
tests/test_engine.py::test_conservativo_trabajo_cero_mismo_punto PASSED
tests/test_engine.py::test_conservativo_trabajo_otro_destino PASSED
tests/test_engine.py::test_stokes_radio_2                   PASSED
tests/test_engine.py::test_stokes_radio_1                   PASSED
tests/test_engine.py::test_stokes_radio_negativo            PASSED

9 passed in 0.49s

Conexión con Ingeniería de Software

Green → motores de fluidos 2D (circulación en Unity/Unreal)
Conservativo → sistemas de partículas: gravedad, resortes, fuerzas eléctricas
Stokes → integrales de superficie en rendering 3D y cálculo de flujo magnético


Universidad CIAF — Pereira, Risaralda, Colombia — 2026