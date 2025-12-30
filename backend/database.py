import sqlite3
import os
from pathlib import Path
from contextlib import contextmanager

# 数据库路径（支持Docker挂载和本地开发）
# Docker环境：挂载到 /app/library_data.db
# 本地开发：../crawler/library_data.db
_docker_db = Path("/app/library_data.db")
_local_db = Path(__file__).parent.parent / "crawler" / "library_data.db"

DB_PATH = _docker_db if _docker_db.exists() else _local_db


@contextmanager
def get_db():
    """获取数据库连接"""
    conn = sqlite3.connect(str(DB_PATH))
    conn.row_factory = sqlite3.Row
    try:
        yield conn
    finally:
        conn.close()


def get_stats():
    """获取统计数据"""
    with get_db() as conn:
        cursor = conn.cursor()
        
        # 馆藏总量
        cursor.execute("SELECT COUNT(*) FROM book_holdings")
        total_holdings = cursor.fetchone()[0]
        
        # 图书总数
        cursor.execute("SELECT COUNT(*) FROM books")
        total_books = cursor.fetchone()[0]
        
        # 借出数量
        cursor.execute("SELECT COUNT(*) FROM book_holdings WHERE status LIKE '%借出%' OR status LIKE '%外借%'")
        borrowed_count = cursor.fetchone()[0]
        
        # 在架数量
        available_count = total_holdings - borrowed_count
        
        # 利用率
        utilization_rate = (borrowed_count / total_holdings * 100) if total_holdings > 0 else 0
        
        return {
            "totalBooks": total_books,
            "totalHoldings": total_holdings,
            "borrowedCount": borrowed_count,
            "availableCount": available_count,
            "utilizationRate": round(utilization_rate, 1)
        }


def get_borrow_trend():
    """获取借阅趋势（按年份统计真实借阅数据）"""
    with get_db() as conn:
        cursor = conn.cursor()

        # 优先使用 borrow_history 表的真实借阅数据
        cursor.execute("""
            SELECT
                year,
                SUM(borrow_count) as total_count
            FROM borrow_history
            GROUP BY year
            ORDER BY year ASC
        """)

        rows = cursor.fetchall()
        if rows and len(rows) > 0:
            # 有真实借阅历史数据
            return [{"date": f"{row[0]}年", "count": row[1]} for row in rows]

        # 如果没有借阅历史，回退到按馆藏入库时间统计
        cursor.execute("""
            SELECT
                strftime('%Y-%m', created_at) as month,
                COUNT(*) as count
            FROM book_holdings
            WHERE status LIKE '%借出%' OR status LIKE '%外借%'
            GROUP BY month
            ORDER BY month DESC
            LIMIT 12
        """)

        rows = cursor.fetchall()
        if not rows:
            # 如果没有时间数据，返回模拟趋势
            return [
                {"date": f"{i}月", "count": 50 + i * 10}
                for i in range(1, 13)
            ]

        return [{"date": row[0], "count": row[1]} for row in reversed(rows)]


def get_top_books(limit=10):
    """获取热门图书（按真实借阅历史排序）"""
    with get_db() as conn:
        cursor = conn.cursor()

        # 优先使用 borrow_history 表的真实借阅数据
        cursor.execute("""
            SELECT
                b.title,
                b.author,
                SUM(h.borrow_count) as total_borrow
            FROM borrow_history h
            JOIN books b ON h.book_id = b.book_id
            GROUP BY h.book_id
            ORDER BY total_borrow DESC
            LIMIT ?
        """, (limit,))

        rows = cursor.fetchall()
        if rows and len(rows) > 0:
            return [
                {"title": row[0] or "未知", "author": row[1] or "未知", "borrowCount": row[2]}
                for row in rows
            ]

        # 如果没有借阅历史，回退到按馆藏借出状态统计
        cursor.execute("""
            SELECT
                b.title,
                b.author,
                COUNT(h.id) as borrow_count
            FROM books b
            LEFT JOIN book_holdings h ON b.book_id = h.book_id
            WHERE h.status LIKE '%借出%' OR h.status LIKE '%外借%'
            GROUP BY b.book_id
            ORDER BY borrow_count DESC
            LIMIT ?
        """, (limit,))

        rows = cursor.fetchall()
        return [
            {"title": row[0] or "未知", "author": row[1] or "未知", "borrowCount": row[2]}
            for row in rows
        ]


def get_category_distribution():
    """获取学科分布"""
    with get_db() as conn:
        cursor = conn.cursor()
        
        cursor.execute("""
            SELECT 
                COALESCE(category, '未分类') as category,
                COUNT(*) as count
            FROM books
            GROUP BY category
            ORDER BY count DESC
            LIMIT 8
        """)
        
        rows = cursor.fetchall()
        return [{"category": row[0], "count": row[1]} for row in rows]


def get_all_summaries():
    """获取所有图书摘要（用于关键词提取）"""
    with get_db() as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT summary FROM books WHERE summary IS NOT NULL AND summary != ''")
        return [row[0] for row in cursor.fetchall()]


def get_all_titles():
    """获取所有图书标题（用于关键词提取）"""
    with get_db() as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT title FROM books WHERE title IS NOT NULL")
        return [row[0] for row in cursor.fetchall()]


