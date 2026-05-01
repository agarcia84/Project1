from PyQt6.QtWidgets import *
from gui import *

class Logic(QMainWindow, Ui_MainWindow):
    def __init__(self):
        super().__init__()
        self.setupUi(self)

        # The starting value of the television
        self.CHANNEL = 0
        self.VOLUME = 0
        self.STATUS = False
        self.MUTED = False

        # the buttons
        self.powerbutton.clicked.connect(lambda : self.power())
        self.mute.clicked.connect(lambda: self.mute_button())
        self.channel_up.clicked.connect(lambda: self.channel_upward())
        self.channel_down.clicked.connect(lambda: self.channel_downward())
        self.vol_up.clicked.connect(lambda: self.volume_up())
        self.vol_down.clicked.connect(lambda: self.volume_down())

    def power(self):
        """
        this will turn the television on and off with the power button
        This will also check what channel it was originally on when turned on
        """
        if not self.STATUS:
            self.STATUS = True
            if self.CHANNEL == 0:
                self.tv_screen.setStyleSheet("background-color: rgb(255, 255, 255);")
            elif self.CHANNEL == 1:
                self.tv_screen.setStyleSheet("background-color: rgb(255, 0, 0);")
            elif self.CHANNEL == 2:
                self.tv_screen.setStyleSheet("background-color: rgb(0, 255, 0);")
            else:
                self.tv_screen.setStyleSheet("background-color: rgb(0, 0, 255);")
        elif self.STATUS:
            self.STATUS = False
            self.tv_screen.setStyleSheet("background-color: rgb(0, 0, 0);")

    def mute_button(self):
        """
        This will switch between on and off with the mute button
        muting it will make the vol meter set to 0
        """
        if not self.MUTED:
            self.MUTED = True
            self.vol_meter.setText("0")
        elif self.MUTED:
            self.MUTED = False
            if self.VOLUME == 0:
                self.vol_meter.setText("0")
            elif self.VOLUME == 1:
                self.vol_meter.setText("1")
            elif self.VOLUME == 2:
                self.vol_meter.setText("2")

    def channel_upward(self):
        """
        this will switch up a channel by 1
        once it reaches the maximum of 3 and is increased again
        then it will go back down to 0
        """
        if self.STATUS:
            if self.CHANNEL < 3:
                self.CHANNEL += 1
                self.channel_meter.setText(f"{self.CHANNEL}")
                if self.CHANNEL == 0:
                    self.tv_screen.setStyleSheet("background-color: rgb(255, 255, 255);")
                elif self.CHANNEL == 1:
                    self.tv_screen.setStyleSheet("background-color: rgb(255, 0, 0);")
                elif self.CHANNEL == 2:
                    self.tv_screen.setStyleSheet("background-color: rgb(0, 255, 0);")
                else:
                    self.tv_screen.setStyleSheet("background-color: rgb(0, 0, 255);")
            else:
                self.CHANNEL = 0
                self.channel_meter.setText(f"{self.CHANNEL}")
                if self.CHANNEL == 0:
                    self.tv_screen.setStyleSheet("background-color: rgb(255, 255, 255);")
                elif self.CHANNEL == 1:
                    self.tv_screen.setStyleSheet("background-color: rgb(255, 0, 0);")
                elif self.CHANNEL == 2:
                    self.tv_screen.setStyleSheet("background-color: rgb(0, 255, 0);")
                else:
                    self.tv_screen.setStyleSheet("background-color: rgb(0, 0, 255);")

    def channel_downward(self):
        """
        this will switch down a channel by 1
        once it reaches the minimum of 0 and is decreased again
        then it will go back up to 3
        """
        if self.STATUS:
            if self.CHANNEL > 0:
                self.CHANNEL -= 1
                self.channel_meter.setText(f"{self.CHANNEL}")
                if self.CHANNEL == 0:
                    self.tv_screen.setStyleSheet("background-color: rgb(255, 255, 255);")
                elif self.CHANNEL == 1:
                    self.tv_screen.setStyleSheet("background-color: rgb(255, 0, 0);")
                elif self.CHANNEL == 2:
                    self.tv_screen.setStyleSheet("background-color: rgb(0, 255, 0);")
                else:
                    self.tv_screen.setStyleSheet("background-color: rgb(0, 0, 255);")
            else:
                self.CHANNEL = 3
                self.channel_meter.setText(f"{self.CHANNEL}")
                if self.CHANNEL == 0:
                    self.tv_screen.setStyleSheet("background-color: rgb(255, 255, 255);")
                elif self.CHANNEL == 1:
                    self.tv_screen.setStyleSheet("background-color: rgb(255, 0, 0);")
                elif self.CHANNEL == 2:
                    self.tv_screen.setStyleSheet("background-color: rgb(0, 255, 0);")
                else:
                    self.tv_screen.setStyleSheet("background-color: rgb(0, 0, 255);")

    def volume_up(self):
        """
        This will turn up the volume by 1 and turn off muted if necessary
        and unlike channel if you reached the maximum or minimum
        it stays at that same number
        """
        if self.STATUS:
            self.MUTED = False
            self.vol_meter.setText(f"{self.VOLUME}")
            if self.VOLUME < 2:
                self.VOLUME += 1
                self.vol_meter.setText(f"{self.VOLUME}")

    def volume_down(self):
        """
        This will turn down the volume by 1 and turn off muted if necessary
        and unlike channel if you reached the maximum or minimum
        it stays at that same number
        """
        if self.STATUS:
            self.MUTED = False
            self.vol_meter.setText(f"{self.VOLUME}")
            if self.VOLUME > 0:
                self.VOLUME -= 1
                self.vol_meter.setText(f"{self.VOLUME}")