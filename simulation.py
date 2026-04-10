import math

# =========================
# = INPUTS =
# =========================
n = int(input("Enter number of spheres (n): "))
r = float(input("Enter sphere radius (r): "))
R = float(input("Enter cylinder radius (R): "))
W = float(input("Enter weight of each sphere (W): "))


# =========================
# = VALIDATION =
# =========================
if not (r < R < 2*r and n >= 1):
    print("Invalid input format")
else:

    # =========================
    # = TRIGONOMETRY =
    # =========================
    cos_theta = (R - r) / r
    sin_theta = math.sqrt(1 - cos_theta**2)
    cot_theta = cos_theta / sin_theta

    # =========================
    # = INITIALIZATION =
    # =========================
    N = []
    h = []
    a = []

    # =========================
    # = LOOP OVER i =
    # =========================
    for i in range(1, n + 1):

        # === Sphere-wall forces ===
        if i < n:
            N_i = (2*i - 1) * W * cot_theta
        else:
            N_i = (n - 1) * W * cot_theta  # last sphere corrected

        N.append(N_i)

        # === Heights ===
        h_i = r + (n - i) * 2 * r * sin_theta
        h.append(h_i)

        # === Parity factor ===
        a_i = (-1)**(i - 1)
        a.append(a_i)

    # =========================
    # = TORQUE SUM =
    # =========================
    torque = 0
    for i in range(n):
        torque += a[i] * N[i] * h[i]

    # =========================
    # = MINIMUM CYLINDER WEIGHT =
    # =========================
    W_c_min = abs(torque) / R

    # =========================
    # = OUTPUT =
    # =========================
    print(f"W_c_min = {W_c_min}")
