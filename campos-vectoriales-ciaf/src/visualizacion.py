"""
visualizacion.py
Visualizaciones para el Proyecto Integrador Final
Universidad CIAF — Cálculo Multivariado 2026
Prof. Aimer A. Rivas Montoya
"""
 
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D  # noqa: F401
from mpl_toolkits.mplot3d.art3d import Poly3DCollection
import os
 
OUTPUT_DIR = os.path.join(os.path.dirname(__file__), '..', 'output')
os.makedirs(OUTPUT_DIR, exist_ok=True)
 
 
# ============================================================
# FIGURA 1 — Campo vectorial + curva (Green, Ejercicio 1)
# ============================================================
def figura_green():
    """
    Grafica el campo F = (x²-y³, x³+y²) con quiver coloreado,
    superpone el círculo x²+y²=4 y marca la dirección antihoraria.
    Guarda: fig_green.png
    """
    fig, ax = plt.subplots(figsize=(7, 7))
    fig.patch.set_facecolor('#0d1117')
    ax.set_facecolor('#0d1117')
 
    # Grid para el campo vectorial
    x = np.linspace(-3, 3, 18)
    y = np.linspace(-3, 3, 18)
    X, Y = np.meshgrid(x, y)
 
    # F = (x²-y³, x³+y²)
    U = X**2 - Y**3
    V = X**3 + Y**2
    M = np.sqrt(U**2 + V**2)
    M[M == 0] = 1e-10
 
    # Quiver coloreado por magnitud
    qv = ax.quiver(X, Y, U / M, V / M, M,
                   cmap='plasma', alpha=0.75,
                   scale=22, width=0.004, pivot='mid')
 
    cb = fig.colorbar(qv, ax=ax, fraction=0.046, pad=0.04)
    cb.set_label('|F|', color='white', fontsize=11)
    cb.ax.yaxis.set_tick_params(color='white')
    plt.setp(cb.ax.yaxis.get_ticklabels(), color='white')
 
    # Círculo C: x²+y²=4
    theta = np.linspace(0, 2 * np.pi, 400)
    cx, cy = 2 * np.cos(theta), 2 * np.sin(theta)
    ax.plot(cx, cy, color='#00e5ff', lw=2.5, label='C: x²+y²=4', zorder=5)
 
    # Flecha antihoraria en el círculo
    idx = 100
    ax.annotate('', xy=(cx[idx+5], cy[idx+5]),
                xytext=(cx[idx], cy[idx]),
                arrowprops=dict(arrowstyle='->', color='#00e5ff', lw=2))
 
    # Región D sombreada
    theta_fill = np.linspace(0, 2 * np.pi, 400)
    xf = 2 * np.cos(theta_fill)
    yf = 2 * np.sin(theta_fill)
    ax.fill(xf, yf, color='#00e5ff', alpha=0.08, label='Región D')
 
    # Etiqueta D en el centro
    ax.text(0, 0, 'D', color='#00e5ff', fontsize=18,
            ha='center', va='center', fontweight='bold')
 
    # Estilo
    ax.set_xlim(-3.2, 3.2)
    ax.set_ylim(-3.2, 3.2)
    ax.set_xlabel('x', color='white', fontsize=13)
    ax.set_ylabel('y', color='white', fontsize=13)
    ax.tick_params(colors='white')
    for spine in ax.spines.values():
        spine.set_edgecolor('#444')
    ax.set_title('Ejercicio 1 — Teorema de Green\n'
                 r'$\oint_C(x^2-y^3)\,dx+(x^3+y^2)\,dy = 24\pi$',
                 color='white', fontsize=13, pad=12)
    ax.legend(loc='upper right', facecolor='#1c2333',
              labelcolor='white', fontsize=10)
 
    path = os.path.join(OUTPUT_DIR, 'fig_green.png')
    plt.savefig(path, dpi=150, bbox_inches='tight', facecolor=fig.get_facecolor())
    plt.close()
    print(f"[OK] Guardada: {path}")
    return path
 
 
