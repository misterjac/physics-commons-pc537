"""Check the membrane and dipole-wall solutions. Python 3 standard library."""
from math import cos, exp, pi, sin, sqrt


SPEED = 2.0
DENSITY = 0.4
DRAG = 3.0
ALPHA = 1.0


def propagate(ranges, rates, step=0.025):
    """Integrate both signed directional currents and the integrated force inward."""
    currents = (SPEED * DENSITY / 2, -SPEED * DENSITY / 2, 0.0)

    def advance(values, direction, dz):
        return tuple(v + dz * d for v, d in zip(values, direction))

    for right, left, profile in ranges:
        def rhs(z, state):
            u = profile(z)
            a, b = rates(u)
            plus = state[0] / (SPEED + u)
            minus = state[1] / (u - SPEED)
            conversion = b * minus - a * plus
            return conversion, -conversion, -DRAG * u * (plus + minus)

        count = round((right - left) / step)
        dz = (left - right) / count
        for index in range(count):
            z = right + index * dz
            k1 = rhs(z, currents)
            k2 = rhs(z + dz/2, advance(currents, k1, dz/2))
            k3 = rhs(z + dz/2, advance(currents, k2, dz/2))
            k4 = rhs(z + dz, advance(currents, k3, dz))
            currents = tuple(v + dz*(a + 2*b + 2*c + d)/6
                             for v, a, b, c, d in zip(currents, k1, k2, k3, k4))
    return currents


def membrane_tests():
    reference = DRAG * DENSITY * SPEED**2 / (2 * ALPHA)

    def test(name, ranges, rates, expected):
        forward, backward, pressure = propagate(ranges, rates)
        print(f"{name:28}  head {pressure:.10f}  prediction {expected:.10f}"
              f"  tail flux {forward:.2e}")
        assert abs(forward + backward) < 1e-14
        assert abs(forward) < 1e-12
        assert abs(pressure - expected) < 5e-10

    def compensated(u):
        eta = 0.6 * u
        return ALPHA + eta*(SPEED+u), ALPHA + eta*(SPEED-u)

    graded = [(0.0, -6.0, lambda z: 0.85 + 0.32*cos(1.7*z)),
              (-6.0, -10.0, lambda z: 0.3),
              (-10.0, -130.0, lambda z: 1.12)]
    test("graded compensated", graded, compensated, reference)
    for alpha_wall in (0.5, 1.0, 2.0):
        rates = lambda u: (alpha_wall, alpha_wall)
        test(f"wall rate {alpha_wall:g}", [(0, -180, lambda z: 0.8)],
             rates, reference * ALPHA / alpha_wall)
    for slope in (0.6, 1.3):
        rates = lambda u: (ALPHA+0.5*u, ALPHA+0.5*u)
        test(f"single rate law, slope {slope}", [(0, -130, lambda z: slope)],
             rates, DRAG*DENSITY*SPEED**2/(2*rates(slope)[0]))


def simpson(func, a, b, n=96):
    assert n % 2 == 0
    dz = (b-a)/n
    return dz/3 * (func(a) + func(b)
                   + sum((4 if j % 2 else 2)*func(a+j*dz) for j in range(1, n)))


def dipole_tests():
    k, dt, dr, rate, rho, chi = 1.3, 0.8, 0.5, 3.0, 1.7, 2.2
    lam = sqrt(k*k+4*dr/dt)
    c1 = 0.24
    c2 = -2*k*lam*c1/(k*k+lam*lam)
    hydro = chi*rho*c1/4
    cp = hydro * (k*k-lam*lam)/(k*k+lam*lam)
    p0 = 2.0

    def perturb(x, theta):
        return c1*cos(k*x)*cos(2*theta)+c2*sin(k*x)*sin(2*theta)

    def psi(x, z, theta):
        return rho/(2*pi)*(1+exp(-lam*z)*perturb(x, theta))

    def redraw(x, theta):
        return (1 + (1+dt*lam/rate)*perturb(x, theta))/(2*pi)

    def flux(x, z):
        angle_count = 32
        p = p0 + cp*cos(k*x)*exp(-lam*z)
        xx = xz = zz = 0.0
        for i in range(angle_count):
            t = (i+0.5)*2*pi/angle_count
            coeff = chi*psi(x, z, t)*2*pi/angle_count
            xx += coeff*(cos(t)**2-0.5)
            zz += coeff*(sin(t)**2-0.5)
            xz += coeff*cos(t)*sin(t)
        return p-xx, -xz, p-zz

    def d1(func, pos, h=3e-5):
        return (func(pos+h)-func(pos-h))/(2*h)

    def d2(func, pos, h=2e-4):
        return (func(pos+h)-2*func(pos)+func(pos-h))/(h*h)

    minimum = (1 - (1+dt*lam/rate)*max(abs(c1), abs(c2)))/(2*pi)
    assert minimum > 0
    max_kinetic = max_force = max_wall = max_norm = 0.0
    for x in (0.0, 0.23, 1.7, 2.5):
        max_norm = max(max_norm, abs(simpson(lambda t: redraw(x, t), 0, 2*pi)-1))
        for z in (0.07, 0.73, 1.29):
            for idx in (0, 1):
                force = d1(lambda v: flux(v, z)[idx], x)
                force += d1(lambda v: flux(x, v)[idx+1], z)
                max_force = max(max_force, abs(force))
            for t in (0.1, 0.47, 1.9):
                kinetic = dt*(d2(lambda v: psi(v,z,t), x)
                              + d2(lambda v: psi(x,v,t), z))
                kinetic += dr*d2(lambda v: psi(x,z,v), t)
                max_kinetic = max(max_kinetic, abs(kinetic))
                wall = dt*d1(lambda v: psi(x,v,t), 0)
                wall -= rate*(psi(x,0,t)-rho*redraw(x,t))
                max_wall = max(max_wall, abs(wall))
    assert max_norm < 1e-12 and max_wall < 1e-8
    assert max_kinetic < 1e-7 and max_force < 1e-8
    x1, x2, height = -0.5, 0.9, 1.1
    excess = lambda x, z: flux(x,z)[2] - p0
    wall = simpson(lambda x: excess(x,0), x1, x2)
    cap = simpson(lambda x: excess(x,height), x1, x2)
    side = simpson(lambda z: flux(x2,z)[1]-flux(x1,z)[1], 0, height)
    full = simpson(lambda x: excess(x,0), 0, 2*pi/k)
    predicted = 2*hydro*k/(k*k+lam*lam)*(sin(k*x2)-sin(k*x1))
    print(f"redraw lower bound {minimum:.8f}  normalization residual {max_norm:.2e}")
    print(f"wall kinetic BC {max_wall:.2e}  kinetic PDE {max_kinetic:.2e}"
          f"  total stress divergence {max_force:.2e}")
    print(f"patch excess {wall:.10f}  cap {cap:.10f}  sides {side:.10f}"
          f"  closure {abs(wall-cap-side):.2e}  full-period excess {full:.2e}")
    assert abs(wall-predicted) < 1e-8 and abs(wall-cap-side) < 1e-8
    assert abs(full) < 1e-12 and side > cap > 0


if __name__ == "__main__":
    membrane_tests()
    dipole_tests()
    print("All checks passed.")
