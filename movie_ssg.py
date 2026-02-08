#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Generador de Sitios Estáticos (SSG) para Películas
Optimizado para entornos móviles (Pydroid/Antigravity)
Conecta con TMDB API y genera sitio completo con SEO técnico
"""

import os
import json
import re
from datetime import datetime
from urllib.parse import quote
import requests

# ============================================================================
# CONFIGURACIÓN - COLOCA TU API KEY AQUÍ
# ============================================================================
# Para uso en móvil/local, define tu API Key aquí:
API_KEY = "9eecf676fbe386a5499e694e9c4711b0"  # <-- REEMPLAZA ESTO CON TU API KEY DE TMDB

# Para producción (Netlify/servidor), usa variable de entorno:
TMDB_API_KEY = os.getenv('TMDB_API_KEY', API_KEY)

# Configuración del sitio
SITE_NAME = "PelisOnline"
SITE_URL = "https://tudominio.netlify.app"  # Cambia por tu dominio
LANGUAGE = "es-MX"
REGION = "MX"

# Configuración del sitio principal (destino del tráfico)
MAIN_SITE_URL = "https://darkstaton.netlify.app"
MAIN_SITE_NAME = "DarkStaton"
CTA_TEXT = "Ver en Calidad HD Premium"

# ============================================================================
# CONFIGURACIÓN DE LA API
# ============================================================================
BASE_URL = "https://api.themoviedb.org/3"
IMAGE_BASE_URL = "https://image.tmdb.org/t/p"

# ============================================================================
# UTILIDADES
# ============================================================================

def slugify(text):
    """Convierte texto a slug URL-friendly"""
    text = text.lower()
    text = re.sub(r'[^\w\s-]', '', text)
    text = re.sub(r'[-\s]+', '-', text)
    return text.strip('-')

def fetch_movies(endpoint, page=1):
    """Obtiene películas desde TMDB API"""
    url = f"{BASE_URL}/{endpoint}"
    params = {
        'api_key': TMDB_API_KEY,
        'language': LANGUAGE,
        'region': REGION,
        'page': page
    }
    
    try:
        response = requests.get(url, params=params, timeout=10)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        print(f"❌ Error al obtener datos de {endpoint}: {e}")
        return None

def get_movie_details(movie_id):
    """Obtiene detalles completos de una película"""
    url = f"{BASE_URL}/movie/{movie_id}"
    params = {
        'api_key': TMDB_API_KEY,
        'language': LANGUAGE,
        'append_to_response': 'credits,videos'
    }
    
    try:
        response = requests.get(url, params=params, timeout=10)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        print(f"❌ Error al obtener detalles de película {movie_id}: {e}")
        return None

def get_genres():
    """Obtiene lista de géneros de películas"""
    url = f"{BASE_URL}/genre/movie/list"
    params = {
        'api_key': TMDB_API_KEY,
        'language': LANGUAGE
    }
    
    try:
        response = requests.get(url, params=params, timeout=10)
        response.raise_for_status()
        return response.json().get('genres', [])
    except requests.exceptions.RequestException as e:
        print(f"❌ Error al obtener géneros: {e}")
        return []

def get_movies_by_genre(genre_id, page=1):
    """Obtiene películas de un género específico"""
    url = f"{BASE_URL}/discover/movie"
    params = {
        'api_key': TMDB_API_KEY,
        'language': LANGUAGE,
        'region': REGION,
        'with_genres': genre_id,
        'sort_by': 'popularity.desc',
        'page': page
    }
    
    try:
        response = requests.get(url, params=params, timeout=10)
        response.raise_for_status()
        return response.json().get('results', [])
    except requests.exceptions.RequestException as e:
        print(f"❌ Error al obtener películas del género {genre_id}: {e}")
        return []

def get_related_movies(movie_id):
    """Obtiene películas similares/relacionadas"""
    url = f"{BASE_URL}/movie/{movie_id}/similar"
    params = {
        'api_key': TMDB_API_KEY,
        'language': LANGUAGE,
        'page': 1
    }
    
    try:
        response = requests.get(url, params=params, timeout=10)
        response.raise_for_status()
        return response.json().get('results', [])[:6]
    except requests.exceptions.RequestException as e:
        print(f"❌ Error al obtener películas relacionadas: {e}")
        return []

def get_top_rated_movies(page=1):
    """Obtiene películas mejor valoradas"""
    url = f"{BASE_URL}/movie/top_rated"
    params = {
        'api_key': TMDB_API_KEY,
        'language': LANGUAGE,
        'region': REGION,
        'page': page
    }
    
    try:
        response = requests.get(url, params=params, timeout=10)
        response.raise_for_status()
        return response.json().get('results', [])
    except requests.exceptions.RequestException as e:
        print(f"❌ Error al obtener películas mejor valoradas: {e}")
        return []

# ============================================================================
# GENERADORES DE HTML
# ============================================================================

def get_base_css():
    """CSS base estilo Cuevana 3 (Dark, Clean, Professional)"""
    return """
    * {
        margin: 0;
        padding: 0;
        box-sizing: border-box;
    }
    
    body {
        font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, 'Helvetica Neue', Arial, sans-serif;
        background: #0d0d0d;
        color: #e5e5e5;
        line-height: 1.6;
        min-height: 100vh;
    }
    
    .container {
        max-width: 1400px;
        margin: 0 auto;
        padding: 0 20px;
    }
    
    /* Header estilo Cuevana */
    header {
        background: #141414;
        border-bottom: 1px solid #2a2a2a;
        padding: 15px 0;
        position: sticky;
        top: 0;
        z-index: 1000;
        box-shadow: 0 2px 10px rgba(0,0,0,0.5);
    }
    
    h1 {
        font-size: 1.8rem;
        font-weight: 700;
        color: #e50914;
        text-align: center;
        margin-bottom: 5px;
        letter-spacing: -0.5px;
    }
    
    h1 a {
        color: #e50914;
        text-decoration: none;
        transition: opacity 0.3s;
    }
    
    h1 a:hover {
        opacity: 0.8;
    }
    
    .subtitle {
        text-align: center;
        color: #808080;
        font-size: 0.9rem;
        margin-bottom: 0;
        font-weight: 400;
    }
    
    /* Barra de búsqueda estilo Cuevana */
    .search-bar {
        background: #1a1a1a;
        padding: 20px 0;
        margin-bottom: 30px;
    }
    
    .search-container {
        max-width: 600px;
        margin: 0 auto;
        position: relative;
    }
    
    .search-input {
        width: 100%;
        padding: 12px 45px 12px 20px;
        background: #2a2a2a;
        border: 1px solid #3a3a3a;
        border-radius: 4px;
        color: #e5e5e5;
        font-size: 0.95rem;
        transition: all 0.3s;
    }
    
    .search-input:focus {
        outline: none;
        border-color: #e50914;
        background: #333;
    }
    
    .search-input::placeholder {
        color: #808080;
    }
    
    /* Grid de películas estilo Cuevana/Netflix */
    .movies-grid {
        display: grid;
        grid-template-columns: repeat(auto-fill, minmax(180px, 1fr));
        gap: 20px;
        margin-top: 30px;
        margin-bottom: 50px;
    }
    
    .movie-card {
        background: #1a1a1a;
        border-radius: 6px;
        overflow: hidden;
        transition: all 0.3s ease;
        cursor: pointer;
        border: 1px solid transparent;
    }
    
    .movie-card:hover {
        transform: scale(1.05);
        border-color: #3a3a3a;
        box-shadow: 0 8px 25px rgba(0,0,0,0.6);
        z-index: 10;
    }
    
    .movie-poster {
        width: 100%;
        aspect-ratio: 2/3;
        object-fit: cover;
        display: block;
        background: #2a2a2a;
    }
    
    .movie-info {
        padding: 12px;
    }
    
    .movie-title {
        font-size: 0.95rem;
        font-weight: 600;
        color: #fff;
        margin-bottom: 8px;
        line-height: 1.3;
        display: -webkit-box;
        -webkit-line-clamp: 2;
        -webkit-box-orient: vertical;
        overflow: hidden;
        min-height: 2.6em;
    }
    
    .movie-meta {
        display: flex;
        justify-content: space-between;
        align-items: center;
        margin-bottom: 10px;
    }
    
    .movie-year {
        color: #808080;
        font-size: 0.85rem;
    }
    
    .movie-rating {
        background: rgba(229, 9, 20, 0.15);
        color: #e50914;
        padding: 3px 8px;
        border-radius: 3px;
        font-size: 0.8rem;
        font-weight: 600;
    }
    
    .cta-button {
        display: block;
        width: 100%;
        padding: 10px;
        background: #e50914;
        color: white;
        text-align: center;
        text-decoration: none;
        border-radius: 4px;
        font-weight: 600;
        font-size: 0.9rem;
        transition: all 0.3s ease;
        border: none;
        cursor: pointer;
    }
    
    .cta-button:hover {
        background: #f40612;
        box-shadow: 0 4px 15px rgba(229, 9, 20, 0.4);
    }
    
    /* Página de película individual */
    .movie-hero {
        position: relative;
        height: 450px;
        background-size: cover;
        background-position: center;
        border-radius: 8px;
        overflow: hidden;
        margin-bottom: 40px;
    }
    
    .movie-hero::before {
        content: '';
        position: absolute;
        top: 0;
        left: 0;
        right: 0;
        bottom: 0;
        background: linear-gradient(to top, #0d0d0d 0%, rgba(13, 13, 13, 0.7) 50%, rgba(13, 13, 13, 0.3) 100%);
    }
    
    .movie-hero-content {
        position: absolute;
        bottom: 30px;
        left: 30px;
        right: 30px;
        z-index: 10;
    }
    
    .movie-hero h1 {
        font-size: 2.5rem;
        text-align: left;
        margin-bottom: 10px;
        text-shadow: 2px 2px 10px rgba(0, 0, 0, 0.9);
        color: #fff;
        background: none;
        -webkit-text-fill-color: initial;
    }
    
    .movie-details {
        display: grid;
        grid-template-columns: 280px 1fr;
        gap: 40px;
        margin-bottom: 40px;
    }
    
    .movie-poster-large {
        width: 100%;
        border-radius: 8px;
        box-shadow: 0 10px 40px rgba(0, 0, 0, 0.7);
    }
    
    .movie-content h2 {
        color: #e50914;
        margin-bottom: 15px;
        font-size: 1.4rem;
        font-weight: 600;
    }
    
    .movie-overview {
        font-size: 1rem;
        line-height: 1.7;
        color: #d0d0d0;
        margin-bottom: 30px;
    }
    
    .movie-stats {
        display: grid;
        grid-template-columns: repeat(auto-fit, minmax(140px, 1fr));
        gap: 15px;
        margin-bottom: 30px;
    }
    
    .stat-item {
        background: #1a1a1a;
        padding: 15px;
        border-radius: 6px;
        border: 1px solid #2a2a2a;
    }
    
    .stat-label {
        color: #808080;
        font-size: 0.8rem;
        margin-bottom: 5px;
        text-transform: uppercase;
        letter-spacing: 0.5px;
    }
    
    .stat-value {
        color: #fff;
        font-size: 1.1rem;
        font-weight: 600;
    }
    
    /* Footer */
    footer {
        text-align: center;
        padding: 40px 20px;
        color: #808080;
        margin-top: 60px;
        border-top: 1px solid #2a2a2a;
        background: #141414;
    }
    
    footer a {
        color: #e50914;
        text-decoration: none;
        transition: opacity 0.3s;
    }
    
    footer a:hover {
        opacity: 0.8;
    }
    
    /* Secciones de categorías */
    .category-header {
        color: #fff;
        font-size: 1.5rem;
        font-weight: 600;
        margin-bottom: 20px;
        padding-left: 5px;
        border-left: 4px solid #e50914;
    }
    
    /* Responsive */
    @media (max-width: 768px) {
        .movies-grid {
            grid-template-columns: repeat(auto-fill, minmax(140px, 1fr));
            gap: 15px;
        }
        
        h1 {
            font-size: 1.5rem;
        }
        
        .movie-details {
            grid-template-columns: 1fr;
        }
        
        .movie-hero {
            height: 300px;
        }
        
        .movie-hero h1 {
            font-size: 1.8rem;
        }
        
        .movie-hero-content {
            left: 20px;
            right: 20px;
            bottom: 20px;
        }
        
        .search-container {
            padding: 0 20px;
        }
    }
    
    @media (max-width: 480px) {
        .movies-grid {
            grid-template-columns: repeat(auto-fill, minmax(120px, 1fr));
            gap: 12px;
        }
        
        .movie-title {
            font-size: 0.85rem;
        }
        
        .cta-button {
            font-size: 0.85rem;
            padding: 8px;
        }
    }
    """

def generate_schema_org(movie):
    """Genera JSON-LD Schema.org para SEO"""
    schema = {
        "@context": "https://schema.org",
        "@type": "Movie",
        "name": movie.get('title', ''),
        "description": movie.get('overview', ''),
        "image": f"{IMAGE_BASE_URL}/w500{movie.get('poster_path', '')}",
        "datePublished": movie.get('release_date', ''),
        "genre": [genre['name'] for genre in movie.get('genres', [])],
    }
    
    if movie.get('vote_average'):
        schema["aggregateRating"] = {
            "@type": "AggregateRating",
            "ratingValue": movie['vote_average'],
            "ratingCount": movie.get('vote_count', 0),
            "bestRating": 10,
            "worstRating": 0
        }
    
    if movie.get('credits', {}).get('cast'):
        schema["actor"] = [
            {"@type": "Person", "name": actor['name']}
            for actor in movie['credits']['cast'][:5]
        ]
    
    if movie.get('credits', {}).get('crew'):
        directors = [crew for crew in movie['credits']['crew'] if crew['job'] == 'Director']
        if directors:
            schema["director"] = [
                {"@type": "Person", "name": director['name']}
                for director in directors
            ]
    
    return json.dumps(schema, ensure_ascii=False, indent=2)

def generate_index_html(movies):
    """Genera la página principal con sliders horizontales y múltiples secciones"""
    
    # Dividir películas en secciones
    trending_movies = movies[:8]  # Primeras 8 para slider de tendencias
    all_grid_movies = movies[:40]  # Todas para el grid principal
    
    # Generar slider horizontal con backdrops
    def generate_slider(movies_list):
        slider_html = ""
        for movie in movies_list:
            title = movie.get('title', 'Sin título')
            slug = slugify(title)
            backdrop = movie.get('backdrop_path', '')
            backdrop_url = f"{IMAGE_BASE_URL}/w1280{backdrop}" if backdrop else f"{IMAGE_BASE_URL}/w500{movie.get('poster_path', '')}"
            year = movie.get('release_date', '')[:4] if movie.get('release_date') else 'N/A'
            rating = movie.get('vote_average', 0)
            overview = movie.get('overview', 'Sin descripción disponible.')[:150]
            
            slider_html += f"""
            <div class="slider-item">
                <a href="/{slug}-online/" class="slider-link">
                    <img src="{backdrop_url}" alt="{title}" class="slider-image" loading="lazy">
                    <div class="slider-overlay">
                        <h3 class="slider-title">{title}</h3>
                        <div class="slider-meta">
                            <span class="slider-year">{year}</span>
                            <span class="slider-rating">⭐ {rating:.1f}</span>
                        </div>
                        <p class="slider-description">{overview}...</p>
                    </div>
                </a>
            </div>"""
        return slider_html
    
    # Generar grid de pósters
    movies_html = ""
    for movie in all_grid_movies:
        title = movie.get('title', 'Sin título')
        slug = slugify(title)
        poster = movie.get('poster_path', '')
        poster_url = f"{IMAGE_BASE_URL}/w500{poster}" if poster else "https://via.placeholder.com/500x750?text=Sin+Imagen"
        year = movie.get('release_date', '')[:4] if movie.get('release_date') else 'N/A'
        rating = movie.get('vote_average', 0)
        
        movies_html += f"""
        <div class="movie-card">
            <img src="{poster_url}" alt="{title}" class="movie-poster" loading="lazy">
            <div class="movie-info">
                <h2 class="movie-title">{title}</h2>
                <div class="movie-meta">
                    <span class="movie-year">{year}</span>
                    <span class="movie-rating">⭐ {rating:.1f}</span>
                </div>
                <a href="/{slug}-online/" class="cta-button">Ver Ahora</a>
            </div>
        </div>
        """
    
    trending_slider = generate_slider(trending_movies)
    
    html = f"""<!DOCTYPE html>
<html lang="es-MX">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Ver Películas Online Gratis en Español Latino | {SITE_NAME}</title>
    <meta name="description" content="Mira las mejores películas online gratis en español latino. Estrenos, películas populares y tendencias actualizadas diariamente. ¡Disfruta ahora!">
    <meta name="keywords" content="películas online, ver películas gratis, películas español latino, estrenos online">
    <link rel="canonical" href="{SITE_URL}/">
    <style>{get_base_css()}</style>
    <style>
    /* Estilos para sliders horizontales */
    .slider-section {{
        margin-bottom: 50px;
        overflow: hidden;
    }}
    
    .slider-container {{
        display: flex;
        gap: 15px;
        overflow-x: auto;
        scroll-behavior: smooth;
        padding: 10px 0;
        scrollbar-width: thin;
        scrollbar-color: #e50914 #1a1a1a;
    }}
    
    .slider-container::-webkit-scrollbar {{
        height: 8px;
    }}
    
    .slider-container::-webkit-scrollbar-track {{
        background: #1a1a1a;
        border-radius: 4px;
    }}
    
    .slider-container::-webkit-scrollbar-thumb {{
        background: #e50914;
        border-radius: 4px;
    }}
    
    .slider-container::-webkit-scrollbar-thumb:hover {{
        background: #f40612;
    }}
    
    .slider-item {{
        flex: 0 0 400px;
        position: relative;
        border-radius: 8px;
        overflow: hidden;
        cursor: pointer;
        transition: transform 0.3s ease;
    }}
    
    .slider-item:hover {{
        transform: scale(1.05);
        z-index: 10;
    }}
    
    .slider-link {{
        display: block;
        text-decoration: none;
        color: inherit;
    }}
    
    .slider-image {{
        width: 100%;
        height: 225px;
        object-fit: cover;
        display: block;
    }}
    
    .slider-overlay {{
        position: absolute;
        bottom: 0;
        left: 0;
        right: 0;
        background: linear-gradient(to top, rgba(0,0,0,0.95) 0%, rgba(0,0,0,0.7) 50%, transparent 100%);
        padding: 20px;
        transform: translateY(60%);
        transition: transform 0.3s ease;
    }}
    
    .slider-item:hover .slider-overlay {{
        transform: translateY(0);
    }}
    
    .slider-title {{
        font-size: 1.1rem;
        font-weight: 600;
        color: #fff;
        margin-bottom: 8px;
        line-height: 1.3;
    }}
    
    .slider-meta {{
        display: flex;
        gap: 15px;
        margin-bottom: 8px;
        font-size: 0.85rem;
    }}
    
    .slider-year {{
        color: #808080;
    }}
    
    .slider-rating {{
        color: #e50914;
        font-weight: 600;
    }}
    
    .slider-description {{
        font-size: 0.85rem;
        color: #d0d0d0;
        line-height: 1.4;
        opacity: 0;
        transition: opacity 0.3s ease;
    }}
    
    .slider-item:hover .slider-description {{
        opacity: 1;
    }}
    
    /* Responsive para sliders */
    @media (max-width: 768px) {{
        .slider-item {{
            flex: 0 0 300px;
        }}
        
        .slider-image {{
            height: 170px;
        }}
    }}
    
    @media (max-width: 480px) {{
        .slider-item {{
            flex: 0 0 250px;
        }}
        
        .slider-image {{
            height: 140px;
        }}
        
        .slider-title {{
            font-size: 0.95rem;
        }}
    }}
    </style>
</head>
<body>
    <header>
        <div class="container">
            <h1><a href="/">🎬 {SITE_NAME}</a></h1>
            <p class="subtitle">Películas y series online en español latino</p>
        </div>
    </header>
    
    <!-- Barra de búsqueda estilo Cuevana -->
    <div class="search-bar">
        <div class="search-container">
            <input type="text" class="search-input" placeholder="Buscar películas, series, géneros..." id="searchInput">
        </div>
    </div>
    
    <main class="container">
        <!-- Slider de tendencias -->
        <section class="slider-section">
            <h2 class="category-header">🔥 En Tendencia</h2>
            <div class="slider-container" id="trendingSlider">
                {trending_slider}
            </div>
        </section>
        
        <!-- Grid principal de películas populares -->
        <section>
            <h2 class="category-header">🎬 Todas las Películas</h2>
            <div class="movies-grid" id="moviesGrid">
                {movies_html}
            </div>
        </section>
    </main>
    
    <footer>
        <p>&copy; {datetime.now().year} {SITE_NAME}. Todos los derechos reservados.</p>
        <p style="margin-top: 15px;">
            <a href="{MAIN_SITE_URL}" target="_blank" rel="noopener">
                🎬 Visita {MAIN_SITE_NAME} para ver en HD Premium
            </a>
        </p>
        <p style="margin-top: 10px; font-size: 0.9rem; color: #606060;">Generado con Python SSG</p>
    </footer>
    
    <script>
    // Búsqueda en tiempo real
    document.getElementById('searchInput').addEventListener('input', function(e) {{
        const searchTerm = e.target.value.toLowerCase();
        const movieCards = document.querySelectorAll('.movie-card');
        const sliderItems = document.querySelectorAll('.slider-item');
        
        // Filtrar grid
        movieCards.forEach(card => {{
            const title = card.querySelector('.movie-title').textContent.toLowerCase();
            card.style.display = title.includes(searchTerm) ? 'block' : 'none';
        }});
        
        // Filtrar sliders
        sliderItems.forEach(item => {{
            const title = item.querySelector('.slider-title').textContent.toLowerCase();
            item.style.display = title.includes(searchTerm) ? 'block' : 'none';
        }});
    }});
    
    // Scroll suave para sliders con mouse wheel
    const sliders = document.querySelectorAll('.slider-container');
    sliders.forEach(slider => {{
        slider.addEventListener('wheel', (e) => {{
            if (e.deltaY !== 0) {{
                e.preventDefault();
                slider.scrollLeft += e.deltaY;
            }}
        }});
    }});
    </script>

</body>
</html>"""
    
    return html

def generate_movie_html(movie):
    """Genera la página individual de una película"""
    title = movie.get('title', 'Sin título')
    original_title = movie.get('original_title', '')
    overview = movie.get('overview', 'Sin descripción disponible.')
    poster = movie.get('poster_path', '')
    backdrop = movie.get('backdrop_path', '')
    poster_url = f"{IMAGE_BASE_URL}/w500{poster}" if poster else "https://via.placeholder.com/500x750"
    backdrop_url = f"{IMAGE_BASE_URL}/original{backdrop}" if backdrop else poster_url
    year = movie.get('release_date', '')[:4] if movie.get('release_date') else 'N/A'
    rating = movie.get('vote_average', 0)
    runtime = movie.get('runtime', 0)
    genres = ', '.join([g['name'] for g in movie.get('genres', [])])
    
    # Meta tags optimizados para CTR
    meta_title = f"Ver {title} ({year}) Online Gratis en Español Latino | {SITE_NAME}"
    meta_description = f"Mira {title} ({year}) online gratis en español latino. {overview[:120]}... ¡Disfruta ahora en HD!"
    
    # Schema.org JSON-LD
    schema = generate_schema_org(movie)
    
    html = f"""<!DOCTYPE html>
<html lang="es-MX">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{meta_title}</title>
    <meta name="description" content="{meta_description}">
    <meta name="keywords" content="{title} online, ver {title}, {title} español latino, {title} gratis">
    <link rel="canonical" href="{SITE_URL}/{slugify(title)}-online/">
    
    <!-- Open Graph / Facebook -->
    <meta property="og:type" content="video.movie">
    <meta property="og:url" content="{SITE_URL}/{slugify(title)}-online/">
    <meta property="og:title" content="{meta_title}">
    <meta property="og:description" content="{meta_description}">
    <meta property="og:image" content="{poster_url}">
    
    <!-- Twitter -->
    <meta property="twitter:card" content="summary_large_image">
    <meta property="twitter:url" content="{SITE_URL}/{slugify(title)}-online/">
    <meta property="twitter:title" content="{meta_title}">
    <meta property="twitter:description" content="{meta_description}">
    <meta property="twitter:image" content="{poster_url}">
    
    <!-- Schema.org JSON-LD -->
    <script type="application/ld+json">
    {schema}
    </script>
    
    <style>{get_base_css()}</style>
</head>
<body>
    <header>
        <div class="container">
            <h1><a href="/" style="text-decoration: none; color: inherit;">🎬 {SITE_NAME}</a></h1>
        </div>
    </header>
    
    <main class="container">
        <div class="movie-hero" style="background-image: url('{backdrop_url}');">
            <div class="movie-hero-content">
                <h1>{title}</h1>
                {f'<p style="color: #a0a0a0; font-size: 1.2rem;">{original_title}</p>' if original_title != title else ''}
            </div>
        </div>
        
        <div class="movie-details">
            <div>
                <img src="{poster_url}" alt="{title}" class="movie-poster-large">
            </div>
            
            <div class="movie-content">
                <h2>Sinopsis</h2>
                <p class="movie-overview">{overview}</p>
                
                <div class="movie-stats">
                    <div class="stat-item">
                        <div class="stat-label">Calificación</div>
                        <div class="stat-value">⭐ {rating:.1f}/10</div>
                    </div>
                    <div class="stat-item">
                        <div class="stat-label">Año</div>
                        <div class="stat-value">{year}</div>
                    </div>
                    <div class="stat-item">
                        <div class="stat-label">Duración</div>
                        <div class="stat-value">{runtime} min</div>
                    </div>
                    <div class="stat-item">
                        <div class="stat-label">Géneros</div>
                        <div class="stat-value">{genres}</div>
                    </div>
                </div>
                
                <a href="{MAIN_SITE_URL}" target="_blank" rel="noopener" class="cta-button" style="max-width: 400px;">▶️ {CTA_TEXT}</a>
                <p style="text-align: center; margin-top: 10px; color: #a0a0a0; font-size: 0.9rem;">Disfruta de {title} en {MAIN_SITE_NAME}</p>
            </div>
        </div>
    </main>
    
    <footer>
        <p>&copy; {datetime.now().year} {SITE_NAME}. Todos los derechos reservados.</p>
        <p style="margin-top: 15px;">
            <a href="{MAIN_SITE_URL}" target="_blank" rel="noopener" style="color: #667eea; text-decoration: none; font-weight: 600;">
                🎬 Ver más películas en {MAIN_SITE_NAME}
            </a>
        </p>
        <p style="margin-top: 10px;"><a href="/" style="color: #a0a0a0; text-decoration: none;">← Volver al inicio</a></p>
    </footer>
</body>
</html>"""
    
    return html

def generate_genre_page(genre_name, genre_id, movies):
    """Genera página para un género específico"""
    genre_slug = slugify(genre_name)
    
    movies_html = ""
    for movie in movies[:20]:  # Limitar a 20 películas por género
        title = movie.get('title', 'Sin título')
        slug = slugify(title)
        poster = movie.get('poster_path', '')
        poster_url = f"{IMAGE_BASE_URL}/w500{poster}" if poster else "https://via.placeholder.com/500x750?text=Sin+Imagen"
        year = movie.get('release_date', '')[:4] if movie.get('release_date') else 'N/A'
        rating = movie.get('vote_average', 0)
        
        movies_html += f"""
        <div class="movie-card">
            <img src="{poster_url}" alt="{title}" class="movie-poster" loading="lazy">
            <div class="movie-info">
                <h2 class="movie-title">{title}</h2>
                <div class="movie-meta">
                    <span class="movie-year">{year}</span>
                    <span class="movie-rating">⭐ {rating:.1f}</span>
                </div>
                <a href="/{slug}-online/" class="cta-button">Ver Película Ahora</a>
            </div>
        </div>
        """
    
    meta_title = f"Películas de {genre_name} Online Gratis en Español Latino | {SITE_NAME}"
    meta_description = f"Mira las mejores películas de {genre_name} online gratis en español latino. Catálogo actualizado con estrenos y clásicos del género {genre_name}."
    
    html = f"""<!DOCTYPE html>
<html lang="es-MX">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{meta_title}</title>
    <meta name="description" content="{meta_description}">
    <meta name="keywords" content="películas {genre_name}, {genre_name} online, ver {genre_name} gratis, {genre_name} español latino">
    <link rel="canonical" href="{SITE_URL}/genero/{genre_slug}-online/">
    <style>{get_base_css()}</style>
</head>
<body>
    <header>
        <div class="container">
            <h1><a href="/" style="text-decoration: none; color: inherit;">🎬 {SITE_NAME}</a></h1>
            <p class="subtitle">Películas de {genre_name}</p>
        </div>
    </header>
    
    <main class="container">
        <h2 style="color: #667eea; margin-bottom: 30px; font-size: 2rem;">Películas de {genre_name} Online</h2>
        <div class="movies-grid">
            {movies_html}
        </div>
    </main>
    
    <footer>
        <p>&copy; {datetime.now().year} {SITE_NAME}. Todos los derechos reservados.</p>
        <p style="margin-top: 15px;">
            <a href="{MAIN_SITE_URL}" target="_blank" rel="noopener" style="color: #667eea; text-decoration: none; font-weight: 600;">
                🎬 Visita {MAIN_SITE_NAME} para más contenido en HD
            </a>
        </p>
        <p style="margin-top: 10px;"><a href="/" style="color: #a0a0a0; text-decoration: none;">← Volver al inicio</a></p>
    </footer>
</body>
</html>"""
    
    return html

def generate_top_page(movies, page_type="top-10"):
    """Genera página de rankings (Top 10, Mejor Valoradas, etc.)"""
    
    movies_html = ""
    for i, movie in enumerate(movies[:10], 1):
        title = movie.get('title', 'Sin título')
        slug = slugify(title)
        poster = movie.get('poster_path', '')
        poster_url = f"{IMAGE_BASE_URL}/w500{poster}" if poster else "https://via.placeholder.com/500x750?text=Sin+Imagen"
        year = movie.get('release_date', '')[:4] if movie.get('release_date') else 'N/A'
        rating = movie.get('vote_average', 0)
        
        movies_html += f"""
        <div class="movie-card" style="position: relative;">
            <div style="position: absolute; top: 10px; left: 10px; background: linear-gradient(45deg, #f093fb 0%, #f5576c 100%); color: white; width: 50px; height: 50px; border-radius: 50%; display: flex; align-items: center; justify-content: center; font-size: 1.5rem; font-weight: 700; z-index: 10; box-shadow: 0 4px 10px rgba(0,0,0,0.3);">
                #{i}
            </div>
            <img src="{poster_url}" alt="{title}" class="movie-poster" loading="lazy">
            <div class="movie-info">
                <h2 class="movie-title">{title}</h2>
                <div class="movie-meta">
                    <span class="movie-year">{year}</span>
                    <span class="movie-rating">⭐ {rating:.1f}</span>
                </div>
                <a href="/{slug}-online/" class="cta-button">Ver Película Ahora</a>
            </div>
        </div>
        """
    
    if page_type == "top-10":
        page_title = "Top 10 Mejores Películas"
        meta_title = f"Top 10 Mejores Películas Online Gratis | {SITE_NAME}"
        meta_description = "Descubre las 10 mejores películas mejor valoradas para ver online gratis en español latino. Ranking actualizado con las películas más populares."
        slug_page = "top-10-peliculas-online"
    else:
        page_title = f"Mejores Películas {datetime.now().year}"
        meta_title = f"Mejores Películas {datetime.now().year} Online Gratis | {SITE_NAME}"
        meta_description = f"Las mejores películas de {datetime.now().year} para ver online gratis en español latino. Estrenos y películas destacadas del año."
        slug_page = f"mejores-peliculas-{datetime.now().year}"
    
    html = f"""<!DOCTYPE html>
<html lang="es-MX">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{meta_title}</title>
    <meta name="description" content="{meta_description}">
    <meta name="keywords" content="top películas, mejores películas, ranking películas, películas mejor valoradas">
    <link rel="canonical" href="{SITE_URL}/{slug_page}/">
    <style>{get_base_css()}</style>
</head>
<body>
    <header>
        <div class="container">
            <h1><a href="/" style="text-decoration: none; color: inherit;">🎬 {SITE_NAME}</a></h1>
            <p class="subtitle">{page_title}</p>
        </div>
    </header>
    
    <main class="container">
        <h2 style="color: #667eea; margin-bottom: 30px; font-size: 2rem;">🏆 {page_title}</h2>
        <div class="movies-grid">
            {movies_html}
        </div>
    </main>
    
    <footer>
        <p>&copy; {datetime.now().year} {SITE_NAME}. Todos los derechos reservados.</p>
        <p style="margin-top: 15px;">
            <a href="{MAIN_SITE_URL}" target="_blank" rel="noopener" style="color: #667eea; text-decoration: none; font-weight: 600;">
                🎬 Visita {MAIN_SITE_NAME} para más contenido en HD
            </a>
        </p>
        <p style="margin-top: 10px;"><a href="/" style="color: #a0a0a0; text-decoration: none;">← Volver al inicio</a></p>
    </footer>
</body>
</html>"""
    
    return html

def generate_sitemap(movies, genres=None, include_tops=False):
    """Genera sitemap.xml para SEO"""
    urls = [f"""
    <url>
        <loc>{SITE_URL}/</loc>
        <lastmod>{datetime.now().strftime('%Y-%m-%d')}</lastmod>
        <changefreq>daily</changefreq>
        <priority>1.0</priority>
    </url>"""]
    
    # Páginas de películas
    for movie in movies:
        title = movie.get('title', '')
        slug = slugify(title)
        urls.append(f"""
    <url>
        <loc>{SITE_URL}/{slug}-online/</loc>
        <lastmod>{datetime.now().strftime('%Y-%m-%d')}</lastmod>
        <changefreq>weekly</changefreq>
        <priority>0.8</priority>
    </url>""")
    
    # Páginas de géneros
    if genres:
        for genre in genres:
            genre_slug = slugify(genre['name'])
            urls.append(f"""
    <url>
        <loc>{SITE_URL}/genero/{genre_slug}-online/</loc>
        <lastmod>{datetime.now().strftime('%Y-%m-%d')}</lastmod>
        <changefreq>weekly</changefreq>
        <priority>0.9</priority>
    </url>""")
    
    # Páginas de tops
    if include_tops:
        urls.append(f"""
    <url>
        <loc>{SITE_URL}/top-10-peliculas-online/</loc>
        <lastmod>{datetime.now().strftime('%Y-%m-%d')}</lastmod>
        <changefreq>daily</changefreq>
        <priority>0.9</priority>
    </url>""")
        urls.append(f"""
    <url>
        <loc>{SITE_URL}/mejores-peliculas-{datetime.now().year}/</loc>
        <lastmod>{datetime.now().strftime('%Y-%m-%d')}</lastmod>
        <changefreq>daily</changefreq>
        <priority>0.9</priority>
    </url>""")
    
    sitemap = f"""<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{''.join(urls)}
</urlset>"""
    
    return sitemap

def generate_robots_txt():
    """Genera robots.txt optimizado para indexación rápida"""
    robots = f"""# Robots.txt optimizado para indexación rápida
User-agent: *
Allow: /

# Sitemap
Sitemap: {SITE_URL}/sitemap.xml

# Crawl-delay para evitar sobrecarga
Crawl-delay: 1

# Permitir todos los bots principales
User-agent: Googlebot
Allow: /

User-agent: Bingbot
Allow: /

User-agent: Slurp
Allow: /

User-agent: DuckDuckBot
Allow: /

User-agent: Baiduspider
Allow: /
"""
    return robots

def generate_rss_feed(movies):
    """Genera RSS feed para notificar a Google de nuevo contenido"""
    from datetime import datetime
    
    items = ""
    for movie in movies[:20]:  # Limitar a 20 últimas películas
        title = movie.get('title', 'Sin título')
        slug = slugify(title)
        overview = movie.get('overview', 'Sin descripción disponible.')[:200]
        release_date = movie.get('release_date', datetime.now().strftime('%Y-%m-%d'))
        
        items += f"""
    <item>
      <title>{title}</title>
      <link>{SITE_URL}/{slug}-online/</link>
      <description>{overview}...</description>
      <pubDate>{release_date}</pubDate>
      <guid>{SITE_URL}/{slug}-online/</guid>
    </item>"""
    
    rss = f"""<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0" xmlns:atom="http://www.w3.org/2005/Atom">
  <channel>
    <title>{SITE_NAME} - Películas Online Gratis</title>
    <link>{SITE_URL}/</link>
    <description>Las mejores películas online gratis en español latino. Estrenos y películas populares actualizadas diariamente.</description>
    <language>es-MX</language>
    <lastBuildDate>{datetime.now().strftime('%a, %d %b %Y %H:%M:%S GMT')}</lastBuildDate>
    <atom:link href="{SITE_URL}/feed.xml" rel="self" type="application/rss+xml" />{items}
  </channel>
</rss>"""
    
    return rss

def generate_humans_txt():
    """Genera humans.txt con información del sitio"""
    humans = f"""/* TEAM */
Sitio: {SITE_NAME}
Contacto: {SITE_URL}
Twitter: @{SITE_NAME}
Ubicación: México

/* SITE */
Última actualización: {datetime.now().strftime('%Y/%m/%d')}
Lenguaje: Español Latino
Doctype: HTML5
IDE: Python, TMDB API
"""
    return humans

def generate_security_txt():
    """Genera security.txt para transparencia"""
    security = f"""Contact: {SITE_URL}
Expires: {(datetime.now().replace(year=datetime.now().year + 1)).strftime('%Y-%m-%dT%H:%M:%S.000Z')}
Preferred-Languages: es, en
Canonical: {SITE_URL}/.well-known/security.txt
"""
    return security

# ============================================================================
# FUNCIÓN PRINCIPAL
# ============================================================================

def main():
    """Función principal del generador"""
    print("=" * 60)
    print("🎬 GENERADOR DE SITIOS ESTÁTICOS - PELÍCULAS")
    print("=" * 60)
    print()
    
    # Validar API Key
    if not TMDB_API_KEY or TMDB_API_KEY == "TU_API_KEY_AQUI":
        print("❌ ERROR: No se encontró API Key de TMDB")
        print("Por favor, define tu API Key en la variable API_KEY al inicio del script")
        print("O configura la variable de entorno TMDB_API_KEY")
        return
    
    print("✅ API Key configurada correctamente")
    print()
    
    # Crear directorio dist
    dist_dir = "dist"
    if not os.path.exists(dist_dir):
        os.makedirs(dist_dir)
        print(f"📁 Creado directorio: {dist_dir}/")
    
    # Obtener películas populares y en tendencia
    print("🔄 Obteniendo películas desde TMDB...")
    all_movies = []
    
    # Películas populares (20 películas)
    popular_data = fetch_movies("movie/popular")
    if popular_data and 'results' in popular_data:
        all_movies.extend(popular_data['results'][:20])
        print(f"✅ Obtenidas {len(popular_data['results'][:20])} películas populares")
    
    # Películas en tendencia (hasta 15 nuevas)
    trending_data = fetch_movies("trending/movie/day")
    if trending_data and 'results' in trending_data:
        # Evitar duplicados
        existing_ids = {m['id'] for m in all_movies}
        new_movies = [m for m in trending_data['results'][:20] if m['id'] not in existing_ids]
        all_movies.extend(new_movies[:15])
        print(f"✅ Obtenidas {len(new_movies[:15])} películas en tendencia")
    
    # Películas mejor valoradas (hasta 10 nuevas para llegar a 40+)
    if len(all_movies) < 40:
        top_rated_data = get_top_rated_movies()
        if top_rated_data:
            existing_ids = {m['id'] for m in all_movies}
            new_movies = [m for m in top_rated_data if m['id'] not in existing_ids]
            needed = 40 - len(all_movies)
            all_movies.extend(new_movies[:needed])
            print(f"✅ Obtenidas {len(new_movies[:needed])} películas mejor valoradas")
    
    if not all_movies:
        print("❌ No se pudieron obtener películas. Verifica tu API Key y conexión a internet.")
        return
    
    print(f"\n📊 Total de películas a procesar: {len(all_movies)}")
    print()
    
    # Generar página principal
    print("🏠 Generando página principal (index.html)...")
    index_html = generate_index_html(all_movies)
    with open(os.path.join(dist_dir, "index.html"), "w", encoding="utf-8") as f:
        f.write(index_html)
    print("✅ index.html generado")
    print()
    
    # Generar páginas individuales
    print("🎬 Generando páginas de películas...")
    for i, movie in enumerate(all_movies, 1):
        title = movie.get('title', 'Sin título')
        movie_id = movie.get('id')
        
        print(f"[{i}/{len(all_movies)}] Generando página para: {title}")
        
        # Obtener detalles completos
        movie_details = get_movie_details(movie_id)
        if not movie_details:
            print(f"    ⚠️  No se pudieron obtener detalles, usando datos básicos")
            movie_details = movie
        
        # Crear directorio para la película
        slug = slugify(title)
        movie_dir = os.path.join(dist_dir, f"{slug}-online")
        if not os.path.exists(movie_dir):
            os.makedirs(movie_dir)
        
        # Generar HTML
        movie_html = generate_movie_html(movie_details)
        with open(os.path.join(movie_dir, "index.html"), "w", encoding="utf-8") as f:
            f.write(movie_html)
        
        print(f"    ✅ Generado: /{slug}-online/index.html")
    
    print()
    
    # Generar páginas de géneros
    print("🎭 Generando páginas por género...")
    genres = get_genres()
    genre_count = 0
    
    if genres:
        genero_dir = os.path.join(dist_dir, "genero")
        if not os.path.exists(genero_dir):
            os.makedirs(genero_dir)
        
        for genre in genres[:10]:  # Limitar a 10 géneros principales
            genre_name = genre['name']
            genre_id = genre['id']
            
            print(f"  Generando página de género: {genre_name}")
            
            # Obtener películas del género
            genre_movies = get_movies_by_genre(genre_id)
            if genre_movies:
                genre_slug = slugify(genre_name)
                genre_page_dir = os.path.join(genero_dir, f"{genre_slug}-online")
                if not os.path.exists(genre_page_dir):
                    os.makedirs(genre_page_dir)
                
                genre_html = generate_genre_page(genre_name, genre_id, genre_movies)
                with open(os.path.join(genre_page_dir, "index.html"), "w", encoding="utf-8") as f:
                    f.write(genre_html)
                
                genre_count += 1
                print(f"    ✅ Generado: /genero/{genre_slug}-online/index.html")
        
        print(f"✅ {genre_count} páginas de género generadas")
    else:
        print("⚠️  No se pudieron obtener géneros")
    
    print()
    
    # Generar páginas de tops
    print("🏆 Generando páginas de rankings...")
    
    # Top 10 películas mejor valoradas
    top_rated = get_top_rated_movies()
    if top_rated:
        top_dir = os.path.join(dist_dir, "top-10-peliculas-online")
        if not os.path.exists(top_dir):
            os.makedirs(top_dir)
        
        top_html = generate_top_page(top_rated, "top-10")
        with open(os.path.join(top_dir, "index.html"), "w", encoding="utf-8") as f:
            f.write(top_html)
        print("  ✅ Generado: /top-10-peliculas-online/index.html")
    
    # Mejores películas del año actual
    current_year_dir = os.path.join(dist_dir, f"mejores-peliculas-{datetime.now().year}")
    if not os.path.exists(current_year_dir):
        os.makedirs(current_year_dir)
    
    year_html = generate_top_page(all_movies, "year")
    with open(os.path.join(current_year_dir, "index.html"), "w", encoding="utf-8") as f:
        f.write(year_html)
    print(f"  ✅ Generado: /mejores-peliculas-{datetime.now().year}/index.html")
    
    print()
    
    # Generar sitemap actualizado
    print("🗺️  Generando sitemap.xml...")
    sitemap = generate_sitemap(all_movies, genres=genres if genres else None, include_tops=True)
    with open(os.path.join(dist_dir, "sitemap.xml"), "w", encoding="utf-8") as f:
        f.write(sitemap)
    print("✅ sitemap.xml generado")
    print()
    
    # Generar robots.txt
    print("🤖 Generando robots.txt...")
    robots = generate_robots_txt()
    with open(os.path.join(dist_dir, "robots.txt"), "w", encoding="utf-8") as f:
        f.write(robots)
    print("✅ robots.txt generado")
    
    # Generar RSS feed
    print("📡 Generando RSS feed...")
    rss = generate_rss_feed(all_movies)
    with open(os.path.join(dist_dir, "feed.xml"), "w", encoding="utf-8") as f:
        f.write(rss)
    print("✅ feed.xml generado")
    
    # Generar humans.txt
    humans = generate_humans_txt()
    with open(os.path.join(dist_dir, "humans.txt"), "w", encoding="utf-8") as f:
        f.write(humans)
    print("✅ humans.txt generado")
    
    # Generar security.txt
    well_known_dir = os.path.join(dist_dir, ".well-known")
    if not os.path.exists(well_known_dir):
        os.makedirs(well_known_dir)
    security = generate_security_txt()
    with open(os.path.join(well_known_dir, "security.txt"), "w", encoding="utf-8") as f:
        f.write(security)
    print("✅ security.txt generado")
    
    print()
    
    # Resumen final
    print("=" * 60)
    print("✨ GENERACIÓN COMPLETADA EXITOSAMENTE")
    print("=" * 60)
    print(f"📁 Archivos generados en: {os.path.abspath(dist_dir)}/")
    print(f"📄 Página principal: index.html")
    print(f"🎬 Páginas de películas: {len(all_movies)}")
    print(f"🎭 Páginas de géneros: {genre_count}")
    print(f"🏆 Páginas de rankings: 2")
    print(f"📊 Total de páginas: {len(all_movies) + genre_count + 3}")
    print()
    print("📋 Archivos SEO generados:")
    print("   🗺️  sitemap.xml")
    print("   🤖 robots.txt")
    print("   📡 feed.xml (RSS)")
    print("   👥 humans.txt")
    print("   🔒 .well-known/security.txt")
    print()
    print(f"🎯 Sitio de destino: {MAIN_SITE_URL}")
    print(f"💡 Estrategia: Todas las páginas redirigen tráfico a {MAIN_SITE_NAME}")
    print()
    print("🚀 Para desplegar en Netlify:")
    print("   1. Sube la carpeta 'dist' a tu repositorio Git")
    print("   2. Configura Netlify para publicar desde 'dist'")
    print("   3. Agrega la variable de entorno TMDB_API_KEY en Netlify")
    print()
    print("📊 Google Search Console:")
    print("   1. Verifica la propiedad del sitio")
    print("   2. Envía el sitemap: {}/sitemap.xml".format(SITE_URL))
    print("   3. Envía el RSS feed: {}/feed.xml".format(SITE_URL))
    print("   4. Solicita indexación de las páginas principales")
    print()
    print("=" * 60)

if __name__ == "__main__":
    main()
