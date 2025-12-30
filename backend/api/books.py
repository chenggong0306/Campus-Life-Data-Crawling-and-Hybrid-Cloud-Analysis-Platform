from fastapi import APIRouter, HTTPException, Query
from fastapi.responses import StreamingResponse
from pydantic import BaseModel
from typing import List, Optional
import csv
import io
import database

router = APIRouter(tags=["Books"])


class BookItem(BaseModel):
    book_id: str
    title: str
    author: Optional[str]
    publisher: Optional[str]
    publish_year: Optional[str]
    isbn: Optional[str]
    category: Optional[str]


class BookDetail(BookItem):
    call_number: Optional[str]
    summary: Optional[str]
    holdings: List[dict]


class BookListResponse(BaseModel):
    total: int
    page: int
    page_size: int
    total_pages: int
    items: List[BookItem]


@router.get("/books", response_model=BookListResponse)
async def get_books(
    page: int = Query(1, ge=1, description="页码"),
    page_size: int = Query(20, ge=1, le=100, description="每页数量"),
    search: Optional[str] = Query(None, description="搜索关键词（书名/作者）"),
    category: Optional[str] = Query(None, description="分类筛选")
):
    """获取图书列表（分页+搜索）"""
    result = database.get_books_paginated(page, page_size, search, category)
    return BookListResponse(**result)


@router.get("/books/{book_id}", response_model=BookDetail)
async def get_book_detail(book_id: str):
    """获取图书详情"""
    book = database.get_book_by_id(book_id)
    if not book:
        raise HTTPException(status_code=404, detail="图书不存在")
    return BookDetail(**book)


@router.get("/books/export/csv")
async def export_books_csv(
    search: Optional[str] = Query(None, description="搜索关键词")
):
    """导出图书数据为CSV"""
    books = database.get_all_books_for_export(search)
    
    output = io.StringIO()
    writer = csv.writer(output)
    
    # 写入表头
    writer.writerow(['书名', '作者', '出版社', '出版年', 'ISBN', '分类', '索书号'])
    
    # 写入数据
    for book in books:
        writer.writerow([
            book.get('title', ''),
            book.get('author', ''),
            book.get('publisher', ''),
            book.get('publish_year', ''),
            book.get('isbn', ''),
            book.get('category', ''),
            book.get('call_number', '')
        ])
    
    output.seek(0)
    
    return StreamingResponse(
        iter([output.getvalue()]),
        media_type="text/csv",
        headers={"Content-Disposition": "attachment; filename=books_export.csv"}
    )


@router.get("/categories")
async def get_categories():
    """获取所有分类"""
    return database.get_all_categories()

