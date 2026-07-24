import numpy as np
from numba import njit

@njit
def throw():
    """Generates a random throw of the javelin ~ U(0,1)"""
    result = np.random.rand()
    return result

@njit
def game_single():
    """Simulation of a single game following the optimal rules for A to maximize its win probability given that B knows if A's first throw
    is above the threshold set by Nash's equilibrium"""

    #First throw
    A1 = throw()
    B1 = throw()

    #In the interval [0, 7/12], A always rethrows
    first_threshold_A1 = 7/12
    #In the interval (7/12, 1], A does not rethrow
    second_threshold_A1 = (np.sqrt(5)-1)/2
    #Given that A's first throw is above (np.sqrt(5)-1)/2, B only rethrows if its first throw is below this number
    threshold_B1 = 0.5*(second_threshold_A1**2 + 1)

    if A1 < first_threshold_A1:
        #A rethrows, B knows A will rethrow
        A_final = throw()
        #B rethrows if its first throw is below 0.5
        if B1 < 0.5:
            B_final = throw()
        else:
            B_final = B1

    elif A1 < second_threshold_A1:
        #A keeps its throw, B thinks A will rethrow
        A_final = A1
        #B rethrows if its first throw is below 0.5, believing A will also rethrow
        if B1 < 0.5:
            B_final = throw()
        else:
            B_final = B1

    else:
        #A keeps its throw, B knows A will keep its throw
        A_final = A1
        #B rethrows if its first throw is below threshold_B1
        if B1 < threshold_B1:
            B_final = throw()
        else:
            B_final = B1
    
    #A wins if its final score is bigger than B's score
    if A_final > B_final:
        win_A = 1

    #If there is a draw the game is repeated
    elif A_final == B_final:
        return game_single()

    else:
        win_A = 0
    
    return win_A

def large_sim(n_games, seed):
    """Runs a large number of games to obtain A's probability of win"""
    #fixed seed for reproducibility
    np.random.seed(seed)
    #initialize array to store outcomes of games
    game_outcome = np.zeros(n_games)
    #loop to simulate large number of games
    for i in range(n_games):
        game_outcome[i] = game_single()
    #probability of win of A
    prob_A = game_outcome.mean()

    return prob_A

Probability_of_winning_A = large_sim(100000000, 42)

print(f'Java-lin\'s probability of winning is : {Probability_of_winning_A:.10f}')



    