# ============================================================
# FIGURA 2 — Curvas de nivel + gradiente (Conservativo, Ej. 2)
# ============================================================
def figura_potencial():
    """
    Curvas de nivel de φ(x,y)=x²y, campo gradiente ∇φ=(2xy,x²),
    puntos A=(0,0) y B=(1,2) marcados con estrellas.
    Guarda: fig_potencial.png
    """
    fig, ax = plt.subplots(figsize=(7, 6))
    fig.patch.set_facecolor('#0d1117')
    ax.set_facecolor('#0d1117')
 
    x = np.linspace(-0.1, 2.2, 300)
    y = np.linspace(-0.1, 2.5, 300)
    X, Y = np.meshgrid(x, y)
    PHI = X**2 * Y  # φ(x,y,z=0 fijo) = x²y
 
    # Curvas de nivel rellenas
    cf = ax.contourf(X, Y, PHI, levels=20, cmap='magma', alpha=0.85)
    cb = fig.colorbar(cf, ax=ax, fraction=0.046, pad=0.04)
    cb.set_label('φ(x,y) = x²y', color='white', fontsize=11)
    cb.ax.yaxis.set_tick_params(color='white')
    plt.setp(cb.ax.yaxis.get_ticklabels(), color='white')
 
    # Contornos
    ax.contour(X, Y, PHI, levels=20, colors='white', linewidths=0.4, alpha=0.4)
 
    # Campo gradiente ∇φ = (2xy, x²)
    xg = np.linspace(0.1, 2.1, 10)
    yg = np.linspace(0.1, 2.4, 10)
    XG, YG = np.meshgrid(xg, yg)
    UG = 2 * XG * YG
    VG = XG**2
    MG = np.sqrt(UG**2 + VG**2)
    MG[MG == 0] = 1e-10
    ax.quiver(XG, YG, UG / MG, VG / MG,
              color='#76ff03', alpha=0.7, scale=22,
              width=0.004, label='∇φ = (2xy, x²)')
 
    # Puntos A y B
    ax.plot(0, 0, '*', color='#ff1744', ms=16, zorder=10, label='A=(0,0,0)')
    ax.plot(1, 2, '*', color='#00e5ff', ms=16, zorder=10, label='B=(1,2,1)')
    ax.annotate('A', (0, 0), textcoords='offset points', xytext=(8, -14),
                color='#ff1744', fontsize=12, fontweight='bold')
    ax.annotate('B', (1, 2), textcoords='offset points', xytext=(8, 5),
                color='#00e5ff', fontsize=12, fontweight='bold')
 
    # Flecha A→B
    ax.annotate('', xy=(1, 2), xytext=(0, 0),
                arrowprops=dict(arrowstyle='->', color='white',
                                lw=1.5, linestyle='dashed'))
 
    ax.text(0.75, 0.9, f'W = φ(B)−φ(A) = 3 J',
            color='white', fontsize=10,
            bbox=dict(facecolor='#1c2333', alpha=0.8, edgecolor='#76ff03'))
 
    ax.set_xlim(-0.1, 2.2)
    ax.set_ylim(-0.1, 2.5)
    ax.set_xlabel('x', color='white', fontsize=13)
    ax.set_ylabel('y', color='white', fontsize=13)
    ax.tick_params(colors='white')
    for spine in ax.spines.values():
        spine.set_edgecolor('#444')
    ax.set_title('Ejercicio 2 — Campo Conservativo\n'
                 r'$\mathbf{F}=(2xy+z^2,\,x^2,\,2xz)$'
                 '   φ(x,y,z) = x²y + xz²',
                 color='white', fontsize=12, pad=12)
    ax.legend(loc='upper left', facecolor='#1c2333',
              labelcolor='white', fontsize=9)
 
    path = os.path.join(OUTPUT_DIR, 'fig_potencial.png')
    plt.savefig(path, dpi=150, bbox_inches='tight', facecolor=fig.get_facecolor())
    plt.close()
    print(f"[OK] Guardada: {path}")
    return path
 
 
