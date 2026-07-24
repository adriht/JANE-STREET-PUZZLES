import numpy as np
from numba import njit
import matplotlib.pyplot as plt

@njit
def flag_polar():
    """Generates the cartesian coordinates of the flag. The position is random"""
    theta = 2*np.pi*np.random.rand()
    f = np.sqrt(np.random.rand())
    f_polar = np.array([f,theta])
    return f_polar
    
@njit
def polar_to_cart(polar_vector):
    """From polar to cartesian coordinates"""
    r = polar_vector[0]
    theta = polar_vector[1]
    x = r*np.cos(theta)
    y = r*np.sin(theta)
    cart_vector = np.array([x,y])
    return cart_vector

@njit
def optimal_aaron(e,f):
    """Aaron chooses its radium optimally"""
    a2 = 2*f*e - e**2
    if e >= 2*f:
        a = 0
    else:
        a = np.sqrt(a2)
    return a

@njit
def game_single(e):
    """Single game with Erin's radius e fixed"""
    # The flag is generated at a random point
    f_polar = flag_polar()
    f = f_polar[0]
    theta = f_polar[1]
    # Polar coordinates of the flag
    f_cart = polar_to_cart(f_polar)
    
    # Erin's coordinates
    e_polar = np.array([e,theta])
    e_cart = polar_to_cart(e_polar)

    # Aaron's coordinates
    a = optimal_aaron(e,f)
    a_polar = np.array([a,0])
    a_cart = polar_to_cart(a_polar)

    # Distances of each player to the flag

    # Erin's distance to the flag
    d_ef_x = f_cart[0] - e_cart[0]
    d_ef_y = f_cart[1] - e_cart[1]
    d_ef = (d_ef_x**2 + d_ef_y**2)**0.5
    
    # Aaron's distance to the flag
    d_af_x = f_cart[0] - a_cart[0]
    d_af_y = f_cart[1] - a_cart[1]
    d_af = (d_af_x**2 + d_af_y**2)**0.5

    # Return 1 if Aaron wins
    if d_ef > d_af:
        return 1  # point for Aaron
    else:
        return 0
        
@njit
def sim_e(e_single, n_sims):
    """Loop to run a large number of games with Erin's radius fixed"""
    aaron_wins = np.zeros(n_sims)
    for i in range(n_sims):
        aaron_wins[i] = game_single(e_single)
    prob_win = aaron_wins.mean()
    return prob_win


# to obtain P_A(e)
e_len = 20
e_vector = np.linspace(1e-5, 1, e_len)
random_seed = 42
p_aaron_vec = np.zeros(e_len) 
n_sims = 10000000

for idx, e in enumerate(e_vector):
    np.random.seed(random_seed)
    p_aaron_vec[idx] = sim_e(e, n_sims)

#plot to visualize P_A vs e and to bound the optimal e for the bisection
plt.figure(figsize=(7,4))
plt.plot(e_vector,p_aaron_vec, '-o')
plt.title(r'Robot Capture the Flag: $P_A(e)$ vs $e$')
plt.xlabel(r'$e$')
plt.ylabel(r'$P_A(e)$')
idx_optimal = np.argmin(p_aaron_vec)
plt.plot(e_vector[idx_optimal],p_aaron_vec[idx_optimal], 'o', color = 'red')
plt.show()

@njit
def optimal_e_bis(e0, ef, n_sims, random_seed, h=1e-1, tol=1e-10, max_iter=100):
    """Bisection to find e, the optimal Erin's radius. The bisectio is performed over the derivative of P_A, as it has 
    a minimum at optimal e"""
    # Initialization of the iteration counter
    i = 0
    # Initialization of the diff variable
    diff = 1
    # Initialization of the actualised e
    e_act = 0
    # Fixed random seed to ensure reproducibility. recalled in every execution of sim_e
    np.random.seed(random_seed)
    pe0_ph = sim_e(e0+h, n_sims)
    np.random.seed(random_seed)
    pe0_mh = sim_e(e0-h, n_sims)
    # Central point derivative for the lower bound of the interval
    dp0 = (pe0_ph - pe0_mh) / (2 * h)
    
    # Iteration to find the e that yield the minimun P_A
    while diff > tol:
        # Checks if the original interval yields the solution
        if abs(ef - e0) <= tol:
            return e0
        # Actualizes the solution e each iteration
        e_act = (ef + e0)/2
        
        np.random.seed(random_seed)
        pe_act_ph = sim_e(e_act+h, n_sims)
        np.random.seed(random_seed)
        pe_act_mh = sim_e(e_act-h, n_sims)
        # Central point derivative for e actualized
        dpact = (pe_act_ph - pe_act_mh) / (2 * h)
        # Checks in which side of e_act lays the solution and actualizes the bound of the interval
        if dpact*dp0 < 0:
            ef = e_act
            diff = abs(e_act - e0)
        else:
            e0 = e_act
            diff = abs(e_act - ef)
        i += 1
        # Stops the loop if the maximum number of iterations is surpased
        if i==max_iter:
            print("Max iters achieved.")
            return e_act

    return e_act

Erins_optimal_e = optimal_e_bis(0.4, 0.6, n_sims, random_seed, h=1e-1, tol=1e-11, max_iter=100)
Aarons_probability_victory = sim_e(Erins_optimal_e, n_sims)

print(f'Erin\'s optimal radius is : {Erins_optimal_e:.10f} and Aaron\'s probability of victory is : {Aarons_probability_victory:.10f}')