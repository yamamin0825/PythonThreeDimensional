# -*- coding: utf-8 -*-

from draw import Draw
import math
from mpl_toolkits.mplot3d.art3d import Poly3DCollection
import numpy as np


draw = Draw()

#-------------------------------------------------------
#国分寺高校入試問題 ４角柱の切り取り問題
"""
x_len = 2
y_len = 2
z_len = 3

# 8つの頂点
points = {
    "E": (0, 0, 0),
    "F": (x_len, 0, 0),
    "G": (x_len, y_len, 0),
    "H": (0, y_len, 0),
    "A": (0, 0, z_len),
    "B": (x_len, 0, z_len),
    "C": (x_len, y_len, z_len),
    "D": (0, y_len, z_len)}

# 辺（どの点とどの点を結ぶか）
edges = [
    ("A","B"), ("B","C"), ("C","D"), ("D","A"),
    ("E","F"), ("F","G"), ("G","H"), ("H","E"),
    ("A","E"), ("B","F"), ("C","G"), ("D","H")
]

draw.draw_3d(points, edges)
"""
"""
# 断面
C = points["C"]
E = points["E"]
F = points["F"]
G = points["G"]
H = points["H"]

faces = [
    [C, F, G],
    [C, H, G],
    [C, E, H],
    [C, E, F],
    [E, F, G, H]
]

draw.draw_3d(points, edges, faces)
"""

#-------------------------------------------------------

#2026年度都立高校入試問題
"""
points = {
    "A": (0, 0, 8),
    "B": (8, 0, 0),
    "C": (4, 4*math.sqrt(3), 0),
    "D": (0, 0, 0)
}

edges = [
            ("A", "B"), ("B", "C"), ("C", "A"),
            ("A", "D"), ("B", "D"), ("C", "D")
        ]

A = points["A"]
B = points["B"]
C = points["C"]
D = points["D"]

M = Draw.internal_division(A, B, 1, 1)
N = Draw.internal_division(A, D, 1, 1)
P = Draw.internal_division(A, C, 1, 7)

faces = [
    [M, C, D], 
    [M, D, N],
    [M, N, P],
    [M, P, C],
    [C, D, N, P]  
]

face_names = {"M":M, "N":N, "P":P}

draw.draw_3d(points, edges, faces, face_names)
"""    
#-------------------------------------------------------
"""
points = {
    "A": (0, 0, 0),
    "B": (4, 0, 0),
    "C": (4, 4 ,0),
    "D": (0, 4, 0),
    "O": (2, 2, 2*math.sqrt(2))
}

edges = [
            ("A", "B"), ("B", "C"), ("C", "D"), ("D", "A"),
            ("A", "O"), ("B", "O"), ("C", "O"), ("D", "O")
        ]


points = {
    "A": (0, 0, 0),
    "B": (4, 0, 0),
    "C": (4, 4 ,0),
    "D": (0, 4, 0),
}

edges = [
            ("A", "B"), ("B", "C"), ("C", "D"), ("D", "A")
        ]

draw.draw_3d(points, edges)
"""


#-------------------------------------------------------
#回転体

#draw.show_rectangle_revolution(3,6)

points = {
    "A": (0, 0, 0),
    "B": (3, 0, 0),
    "C": (0, 0 ,3),
    "D": (0, 4 ,0),
    "E": (3, 4, 0),
    "F": (0, 4 ,3)
}

points2 = {
    "A": (0, 0, 0),
    "B": (0, 0 ,3),
    "C": (-3, 0 ,0),
    "D": (0, 4 ,0),
    "E": (0, 4 ,3),
    "F": (-3, 4 ,0)
}

edges = [
            ("A", "B"), ("B", "E"), ("E", "D"), ("D", "A"),
            ("A", "C"), ("B", "C"), ("D", "F"), ("E", "F"), ("C", "F")
        ]
#points2 = draw.roll(points, "A", "D", 90)

draw.draw_3d(points, edges)

