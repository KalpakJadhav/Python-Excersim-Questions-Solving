import math

TOL = 0.05   # max perpendicular distance for a prism to count as "on the beam"
EPS = 1e-9   # the prism we just left (distance 0) must never be hit again


def find_sequence(start, prisms):
    x, y, angle = start["x"], start["y"], start["angle"] % 360
    sequence = []
    seen = set()

    while True:
        rad = math.radians(angle)
        dx, dy = math.cos(rad), math.sin(rad)

        best, best_dist = None, None
        for prism in prisms:
            vx, vy = prism["x"] - x, prism["y"] - y
            along = vx * dx + vy * dy          # distance ahead along the beam
            off = abs(vx * dy - vy * dx)       # perpendicular distance from the beam
            if along > EPS and off <= TOL:
                if best_dist is None or along < best_dist:
                    best, best_dist = prism, along

        if best is None:
            break

        angle = (angle + best["angle"]) % 360
        state = (best["id"], round(angle, 6))
        if state in seen:                      # trapped in a cycle
            break
        seen.add(state)

        sequence.append(best["id"])
        x, y = best["x"], best["y"]

    return sequence