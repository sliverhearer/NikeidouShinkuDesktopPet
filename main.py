import sys
import random
import time
from PyQt5.QtWidgets import QApplication, QWidget
from PyQt5.QtGui import QPixmap, QPainter, QCursor
from PyQt5.QtCore import Qt, QTimer, QPoint

class DesktopPet(QWidget):
    def __init__(self):
        super().__init__()
        # 窗口设置
        self.init_window()
        
        # 加载宠物图片（这里使用多张图片实现动画）
        self.frames = []
        self.load_frames()
        self.current_frame = 0
        
        # 宠物状态
        self.is_dragging = False
        self.drag_position = QPoint()
        self.move_direction = [random.choice([-2, -1, 1, 2]), random.choice([-2, -1, 1, 2])]
        
        # 定时器控制动画和移动
        self.animation_timer = QTimer(self)
        self.animation_timer.timeout.connect(self.update_frame)
        self.animation_timer.start(1000)  # 每100ms更新一帧
        
        self.move_timer = QTimer(self)
        self.move_timer.timeout.connect(self.move_randomly)
        self.move_timer.start(50)  # 每50ms移动一次

    def init_window(self):
        # 设置窗口无边框、置顶、透明
        self.setWindowFlags(
            Qt.FramelessWindowHint |  # 无边框
            Qt.WindowStaysOnTopHint |  # 窗口置顶
            Qt.SubWindow  # 子窗口
        )
        self.setAttribute(Qt.WA_TranslucentBackground)  # 背景透明
        
        # 获取屏幕尺寸
        screen_geometry = QApplication.desktop().availableGeometry()
        self.screen_width = screen_geometry.width()
        self.screen_height = screen_geometry.height()
        
        # 初始位置
        self.setGeometry(100, 100, 200, 200)
        self.show()

    def load_frames(self):
        # 这里假设你有一系列命名为pet_0.png, pet_1.png...的图片
        # 实际使用时请替换为你的图片路径
        try:
            for i in range(5):  # 假设有4帧动画
                frame = QPixmap(f"pet_{i}.png")
                if not frame.isNull():
                    self.frames.append(frame.scaled(200, 200, Qt.KeepAspectRatio, Qt.SmoothTransformation))
        except:
            # 如果加载失败，使用一个简单的红色方块代替
            for _ in range(4):
                pixmap = QPixmap(100, 100)
                pixmap.fill(Qt.red)
                self.frames.append(pixmap)

    def paintEvent(self, event):
        if self.frames:
            painter = QPainter(self)
            painter.drawPixmap(0, 0, self.frames[self.current_frame])

    def update_frame(self):
        # 更新动画帧
        if self.frames:
            self.current_frame = (self.current_frame + 1) % len(self.frames)
            self.update()

    def mousePressEvent(self, event):
        # 鼠标按下时开始拖拽
        if event.button() == Qt.LeftButton:
            self.is_dragging = True
            self.drag_position = event.globalPos() - self.frameGeometry().topLeft()
            event.accept()
        # 右键点击关闭程序
        elif event.button() == Qt.RightButton:
            QApplication.quit()

    def mouseMoveEvent(self, event):
        # 鼠标移动时拖拽窗口
        if self.is_dragging and event.buttons() & Qt.LeftButton:
            self.move(event.globalPos() - self.drag_position)
            event.accept()

    def mouseReleaseEvent(self, event):
        # 鼠标释放时结束拖拽
        self.is_dragging = False

    def move_randomly(self):
        # 随机移动
        current_pos = self.pos()
        new_x = current_pos.x() + self.move_direction[0]
        new_y = current_pos.y() + self.move_direction[1]
        
        # 碰到边界反弹
        if new_x <= 0 or new_x + self.width() >= self.screen_width:
            self.move_direction[0] = -self.move_direction[0]
        if new_y <= 0 or new_y + self.height() >= self.screen_height:
            self.move_direction[1] = -self.move_direction[1]
        
        # 随机改变方向（增加随机性）
        if random.random() < 0.01:  # 1%的概率改变X方向
            self.move_direction[0] = random.choice([-2, -1, 1, 2])
        if random.random() < 0.01:  # 1%的概率改变Y方向
            self.move_direction[1] = random.choice([-2, -1, 1, 2])
        
        # 应用新位置
        self.move(new_x, new_y)

if __name__ == "__main__":
    app = QApplication(sys.argv)
    pet = DesktopPet()
    sys.exit(app.exec_())
