import requests
from typing import List, Dict, Optional

def search_jikan(query: str, media_type: str) -> List[Dict]:
    """
    Search Jikan API for anime or manga
    
    Args:
        query: Search term
        media_type: 'Anime' or 'Manga'
    
    Returns:
        List of formatted results
    """
    try:
        # Determine API endpoint
        type_param = 'anime' if media_type == 'Anime' else 'manga'
        url = f'https://api.jikan.moe/v4/{type_param}'
        
        params = {
            'q': query,
            'limit': 10
        }
        
        response = requests.get(url, params=params, timeout=10)
        response.raise_for_status()
        data = response.json()
        
        # Format results
        results = []
        for item in data.get('data', []):
            result = {
                'external_id': str(item.get('mal_id')),
                'title': item.get('title'),
                'cover_image_url': item.get('images', {}).get('jpg', {}).get('image_url'),
                'total_episodes': item.get('episodes') if media_type == 'Anime' else item.get('chapters'),
                'external_score': item.get('score'),
                'synopsis': item.get('synopsis'),
                'source': 'Jikan API'
            }
            results.append(result)
        
        return results
    
    except requests.exceptions.RequestException as e:
        print(f"Error calling Jikan API: {e}")
        return []


def search_open_library(query: str) -> List[Dict]:
    """
    Search Open Library API for books
    
    Args:
        query: Search term
    
    Returns:
        List of formatted results
    """
    try:
        url = 'https://openlibrary.org/search.json'
        
        params = {
            'q': query,
            'limit': 10
        }
        
        response = requests.get(url, params=params, timeout=10)
        response.raise_for_status()
        data = response.json()
        # Format results
        results = []
        for item in data.get('docs', []):
            # Get cover image
            cover_id = item.get('cover_i')
            cover_url = f'https://covers.openlibrary.org/b/id/{cover_id}-L.jpg' if cover_id else None
            
            # Get first author
            authors = item.get('author_name', ['Unknown'])
            
            result = {
                'external_id': item.get('key', '').replace('/works/', ''),
                'title': item.get('title'),
                'cover_image_url': cover_url,
                'total_episodes': item.get('number_of_pages_median'), 
                'external_score': item.get('ratings_average'),
                'synopsis': f"By {authors[0]}. First published: {item.get('first_publish_year', 'Unknown')}",
                'source': 'Open Library'
            }
            results.append(result)
        
        return results
    
    except requests.exceptions.RequestException as e:
        print(f"Error calling Open Library API: {e}")
        return []


def search_external_api(query: str, category: str) -> List[Dict]:
    """
    Route search to appropriate external API based on category
    
    Args:
        query: Search term
        category: Media category (Anime, Manga, Book, Movie, Series)
    
    Returns:
        List of search results
    """
    if category in ['Anime', 'Manga']:
        return search_jikan(query, category)
    
    elif category == 'Book':
        return search_open_library(query)
    
    elif category in ['Movie', 'Series']:
        return [{
            'title': 'Movie/Series search not yet implemented',
            'synopsis': 'TMDB integration coming soon',
            'source': 'Not available'
        }]
    
    else:
        return []