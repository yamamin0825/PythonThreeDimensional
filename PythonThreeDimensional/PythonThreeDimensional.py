# -*- coding: utf-8 -*-

from draw import Draw
import math
from mpl_toolkits.mplot3d.art3d import Poly3DCollection

draw = Draw()

#draw.show_sankakutyu(3, 4, 5)


def cut_func(points, ax):
    C = points["C"]
    E = points["E"]
    F = points["F"]
    G = points["G"]
    H = points["H"]

    faces = [
        [C, F, G],        # 側面
        [C, H, G],        # 側面
        [C, E, H],        # 側面
        [C, E, F],        # 側面
        [E, F, G, H]      # ★ 底面（四角形）
    ]

    poly = Poly3DCollection(
        faces,
        facecolor="orange",
        edgecolor="black",
        alpha=0.6
    )
    ax.add_collection3d(poly)

draw.show_shikakutyu(2, 2, 6, cut_func)

"""
points = {
    "A": (0, 0, 0),
    "B": (6, 0, 0),
    "C": (3, 3*math.sqrt(3), 0),
    "D": (3, math.sqrt(3), 5)
}


points2 = {
    "A": (0, 0, 8),
    "B": (8, 0, 0),
    "C": (4, 4*math.sqrt(3), 0),
    "D": (0, 0, 0)
}

def cut_func(points, ax):
    A = points["A"]
    B = points["B"]
    C = points["C"]
    D = points["D"]

    M = Draw.internal_division(A, B, 1, 1)
    N = Draw.internal_division(A, D, 1, 1)
    P = Draw.internal_division(A, C, 1, 7)

    # --- 四角すい M-CDNP ---
    faces = [
        [M, C, D],        # 側面
        [M, D, N],        # 側面
        [M, N, P],        # 側面
        [M, P, C],        # 側面
        [C, D, N, P]      # ★ 底面（四角形）
    ]

    poly = Poly3DCollection(
        faces,
        facecolor="orange",
        edgecolor="black",
        alpha=0.6
    )
    ax.add_collection3d(poly)

    # --- 点と名前 ---
    for name, pt in {
        "A":A, "B":B, "C":C, "D":D,
        "M":M, "N":N, "P":P
    }.items():
        ax.scatter(*pt, color="red")
        ax.text(*pt, " " + name)



draw.draw_tetrahedron(points2, cut_func)


points = {
    "A": (0, 0, 0),
    "B": (2, 0, 0),
    "C": (2, 2, 0),
    "D": (0, 2, 0),
    "E": (2, 2, 6)
}

draw.draw_square_pyramid(points)
"""