# ============================================================
# FIGURA 3 — Superficie 3D + borde (Stokes, Ejercicio 3)
# ============================================================
def figura_stokes():
    """
    Disco z=0, x²+y²≤4 como superficie semitransparente,
    borde C como círculo rojo y vector normal n=k desde el centro.
    Guarda: fig_stokes.png
    """
    fig = plt.figure(figsize=(8, 7))
    fig.patch.set_facecolor('#0d1117')
    ax = fig.add_subplot(111, projection='3d')
    ax.set_facecolor('#0d1117')
 
    # Disco: superficie semitransparente
    r_vals = np.linspace(0, 2, 30)
    theta_vals = np.linspace(0, 2 * np.pi, 60)
    R_grid, T_grid = np.meshgrid(r_vals, theta_vals)
    Xd = R_grid * np.cos(T_grid)
    Yd = R_grid * np.sin(T_grid)
    Zd = np.zeros_like(Xd)
    ax.plot_surface(Xd, Yd, Zd, color='#00e5ff', alpha=0.25,
                    rstride=2, cstride=2, linewidth=0)
 
    # Borde C: círculo rojo
    theta_c = np.linspace(0, 2 * np.pi, 400)
    Xc = 2 * np.cos(theta_c)
    Yc = 2 * np.sin(theta_c)
    Zc = np.zeros_like(Xc)
    ax.plot(Xc, Yc, Zc, color='#ff1744', lw=2.5,
            label='C: x²+y²=4, z=0', zorder=5)
 
    # Flecha antihoraria en C
    idx = 60
    ax.quiver(Xc[idx], Yc[idx], 0,
              Xc[idx+5] - Xc[idx], Yc[idx+5] - Yc[idx], 0,
              color='#ff1744', length=0.4, arrow_length_ratio=0.6, lw=2)
 
    # Vector normal n = k
    ax.quiver(0, 0, 0, 0, 0, 2.2,
              color='#76ff03', lw=2.5, arrow_length_ratio=0.12,
              label='n = k')
    ax.text(0.15, 0.15, 2.4, 'n = k', color='#76ff03', fontsize=11)
 
    # Etiqueta S
    ax.text(0.8, 0.8, 0.05, 'S', color='#00e5ff', fontsize=16,
            fontweight='bold')
 
    # Resultado
    ax.text2D(0.05, 0.02,
              r'$\oint_C \mathbf{F}\cdot d\mathbf{r} = \iint_S(\nabla\times\mathbf{F})\cdot\mathbf{n}\,dS = \pi R^2 = 4\pi$',
              transform=ax.transAxes, color='white', fontsize=9,
              bbox=dict(facecolor='#1c2333', alpha=0.85, edgecolor='#76ff03'))
 
    ax.set_xlabel('x', color='white', labelpad=8)
    ax.set_ylabel('y', color='white', labelpad=8)
    ax.set_zlabel('z', color='white', labelpad=8)
    ax.tick_params(colors='white')
    ax.xaxis.pane.fill = False
    ax.yaxis.pane.fill = False
    ax.zaxis.pane.fill = False
    ax.xaxis.pane.set_edgecolor('#333')
    ax.yaxis.pane.set_edgecolor('#333')
    ax.zaxis.pane.set_edgecolor('#333')
    ax.set_title('Ejercicio 3 — Teorema de Stokes\n'
                 'F = (z, x, y)   →   curl F = (1,1,1)',
                 color='white', fontsize=12, pad=14)
    ax.legend(loc='upper left', facecolor='#1c2333',
              labelcolor='white', fontsize=9)
    ax.set_zlim(0, 2.8)
    ax.view_init(elev=25, azim=40)
 
    path = os.path.join(OUTPUT_DIR, 'fig_stokes.png')
    plt.savefig(path, dpi=150, bbox_inches='tight', facecolor=fig.get_facecolor())
    plt.close()
    print(f"[OK] Guardada: {path}")
    return path
 
 
# ============================================================
# MAIN
# ============================================================
if __name__ == "__main__":
    print("Generando visualizaciones...")
    figura_green()
    figura_potencial()
    figura_stokes()
    print("\n¡Las 3 figuras fueron generadas en output/")