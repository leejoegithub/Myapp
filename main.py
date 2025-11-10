"""
学生管理系统主程序入口
"""
import sys
from PySide6.QtWidgets import QApplication
from PySide6.QtGui import QIcon
from gui import StudentManagementGUI


def main():
    """主函数"""
    app = QApplication(sys.argv)
    
    # 设置应用程序信息
    app.setApplicationName("学生管理系统")
    app.setApplicationVersion("1.0.0")
    app.setOrganizationName("Student Management")
    
    # 设置应用程序图标
    # 尝试使用系统内置图标
    app_icon = QIcon.fromTheme("applications-education", 
                                QIcon.fromTheme("document-edit",
                                                QIcon.fromTheme("office-address-book")))
    
    # 如果系统图标不可用，创建一个简单的图标
    if app_icon.isNull():
        from PySide6.QtGui import QPixmap, QPainter, QColor
        from PySide6.QtCore import Qt
        pixmap = QPixmap(32, 32)
        pixmap.fill(QColor(70, 130, 180))  # 钢蓝色背景
        painter = QPainter(pixmap)
        painter.setPen(QColor(255, 255, 255))
        painter.setFont(painter.font())
        painter.drawText(pixmap.rect(), Qt.AlignCenter, "李")
        painter.end()
        app_icon = QIcon(pixmap)
    
    app.setWindowIcon(app_icon)
    
    # 创建主窗口
    window = StudentManagementGUI()
    window.show()
    
    # 运行应用程序
    sys.exit(app.exec())


if __name__ == "__main__":
    main()

