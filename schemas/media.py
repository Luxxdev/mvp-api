from pydantic import BaseModel, field_validator, Field
from typing import Optional, List
from model.media import Media
from schemas.comment import show_comment
from datetime import datetime

from schemas import CommentSchema

class MediaSchema(BaseModel):
    """ Defines how a new media to be inserted should be represented."""

    name: str = Field("Media name", description="The media name")
    category: str = Field("Book", description="Media category")
    progress: int = Field(0, description="Current progress")
    complete: int = Field(0, description="Completion status")
    score: int = Field(7, description="User's personal rating (1-10)")
    date: Optional[str] = Field("10-10-2010", description="Date added")

    # NEW: External API fields (all optional)
    external_id: Optional[str] = Field(None, description="ID from external API")
    cover_image_url: Optional[str] = Field(None, description="Cover image URL")
    total_episodes: Optional[int] = Field(None, description="Total episodes/chapters/pages")
    external_score: Optional[float] = Field(None, description="Average score from external API")
    synopsis: Optional[str] = Field(None, description="Description/synopsis")
    
    @field_validator('name','category','external_id', mode='before')
    @classmethod
    def convert_text_to_string(cls, v):
        """Ensure text is always a string, even if a number is passed"""
        return str(v)
    
    @field_validator('total_episodes', 'external_score', 'score', 'external_id', 'cover_image_url', 'synopsis', mode='before')
    @classmethod
    def empty_str_to_none(cls, v):
        """Convert empty strings and 'null' string to None"""
        if v == '' or v == 'null' or v == 'None':
            return None
        return v
    

class SearchMediaSchema(BaseModel):
    """ Defines how the search structure should be. The search will be done only based on the product name."""

    id: int = Field(1, description="Media ID")

class MediasListSchema(BaseModel):
    """ Defines how a list of products will be returned."""

    medias: List[MediaSchema]

class MediaViewSchema(BaseModel):
    """ Defines how a media will be returned. Comments inlcuded."""

    id: int = Field(1, description="Media ID")
    name: str = Field("Media name", description="Media name")
    category: str = Field("Book", description="Media category")
    progress: int = Field(5, description="Current progress")
    complete: int = Field(0, description="Completion status")
    score: int = Field(7, description="User's personal rating (1-10)")
    date: str = Field("10-10-2010", description="Date added")
    total_comments: int = Field(1, description="Total number of comments")
    comments: List[CommentSchema]

    # NEW: External API fields
    external_id: Optional[str] = Field(None, description="ID from external API")
    cover_image_url: Optional[str] = Field(None, description="Cover image URL")
    total_episodes: Optional[int] = Field(None, description="Total episodes/chapters/pages")
    external_score: Optional[float] = Field(None, description="Average score from external API")
    synopsis: Optional[str] = Field(None, description="Description/synopsis")


class MediaUpdateSchema(BaseModel):
    """Defines how the data should be structured when updating a product."""

    id: int = Field(1, description="Media ID")
    name: Optional[str] = Field("New media name", description="Updated media name")
    category: Optional[str] = Field("New category", description="Updated category")
    progress: Optional[int] = Field(0, description="Updated progress")
    complete: Optional[int] = Field(0, description="Updated completion status")
    score: Optional[int] = Field(7, description="User's personal rating (1-10)")
    date: Optional[str] = Field("10-10-2010", description="Updated date")

    # NEW: External API fields 
    external_id: Optional[str] = Field(None, description="ID from external API")
    cover_image_url: Optional[str] = Field(None, description="Cover image URL")
    total_episodes: Optional[int] = Field(None, description="Total episodes/chapters")
    external_score: Optional[float] = Field(None, description="Average score from external API")
    synopsis: Optional[str] = Field(None, description="Description/synopsis")

    @field_validator('name','category','external_id', mode='before')
    @classmethod
    def convert_text_to_string(cls, v):
        """Ensure text is always a string, even if a number is passed"""
        return str(v)
    
    @field_validator('total_episodes', 'external_score', 'score', 'external_id', 'cover_image_url', 'synopsis', mode='before')
    @classmethod
    def empty_str_to_none(cls, v):
        """Convert empty strings and 'null' string to None"""
        if v == '' or v == 'null' or v == 'None':
            return None
        return v


# External API
class SearchExternalSchema(BaseModel):
    """ Schema for searching external APIs """
    query: str = Field(..., description="Search term")
    category: str = Field("Manga", description="Media category: Anime, Manga, Book, Movie, Series")


class ExternalResultSchema(BaseModel):
    """ Schema for external API search result """
    external_id: Optional[str] = Field(None, description="ID from external API")
    title: Optional[str] = Field(None, description="Media title")
    cover_image_url: Optional[str] = Field(None, description="Cover image URL")
    total_episodes: Optional[int] = Field(None, description="Total episodes/chapters")
    external_score: Optional[float] = Field(None, description="Average score from external API")
    synopsis: Optional[str] = Field(None, description="Description/synopsis")
    source: Optional[str] = Field(None, description="Source API")


class ExternalResultsListSchema(BaseModel):
    """ Schema for list of external API results """
    results: List[ExternalResultSchema]


def show_medias(medias: List[Media]):
    """ Returns a representation of the product following the schema defined in MedialsListSchema."""

    result = []
    for media in medias:
        result.append(show_media(media))
        
    return {"medias": result}

def show_media(media: Media):
    """ Returns a representation of the product following the schema defined in MediaViewSchema."""

    return {
        "id": media.id,
        "name": media.name,
        "category": media.category,
        "progress": media.progress,
        "complete": media.complete,
        "score": media.score,
        "date": datetime.strftime(media.date,"%d-%m-%Y"),
        "total_comments": len(media.comments),
        "comments": [show_comment(comment) for comment in media.comments],

        # External API 
        "external_id": media.external_id,
        "cover_image_url": media.cover_image_url,
        "total_episodes": media.total_episodes,
        "external_score": media.external_score,
        "synopsis": media.synopsis
    }