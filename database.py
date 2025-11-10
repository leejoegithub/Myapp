"""
数据库操作模块
处理SQLite3数据库的CRUD操作
"""
import sqlite3
from typing import List, Dict, Optional


class StudentDB:
    """学生数据库操作类"""
    
    def __init__(self, db_name: str = "students.db"):
        """
        初始化数据库连接
        
        Args:
            db_name: 数据库文件名
        """
        self.db_name = db_name
        self.init_database()
    
    def get_connection(self) -> sqlite3.Connection:
        """获取数据库连接"""
        return sqlite3.connect(self.db_name)
    
    def init_database(self):
        """初始化数据库和表结构"""
        conn = self.get_connection()
        cursor = conn.cursor()
        
        # 检查表是否存在
        cursor.execute("""
            SELECT name FROM sqlite_master 
            WHERE type='table' AND name='student'
        """)
        table_exists = cursor.fetchone() is not None
        
        if not table_exists:
            # 创建student表
            cursor.execute("""
                CREATE TABLE student (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name TEXT NOT NULL,
                    age INTEGER,
                    grade TEXT,
                    email TEXT,
                    phone TEXT,
                    address TEXT,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            """)
        else:
            # 检查表结构是否正确
            cursor.execute("PRAGMA table_info(student)")
            existing_columns = {row[1]: row[2] for row in cursor.fetchall()}
            
            # 检查必需的列是否存在
            required_columns = {
                'id': 'INTEGER',
                'name': 'TEXT',
                'age': 'INTEGER',
                'grade': 'TEXT',
                'email': 'TEXT',
                'phone': 'TEXT',
                'address': 'TEXT',
                'created_at': 'TIMESTAMP'
            }
            
            # 如果缺少 id 列（关键列），删除旧表并重新创建
            # 其他列可以尝试添加，但 id 列是主键，无法添加
            if 'id' not in existing_columns:
                # 备份数据（如果有其他列）
                try:
                    cursor.execute("SELECT * FROM student")
                    old_data = cursor.fetchall()
                    old_columns = [desc[0] for desc in cursor.description] if old_data else []
                    
                    # 删除旧表
                    cursor.execute("DROP TABLE IF EXISTS student")
                    
                    # 重新创建表
                    cursor.execute("""
                        CREATE TABLE student (
                            id INTEGER PRIMARY KEY AUTOINCREMENT,
                            name TEXT NOT NULL,
                            age INTEGER,
                            grade TEXT,
                            email TEXT,
                            phone TEXT,
                            address TEXT,
                            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                        )
                    """)
                    
                    # 尝试恢复数据（如果可能）
                    if old_data and old_columns:
                        # 找到 name 列的索引
                        if 'name' in old_columns:
                            name_idx = old_columns.index('name')
                            for row in old_data:
                                try:
                                    cursor.execute("""
                                        INSERT INTO student (name, age, grade, email, phone, address)
                                        VALUES (?, ?, ?, ?, ?, ?)
                                    """, (
                                        row[name_idx] if name_idx < len(row) else None,
                                        row[old_columns.index('age')] if 'age' in old_columns and old_columns.index('age') < len(row) else None,
                                        row[old_columns.index('grade')] if 'grade' in old_columns and old_columns.index('grade') < len(row) else None,
                                        row[old_columns.index('email')] if 'email' in old_columns and old_columns.index('email') < len(row) else None,
                                        row[old_columns.index('phone')] if 'phone' in old_columns and old_columns.index('phone') < len(row) else None,
                                        row[old_columns.index('address')] if 'address' in old_columns and old_columns.index('address') < len(row) else None,
                                    ))
                                except (IndexError, ValueError):
                                    pass  # 跳过无法恢复的行
                except Exception:
                    # 如果备份失败，直接重新创建表
                    cursor.execute("DROP TABLE IF EXISTS student")
                    cursor.execute("""
                        CREATE TABLE student (
                            id INTEGER PRIMARY KEY AUTOINCREMENT,
                            name TEXT NOT NULL,
                            age INTEGER,
                            grade TEXT,
                            email TEXT,
                            phone TEXT,
                            address TEXT,
                            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                        )
                    """)
            else:
                # 添加其他缺失的列（如果可能）
                for col_name, col_type in required_columns.items():
                    if col_name not in existing_columns and col_name != 'id':
                        try:
                            if col_name == 'created_at':
                                cursor.execute(f"ALTER TABLE student ADD COLUMN {col_name} TIMESTAMP DEFAULT CURRENT_TIMESTAMP")
                            elif col_type == 'INTEGER':
                                cursor.execute(f"ALTER TABLE student ADD COLUMN {col_name} INTEGER")
                            else:
                                cursor.execute(f"ALTER TABLE student ADD COLUMN {col_name} TEXT")
                        except sqlite3.OperationalError:
                            pass  # 列可能已存在或无法添加
        
        conn.commit()
        conn.close()
    
    def create_student(self, name: str, age: int = None, grade: str = None, 
                      email: str = None, phone: str = None, address: str = None) -> int:
        """
        创建新学生记录
        
        Args:
            name: 学生姓名
            age: 年龄
            grade: 年级
            email: 邮箱
            phone: 电话
            address: 地址
            
        Returns:
            新创建学生的ID
        """
        conn = self.get_connection()
        cursor = conn.cursor()
        
        cursor.execute("""
            INSERT INTO student (name, age, grade, email, phone, address)
            VALUES (?, ?, ?, ?, ?, ?)
        """, (name, age, grade, email, phone, address))
        
        student_id = cursor.lastrowid
        conn.commit()
        conn.close()
        
        return student_id
    
    def get_all_students(self) -> List[Dict]:
        """
        获取所有学生记录
        
        Returns:
            学生记录列表
        """
        conn = self.get_connection()
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()
        
        cursor.execute("SELECT * FROM student ORDER BY id ASC")
        rows = cursor.fetchall()
        
        students = [dict(row) for row in rows]
        conn.close()
        
        return students
    
    def get_student_by_id(self, student_id: int) -> Optional[Dict]:
        """
        根据ID获取学生记录
        
        Args:
            student_id: 学生ID
            
        Returns:
            学生记录字典，如果不存在则返回None
        """
        conn = self.get_connection()
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()
        
        cursor.execute("SELECT * FROM student WHERE id = ?", (student_id,))
        row = cursor.fetchone()
        
        conn.close()
        
        return dict(row) if row else None
    
    def update_student(self, student_id: int, name: str = None, age: int = None,
                      grade: str = None, email: str = None, phone: str = None,
                      address: str = None) -> bool:
        """
        更新学生记录
        
        Args:
            student_id: 学生ID
            name: 学生姓名
            age: 年龄
            grade: 年级
            email: 邮箱
            phone: 电话
            address: 地址
            
        Returns:
            更新是否成功
        """
        conn = self.get_connection()
        cursor = conn.cursor()
        
        # 构建更新字段
        updates = []
        values = []
        
        if name is not None:
            updates.append("name = ?")
            values.append(name)
        if age is not None:
            updates.append("age = ?")
            values.append(age)
        if grade is not None:
            updates.append("grade = ?")
            values.append(grade)
        if email is not None:
            updates.append("email = ?")
            values.append(email)
        if phone is not None:
            updates.append("phone = ?")
            values.append(phone)
        if address is not None:
            updates.append("address = ?")
            values.append(address)
        
        if not updates:
            conn.close()
            return False
        
        values.append(student_id)
        sql = f"UPDATE student SET {', '.join(updates)} WHERE id = ?"
        
        cursor.execute(sql, values)
        conn.commit()
        conn.close()
        
        return cursor.rowcount > 0
    
    def delete_student(self, student_id: int) -> bool:
        """
        删除学生记录
        
        Args:
            student_id: 学生ID
            
        Returns:
            删除是否成功
        """
        conn = self.get_connection()
        cursor = conn.cursor()
        
        cursor.execute("DELETE FROM student WHERE id = ?", (student_id,))
        conn.commit()
        conn.close()
        
        return cursor.rowcount > 0
    
    def search_students(self, keyword: str) -> List[Dict]:
        """
        搜索学生记录
        
        Args:
            keyword: 搜索关键词
            
        Returns:
            匹配的学生记录列表
        """
        conn = self.get_connection()
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()
        
        search_pattern = f"%{keyword}%"
        cursor.execute("""
            SELECT * FROM student 
            WHERE name LIKE ? OR grade LIKE ? OR email LIKE ? OR phone LIKE ?
            ORDER BY id ASC
        """, (search_pattern, search_pattern, search_pattern, search_pattern))
        
        rows = cursor.fetchall()
        students = [dict(row) for row in rows]
        conn.close()
        
        return students

