import numpy as np
import matplotlib.pyplot as plt
from numba import njit

@njit
def long_jump(threshold):
    """Simulates an attemp to score by a single robot. The robot advances and when its position is >= to the threshold jumps"""

    position = 0
    while position < threshold:
        advance = np.random.rand()
        position += advance

    if position >= 1:
        score = 0
    else:
        jump = np.random.rand()
        score = position + jump

    return score

@njit
def single_game(threshold_A, threshold_B):
    """Simulates a single game where each robot chooses its threshold to jump"""

    score_A = long_jump(threshold_A)
    score_B = long_jump(threshold_B)

    if score_A > score_B:
        win_A = 1
    elif score_A == score_B:
        if score_A == 0:
            return 1 if np.random.rand() < 0.5 else 0
        else:
            return single_game(threshold_A, threshold_B)
    else:
        win_A = 0

    return win_A 

@njit
def large_sim(n_games, seed, threshold_A, threshold_B):
    """Runs a large number of games to obtain A's probability of win"""
    # Fixed seed for reproducibility
    np.random.seed(seed)
    #initialize variable to store outcomes of games
    wins_A = 0
    # Loop to simulate large number of games
    for i in range(n_games):
        wins_A += single_game(threshold_A, threshold_B)
    # Probability of win of A
    prob_A = wins_A/n_games

    return prob_A

seed = 42
n_games = 100000
n_thresholds = 20
threshold_array = np.linspace(0,1,n_thresholds)
np.random.seed(seed)
win_array = np.zeros((n_thresholds, n_thresholds))
for i, threshold_A in enumerate(threshold_array):
    for j, threshold_B in enumerate(threshold_array):
        win_A = large_sim(n_games, seed, threshold_A, threshold_B)
        win_array[i][j] = win_A


fig, ax = plt.subplots(figsize=(8,6))

# Generar la malla de coordenadas exacta correspondiente a los indices del array
Y_coords = threshold_array  # Corresponden al índice 'i' (filas) -> Eje Y visualmente suele invertirse en matplotlib pero imshow maneja esto. 
                            # Para pcolormesh o colorbar precisa:
X_coords, Y_coords = np.meshgrid(threshold_array, threshold_array)

# Usamos shading='auto' para que cada celda se centre exactamente sobre el valor del array
im = ax.pcolormesh(X_coords, Y_coords, win_array.T, cmap='viridis', edgecolors='k') 
# Nota: A veces es necesario .T (transpose) si los índices de fila/columna no coinciden con la orientación visual deseada.
# En numpy estándar para imshow/pcolor: 
# row index = i -> Eje Y vertical
# col index = j -> Eje X horizontal
win_array_T = win_array.T # No es necesario transposear SIempre que se use meshgrid('xy') y los índices sean fila,col directo, pero pcolormesh espera (x,y) grid.

im = ax.pcolormesh(X_coords, Y_coords, win_array, cmap='viridis', shading='auto') 

ax.set_xlabel(r'$x_B$') # Eje X
ax.set_ylabel(r'$x_A$')  # Eje Y
plt.title(f'Probability of win (A) vs Thresholds')

# Añadir leyenda etiquetada
cbar = plt.colorbar(im, ax=ax)
cbar.set_label('P(Victory)', rotation=270) # Rotar el texto verticalmente si es necesario por espacio

fig.tight_layout()
plt.show()

#######OPTIMAL PLAY#######
def optimal_play(n_games, seed, threshold_A_lb, threshold_A_ub, leng):

    threshold_B = 0
    threshold_A = 0.5
    threshold_A_array = np.linspace(threshold_A_lb, threshold_A_ub, leng)
    step = threshold_A_array[1] - threshold_A_array[0]
    historical = set()
    while True:
        if np.abs(threshold_A - threshold_B) <= step or threshold_A in historical:
            break
        historical.add(threshold_A)
        threshold_B = threshold_A
        win_A_array = np.zeros(leng)
        for i, threshold_A_it in enumerate(threshold_A_array):
            win_A = large_sim(n_games, seed, threshold_A_it, threshold_B)
            win_A_array[i] = win_A

        idx_A = np.argmax(win_A_array)
        threshold_A = threshold_A_array[idx_A]
        print(threshold_A)

    return (threshold_A + threshold_B) / 2

x_a = optimal_play(100000, 42, 0.3, 0.5, 1000)
print(x_a)
