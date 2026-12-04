from fastapi import FastAPI, HTTPException

app = FastAPI(title="Библиотека")

books = [
    {"id": 1, "title": "Маленький принц", "author": "Антуан де Сент-Экзюпери", "genre": "сказка"},
    {"id": 2, "title": "Мастер и Маргарита", "author": "Михаил Булгаков"},
]


@app.get("/books")
def list_books():
    return books


@app.get("/books/{book_id}")
def get_book(book_id: int):
    for book in books:
        if book["id"] == book_id:
            return book
    raise HTTPException(status_code=404, detail="Книга не найдена")
