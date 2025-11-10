"""
PySide6 GUI界面模块
提供学生管理系统的图形用户界面
"""
from PySide6.QtWidgets import (
    QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QLabel, QLineEdit, QPushButton, QTableWidget, QTableWidgetItem,
    QMessageBox, QGroupBox, QFormLayout, QTextEdit
)
from PySide6.QtGui import QAction, QIcon, QActionGroup
from PySide6.QtCore import Qt, QTimer, QDateTime
from typing import Tuple
import re
from database import StudentDB


class StudentManagementGUI(QMainWindow):
    """学生管理系统主窗口"""
    
    def __init__(self):
        super().__init__()
        self.db = StudentDB()
        self.current_student_id = None
        self.current_theme = "system"  # 当前主题：system, light, dark
        self.init_ui()
        self.load_students()
    
    def init_ui(self):
        """初始化用户界面"""
        self.setWindowTitle("学生管理系统 - CRUD应用程序")
        self.setGeometry(100, 100, 1200, 700)
        
        # 设置窗口图标
        self.set_window_icon()
        
        # 创建菜单栏
        self.create_menu_bar()
        
        # 创建中央部件
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        # 主布局
        main_layout = QHBoxLayout(central_widget)
        
        # 左侧：表单区域
        left_panel = self.create_form_panel()
        main_layout.addWidget(left_panel, 1)
        
        # 右侧：列表区域
        right_panel = self.create_list_panel()
        main_layout.addWidget(right_panel, 2)
        
        # 设置样式
        self.apply_theme(self.current_theme)
        
        # 创建状态栏
        self.init_status_bar()
    
    def apply_theme(self, theme: str):
        """应用主题样式
        
        Args:
            theme: 主题名称，可选值：'system', 'light', 'dark'
        """
        self.current_theme = theme
        
        if theme == "light":
            stylesheet = self.get_light_theme()
        elif theme == "dark":
            stylesheet = self.get_dark_theme()
        else:  # system
            stylesheet = self.get_system_theme()
        
        self.setStyleSheet(stylesheet)
        
        # 更新主题菜单的选中状态（QActionGroup会自动处理，但为了确保正确，我们手动设置）
        if hasattr(self, 'theme_menu'):
            for action in self.theme_menu.actions():
                if action.data() == theme:
                    action.setChecked(True)
                    break
    
    def get_system_theme(self) -> str:
        """获取系统主题样式（使用系统调色板）"""
        return """
            QMainWindow {
                background-color: #f5f5f5;
            }
            QGroupBox {
                font-weight: bold;
                font-family: "SimHei", "Microsoft YaHei", "黑体", sans-serif;
                color: black;
                border: 2px solid #cccccc;
                border-radius: 5px;
                margin-top: 10px;
                padding-top: 10px;
            }
            QGroupBox::title {
                subcontrol-origin: margin;
                left: 10px;
                padding: 0 5px;
                color: black;
                font-family: "SimHei", "Microsoft YaHei", "黑体", sans-serif;
                font-weight: bold;
            }
            QPushButton {
                background-color: #4CAF50;
                color: white;
                border: none;
                padding: 8px 16px;
                border-radius: 4px;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: #45a049;
            }
            QPushButton:pressed {
                background-color: #3d8b40;
            }
            QPushButton#updateBtn {
                background-color: #2196F3;
            }
            QPushButton#updateBtn:hover {
                background-color: #0b7dda;
            }
            QPushButton#deleteBtn {
                background-color: #f44336;
            }
            QPushButton#deleteBtn:hover {
                background-color: #da190b;
            }
            QPushButton#clearBtn {
                background-color: #ff9800;
            }
            QPushButton#clearBtn:hover {
                background-color: #e68900;
            }
            QLineEdit {
                padding: 6px 8px;
                border: 2px solid palette(mid);
                border-radius: 4px;
                background-color: palette(base);
                color: palette(text);
                selection-background-color: palette(highlight);
                selection-color: palette(highlighted-text);
                font-size: 13px;
            }
            QLineEdit:focus {
                border: 2px solid palette(highlight);
                background-color: palette(base);
                color: palette(text);
            }
            QLineEdit:hover {
                border: 2px solid palette(highlight);
            }
            QLineEdit:disabled {
                background-color: palette(button);
                color: palette(mid);
                border: 2px solid palette(mid);
            }
            QTextEdit {
                padding: 6px 8px;
                border: 2px solid palette(mid);
                border-radius: 4px;
                background-color: palette(base);
                color: palette(text);
                selection-background-color: palette(highlight);
                selection-color: palette(highlighted-text);
                font-family: "KaiTi", "楷体", "STKaiti", serif;
                font-size: 13px;
            }
            QTextEdit:focus {
                border: 2px solid palette(highlight);
                background-color: palette(base);
                color: palette(text);
            }
            QTextEdit:hover {
                border: 2px solid palette(highlight);
            }
            QTextEdit:disabled {
                background-color: palette(button);
                color: palette(mid);
                border: 2px solid palette(mid);
            }
            QTableWidget {
                border: 1px solid #ddd;
                gridline-color: #ddd;
            }
            QTableWidget::item:selected {
                background-color: #b3d9ff;
            }
            QLabel {
                color: black;
            }
            QMessageBox {
                background-color: white;
            }
            QMessageBox QLabel {
                background-color: white;
                color: black;
                font-family: "SimSun", "宋体", "NSimSun", serif;
            }
            QMessageBox QPushButton {
                background-color: #4CAF50;
                color: white;
                border: none;
                padding: 6px 20px;
                border-radius: 4px;
                font-weight: bold;
                min-width: 80px;
            }
            QMessageBox QPushButton:hover {
                background-color: #45a049;
            }
            QMessageBox QPushButton:pressed {
                background-color: #3d8b40;
            }
            QStatusBar {
                background-color: #f0f0f0;
                color: black;
                border-top: 1px solid #ddd;
                padding: 2px;
            }
            QMenuBar {
                background-color: #ffffff;
                color: black;
                font-family: "SimHei", "Microsoft YaHei", "黑体", sans-serif;
                font-weight: bold;
                font-size: 12px;
                padding: 2px;
            }
            QMenuBar::item {
                background-color: transparent;
                padding: 4px 8px;
            }
            QMenuBar::item:selected {
                background-color: #e0e0e0;
            }
            QMenu {
                background-color: #ffffff;
                color: black;
                font-family: "SimHei", "Microsoft YaHei", "黑体", sans-serif;
                font-weight: bold;
                border: 1px solid #ccc;
                padding: 2px;
            }
            QMenu::item {
                padding: 4px 20px 4px 8px;
            }
            QMenu::item:selected {
                background-color: #e0e0e0;
            }
        """
    
    def get_light_theme(self) -> str:
        """获取白色主题样式"""
        return """
            QMainWindow {
                background-color: #ffffff;
            }
            QGroupBox {
                font-weight: bold;
                font-family: "SimHei", "Microsoft YaHei", "黑体", sans-serif;
                color: #000000;
                border: 2px solid #cccccc;
                border-radius: 5px;
                margin-top: 10px;
                padding-top: 10px;
                background-color: #fafafa;
            }
            QGroupBox::title {
                subcontrol-origin: margin;
                left: 10px;
                padding: 0 5px;
                color: #000000;
                font-family: "SimHei", "Microsoft YaHei", "黑体", sans-serif;
                font-weight: bold;
            }
            QPushButton {
                background-color: #4CAF50;
                color: white;
                border: none;
                padding: 8px 16px;
                border-radius: 4px;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: #45a049;
            }
            QPushButton:pressed {
                background-color: #3d8b40;
            }
            QPushButton#updateBtn {
                background-color: #2196F3;
            }
            QPushButton#updateBtn:hover {
                background-color: #0b7dda;
            }
            QPushButton#deleteBtn {
                background-color: #f44336;
            }
            QPushButton#deleteBtn:hover {
                background-color: #da190b;
            }
            QPushButton#clearBtn {
                background-color: #ff9800;
            }
            QPushButton#clearBtn:hover {
                background-color: #e68900;
            }
            QLineEdit {
                padding: 6px 8px;
                border: 2px solid #999999;
                border-radius: 4px;
                background-color: #ffffff;
                color: #000000;
                selection-background-color: #0078d4;
                selection-color: #ffffff;
                font-size: 13px;
            }
            QLineEdit:focus {
                border: 2px solid #0078d4;
                background-color: #ffffff;
                color: #000000;
            }
            QLineEdit:hover {
                border: 2px solid #0078d4;
            }
            QLineEdit:disabled {
                background-color: #f0f0f0;
                color: #999999;
                border: 2px solid #cccccc;
            }
            QTextEdit {
                padding: 6px 8px;
                border: 2px solid #999999;
                border-radius: 4px;
                background-color: #ffffff;
                color: #000000;
                selection-background-color: #0078d4;
                selection-color: #ffffff;
                font-family: "KaiTi", "楷体", "STKaiti", serif;
                font-size: 13px;
            }
            QTextEdit:focus {
                border: 2px solid #0078d4;
                background-color: #ffffff;
                color: #000000;
            }
            QTextEdit:hover {
                border: 2px solid #0078d4;
            }
            QTextEdit:disabled {
                background-color: #f0f0f0;
                color: #999999;
                border: 2px solid #cccccc;
            }
            QTableWidget {
                border: 1px solid #cccccc;
                gridline-color: #cccccc;
                background-color: #ffffff;
                color: #000000;
            }
            QTableWidget::item:selected {
                background-color: #0078d4;
                color: #ffffff;
            }
            QTableWidget::item {
                color: #000000;
            }
            QLabel {
                color: #000000;
            }
            QMessageBox {
                background-color: #ffffff;
            }
            QMessageBox QLabel {
                background-color: #ffffff;
                color: #000000;
                font-family: "SimSun", "宋体", "NSimSun", serif;
            }
            QMessageBox QPushButton {
                background-color: #4CAF50;
                color: white;
                border: none;
                padding: 6px 20px;
                border-radius: 4px;
                font-weight: bold;
                min-width: 80px;
            }
            QMessageBox QPushButton:hover {
                background-color: #45a049;
            }
            QMessageBox QPushButton:pressed {
                background-color: #3d8b40;
            }
            QStatusBar {
                background-color: #f0f0f0;
                color: #000000;
                border-top: 1px solid #cccccc;
                padding: 2px;
            }
            QMenuBar {
                background-color: #ffffff;
                color: #000000;
                font-family: "SimHei", "Microsoft YaHei", "黑体", sans-serif;
                font-weight: bold;
                font-size: 12px;
                padding: 2px;
            }
            QMenuBar::item {
                background-color: transparent;
                padding: 4px 8px;
            }
            QMenuBar::item:selected {
                background-color: #e0e0e0;
            }
            QMenu {
                background-color: #ffffff;
                color: #000000;
                font-family: "SimHei", "Microsoft YaHei", "黑体", sans-serif;
                font-weight: bold;
                border: 1px solid #cccccc;
                padding: 2px;
            }
            QMenu::item {
                padding: 4px 20px 4px 8px;
            }
            QMenu::item:selected {
                background-color: #e0e0e0;
            }
        """
    
    def get_dark_theme(self) -> str:
        """获取黑色主题样式"""
        return """
            QMainWindow {
                background-color: #1e1e1e;
            }
            QGroupBox {
                font-weight: bold;
                font-family: "SimHei", "Microsoft YaHei", "黑体", sans-serif;
                color: #ffffff;
                border: 2px solid #555555;
                border-radius: 5px;
                margin-top: 10px;
                padding-top: 10px;
                background-color: #2d2d2d;
            }
            QGroupBox::title {
                subcontrol-origin: margin;
                left: 10px;
                padding: 0 5px;
                color: #ffffff;
                font-family: "SimHei", "Microsoft YaHei", "黑体", sans-serif;
                font-weight: bold;
            }
            QPushButton {
                background-color: #4CAF50;
                color: white;
                border: none;
                padding: 8px 16px;
                border-radius: 4px;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: #45a049;
            }
            QPushButton:pressed {
                background-color: #3d8b40;
            }
            QPushButton#updateBtn {
                background-color: #2196F3;
            }
            QPushButton#updateBtn:hover {
                background-color: #0b7dda;
            }
            QPushButton#deleteBtn {
                background-color: #f44336;
            }
            QPushButton#deleteBtn:hover {
                background-color: #da190b;
            }
            QPushButton#clearBtn {
                background-color: #ff9800;
            }
            QPushButton#clearBtn:hover {
                background-color: #e68900;
            }
            QLineEdit {
                padding: 6px 8px;
                border: 2px solid #666666;
                border-radius: 4px;
                background-color: #2d2d2d;
                color: #ffffff;
                selection-background-color: #0078d4;
                selection-color: #ffffff;
                font-size: 13px;
            }
            QLineEdit:focus {
                border: 2px solid #0078d4;
                background-color: #2d2d2d;
                color: #ffffff;
            }
            QLineEdit:hover {
                border: 2px solid #0078d4;
            }
            QLineEdit:disabled {
                background-color: #1e1e1e;
                color: #666666;
                border: 2px solid #444444;
            }
            QTextEdit {
                padding: 6px 8px;
                border: 2px solid #666666;
                border-radius: 4px;
                background-color: #2d2d2d;
                color: #ffffff;
                selection-background-color: #0078d4;
                selection-color: #ffffff;
                font-family: "KaiTi", "楷体", "STKaiti", serif;
                font-size: 13px;
            }
            QTextEdit:focus {
                border: 2px solid #0078d4;
                background-color: #2d2d2d;
                color: #ffffff;
            }
            QTextEdit:hover {
                border: 2px solid #0078d4;
            }
            QTextEdit:disabled {
                background-color: #1e1e1e;
                color: #666666;
                border: 2px solid #444444;
            }
            QTableWidget {
                border: 1px solid #555555;
                gridline-color: #555555;
                background-color: #2d2d2d;
                color: #ffffff;
            }
            QTableWidget::item:selected {
                background-color: #0078d4;
                color: #ffffff;
            }
            QTableWidget::item {
                color: #ffffff;
            }
            QLabel {
                color: #ffffff;
            }
            QMessageBox {
                background-color: #2d2d2d;
            }
            QMessageBox QLabel {
                background-color: #2d2d2d;
                color: #ffffff;
                font-family: "SimSun", "宋体", "NSimSun", serif;
            }
            QMessageBox QPushButton {
                background-color: #4CAF50;
                color: white;
                border: none;
                padding: 6px 20px;
                border-radius: 4px;
                font-weight: bold;
                min-width: 80px;
            }
            QMessageBox QPushButton:hover {
                background-color: #45a049;
            }
            QMessageBox QPushButton:pressed {
                background-color: #3d8b40;
            }
            QStatusBar {
                background-color: #2d2d2d;
                color: #ffffff;
                border-top: 1px solid #555555;
                padding: 2px;
            }
            QMenuBar {
                background-color: #2d2d2d;
                color: #ffffff;
                font-family: "SimHei", "Microsoft YaHei", "黑体", sans-serif;
                font-weight: bold;
                font-size: 12px;
                padding: 2px;
            }
            QMenuBar::item {
                background-color: transparent;
                padding: 4px 8px;
            }
            QMenuBar::item:selected {
                background-color: #404040;
            }
            QMenu {
                background-color: #2d2d2d;
                color: #ffffff;
                font-family: "SimHei", "Microsoft YaHei", "黑体", sans-serif;
                font-weight: bold;
                border: 1px solid #555555;
                padding: 2px;
            }
            QMenu::item {
                padding: 4px 20px 4px 8px;
            }
            QMenu::item:selected {
                background-color: #404040;
            }
        """
    
    def init_status_bar(self):
        """初始化状态栏"""
        status_bar = self.statusBar()
        
        # 左侧：显示选中数据的行列信息
        self.status_position_label = QLabel("行: - | 列: -")
        self.status_position_label.setStyleSheet("padding-left: 10px;")
        status_bar.addWidget(self.status_position_label)
        
        # 右侧：显示系统时间和日期
        self.status_time_label = QLabel()
        self.status_time_label.setStyleSheet("padding-right: 10px;")
        status_bar.addPermanentWidget(self.status_time_label)
        
        # 创建定时器更新时间
        self.timer = QTimer(self)
        self.timer.timeout.connect(self.update_status_time)
        self.timer.start(1000)  # 每秒更新一次
        
        # 立即更新一次时间
        self.update_status_time()
        
        # 初始化行列信息
        self.update_status_position()
    
    def update_status_time(self):
        """更新状态栏时间"""
        current_datetime = QDateTime.currentDateTime()
        time_str = current_datetime.toString("yyyy-MM-dd HH:mm:ss")
        self.status_time_label.setText(time_str)
    
    def update_status_position(self):
        """更新状态栏行列信息"""
        # 使用 currentRow() 和 currentColumn() 获取当前行和列
        # 这样即使整行选择也能正确显示当前列
        row = self.table.currentRow()
        column = self.table.currentColumn()
        
        if row >= 0:
            # 获取列名
            column_header = self.table.horizontalHeaderItem(column)
            column_name = column_header.text() if column_header else f"列{column + 1}"
            self.status_position_label.setText(f"行: {row + 1} | 列: {column_name}")
        else:
            self.status_position_label.setText("行: - | 列: -")
    
    def set_window_icon(self):
        """设置窗口图标"""
        # 尝试使用系统内置图标，如果失败则使用默认图标
        # 使用教育/学校相关的图标
        icon = QIcon.fromTheme("applications-education", 
                               QIcon.fromTheme("document-edit",
                                               QIcon.fromTheme("office-address-book")))
        
        # 如果系统图标不可用，创建一个简单的图标
        if icon.isNull():
            # 创建一个简单的图标（使用内置的图标样式）
            from PySide6.QtGui import QPixmap, QPainter, QColor
            pixmap = QPixmap(32, 32)
            pixmap.fill(QColor(70, 130, 180))  # 钢蓝色背景
            painter = QPainter(pixmap)
            painter.setPen(QColor(255, 255, 255))
            painter.setFont(painter.font())
            painter.drawText(pixmap.rect(), Qt.AlignCenter, "学")
            painter.end()
            icon = QIcon(pixmap)
        
        self.setWindowIcon(icon)
    
    def create_menu_bar(self):
        """创建菜单栏"""
        menu_bar = self.menuBar()
        
        # 创建菜单
        create_menu = menu_bar.addMenu("创建")
        update_menu = menu_bar.addMenu("更新")
        delete_menu = menu_bar.addMenu("删除")
        self.theme_menu = menu_bar.addMenu("主题")
        help_menu = menu_bar.addMenu("帮助")
        about_menu = menu_bar.addMenu("应用版本")
        
        # 创建菜单项
        # 创建菜单
        create_action = QAction("创建学生", self)
        create_action.setShortcut("Ctrl+N")
        create_action.triggered.connect(self.create_student)
        create_menu.addAction(create_action)
        
        # 更新菜单
        update_action = QAction("更新学生", self)
        update_action.setShortcut("Ctrl+U")
        update_action.triggered.connect(self.update_student)
        update_menu.addAction(update_action)
        
        # 删除菜单
        delete_action = QAction("删除学生", self)
        delete_action.setShortcut("Ctrl+D")
        delete_action.triggered.connect(self.delete_student)
        delete_menu.addAction(delete_action)
        
        # 主题菜单
        theme_group = QActionGroup(self)
        theme_group.setExclusive(True)  # 确保只有一个选项被选中
        
        system_theme_action = QAction("系统主题", self)
        system_theme_action.setCheckable(True)
        system_theme_action.setData("system")
        system_theme_action.triggered.connect(lambda: self.apply_theme("system"))
        theme_group.addAction(system_theme_action)
        if self.current_theme == "system":
            system_theme_action.setChecked(True)
        self.theme_menu.addAction(system_theme_action)
        
        light_theme_action = QAction("白色主题", self)
        light_theme_action.setCheckable(True)
        light_theme_action.setData("light")
        light_theme_action.triggered.connect(lambda: self.apply_theme("light"))
        theme_group.addAction(light_theme_action)
        if self.current_theme == "light":
            light_theme_action.setChecked(True)
        self.theme_menu.addAction(light_theme_action)
        
        dark_theme_action = QAction("黑色主题", self)
        dark_theme_action.setCheckable(True)
        dark_theme_action.setData("dark")
        dark_theme_action.triggered.connect(lambda: self.apply_theme("dark"))
        theme_group.addAction(dark_theme_action)
        if self.current_theme == "dark":
            dark_theme_action.setChecked(True)
        self.theme_menu.addAction(dark_theme_action)
        
        # 帮助菜单
        help_action = QAction("使用帮助", self)
        help_action.setShortcut("F1")
        help_action.triggered.connect(self.show_help)
        help_menu.addAction(help_action)
        
        help_menu.addSeparator()
        
        about_action = QAction("关于", self)
        about_action.triggered.connect(self.show_about)
        help_menu.addAction(about_action)
        
        # 应用版本菜单
        version_action = QAction("版本信息", self)
        version_action.triggered.connect(self.show_version)
        about_menu.addAction(version_action)
    
    def show_help(self):
        """显示帮助信息"""
        help_text = """
        <h3>学生管理系统使用帮助</h3>
        <p><b>创建学生：</b></p>
        <ul>
            <li>在左侧表单中填写学生信息</li>
            <li>姓名是必填项</li>
            <li>点击"创建学生"按钮或使用快捷键 Ctrl+N</li>
        </ul>
        <p><b>更新学生：</b></p>
        <ul>
            <li>在右侧列表中双击或单击选中学生记录</li>
            <li>学生信息会自动加载到左侧表单</li>
            <li>修改信息后点击"更新学生"按钮或使用快捷键 Ctrl+U</li>
        </ul>
        <p><b>删除学生：</b></p>
        <ul>
            <li>在右侧列表中选中要删除的学生记录</li>
            <li>点击"删除选中"按钮或使用快捷键 Ctrl+D</li>
            <li>确认删除操作</li>
        </ul>
        <p><b>搜索功能：</b></p>
        <ul>
            <li>在搜索框中输入关键词</li>
            <li>系统会自动搜索姓名、年级、邮箱、电话字段</li>
        </ul>
        <p><b>排序功能：</b></p>
        <ul>
            <li>点击表头可以按该列进行升序/降序排序</li>
        </ul>
        """
        QMessageBox.information(self, "使用帮助", help_text)
    
    def show_about(self):
        """显示关于信息"""
        about_text = """
        <h3>关于学生管理系统</h3>
        <p>这是一个功能完整的学生信息管理系统，</p>
        <p>支持学生的增删改查操作。</p>
        <p><b>开发技术：</b></p>
        <ul>
            <li>Python 3</li>
            <li>PySide6 (Qt6)</li>
            <li>SQLite3 数据库</li>
        </ul>
        """
        QMessageBox.about(self, "关于", about_text)
    
    def show_version(self):
        """显示版本信息"""
        version_text = """
        <h3>学生管理系统</h3>
        <p><b>版本：</b>1.0.0</p>
        <p><b>发布日期：</b>2025年</p>
        <p><b>功能特性：</b></p>
        <ul>
            <li>学生信息的创建、更新、删除</li>
            <li>学生信息搜索功能</li>
            <li>表格排序功能</li>
            <li>数据持久化存储</li>
        </ul>
        """
        QMessageBox.information(self, "版本信息", version_text)
    
    def create_form_panel(self) -> QGroupBox:
        """创建表单面板"""
        form_group = QGroupBox("学生信息")
        form_layout = QFormLayout()
        
        # 姓名输入
        self.name_input = QLineEdit()
        self.name_input.setPlaceholderText("请输入学生姓名")
        form_layout.addRow("姓名:", self.name_input)
        
        # 年龄输入
        self.age_input = QLineEdit()
        self.age_input.setPlaceholderText("请输入年龄")
        form_layout.addRow("年龄:", self.age_input)
        
        # 年级输入
        self.grade_input = QLineEdit()
        self.grade_input.setPlaceholderText("例如：一年级、二年级")
        form_layout.addRow("年级:", self.grade_input)
        
        # 邮箱输入
        self.email_input = QLineEdit()
        self.email_input.setPlaceholderText("example@email.com")
        form_layout.addRow("邮箱:", self.email_input)
        
        # 电话输入
        self.phone_input = QLineEdit()
        self.phone_input.setPlaceholderText("请输入电话号码")
        form_layout.addRow("电话:", self.phone_input)
        
        # 地址输入
        self.address_input = QTextEdit()
        self.address_input.setPlaceholderText("请输入地址")
        self.address_input.setMaximumHeight(80)
        form_layout.addRow("地址:", self.address_input)
        
        # 按钮区域
        button_layout = QVBoxLayout()
        
        # 创建按钮
        self.create_btn = QPushButton("创建学生")
        self.create_btn.clicked.connect(self.create_student)
        button_layout.addWidget(self.create_btn)
        
        # 更新按钮
        self.update_btn = QPushButton("更新学生")
        self.update_btn.setObjectName("updateBtn")
        self.update_btn.clicked.connect(self.update_student)
        self.update_btn.setEnabled(False)
        button_layout.addWidget(self.update_btn)
        
        # 清除按钮
        self.clear_btn = QPushButton("清除表单")
        self.clear_btn.setObjectName("clearBtn")
        self.clear_btn.clicked.connect(self.clear_form)
        button_layout.addWidget(self.clear_btn)
        
        form_layout.addRow(button_layout)
        form_group.setLayout(form_layout)
        
        return form_group
    
    def create_list_panel(self) -> QGroupBox:
        """创建列表面板"""
        list_group = QGroupBox("学生列表")
        list_layout = QVBoxLayout()
        
        # 搜索区域
        search_layout = QHBoxLayout()
        search_label = QLabel("搜索:")
        self.search_input = QLineEdit()
        self.search_input.setPlaceholderText("输入关键词搜索...")
        self.search_input.textChanged.connect(self.search_students)
        search_btn = QPushButton("搜索")
        search_btn.clicked.connect(self.search_students)
        
        search_layout.addWidget(search_label)
        search_layout.addWidget(self.search_input)
        search_layout.addWidget(search_btn)
        list_layout.addLayout(search_layout)
        
        # 表格
        self.table = QTableWidget()
        self.table.setColumnCount(7)
        self.table.setHorizontalHeaderLabels([
            "ID", "姓名", "年龄", "年级", "邮箱", "电话", "地址"
        ])
        self.table.horizontalHeader().setStretchLastSection(True)
        self.table.setSelectionBehavior(QTableWidget.SelectRows)
        self.table.setSelectionMode(QTableWidget.SingleSelection)
        self.table.setEditTriggers(QTableWidget.NoEditTriggers)
        # 启用列排序功能
        self.table.setSortingEnabled(True)
        self.table.cellDoubleClicked.connect(self.load_student_to_form)
        self.table.itemSelectionChanged.connect(self.on_table_selection_changed)
        # 监听当前单元格变化，更新状态栏列值
        self.table.currentCellChanged.connect(self.update_status_position)
        list_layout.addWidget(self.table)
        
        # 操作按钮
        action_layout = QHBoxLayout()
        
        self.refresh_btn = QPushButton("刷新列表")
        self.refresh_btn.clicked.connect(self.load_students)
        action_layout.addWidget(self.refresh_btn)
        
        self.delete_btn = QPushButton("删除选中")
        self.delete_btn.setObjectName("deleteBtn")
        self.delete_btn.clicked.connect(self.delete_student)
        action_layout.addWidget(self.delete_btn)
        
        list_layout.addLayout(action_layout)
        list_group.setLayout(list_layout)
        
        return list_group
    
    def clear_form(self):
        """清除表单"""
        self.name_input.clear()
        self.age_input.clear()
        self.grade_input.clear()
        self.email_input.clear()
        self.phone_input.clear()
        self.address_input.clear()
        self.current_student_id = None
        self.update_btn.setEnabled(False)
        self.update_btn.setText("更新学生")
        self.create_btn.setEnabled(True)
        # 更新状态栏行列信息
        self.update_status_position()
    
    def get_form_data(self) -> dict:
        """获取表单数据"""
        data = {
            'name': self.name_input.text().strip(),
            'age': self.age_input.text().strip(),
            'grade': self.grade_input.text().strip(),
            'email': self.email_input.text().strip(),
            'phone': self.phone_input.text().strip(),
            'address': self.address_input.toPlainText().strip()
        }
        
        # 转换年龄为整数
        if data['age']:
            try:
                data['age'] = int(data['age'])
            except ValueError:
                data['age'] = None
        else:
            data['age'] = None
        
        # 空字符串转换为None
        for key in ['grade', 'email', 'phone', 'address']:
            if not data[key]:
                data[key] = None
        
        return data
    
    def validate_form_data(self, data: dict) -> Tuple[bool, str]:
        """
        验证表单数据
        
        Returns:
            (是否有效, 错误消息)
        """
        # 验证姓名
        if not data['name']:
            return False, "请输入学生姓名！"
        
        if len(data['name']) > 50:
            return False, "姓名长度不能超过50个字符！"
        
        # 验证年龄
        if data['age'] is not None:
            if data['age'] < 0 or data['age'] > 150:
                return False, "年龄必须在0-150之间！"
        
        # 验证邮箱格式
        if data['email']:
            email_pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
            if not re.match(email_pattern, data['email']):
                return False, "邮箱格式不正确！"
        
        # 验证电话格式（简单验证）
        if data['phone']:
            phone_digits = ''.join(filter(str.isdigit, data['phone']))
            if len(phone_digits) < 7 or len(phone_digits) > 15:
                return False, "电话号码格式不正确！"
        
        return True, ""
    
    def create_student(self):
        """创建学生"""
        data = self.get_form_data()
        
        if not data['name']:
            QMessageBox.warning(self, "警告", "请输入学生姓名！")
            return
        
        try:
            student_id = self.db.create_student(
                name=data['name'],
                age=data['age'],
                grade=data['grade'],
                email=data['email'],
                phone=data['phone'],
                address=data['address']
            )
            QMessageBox.information(self, "成功", f"学生创建成功！ID: {student_id}")
            self.clear_form()
            self.load_students()
        except Exception as e:
            QMessageBox.critical(self, "错误", f"创建学生失败：{str(e)}")
    
    def update_student(self):
        """更新学生"""
        if not self.current_student_id:
            QMessageBox.warning(self, "警告", "请先选择要更新的学生！\n提示：双击表格中的学生记录或单击选中后会自动加载到表单。")
            return
        
        # 获取原始数据用于对比
        original_student = self.db.get_student_by_id(self.current_student_id)
        if not original_student:
            QMessageBox.warning(self, "警告", "无法找到要更新的学生记录！")
            self.clear_form()
            return
        
        # 获取表单数据
        data = self.get_form_data()
        
        # 验证数据
        is_valid, error_msg = self.validate_form_data(data)
        if not is_valid:
            QMessageBox.warning(self, "数据验证失败", error_msg)
            return
        
        # 检查是否有变化
        has_changes = (
            data['name'] != original_student.get('name', '') or
            data['age'] != original_student.get('age') or
            data['grade'] != original_student.get('grade', '') or
            data['email'] != original_student.get('email', '') or
            data['phone'] != original_student.get('phone', '') or
            data['address'] != original_student.get('address', '')
        )
        
        if not has_changes:
            QMessageBox.information(self, "提示", "没有检测到任何更改，无需更新。")
            return
        
        # 确认更新
        reply = QMessageBox.question(
            self, "确认更新",
            f"确定要更新ID为 {self.current_student_id} 的学生信息吗？",
            QMessageBox.Yes | QMessageBox.No,
            QMessageBox.No
        )
        
        if reply != QMessageBox.Yes:
            return
        
        try:
            success = self.db.update_student(
                student_id=self.current_student_id,
                name=data['name'],
                age=data['age'],
                grade=data['grade'],
                email=data['email'],
                phone=data['phone'],
                address=data['address']
            )
            
            if success:
                # 保存当前选中的行号，用于更新后重新选中
                selected_rows = self.table.selectedItems()
                was_selected = len(selected_rows) > 0
                
                QMessageBox.information(
                    self, "成功", 
                    f"学生信息更新成功！\n学生ID: {self.current_student_id}\n姓名: {data['name']}"
                )
                
                # 重新加载列表
                self.load_students()
                
                # 如果之前有选中，尝试重新选中更新后的行
                if was_selected:
                    self.highlight_updated_student(self.current_student_id)
                
                self.clear_form()
            else:
                QMessageBox.warning(self, "警告", "更新失败，学生可能不存在！")
        except Exception as e:
            QMessageBox.critical(self, "错误", f"更新学生失败：{str(e)}")
    
    def delete_student(self):
        """删除学生"""
        selected_rows = self.table.selectedItems()
        if not selected_rows:
            QMessageBox.warning(self, "警告", "请先选择要删除的学生！")
            return
        
        # 获取选中行的ID
        row = selected_rows[0].row()
        student_id = int(self.table.item(row, 0).text())
        
        # 确认删除
        reply = QMessageBox.question(
            self, "确认删除",
            f"确定要删除ID为 {student_id} 的学生吗？",
            QMessageBox.Yes | QMessageBox.No,
            QMessageBox.No
        )
        
        if reply == QMessageBox.Yes:
            try:
                success = self.db.delete_student(student_id)
                if success:
                    QMessageBox.information(self, "成功", "学生删除成功！")
                    self.load_students()
                    self.clear_form()
                else:
                    QMessageBox.warning(self, "警告", "删除失败，学生可能不存在！")
            except Exception as e:
                QMessageBox.critical(self, "错误", f"删除学生失败：{str(e)}")
    
    def on_table_selection_changed(self):
        """表格选择改变时的处理"""
        selected_items = self.table.selectedItems()
        if selected_items:
            row = selected_items[0].row()
            self.load_student_to_form_by_row(row)
        # 更新状态栏行列信息
        self.update_status_position()
    
    def load_student_to_form(self, row: int, column: int):
        """双击表格时将选中的学生加载到表单"""
        self.load_student_to_form_by_row(row)
    
    def load_student_to_form_by_row(self, row: int):
        """根据行号将学生加载到表单"""
        if row < 0 or row >= self.table.rowCount():
            return
        
        student_id_item = self.table.item(row, 0)
        if not student_id_item:
            return
        
        try:
            student_id = int(student_id_item.text())
            student = self.db.get_student_by_id(student_id)
            
            if student:
                self.current_student_id = student['id']
                self.name_input.setText(student.get('name', ''))
                self.age_input.setText(str(student.get('age', '')) if student.get('age') else '')
                self.grade_input.setText(student.get('grade', ''))
                self.email_input.setText(student.get('email', ''))
                self.phone_input.setText(student.get('phone', ''))
                self.address_input.setPlainText(student.get('address', ''))
                
                self.update_btn.setEnabled(True)
                self.create_btn.setEnabled(False)
                
                # 更新按钮文本显示当前编辑的学生
                self.update_btn.setText(f"更新学生 (ID: {student_id})")
        except (ValueError, TypeError) as e:
            QMessageBox.warning(self, "错误", f"加载学生信息失败：{str(e)}")
    
    def load_students(self):
        """加载学生列表"""
        students = self.db.get_all_students()
        self.populate_table(students)
    
    def search_students(self):
        """搜索学生"""
        keyword = self.search_input.text().strip()
        if keyword:
            students = self.db.search_students(keyword)
        else:
            students = self.db.get_all_students()
        self.populate_table(students)
    
    def highlight_updated_student(self, student_id: int):
        """高亮显示更新后的学生行"""
        for row in range(self.table.rowCount()):
            item = self.table.item(row, 0)
            if item and item.text() == str(student_id):
                # 选中该行
                self.table.selectRow(row)
                # 滚动到该行
                self.table.scrollToItem(item)
                break
    
    def populate_table(self, students: list):
        """填充表格数据"""
        # 保存当前选中的学生ID（如果有）
        current_selected_id = None
        selected_items = self.table.selectedItems()
        if selected_items:
            current_selected_id = self.table.item(selected_items[0].row(), 0).text()
        
        # 暂时禁用排序，避免填充数据时触发自动排序
        self.table.setSortingEnabled(False)
        
        self.table.setRowCount(len(students))
        
        for row, student in enumerate(students):
            self.table.setItem(row, 0, QTableWidgetItem(str(student.get('id', ''))))
            self.table.setItem(row, 1, QTableWidgetItem(student.get('name', '')))
            self.table.setItem(row, 2, QTableWidgetItem(str(student.get('age', '')) if student.get('age') else ''))
            self.table.setItem(row, 3, QTableWidgetItem(student.get('grade', '')))
            self.table.setItem(row, 4, QTableWidgetItem(student.get('email', '')))
            self.table.setItem(row, 5, QTableWidgetItem(student.get('phone', '')))
            self.table.setItem(row, 6, QTableWidgetItem(student.get('address', '')))
        
        # 重新启用排序，并设置默认按ID列升序排序
        self.table.setSortingEnabled(True)
        self.table.sortItems(0, Qt.AscendingOrder)  # 0是ID列的索引，升序排列
        
        # 调整列宽
        self.table.resizeColumnsToContents()
        
        # 如果之前有选中，尝试重新选中
        if current_selected_id:
            for row in range(self.table.rowCount()):
                if self.table.item(row, 0) and self.table.item(row, 0).text() == current_selected_id:
                    self.table.selectRow(row)
                    break

