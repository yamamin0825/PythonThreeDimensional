# -*- coding: utf-8 -*-

import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
from matplotlib.widgets import Button, Slider, RadioButtons
import numpy as np

class AnimeRotateBody:
    def __init__(self):
        self.is_rotating = False
        self.ani = None

        self.ax_circle_button = None
        self.circle_button = None

    def show_circle_anime(self, fig, ax, points, x_len, z_len):

        self.ax_circle_button = plt.axes([0.75,0.05,0.2,0.075])
        self.circle_button = Button(self.ax_circle_button,"Circle")

        def rotate_z(p, theta):
            x, y, z = p
            xr = x*np.cos(theta) - y*np.sin(theta)
            yr = x*np.sin(theta) + y*np.cos(theta)
            return (xr, yr, z)

        def draw_cylinder(event):

            A = np.array(points["A"])
            B = np.array(points["B"])
            C = np.array(points["C"])
            D = np.array(points["D"])

            radius = np.linalg.norm(D-A)
            height = np.linalg.norm(B-A)

            z_vals = np.linspace(0, height, 30)
            theta_vals = np.linspace(0, 2*np.pi, 80)

            def update(frame):

                theta = theta_vals[frame]

                ax.clear()

                # ---- 軸 ----
                ax.set_xlim(-x_len, x_len)
                ax.set_ylim(-x_len, x_len)
                ax.set_zlim(0, z_len)
                ax.set_box_aspect([2*x_len,2*x_len,z_len])

                ax.set_xlabel("x")
                ax.set_ylabel("y")
                ax.set_zlabel("z")

                # ---- 長方形回転 ----
                rotated = {}

                for name,p in points.items():
                    rotated[name] = rotate_z(p,theta)

                edges = [("A","B"),("B","C"),("C","D"),("D","A")]

                for p,q in edges:

                    x = [rotated[p][0],rotated[q][0]]
                    y = [rotated[p][1],rotated[q][1]]
                    z = [rotated[p][2],rotated[q][2]]

                    ax.plot(x,y,z,color="black")

                # ---- 円柱 ----
                theta_mesh = theta_vals[:frame]

                theta_m,z = np.meshgrid(theta_mesh,z_vals)

                x = radius*np.cos(theta_m)
                y = radius*np.sin(theta_m)

                ax.plot_surface(
                    x,y,z,
                    alpha=0.3,
                    color="orange"
                )

            self.ani = FuncAnimation(
                fig,
                update,
                frames=len(theta_vals),
                interval=40
            )

            fig.canvas.draw_idle()

        self.circle_button.on_clicked(draw_cylinder)
