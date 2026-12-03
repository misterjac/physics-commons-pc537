"""Dry run-and-tumble channel with an immobilizing and a steering contact law."""

import math
import random


def simpson(function, lo, hi, steps):
    h = (hi - lo) / steps
    weighted = function(lo) + function(hi)
    weighted += sum((4 if k % 2 else 2) * function(lo + k*h) for k in range(1, steps))
    return h * weighted / 3


def impulse(theta, residence, steering):
    if steering == 0:
        return residence * math.cos(theta)
    end = min(math.pi / 2, theta + steering * residence)
    return (math.sin(end) - math.sin(theta)) / steering


def contact_quadrature(kappa, steering):
    # Integrate the discounted force directly, independently of its closed form.
    def angular_integrand(s):
        tangent_time = (math.pi / 2 - s) / steering
        expected = simpson(lambda t: math.exp(-kappa*t) * math.cos(s+steering*t),
                           0, tangent_time, 140)
        return math.cos(s) * expected
    return simpson(angular_integrand, 0, math.pi / 2, 150)


def contact_formula(kappa, steering):
    b = kappa / steering
    return (math.pi*kappa/4 - steering/2 +
            steering*(1-b*math.exp(-math.pi*b/2))/(1+b*b)) / (kappa*kappa + steering*steering)


def simulated_channel(events):
    """Follow one swimmer from hit to hit, including every bulk tumble."""
    rng = random.Random(537)
    width, v, alpha, kappa = 3.0, 1.0, 2.0, 1.0
    pos = width / 2
    normal = 1.0
    total_time = bulk_time = 0.0
    residence = [0.0, 0.0]
    forces = [0.0, 0.0]
    hits = [0, 0]
    for _ in range(events):
        to_wall = (width-pos) / (v*normal) if normal > 0 else -pos / (v*normal)
        to_tumble = rng.expovariate(alpha)
        step = min(to_wall, to_tumble)
        bulk_time += step
        total_time += step
        if to_tumble < to_wall:
            pos += v * normal * step
            normal = math.cos(2*math.pi*rng.random())
        else:
            side = int(normal > 0)
            pos = width if side else 0
            hits[side] += 1
            dwell = rng.expovariate(kappa)
            residence[side] += dwell
            total_time += dwell
            angle = math.acos(abs(normal))
            forces[side] += v * impulse(angle, dwell, kappa if side else 0)
            sine_out = 2*rng.random()-1
            normal = (1-2*side) * math.sqrt(1-sine_out**2)
    density = 1 / (width + 2*v/(math.pi*kappa))
    expected_flux = density*v/math.pi
    theory = [density*v*v/(4*kappa), expected_flux*v*contact_formula(kappa, kappa)]
    print(f"one-swimmer strip, W=1, H={width:g}, events={events}, seed=537")
    print(f"  bulk density measured {bulk_time/(width*total_time):.6f}, exact {density:.6f}")
    for wall in range(2):
        pressure = forces[wall]/total_time
        print(f"  wall {wall}: arrival rate {hits[wall]/total_time:.6f}, "
              f"surface count {residence[wall]/total_time:.6f}, mean force {pressure:.6f}, "
              f"exact force {theory[wall]:.6f}")
        assert abs(pressure/theory[wall]-1) < 0.035
        assert abs(hits[wall]/total_time/expected_flux-1) < 0.035
    assert abs(bulk_time/total_time/width/density-1) < 0.015


def main():
    ratio = 0.5 - math.exp(-math.pi/2)/math.pi
    for steering in [0.2, 0.6, 1.0, 2.0, 10.0]:
        quad = contact_quadrature(1.0, steering)
        exact = contact_formula(1.0, steering)
        assert abs(quad-exact) < 2e-8
        print(f"a/kappa={steering:4.1f}: kappa I={exact:.10f}, quadrature error {abs(quad-exact):.2e}")
    assert abs(4*contact_formula(1.0, 1.0)/math.pi-ratio) < 2e-15
    print(f"exact pressure ratio P_1/P_0={ratio:.10f}")
    for power in range(1, 7):
        # Eq. (6) applied to g(theta)=cos(power*theta).
        def weighted_generator(theta):
            c, s = math.cos(theta), math.sin(theta)
            return c/2*(-power**2*c*c*math.cos(power*theta) +
                        3*power*s*c*math.sin(power*theta))
        value = simpson(weighted_generator, -math.pi/2, math.pi/2, 4000)
        assert abs(value) < 2e-10
    print("cosine invariant contact law: six generator moments passed")
    simulated_channel(600000)


if __name__ == "__main__":
    main()
