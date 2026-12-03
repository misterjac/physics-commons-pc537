"""Exact rational checks for the dry pressure examples in dry.md."""

from fractions import Fraction as F


def solve(matrix, rhs):
    a = [[F(x) for x in row] + [F(y)] for row, y in zip(matrix, rhs)]
    n = len(a)
    for k in range(n):
        pivot = next(i for i in range(k, n) if a[i][k])
        a[k], a[pivot] = a[pivot], a[k]
        factor = a[k][k]
        a[k] = [x / factor for x in a[k]]
        for j, row in enumerate(a):
            if k != j:
                a[j] = [x - row[k] * t for x, t in zip(row, a[k])]
    return [row[-1] for row in a]


def inertial_chiral(m, omega):
    f, diffusion, zeta, thermal = map(F, (4, 1, 2, 1))
    # Stationarity of vx*ex, vx*ey and vx^2 in homogeneous isotropic bulk.
    relax = diffusion + zeta / m
    s, b, kinetic = solve(
        [[relax, omega, 0],
         [-omega, relax, 0],
         [-m * f, 0, zeta]],
        [f / (2 * m), 0, zeta * thermal])
    impulse = f * (diffusion * s - omega * b) / (diffusion**2 + omega**2)
    green_kubo = thermal + f**2 * diffusion / (2 * zeta * (diffusion**2 + omega**2))
    assert kinetic + impulse == green_kubo
    return kinetic, impulse, green_kubo


def kinetic_layers(wall_rate):
    # Alternate forward/backward states in each bin, then left/right pins.
    speeds = list(map(F, (2, 1, 4, 3)))
    flips = [F(1), F(5, 4), F(2), F(7, 3)]
    dx, zeta, rho, left_rate = F(1, 3), F(3), F(2), F(5, 2)
    n = 2 * len(speeds) + 2
    left, right = n - 2, n - 1
    # Forward master equation, column=source, row=destination.
    generator = [[F(0)] * n for _ in range(n)]

    def edge(src, dst, rate):
        generator[src][src] -= rate
        generator[dst][src] += rate

    for j, (speed, flip) in enumerate(zip(speeds, flips)):
        plus, minus = 2 * j, 2 * j + 1
        edge(plus, minus, flip)
        edge(minus, plus, flip)
        edge(plus, plus + 2 if j + 1 < len(speeds) else right, speed / dx)
        edge(minus, minus - 2 if j else left, speed / dx)
    edge(left, 0, left_rate)
    edge(right, n - 3, wall_rate)

    # The bulk intensity is fixed in every experiment, independently of wall.
    constraints = generator[1:] + [[F(1)] + [F(0)] * (n - 1)]
    weights = solve(constraints, [F(0)] * (n - 1) + [rho * dx / 2])
    assert all(sum(a * b for a, b in zip(row, weights)) == 0 for row in generator)
    current = rho * speeds[0] / 2
    for j, speed in enumerate(speeds):
        assert weights[2 * j] == weights[2 * j + 1] == current * dx / speed
    assert weights[right] == current / wall_rate
    force = zeta * speeds[-1] * weights[right]
    bulk_force = zeta * current * speeds[0] / flips[0]
    residual = weights[right] * zeta * (speeds[-1] - speeds[0] * wall_rate / flips[0])
    assert force - bulk_force == residual
    return weights[right], force, residual


def alignment_clock():
    d, c, rate = F(3, 5), F(7, 4), F(2, 3)
    directions = [(F(3, 5), F(4, 5)), (F(5, 13), F(-12, 13))]
    impulses = []
    for (x, y), force in zip(directions, (F(7, 5), F(19, 3))):
        hx = (d * x - c * y) / (d * d + c * c)
        hy = (d * y + c * x) / (d * d + c * c)
        # Acting on first harmonics: generator = force * (-d I + c U).
        assert force * (-d * hx - c * hy) == -force * x
        assert force * (-d * hy + c * hx) == -force * y
        impulses.append((hx, hy))
    # Direct action of both jump maps on sum(chi_i * test(r_i)).
    xi, xj = F(3, 4), F(-2, 3)
    h_i, h_j = (impulse[0] for impulse in impulses)
    before = h_i * xi**3 + h_j * xj**3
    jump = rate * (h_j * (xi**3 + xj**3) - before)
    jump += rate * (h_i * (xi**3 + xj**3) - before)
    # Integrated bond tested against derivative of the cubic.
    avg_derivative = xi**2 + xi * xj + xj**2
    bond = rate * (h_j - h_i) * (xi - xj) * avg_derivative
    assert jump == bond
    return jump


if __name__ == "__main__":
    print("Inertial chiral gas | kinetic, active impulse, total per particle")
    for omega in map(F, (0, 3, -3)):
        for mass in (F(1, 4), F(1), F(3)):
            parts = inertial_chiral(mass, omega)
            print(f"omega={omega} m={mass}: " + ", ".join(map(str, parts)))
    print("Kinetic layers | surface population, wall force, excess over bulk")
    for wall_rate in (F(3, 2), F(1), F(2)):
        parts = kinetic_layers(wall_rate)
        print(f"surface flip rate={wall_rate}: " + ", ".join(map(str, parts)))
    print(f"Quorum clock cancels exactly; alignment weak bond flux={alignment_clock()}")