def get_books_paginated(page: int, page_size: int, search: str = None, category: str = None):
    """分页获取图书列表"""
    with get_db() as conn:
        cursor = conn.cursor()

        # 构建查询条件
        conditions = []
        params = []

        if search:
            conditions.append("(title LIKE ? OR author LIKE ?)")
            params.extend([f"%{search}%", f"%{search}%"])

        if category:
            conditions.append("category = ?")
            params.append(category)

        where_clause = "WHERE " + " AND ".join(conditions) if conditions else ""

        # 获取总数
        cursor.execute(f"SELECT COUNT(*) FROM books {where_clause}", params)
        total = cursor.fetchone()[0]

        # 获取分页数据
        offset = (page - 1) * page_size
        cursor.execute(f"""
            SELECT book_id, title, author, publisher, publish_year, isbn, category
            FROM books {where_clause}
            ORDER BY created_at DESC
            LIMIT ? OFFSET ?
        """, params + [page_size, offset])

        items = [dict(row) for row in cursor.fetchall()]

        return {
            "total": total,
            "page": page,
            "page_size": page_size,
            "total_pages": (total + page_size - 1) // page_size,
            "items": items
        }


def get_book_by_id(book_id: str):
    """获取图书详情"""
    with get_db() as conn:
        cursor = conn.cursor()

        # 获取图书基本信息
        cursor.execute("""
            SELECT book_id, title, author, publisher, publish_year, isbn,
                   call_number, category, summary
            FROM books WHERE book_id = ?
        """, (book_id,))

        row = cursor.fetchone()
        if not row:
            return None

        book = dict(row)

        # 获取馆藏信息
        cursor.execute("""
            SELECT barcode, call_number, location, loan_type, status, due_date
            FROM book_holdings WHERE book_id = ?
        """, (book_id,))

        book["holdings"] = [dict(h) for h in cursor.fetchall()]

        return book


def get_all_books_for_export(search: str = None):
    """获取所有图书用于导出"""
    with get_db() as conn:
        cursor = conn.cursor()

        if search:
            cursor.execute("""
                SELECT book_id, title, author, publisher, publish_year, isbn, category, call_number
                FROM books
                WHERE title LIKE ? OR author LIKE ?
                ORDER BY created_at DESC
            """, (f"%{search}%", f"%{search}%"))
        else:
            cursor.execute("""
                SELECT book_id, title, author, publisher, publish_year, isbn, category, call_number
                FROM books
                ORDER BY created_at DESC
            """)

        return [dict(row) for row in cursor.fetchall()]


def get_all_categories():
    """获取所有分类"""
    with get_db() as conn:
        cursor = conn.cursor()
        cursor.execute("""
            SELECT DISTINCT category FROM books
            WHERE category IS NOT NULL AND category != ''
            ORDER BY category
        """)
        return [row[0] for row in cursor.fetchall()]


def get_borrow_history_by_year():
    """获取按年份汇总的借阅历史数据"""
    with get_db() as conn:
        cursor = conn.cursor()

        # 检查表是否存在
        cursor.execute("""
            SELECT name FROM sqlite_master
            WHERE type='table' AND name='borrow_history'
        """)
        if not cursor.fetchone():
            return []

        cursor.execute("""
            SELECT year, SUM(borrow_count) as total_count
            FROM borrow_history
            GROUP BY year
            ORDER BY year
        """)

        return [{"year": row[0], "count": row[1]} for row in cursor.fetchall()]


def get_reader_type_distribution():
    """获取读者类型分布"""
    with get_db() as conn:
        cursor = conn.cursor()

        # 检查表是否存在
        cursor.execute("""
            SELECT name FROM sqlite_master
            WHERE type='table' AND name='loan_analysis'
        """)
        if not cursor.fetchone():
            return []

        cursor.execute("""
            SELECT reader_type, SUM(borrow_count) as total_count
            FROM loan_analysis
            GROUP BY reader_type
            ORDER BY total_count DESC
        """)

        return [{"reader_type": row[0], "count": row[1]} for row in cursor.fetchall()]


def get_book_borrow_history(book_id: str):
    """获取单本书的借阅历史"""
    with get_db() as conn:
        cursor = conn.cursor()

        # 检查表是否存在
        cursor.execute("""
            SELECT name FROM sqlite_master
            WHERE type='table' AND name='borrow_history'
        """)
        if not cursor.fetchone():
            return []

        cursor.execute("""
            SELECT year, borrow_count
            FROM borrow_history
            WHERE book_id = ?
            ORDER BY year
        """, (book_id,))

        return [{"year": row[0], "count": row[1]} for row in cursor.fetchall()]


def get_total_borrow_stats():
    """获取总借阅统计"""
    with get_db() as conn:
        cursor = conn.cursor()

        # 检查表是否存在
        cursor.execute("""
            SELECT name FROM sqlite_master
            WHERE type='table' AND name='borrow_history'
        """)
        if not cursor.fetchone():
            return {"total_borrows": 0, "books_with_history": 0, "years_covered": 0}

        # 总借阅次数
        cursor.execute("SELECT SUM(borrow_count) FROM borrow_history")
        total_borrows = cursor.fetchone()[0] or 0

        # 有借阅历史的图书数
        cursor.execute("SELECT COUNT(DISTINCT book_id) FROM borrow_history")
        books_with_history = cursor.fetchone()[0]

        # 覆盖年份数
        cursor.execute("SELECT COUNT(DISTINCT year) FROM borrow_history")
        years_covered = cursor.fetchone()[0]

        return {
            "total_borrows": total_borrows,
            "books_with_history": books_with_history,
            "years_covered": years_covered
        }

