# -*- coding: utf-8 -*-

import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
from matplotlib.widgets import Button, Slider, RadioButtons
import numpy as np

class AnimeRotate:
    def __init__(self):
        self.is_rotating = False
        self.ani = None

        self.ax_button = None
        self.button = None

        self.ax_slider = None
        self.slider = None

        self.ax_radio = None
        self.radio = None

        self.speed = 2 
        self.angle = 0 
        self.axis = "z"
        self.elev = 20
        self.azim = 0

        self.ax_circle_button = None
        self.circle_button = None
        self.circle_ani = None

    def show_anime(self, fig, ax):

        def update(frame):
            if self.is_rotating:
                if self.axis == "z":
                    self.azim += self.speed
                elif self.axis == "x":
                    self.elev += self.speed
                elif self.axis == "y":
                    self.elev += self.speed
                    self.azim += self.speed

                ax.view_init(elev=self.elev, azim=self.azim)
            return []

        def toggle(event):
            self.is_rotating = not self.is_rotating

        def change_speed(val):
            self.speed = val

        def change_axis(label):
            self.axis = label

        self.ax_button = plt.axes([0.75, 0.05, 0.18, 0.075])
        self.button = Button(self.ax_button, "STOP / START")
        self.button.on_clicked(toggle)

        self.ax_slider = plt.axes([0.20, 0.01, 0.40, 0.03])
        self.slider = Slider(
            ax=self.ax_slider,
            label="Speed",
            valmin=0,
            valmax=10,
            valinit=self.speed,
            valstep=0.5
        )
        self.slider.on_changed(change_speed)

        self.ax_radio = plt.axes([0.02, 0.60, 0.12, 0.18])
        self.radio = RadioButtons(self.ax_radio, ("z", "x", "y"))
        self.radio.on_clicked(change_axis)

        self.ani = FuncAnimation(
            fig,
            update,
            frames=range(0, 360, 2),
            interval=50
        )

    def show_circle_anime(self, fig, ax, points, x_len, z_len):
        # ---- ボタン ----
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

            self.circle_ani = FuncAnimation(
                fig,
                update,
                frames=len(theta_vals),
                interval=40
            )

            fig.canvas.draw_idle()

        self.circle_button.on_clicked(draw_cylinder)
