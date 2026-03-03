# -*- coding: utf-8 -*-

import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D
from mpl_toolkits.mplot3d.art3d import Poly3DCollection
import matplotlib.pyplot as plt
from matplotlib.ticker import FormatStrFormatter
from draw_anime import DrawAnime

class Draw:

    def __init__(self):
        self.anime = DrawAnime() 

    #-----------------------------------
    # 内分点（AP:PB = m:n）
    #-----------------------------------
    @staticmethod
    def internal_division(P, Q, m, n):
        return tuple((n*p + m*q) / (m + n) for p, q in zip(P, Q))

    #-----------------------------------
    # ３角すいの描画、pointsは４つの点の配列
    # points = {
    #   "A": (0, 0, 0),
    #   "B": (6, 0, 0),
    #   "C": (3, 3*math.sqrt(3), 0),
    #   "D": (3, math.sqrt(3), 5)
    # cut_funcは切り取りたい点を描画する関数
    #-----------------------------------
    def draw_tetrahedron(self, points, cut_func=None):

        edges = [
            ("A", "B"), ("B", "C"), ("C", "A"),
            ("A", "D"), ("B", "D"), ("C", "D")
        ]

        fig = plt.figure()
        ax = fig.add_subplot(111, projection="3d")

        # 辺を描画
        for p, q in edges:
            x = [points[p][0], points[q][0]]
            y = [points[p][1], points[q][1]]
            z = [points[p][2], points[q][2]]
            ax.plot(x, y, z, color="black")

        # 点と名前
        for name, (x, y, z) in points.items():
            ax.scatter(x, y, z, color="red")
            ax.text(x, y, z, " " + name)

        xs = [p[0] for p in points.values()]
        ys = [p[1] for p in points.values()]
        zs = [p[2] for p in points.values()]

        ax.set_box_aspect([
            max(xs) - min(xs),
            max(ys) - min(ys),
            max(zs) - min(zs)
        ])

        ax.xaxis.set_major_formatter(FormatStrFormatter('%d'))
        ax.yaxis.set_major_formatter(FormatStrFormatter('%d'))
        ax.zaxis.set_major_formatter(FormatStrFormatter('%d'))

        ax.set_xlabel("x")
        ax.set_ylabel("y")
        ax.set_zlabel("z")

        if cut_func is not None:
            cut_func(points, ax)

        self.anime.show_anime(fig, ax)
        plt.show()

    #-----------------------------------
    # ４角すいの描画
    #-----------------------------------
    def draw_square_pyramid(self, points, cut_func=None):

        edges = [
            ("A","B"), ("B","C"), ("C","D"), ("D","A"),
            ("A","E"), ("B","E"), ("C","E"), ("D","E")
        ]

        fig = plt.figure()
        ax = fig.add_subplot(111, projection="3d")

        # 辺を描画
        for p, q in edges:
            x = [points[p][0], points[q][0]]
            y = [points[p][1], points[q][1]]
            z = [points[p][2], points[q][2]]
            ax.plot(x, y, z, color="black")

        # 点と名前
        for name, (x, y, z) in points.items():
            ax.scatter(x, y, z, color="red")
            ax.text(x, y, z, " " + name)

        xs = [p[0] for p in points.values()]
        ys = [p[1] for p in points.values()]
        zs = [p[2] for p in points.values()]

        ax.set_box_aspect([
            max(xs) - min(xs),
            max(ys) - min(ys),
            max(zs) - min(zs)
        ])

        ax.xaxis.set_major_formatter(FormatStrFormatter('%d'))
        ax.yaxis.set_major_formatter(FormatStrFormatter('%d'))
        ax.zaxis.set_major_formatter(FormatStrFormatter('%d'))

        ax.set_xlabel("x")
        ax.set_ylabel("y")
        ax.set_zlabel("z")

        if cut_func is not None:
            cut_func(points, ax)

        self.anime.show_anime(fig, ax)
        plt.show()
    
    #-----------------------------------
    # ３角柱の描画
    #-----------------------------------
    def show_sankakutyu(self, x_len, y_len, z_len, cut_func=None):
    
        points = {
            "A": (0, 0, 0),
            "B": (x_len, 0, 0),
            "C": (x_len, y_len, 0),
            "D": (0, 0, z_len),
            "E": (x_len, 0, z_len),
            "F": (x_len, y_len, z_len),
        }

        edges = [
            ("A","B"), ("B","C"), ("C","A"),
            ("D","E"), ("E","F"), ("F","D"),
            ("A","D"), ("B","E"), ("C","F")
        ]

        fig = plt.figure()
        ax = fig.add_subplot(111, projection='3d')

        for p, q in edges:
            x = [points[p][0], points[q][0]]
            y = [points[p][1], points[q][1]]
            z = [points[p][2], points[q][2]]
            ax.plot(x, y, z, color='black')

        for name, (x, y, z) in points.items():
            ax.scatter(x, y, z, color='red')
            ax.text(x, y, z, " " + name)

        ax.set_box_aspect([x_len, y_len, z_len])

        ax.xaxis.set_major_formatter(FormatStrFormatter('%d'))
        ax.yaxis.set_major_formatter(FormatStrFormatter('%d'))
        ax.zaxis.set_major_formatter(FormatStrFormatter('%d'))

        ax.set_xlabel("x")
        ax.set_ylabel("y")
        ax.set_zlabel("z")

        if cut_func is not None:
            cut_func(points, ax)

        self.anime.show_anime(fig, ax)
        plt.show()

    #-----------------------------------
    # ４角柱の描画
    #-----------------------------------
    def show_shikakutyu(self, x_len, y_len, z_len, cut_func=None):

        # 立方体の8つの頂点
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

        fig = plt.figure()
        ax = fig.add_subplot(111, projection='3d')

        # 辺を描く
        for p, q in edges:
            x = [points[p][0], points[q][0]]
            y = [points[p][1], points[q][1]]
            z = [points[p][2], points[q][2]]
            ax.plot(x, y, z, color='black')

        # 点と名前を描く
        for name, (x, y, z) in points.items():
            ax.scatter(x, y, z, color='red')
            ax.text(x, y, z, " " + name, fontsize=12)

        # x・y・z の長さの見え方
        ax.xaxis.set_major_formatter(FormatStrFormatter('%d'))
        ax.yaxis.set_major_formatter(FormatStrFormatter('%d'))
        ax.zaxis.set_major_formatter(FormatStrFormatter('%d'))

        ax.set_box_aspect([x_len,y_len,z_len])
        ax.set_xlabel("x")
        ax.set_ylabel("y")
        ax.set_zlabel("z")

        if cut_func is not None:
            cut_func(points, ax)

        self.anime.show_anime(fig, ax)
        plt.show()

    




