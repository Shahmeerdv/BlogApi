from fastapi import APIRouter, HTTPException, Depends
from schemas import PostCreate, Post
from database import fake_posts_db
from routers.user_routes import get_current_user

router = APIRouter()
post_id_counter = 1

@router.post("/posts", response_model=Post)
def create_post(post: PostCreate, user: str = Depends(get_current_user)):
    global post_id_counter
    new_post = Post(id=post_id_counter, title=post.title, content=post.content, owner=user)
    fake_posts_db.append(new_post)
    post_id_counter += 1
    return new_post

@router.get("/posts", response_model=list[Post])
def get_all_posts():
    return fake_posts_db

@router.get("/posts/me", response_model=list[Post])
def get_my_posts(user: str = Depends(get_current_user)):
    return [p for p in fake_posts_db if p.owner == user]

@router.put("/posts/{post_id}", response_model=Post)
def update_post(post_id: int, post: PostCreate, user: str = Depends(get_current_user)):
    for p in fake_posts_db:
        if p.id == post_id:
            if p.owner != user:
                raise HTTPException(403, "Not your post")
            p.title, p.content = post.title, post.content
            return p
    raise HTTPException(404, "Post not found")

@router.delete("/posts/{post_id}")
def delete_post(post_id: int, user: str = Depends(get_current_user)):
    for p in fake_posts_db:
        if p.id == post_id:
            if p.owner != user:
                raise HTTPException(403, "Not your post")
            fake_posts_db.remove(p)
            return {"msg": "Deleted"}
    raise HTTPException(404, "Post not found")
