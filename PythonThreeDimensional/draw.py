# -*- coding: utf-8 -*-

import math
import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D
from mpl_toolkits.mplot3d.art3d import Poly3DCollection
import matplotlib.pyplot as plt
from matplotlib.ticker import FormatStrFormatter

from anime_rotate import AnimeRotate
from anime_rotate_body import AnimeRotateBody

class Draw:

    def __init__(self):
        self.animeRotate = AnimeRotate() 
        self.animeRotateBody = AnimeRotateBody() 

    #-----------------------------------
    # 内分点（AP:PB = m:n）
    #-----------------------------------
    @staticmethod
    def internal_division(P, Q, m, n):
        return tuple((n*p + m*q) / (m + n) for p, q in zip(P, Q))

    #-----------------------------------
    # 
    #-----------------------------------
    def _draw_ax(self, ax, points, edges):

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

        """
        ax.set_xlim(-max(xs), max(xs))
        ax.set_ylim(-max(ys), max(ys))
        ax.set_zlim(-max(zs), max(zs))
        
        ax.set_box_aspect([
            (max(xs) - min(xs)) * 2,
            (max(ys) - min(ys)) * 2,
            (max(zs) - min(zs)) * 2
        ])
        """
        ax.set_box_aspect([
            (max(xs) - min(xs)),
            (max(ys) - min(ys)),
            (max(zs) - min(zs))
        ])

        ax.xaxis.set_major_formatter(FormatStrFormatter('%d'))
        ax.yaxis.set_major_formatter(FormatStrFormatter('%d'))
        ax.zaxis.set_major_formatter(FormatStrFormatter('%d'))

        ax.set_xlabel("x")
        ax.set_ylabel("y")
        ax.set_zlabel("z")

    #-----------------------------------
    # 立体図形を描画する
    #-----------------------------------
    def draw_3d(self, points, edges, faces=None, faces_names=None):

        fig = plt.figure(figsize=(8,6))
        plt.subplots_adjust(bottom=0.15)
        ax = fig.add_subplot(111, projection="3d")

        self._draw_ax(ax, points, edges)

        if faces is not None:
            poly = Poly3DCollection(
                faces,
                facecolor="orange",
                edgecolor="black",
                alpha=0.6
            )
            ax.add_collection3d(poly)

            if faces_names is not None:
                for name, pt in faces_names.items():
                    ax.scatter(*pt, color="red")
                    ax.text(*pt, " " + name)

        self.animeRotate.show_anime(fig, ax)
        plt.show()

    def roll(self, points, edge1, edge2, angle_deg):

        P1 = np.array(points[edge1])
        P2 = np.array(points[edge2])

        # 回転軸
        axis = P2 - P1
        axis = axis / np.linalg.norm(axis)

        ux, uy, uz = axis

        angle = np.radians(angle_deg)

        c = np.cos(angle)
        s = np.sin(angle)

        # Rodrigues回転行列
        R = np.array([
            [c + ux*ux*(1-c), ux*uy*(1-c) - uz*s, ux*uz*(1-c) + uy*s],
            [uy*ux*(1-c) + uz*s, c + uy*uy*(1-c), uy*uz*(1-c) - ux*s],
            [uz*ux*(1-c) - uy*s, uz*uy*(1-c) + ux*s, c + uz*uz*(1-c)]
        ])

        new_points = {}

        for name, P in points.items():

            P = np.array(P)

            # 軸を原点に移動
            P_shift = P - P1

            # 回転
            P_rot = R @ P_shift

            # 元の位置に戻す
            P_final = P_rot + P1

            new_points[name] = tuple(P_final)

        # -----------------------
        # 床(z=0)に合わせる
        # -----------------------
        min_z = min(p[2] for p in new_points.values())

        corrected = {}
        for name,(x,y,z) in new_points.items():
            corrected[name] = (x, y, z - min_z)

        return corrected

    def show_rectangle_revolution(self, x_len, z_len):

        points = {
            "A":(0,0,0),
            "B":(0,0,z_len),
            "C":(x_len,0,z_len),
            "D":(x_len,0,0)
        }

        fig = plt.figure()
        ax = fig.add_subplot(111, projection="3d")

        # ---- 長方形を描く ----
        edges = [("A","B"),("B","C"),("C","D"),("D","A")]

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

        ax.set_xlim(-x_len, x_len)
        ax.set_ylim(-x_len, x_len)
        ax.set_zlim(0, z_len)

        ax.set_box_aspect([2*x_len, 2*x_len, z_len])

        ax.set_xlabel("x")
        ax.set_ylabel("y")
        ax.set_zlabel("z")

        plt.show()

        
    




