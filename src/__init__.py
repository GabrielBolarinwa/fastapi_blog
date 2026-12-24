from typing import TypedDict

from fastapi import FastAPI
from starlette.responses import HTMLResponse

app = FastAPI()

Post = TypedDict('Post', {'id': int, 'author': str, 'title': str, "content": str, "date_posted": str})
posts: list[Post] = [
    {
        "id": 1,
        "author": "Bolarinwa Gabriel",
        "title": "Building my first blog",
        "content": "I'll build cool shit with this framework",
        "date_posted": "December 24, 2026"
    },
    {
        "id": 2,
        "author": "Jane Doe",
        "title": "Python is Great for Web Development",
        "content": "Python is a great language for web development, and FastAPI makes it even better",
        "date_posted": "April 21, 2025"
    }
]


@app.get("/", response_class=HTMLResponse, include_in_schema=False)
@app.get("/posts", response_class=HTMLResponse, include_in_schema=False)
def home():
    return (f"<h1>"
            f"{posts[0]['title']}"
            f"</h1>")


@app.get("/api/posts")
def get_posts():
    return posts
