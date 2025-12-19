from sqlalchemy import Column, String, Integer, DateTime, Float, Text,UniqueConstraint
from sqlalchemy.orm import relationship
from datetime import datetime
from typing import Union

from  model import Base, Comment


class Media(Base):
    __tablename__ = 'media'

    __table_args__ = (
        UniqueConstraint('category', 'external_id'),
    )
    id = Column("pk_media", Integer, primary_key=True)
    name = Column(String(200))
    category = Column(String(50))
    progress = Column(Integer)
    complete = Column(Integer, default=0) 
    score = Column(Integer)             
    date = Column(DateTime, default=datetime.now)

    external_id = Column(String(100))        
    cover_image_url = Column(Text)           
    total_episodes = Column(Integer)         
    external_score = Column(Float)           
    synopsis = Column(Text)                  

    comments = relationship("Comment",back_populates="media", cascade="all, delete-orphan")

    def __init__(self, name: str, category: str, progress: int, 
                 complete: int, date: Union[DateTime, None] = None,
                 external_id: str = None, cover_image_url: str = None,
                 total_episodes: int = None, external_score: float = None,
                 score: int = None, synopsis: str = None):
        
        """Creates a Media 

        Arguments:
            name: name of the media.
            category: category of the media (e.g., Manga, Series, Movie, Book).
            progress: current progress (e.g., chapters read, episodes watched).
            complete: have finished the media? (0 for no, 1 for yes).
            score: User's personal rating (1-10)
            date: start date (dd-mm-yyyy).
            
            external_id: ID from external API
            cover_image_url: URL to cover image
            total_episodes: total episodes/chapters
            external_score: average score from external API
            synopsis: description/synopsis
            """
        
        self.name = name
        self.category = category
        self.progress = progress
        self.complete = complete
        self.score = score
        self.date = date

        # External API fields
        self.external_id = external_id
        self.cover_image_url = cover_image_url
        self.total_episodes = total_episodes
        self.external_score = external_score
        self.synopsis = synopsis
       

    def add_comment(self, comment:Comment):
        """ Adds a new comment to the media."""

        self.comments.append(comment)

    def remove_comment(self, comment:Comment):
        """ Removes a comment from the media."""

        self.comments.remove(comment)