from pydantic import BaseModel, field_validator, Field
from model.comment import Comment

class CommentSchema(BaseModel):
    """Defines how a new comment to be inserted should be represented"""

    media_id: int = Field(1, description="ID of the associated media")
    text: str = Field("My comment", description="Comment text")
    
    @field_validator('text', mode='before')
    @classmethod
    def convert_text_to_string(cls, v):
        """Ensure text is always a string, even if a number is passed"""
        return str(v)

class CommentDeleteSchema(BaseModel):
    """ Defines how the data should be structured when a delete request is made."""

    id: int = Field(1, description="Comment ID to delete")

class CommentUpdateSchema(BaseModel):
    """Defines how the data should be structured when updating a comment."""

    id: int = Field(1, description="Comment ID to update")
    text: str = Field("My updated comment", description="Updated comment text")
    
    @field_validator('text', mode='before')
    @classmethod
    def convert_text_to_string(cls, v):
        """Ensure text is always a string, even if a number is passed"""
        return str(v)

class CommentViewSchema(BaseModel):
    """ Defines how a comment will be returned."""

    id: int = Field(1, description="Comment ID")
    text: str = Field("My comment", description="Comment text")
    media_id: int = Field(1, description="ID of the associated media")

def show_comment(comment: Comment):
    """ Returns a represntation of a comment following the schema defined in CommentViewSchema."""
    
    return {
        "id": comment.id,
        "text": comment.text,
        "media_id": comment.media_id,
    }