import matplotlib.pyplot as plt
import matplotlib.animation as animation
import numpy as np
# Parámetros de la escena
ancho = 10
alto = 6

# Crea la figura y los ejes
fig, ax = plt.subplots(figsize=(ancho, alto))
ax.set_xlim(0, ancho)
ax.set_ylim(0, alto)
ax.axis('off')  # Oculta los ejes

# Dibuja el fondo (cielo y mar)
cielo = plt.Rectangle((0, alto/2), ancho, alto/2, color='#FFA500')  # Naranja atardecer
mar = plt.Rectangle((0, 0), ancho, alto/2, color='#1E90FF')  # Azul mar
ax.add_patch(cielo)
ax.add_patch(mar)

# Crea el sol
sol_radio = 0.8
sol = plt.Circle((ancho/2, alto-1.5), sol_radio, color='yellow', zorder=10)
ax.add_patch(sol)

# Montañas simples
montana_x = np.array([0, 2, 4, 6, 8, 10])
montana_y = np.array([alto/2, 4, alto/2+1, 3.5, alto/2+0.5, alto/2])
ax.fill_between(montana_x, montana_y, alto/2, color="#654321")

# Función de animación
def animar(frame):
    # Calcula la nueva posición del sol
    y_nueva = alto/2 + (alto/2-1.5) * np.cos(np.pi * frame / 100)
    sol.center = (ancho/2, y_nueva)
    # Cambia el color del cielo gradualmente
    color_cielo = np.array([1, 0.65 - 0.4*frame/100, 0])
    cielo.set_color(color_cielo)
    return sol, cielo

# Crea la animación
ani = animation.FuncAnimation(fig, animar, frames=100, interval=60, blit=True)

plt.show()