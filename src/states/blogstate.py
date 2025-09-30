from typing import TypedDict, Optional
from pydantic import BaseModel, Field

class Blog(BaseModel):
    title:str=Field(description = "the Title of the blog post")
    content:str=Field(description="the main content of the blog post")

class BlogState(TypedDict, total=False):
    topic: str 
    blog:Optional[Blog]
    current_language:str