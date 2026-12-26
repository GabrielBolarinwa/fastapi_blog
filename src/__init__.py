from typing import TypedDict

from fastapi import FastAPI
from starlette.requests import Request
from starlette.staticfiles import StaticFiles
from starlette.templating import Jinja2Templates

app = FastAPI()
app.mount("/static", StaticFiles(directory="static"), name="static")

templates = Jinja2Templates(directory="templates")

Post = TypedDict(
    "Post", {"id": int, "author": str, "title": str, "content": str, "date_posted": str}
)
posts: list[Post] = [
    {
        "id": 1,
        "author": "Bolarinwa Gabriel",
        "title": "Building my first blog",
        "content": "I'll build cool shit with this framework",
        "date_posted": "December 24, 2026",
    },
    {
        "id": 2,
        "author": "Jane Doe",
        "title": "Python is Great for Web Development",
        "content": "Python is a great language for web development, and FastAPI makes it even better",
        "date_posted": "April 21, 2025",
    },
]


@app.get("/", include_in_schema=False, name="home")
@app.get("/posts", include_in_schema=False, name="posts")
def home(request: Request):
    return templates.TemplateResponse(
        request, "home.html", {"posts": posts, "title": "Homepage"}
    )


@app.get("/api/posts")
def get_posts():
    return posts
