# -*- coding: utf-8 -*-

import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
from matplotlib.widgets import Button, Slider, RadioButtons

class DrawAnime:
    def __init__(self):
        self.is_rotating = True
        self.ani = None
        self.ax_button = None
        self.button = None
        self.ax_slider = None
        self.slider = None
        self.ax_radio = None
        self.radio = None
        self.speed = 2          # ← 回転速度（角度の増分）
        self.angle = 0          # ← 現在の角度
        self.axis = "z"         # ← 回転軸
        self.elev = 20
        self.azim = 0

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
            #self.angle = 0   # 切替時にリセット

        self.ax_button = plt.axes([0.75, 0.05, 0.18, 0.075])
        self.button = Button(self.ax_button, "STOP / START")
        self.button.on_clicked(toggle)

        # スピードスライダー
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

        # 回転軸ラジオボタン
        self.ax_radio = plt.axes([0.02, 0.60, 0.12, 0.18])
        self.radio = RadioButtons(self.ax_radio, ("z", "x", "y"))
        self.radio.on_clicked(change_axis)

        self.ani = FuncAnimation(
            fig,
            update,
            frames=range(0, 360, 2),
            interval=50
        )
