from math import log
import matplotlib.pyplot as plt
from matplotlib.patches import Arc, Rectangle
import numpy as np

def generate_fibonacci_for_spiral(n):
    """Generates first n terms starting from 1, 1 (necessary for square matching)."""
    fib = [1, 1]
    while len(fib) < n:
        fib.append(fib[-1] + fib[-2])
    return fib

def draw_golden_spiral(n_terms=7):
    """Draws a Golden Spiral based on nested Fibonacci squares."""
    lengths = generate_fibonacci_for_spiral(n_terms)
    print(lengths)

    fig, ax = plt.subplots(figsize=(120, 120))
    ax.set_aspect('equal') # Keep squares square
    plt.grid(False)
    plt.title(f"Golden Spiral (Fibonacci Squares {lengths})")

    # Tracking position and origin shifts
    current_pos = np.array([0.0, 0.0])

    # Pre-defined rotations and shifts for each new square
    shifts = [
        (np.array([1, 0]), 0, 90),     # Right, Arc Top-Right
        (np.array([-1, 1]), 90, 180),     # Up, Arc Top-Left
        (np.array([-1, -1]), 180, 270), # Left, Arc Bottom-Left
        (np.array([0, -1]), 270, 360), # Down, Arc Bottom-Right
    ]

    # Draw initial square (1x1)
    L = lengths[0]
    ax.add_patch(Rectangle(current_pos, L, L, edgecolor='black', facecolor='lavender', alpha=0.5))
    ax.text(current_pos[0] + L/2,current_pos[1] + L/2, L,
            ha='center', va='center', fontsize=L, color='black')

    # Handle the unique first arc manually (draws top-left to bottom-right of first square)
    arc_origin = current_pos + np.array([L, 0])
    # ax.add_patch(Arc(arc_origin, L*2, L*2, angle=0, theta1=180, theta2=270, color='darkred', lw=2))

    # Move starting position for the loop
    current_pos += shifts[0][0] * L

    # # Loop for subsequent squares
    for i in range(1, n_terms-1):
        L = lengths[i]
        shift_vec, theta1, theta2 = shifts[i % 4]

        # Draw the Square
        ax.add_patch(Rectangle(current_pos, L, L, edgecolor='black', facecolor='lavender', alpha=0.5))
        ax.text(current_pos[0] + L/2, current_pos[1] + L/2, L,
            ha='center', va='center', fontsize=(L/(8 + len(str(L)))), color='black')
        # Determine arc origin based on movement quadrant
        direction = i % 4
        a = i
        b = i
        if direction == 1: # Moving top
            # arc_origin = current_pos + np.array([L, L]) # Top-right corner
            a = i-1
            b = i
        elif direction == 2: # Moving left
            a = i+1
            b = i-1

        elif direction == 3: # Moving down
            # arc_origin = current_pos                 # Bottom-left corner
            b = i+1
        elif direction == 0: # Moving right
            # arc_origin = current_pos + np.array([L, 0]) # Bottom-right corner
            a = i

        # # Draw the Arc (Quarter Circle)
        # ax.add_patch(Arc(arc_origin, L*2, L*2, angle=0, theta1=theta1, theta2=theta2, color='darkred', lw=2))

        # Prepare next square position
        next_L = lengths[i] if i+1 < n_terms else 0 # handle last index
        # current_pos += shifts[(i+1) % 4][0] * L
        current_pos[0] += shifts[direction][0][0] * lengths[a]
        current_pos[1] += shifts[direction][0][1] * lengths[b]
        print(current_pos, shifts[direction][0], direction, f"i={i}" , L)

    # Dynamic limits to frame the spiral
    max_dim = lengths[-1]
    ax.set_xlim(-max_dim * 1.1, max_dim * 1.1)
    ax.set_ylim(-max_dim * 1.1, max_dim * 1.1)
    plt.savefig('golden_spiral.png', bbox_inches='tight')
    plt.close()

draw_golden_spiral(int(input("n:")))
