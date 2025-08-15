import sys
import random
from PyQt5.QtWidgets import QApplication, QWidget, QLabel
from PyQt5.QtGui import QPixmap, QMovie
from PyQt5.QtCore import Qt, QTimer, QPoint

class DesktopPet(QWidget):
    def __init__(self, gif_path):  # 接收GIF路径参数
        super().__init__()
        self.gif_path = gif_path  # 保存GIF路径
        self.gif_label = QLabel(self)
        self.init_window()
        self.load_gif()  # 加载指定路径的GIF

        # 宠物状态保持不变
        self.is_dragging = False
        self.drag_position = QPoint()
        self.move_direction = [random.choice([-2, -1, 1, 2]), random.choice([-2, -1, 1, 2])]
        
        self.move_timer = QTimer(self)
        self.move_timer.timeout.connect(self.move_randomly)
        self.move_timer.start(50)

    def init_window(self):
        self.setWindowFlags(
            Qt.FramelessWindowHint | 
            Qt.WindowStaysOnTopHint | 
            Qt.SubWindow
        )
        self.setAttribute(Qt.WA_TranslucentBackground)
        
        screen_geometry = QApplication.desktop().availableGeometry()
        self.screen_width = screen_geometry.width()
        self.screen_height = screen_geometry.height()
        
        # 随机初始位置，避免重叠
        self.setGeometry(
            random.randint(100, self.screen_width - 200),
            random.randint(100, self.screen_height - 200),
            200, 200
        )
        self.show()

    def load_gif(self):
        # 加载指定路径的GIF文件
        self.movie = QMovie(self.gif_path)
        
        if self.movie.isValid():
            self.movie.setScaledSize(self.size())
            self.gif_label.setMovie(self.movie)
            self.movie.start()
            self.gif_label.resize(self.size())
        else:
            pixmap = QPixmap(100, 100)
            pixmap.fill(Qt.red)
            self.gif_label.setPixmap(pixmap)
        
        self.gif_label.show()

    # 其他方法保持不变...
    def resizeEvent(self, event):
        if hasattr(self, 'gif_label'):
            if hasattr(self, 'movie') and self.movie.isValid():
                self.movie.setScaledSize(self.size())
            self.gif_label.resize(self.size())
        super().resizeEvent(event)

    def mousePressEvent(self, event):
        if event.button() == Qt.LeftButton:
            self.is_dragging = True
            self.drag_position = event.globalPos() - self.frameGeometry().topLeft()
            event.accept()
        elif event.button() == Qt.RightButton:
            QApplication.quit()

    def mouseMoveEvent(self, event):
        if self.is_dragging and event.buttons() & Qt.LeftButton:
            self.move(event.globalPos() - self.drag_position)
            event.accept()

    def mouseReleaseEvent(self, event):
        self.is_dragging = False

    def move_randomly(self):
        current_pos = self.pos()
        new_x = current_pos.x() + self.move_direction[0]
        new_y = current_pos.y() + self.move_direction[1]
        
        if new_x <= 0 or new_x + self.width() >= self.screen_width:
            self.move_direction[0] = -self.move_direction[0]
        if new_y <= 0 or new_y + self.height() >= self.screen_height:
            self.move_direction[1] = -self.move_direction[1]
        
        if random.random() < 0.01:
            self.move_direction[0] = random.choice([-2, -1, 1, 2])
        if random.random() < 0.01:
            self.move_direction[1] = random.choice([-2, -1, 1, 2])
        
        self.move(new_x, new_y)

if __name__ == "__main__":
    app = QApplication(sys.argv)
    
    # 生成多个宠物窗口，每个窗口播放不同的GIF
    # 替换为你的GIF文件路径列表
    gif_files = [
        "pet_1.gif",
        "pet_2.gif",
        "pet_3.gif"
    ]
    
    # 创建并显示所有宠物窗口
    pets = [DesktopPet(gif) for gif in gif_files]
    
    sys.exit(app.exec_())