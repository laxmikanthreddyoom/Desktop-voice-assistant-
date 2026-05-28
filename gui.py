from PyQt5.QtWidgets import QApplication, QWidget
from PyQt5.QtCore import Qt, QPropertyAnimation, QRect
# from PyQt5.QtGui import QColorh  
import sys

class SiriUI(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("LARA")
        # self.setGeometry(600, 300, 200, 200)
        screen = QApplication.primaryScreen().geometry()

        window_width = 200
        window_height = 200

        x = (screen.width() - window_width) // 2
        y = screen.height() - window_height - 40   # 40px margin from bottom

        self.setGeometry(x, y, window_width, window_height)


        # Transparent window
        self.setAttribute(Qt.WA_TranslucentBackground)
        self.setWindowFlags(Qt.FramelessWindowHint | Qt.WindowStaysOnTopHint)

        # Animated circle
        self.circle = QWidget(self)
        self.circle.setGeometry(40, 40, 120, 120)
        self.circle.setStyleSheet(
            "background-color: rgba(0, 170, 255, 255); border-radius: 50px;"
        )

        self.animation = QPropertyAnimation(self.circle, b"geometry")
        self.animation.setDuration(800)
        self.animation.setStartValue(QRect(50, 50, 100, 100))
        self.animation.setEndValue(QRect(40, 40, 120, 120))
        self.animation.setLoopCount(-1)
        self.animation.start()

    def show_ui(self):
        self.show()

    def hide_ui(self):
        self.hide()


if __name__ == "__main__":
    app = QApplication(sys.argv)
    ui = SiriUI()
    ui.show_ui()
    sys.exit(app.exec_())
