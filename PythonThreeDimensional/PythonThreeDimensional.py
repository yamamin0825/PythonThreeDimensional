# -*- coding: utf-8 -*-

from draw import Draw
import math
from mpl_toolkits.mplot3d.art3d import Poly3DCollection

draw = Draw()

#-------------------------------------------------------
"""
国分寺高校入試問題 ４角柱の切り取り問題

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

#-------------------------------------------------------
"""
#2026年度都立高校入試問題

points = {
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

draw.draw_tetrahedron(points, cut_func)
"""

#-------------------------------------------------------
#正四面体

points = {
    "A": (0, 0, 0),
    "B": (8, 0, 0),
    "C": (4, 4 * math.sqrt(3), 0),
    "D": (4, 4 * math.sqrt(3) / 3, 8 * math.sqrt(6) / 3),
}

draw.draw_tetrahedron(points)



