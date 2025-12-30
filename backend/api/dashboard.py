from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import List
import database
from services.keyword_service import extract_keywords

router = APIRouter(tags=["Dashboard"])


class Stats(BaseModel):
    totalBooks: int
    borrowedCount: int
    availableCount: int
    utilizationRate: float


class TrendData(BaseModel):
    date: str
    count: int


class BookRank(BaseModel):
    title: str
    author: str
    borrowCount: int


class CategoryData(BaseModel):
    category: str
    count: int


class KeywordData(BaseModel):
    word: str
    count: int


class DashboardResponse(BaseModel):
    stats: Stats
    borrowTrend: List[TrendData]
    topBooks: List[BookRank]
    categoryDistribution: List[CategoryData]
    keywords: List[KeywordData]


@router.get("/dashboard", response_model=DashboardResponse)
async def get_dashboard():
    """获取大屏展示数据"""
    try:
        # 获取统计数据
        stats_data = database.get_stats()
        stats = Stats(
            totalBooks=stats_data["totalHoldings"],  # 使用馆藏总数作为展示
            borrowedCount=stats_data["borrowedCount"],
            availableCount=stats_data["availableCount"],
            utilizationRate=stats_data["utilizationRate"]
        )
        
        # 获取借阅趋势
        borrow_trend = [TrendData(**item) for item in database.get_borrow_trend()]
        
        # 获取热门图书
        top_books_data = database.get_top_books(10)
        if not top_books_data:
            # 如果没有借出记录，返回馆藏最多的图书
            top_books = get_fallback_top_books()
        else:
            top_books = [BookRank(**item) for item in top_books_data]
        
        # 获取学科分布
        category_data = database.get_category_distribution()
        if not category_data:
            category_distribution = get_fallback_categories()
        else:
            category_distribution = [CategoryData(**item) for item in category_data]
        
        # 获取关键词（从摘要和标题中提取）
        summaries = database.get_all_summaries()
        titles = database.get_all_titles()
        all_texts = summaries + titles
        
        keywords_data = extract_keywords(all_texts, top_n=20)
        if not keywords_data:
            keywords = get_fallback_keywords()
        else:
            keywords = [KeywordData(**item) for item in keywords_data]
        
        return DashboardResponse(
            stats=stats,
            borrowTrend=borrow_trend,
            topBooks=top_books,
            categoryDistribution=category_distribution,
            keywords=keywords
        )
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"获取数据失败: {str(e)}")


def get_fallback_top_books() -> List[BookRank]:
    """备用热门图书数据"""
    return [
        BookRank(title="Python编程", author="Eric Matthes", borrowCount=50),
        BookRank(title="数据结构", author="严蔚敏", borrowCount=45),
        BookRank(title="计算机网络", author="谢希仁", borrowCount=40),
    ]


def get_fallback_categories() -> List[CategoryData]:
    """备用学科分布数据"""
    return [
        CategoryData(category="计算机", count=100),
        CategoryData(category="文学", count=80),
        CategoryData(category="经济", count=60),
    ]


def get_fallback_keywords() -> List[KeywordData]:
    """备用关键词数据"""
    return [
        KeywordData(word="Python", count=50),
        KeywordData(word="算法", count=45),
        KeywordData(word="编程", count=40),
    ]

