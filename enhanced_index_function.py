# Agregar este código al archivo movie_ssg.py
# Reemplazar la función generate_index_html (líneas 562-651) con esta versión mejorada:

def generate_index_html(movies):
    """Genera la página principal con sliders horizontales y múltiples secciones"""
    
    # Dividir películas en secciones
    trending_movies = movies[:8]  # Primeras 8 para slider de tendencias
    popular_movies = movies[8:20]  # Siguientes 12 para populares  
    top_rated_movies = movies[20:32]  # Siguientes 12 para mejor valoradas
    all_grid_movies = movies[:40]  # Todas para el grid principal
    
    # Generar slider horizontal con backdrops
    def generate_slider(movies_list, slider_id):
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
    
    trending_slider = generate_slider(trending_movies, "trending")
    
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
