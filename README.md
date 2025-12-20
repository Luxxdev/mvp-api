# Media Fetch API

A RESTful API built with Flask for managing media consumption tracking. This API provides endpoints for managing media items (books, movies, manga, anime, series), comments, and integration with external APIs for fetching media information.

This project was made as part of the PUC-RJ post-graduation course.

[Front-end](https://github.com/Luxxdev/mvp-front-end)

## Features

- **Media CRUD Operations**: Create, read, update, and delete media items
- **Comment System**: Add, edit, and delete comments on media items
- **External API Integration**: 
  - Jikan API for anime and manga information
  - Open Library API for book information
- **Data Validation**: Comprehensive input validation using Pydantic schemas
- **Auto-Documentation**: OpenAPI 3.0 specification with interactive Swagger UI
- **CORS Support**: Cross-origin resource sharing enabled for web integration
- **SQLite Database**: Lightweight database with SQLAlchemy ORM

## Technologies Used

- **Flask 3.1.2**: Web framework
- **Flask-OpenAPI3 4.3.0**: OpenAPI 3.0 specification and documentation
- **SQLAlchemy 2.0.44**: ORM for database operations
- **SQLAlchemy-Utils 0.42.0**: Database utilities
- **Pydantic 2.12.5**: Data validation and serialization
- **Flask-CORS 6.0.1**: Cross-origin resource sharing support
- **Requests 2.32.5**: HTTP library for external API calls
- **SQLite**: Lightweight database engine

## Project Structure

```
api/
├── app.py                 # Main Flask application with route definitions
├── requirements.txt       # Python dependencies
├── external_apis.py       # External API integration (Jikan, Open Library)
├── Dockerfile            # Docker configuration for Flask deployment
├── model/
│   ├── __init__.py       # Database configuration and session management
│   ├── base.py           # SQLAlchemy base class
│   ├── media.py          # Media model definition
│   └── comment.py        # Comment model definition
├── schemas/
│   ├── __init__.py       # Schema imports
│   ├── media.py          # Media-related schemas (CRUD operations)
│   ├── comment.py        # Comment-related schemas
│   └── error.py          # Error response schema
├── database/             # SQLite database directory (auto-created)
│   └── db.sqlite3       # SQLite database file (auto-generated)
└── README.md            # This file
```

## Setup and Installation

### Prerequisites

- Python 3.8 or higher
- pip (Python package installer)
- Virtual environment (recommended)

### Installation Steps

#### Option 1: Using Docker (Recommended)

1. **Clone the repository**:
   ```bash
   git clone https://github.com/Luxxdev/mvp-api.git
   ```

2. **Build and run the Docker container**:
   ```bash
   docker build -t media-archive-api .
   docker run -d -p 5000:5000 --name media-archive-api media-archive-api
   ```

3. **Access the API**:
   - API Base URL: `http://127.0.0.1:5000`
   - Interactive Documentation: `http://127.0.0.1:5000/openapi`

#### Option 2: Without Docker

1. **Clone the repository**:
   ```bash
   git clone https://github.com/Luxxdev/mvp-api.git
   cd mvptemp/api
   ```

2. **Create a virtual environment** (recommended):
   ```bash
   # Windows
   python -m venv venv
   venv\Scripts\activate
   
   # macOS/Linux
   python3 -m venv venv
   source venv/bin/activate
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the application**:
   ```bash
   flask run --host 0.0.0.0 --port 5000 --reload
   ```
   
   The `--reload` flag enables auto-reload during development.

5. **Access the API**:
   - API Base URL: `http://127.0.0.1:5000`
   - Interactive Documentation: `http://127.0.0.1:5000/openapi`

### Database Setup

The application automatically creates the SQLite database on first run. The database file will be created at `database/db.sqlite3` with the following tables:

- **media**: Stores media items with user data and external API information
- **comment**: Stores comments linked to media items

## API Documentation

Once the server is running, access the interactive API documentation at:

**`http://127.0.0.1:5000/openapi`**

The OpenAPI documentation provides:
- Complete endpoint listing
- Request/response schemas
- Try-it-out functionality for testing endpoints
- Data validation requirements

## API Endpoints

### Home

#### Redirect to Documentation
- **GET** `/`
- Redirects to `/openapi` for documentation selection

---

### Media Endpoints

#### Get All Media
```http
GET /medias
```

**Response**: List of all registered media items with their comments

**Success Response (200)**:
```json
{
  "medias": [
    {
      "id": 1,
      "name": "Attack on Titan",
      "category": "Anime",
      "progress": 75,
      "complete": 0,
      "date": "15-01-2024",
      "score": 9,
      "external_id": "16498",
      "cover_image_url": "https://cdn.myanimelist.net/images/anime/...",
      "total_episodes": 87,
      "external_score": 8.54,
      "synopsis": "Centuries ago, mankind was slaughtered...",
      "total_comments": 2,
      "comments": [...]
    }
  ]
}
```

---

#### Get Single Media
```http
GET /media?id={media_id}
```

**Parameters**:
- `id` (query, required): Media ID

**Success Response (200)**: Single media object

**Error Response (404)**:
```json
{
  "mesage": "Media not found."
}
```

---

#### Create Media
```http
POST /media
```

**Body Parameters** (form-data):
- `name` (string, required): Media title
- `category` (string, required): Media category (Movie, Book, Manga, Anime, Series)
- `progress` (integer, required): Current progress (episodes, pages, chapters)
- `complete` (integer, required): Completion status (0 or 1)
- `date` (string, required): Start date in DD-MM-YYYY format
- `score` (integer, optional): User rating (0-10)
- `external_id` (string, optional): External API identifier
- `cover_image_url` (string, optional): Cover image URL from external API
- `total_episodes` (integer, optional): Total episodes/pages/chapters
- `external_score` (float, optional): External rating
- `synopsis` (string, optional): Description from external API

**Success Response (200)**: Created media object

**Error Responses**:
- `409`: Media with same name already exists
- `400`: Invalid data or missing required fields

---

#### Update Media
```http
PATCH /media?id={media_id}
```

**Parameters**:
- `id` (query, required): Media ID

**Body Parameters** (form-data): Same as POST, all optional except `id`

**Success Response (200)**: Updated media object

**Error Responses**:
- `404`: Media not found
- `409`: Name conflict with existing media
- `400`: Invalid data

---

#### Delete Media
```http
DELETE /media?id={media_id}
```

**Parameters**:
- `id` (query, required): Media ID

**Success Response (200)**:
```json
{
  "mesage": "Media removed",
  "media": { ... }
}
```

**Error Response (404)**: Media not found

---

### Comment Endpoints

#### Add Comment
```http
POST /comment
```

**Body Parameters** (form-data):
- `media_id` (integer, required): ID of the media item
- `text` (string, required): Comment text

**Success Response (200)**:
```json
{
  "mesage": "Comment added.",
  "comment": {
    "id": 1,
    "text": "Great series!",
    "media_id": 1
  }
}
```

**Error Response (404)**: Media not found

---

#### Update Comment
```http
PATCH /comment
```

**Body Parameters** (form-data):
- `id` (integer, required): Comment ID
- `text` (string, required): New comment text

**Success Response (200)**: Updated comment object

**Error Responses**:
- `404`: Comment not found
- `400`: Invalid data

---

#### Delete Comment
```http
DELETE /comment?id={comment_id}
```

**Parameters**:
- `id` (query, required): Comment ID

**Success Response (200)**:
```json
{
  "mesage": "Comment removed",
  "comment": { ... }
}
```

**Error Response (404)**: Comment not found

---

### External API Search

#### Search External APIs
```http
GET /search?query={search_term}&category={category}
```

**Parameters**:
- `query` (query, required): Search term (minimum 2 characters)
- `category` (query, required): Media category (Anime, Manga, Book, Movie, Series)

**Supported APIs**:
- **Anime/Manga**: Jikan API (MyAnimeList data)
- **Books**: Open Library API
- **Movies/Series**: Not yet implemented (TMDB planned)

**Success Response (200)**:
```json
{
  "results": [
    {
      "external_id": "16498",
      "title": "Shingeki no Kyojin",
      "cover_image_url": "https://cdn.myanimelist.net/images/anime/...",
      "total_episodes": 25,
      "external_score": 8.54,
      "synopsis": "Several hundred years ago, humans were...",
      "source": "Jikan API"
    }
  ]
}
```

**Error Response (400)**:
```json
{
  "mesage": "Search query must be at least 2 characters."
}
```

---

## Data Models

### Media Model
```python
{
    "id": integer,                    # Auto-generated primary key
    "name": string,                   # Media title
    "category": string,               # Movie, Book, Manga, Anime, Series
    "progress": integer,              # Current progress
    "complete": integer,              # 0 (incomplete) or 1 (complete)
    "date": string,                   # DD-MM-YYYY format
    "score": integer,                 # User rating (0-10)
    "external_id": string,            # External API identifier
    "cover_image_url": string,        # Cover image URL
    "total_episodes": integer,        # Total episodes/pages/chapters
    "external_score": float,          # External rating
    "synopsis": string,               # Description
    "total_comments": integer,        # Count of comments
    "comments": [Comment]             # List of comment objects
}
```

### Comment Model
```python
{
    "id": integer,                    # Auto-generated primary key
    "text": string,                   # Comment content
    "media_id": integer               # Foreign key to media
}
```

## External API Integration

### Jikan API (Anime & Manga)
- **Base URL**: `https://api.jikan.moe/v4/`
- **Documentation**: https://docs.api.jikan.moe/
- **Rate Limit**: 60 requests per minute, 3 requests per second

**Features**:
- Search anime and manga by title
- Retrieve cover images, episodes/chapters count
- Get MAL scores and synopses

### Open Library API (Books)
- **Base URL**: `https://openlibrary.org/`
- **Documentation**: https://openlibrary.org/developers/api
- **Rate Limit**: None specified

**Features**:
- Search books by title
- Retrieve cover images, page counts
- Get author information and ratings


## Error Handling

The API returns appropriate HTTP status codes:

| Code | Description |
|------|-------------|
| 200 | Success |
| 400 | Bad Request (validation errors, invalid data) |
| 404 | Not Found (resource doesn't exist) |
| 409 | Conflict (duplicate media) |

**Error Response Format**:
```json
{
    "mesage": "Error description"
}
```

## CORS Configuration

The API is configured to accept requests from any origin with:
- `Access-Control-Allow-Origin: *`
- `Access-Control-Allow-Methods: *`
- `Access-Control-Allow-Headers: *`
- `Access-Control-Allow-Credentials: true`

This configuration is suitable for development. For production, restrict origins to specific domains.

## Database Schema

### Media Table
- `pk_media` (Primary Key): Auto-incrementing integer
- `name` (String, Not Null): Media title
- `category` (String, Not Null): Media category
- `progress` (Integer, Not Null): Current progress
- `complete` (Integer, Not Null): Completion status (0 or 1)
- `date` (DateTime, Not Null): Start date
- `score` (Integer, Nullable): User rating
- `external_id` (String, Nullable): External API ID
- `cover_image_url` (String, Nullable): Cover image URL
- `total_episodes` (Integer, Nullable): Total episodes/pages
- `external_score` (Float, Nullable): External rating
- `synopsis` (String, Nullable): Description

### Comment Table
- `id` (Primary Key): Auto-incrementing integer
- `text` (String, Not Null): Comment content
- `media_id` (Foreign Key): References media.pk_media (CASCADE DELETE)

## Testing

Test the API endpoints using:

### 1. Interactive Documentation (Recommended)
Visit `http://127.0.0.1:5000/openapi` and use the built-in testing interface.

### 2. cURL Examples

**Create Media**:
```bash
curl -X POST "http://127.0.0.1:5000/media" \
  -H "Content-Type: application/x-www-form-urlencoded" \
  -d "name=Attack on Titan&category=Anime&progress=0&complete=0&date=15-01-2024&score=9"
```

**Get All Media**:
```bash
curl -X GET "http://127.0.0.1:5000/medias"
```

**Search External API**:
```bash
curl -X GET "http://127.0.0.1:5000/search?query=attack%20on%20titan&category=Anime"
```

**Add Comment**:
```bash
curl -X POST "http://127.0.0.1:5000/comment" \
  -H "Content-Type: application/x-www-form-urlencoded" \
  -d "media_id=1&text=Great anime!"
```

### 3. Postman
Import the OpenAPI specification from `/openapi` for automatic collection generation.

### 4. Python Requests
```python
import requests

# Create media
response = requests.post('http://127.0.0.1:5000/media', data={
    'name': 'Attack on Titan',
    'category': 'Anime',
    'progress': 0,
    'complete': 0,
    'date': '15-01-2024',
    'score': 9
})

print(response.json())
```

## Known Issues

- External API calls are synchronous and may cause delays
- No rate limiting implemented for external API calls
- Movie and Series external search not yet implemented

## License

This project is for educational purposes as part of the PUC-RJ post-graduation course.

## Related Links

- [Flask Documentation](https://flask.palletsprojects.com/)
- [SQLAlchemy Documentation](https://docs.sqlalchemy.org/)
- [Jikan API Documentation](https://docs.api.jikan.moe/)

- [Open Library API Documentation](https://openlibrary.org/developers/api)
