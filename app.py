from flask import Flask, render_template, request
import joblib
import os
import pandas as pd
import time
from datetime import timedelta
import numpy as np
import random
import ast

# ========================
# Path to unified model
# ========================
# Get the directory where this script is located
base_dir = os.path.dirname(os.path.abspath(__file__))
model_path = os.path.join(base_dir, "model", "model_recommendations.pkl")

# ========================
# Load the unified model
# ========================
print("Chargement du modèle unifié...")
print(f"Chemin du modèle: {model_path}")
start_load = time.time()

try:
    model_bundle = joblib.load(model_path)

    if isinstance(model_bundle, dict):
        print("Clés disponibles dans le modèle:", model_bundle.keys())

        vectorizer = model_bundle.get('vectorizer')
        knn = model_bundle.get('knn_model')
        df_full = model_bundle.get('df_full')

        if vectorizer is None or knn is None or df_full is None:
            raise ValueError("Le fichier doit contenir : 'vectorizer', 'knn_model', 'df_full'")
        
        print(f"DataFrame chargé avec {len(df_full)} produits")
        print("Colonnes disponibles:", df_full.columns.tolist())
        
        # Check if image column exists and what type it is
        if 'image' in df_full.columns:
            print("Type de la colonne 'image':", type(df_full['image'].iloc[0]) if len(df_full) > 0 else "empty")
            # Sample the first image value
            if len(df_full) > 0:
                sample = df_full['image'].iloc[0]
                print("Exemple d'image:", sample[:200] if isinstance(sample, str) else sample)
    else:
        raise TypeError("Le fichier n'est pas un dictionnaire.")

    load_time = time.time() - start_load
    print(f"Modèle chargé en {load_time:.2f} secondes")

except FileNotFoundError:
    print(f"Erreur: Fichier non trouvé à l'emplacement: {model_path}")
    print("Vérifiez que le chemin est correct et que le fichier existe.")
    print(f"Le fichier devrait se trouver dans: {os.path.join(base_dir, 'model', 'model_recommendations.pkl')}")
    raise
except Exception as e:
    print(f"Erreur de chargement du modèle : {str(e)}")
    raise

# ========================
# Helper function to extract first image from list or string
# ========================
def extract_first_image(image_data):
    """
    Extract the first image URL from various formats:
    - If it's a list, take the first element
    - If it's a string representation of a list, parse it
    - If it's a single string URL, return it
    - Otherwise return None
    """
    if image_data is None:
        return None
    
    # If it's already a string
    if isinstance(image_data, str):
        # Check if it looks like a list representation
        if image_data.startswith('[') and image_data.endswith(']'):
            try:
                # Try to parse it as a list
                parsed = ast.literal_eval(image_data)
                if isinstance(parsed, list) and len(parsed) > 0:
                    return str(parsed[0])
            except:
                # If parsing fails, it might be a single URL
                pass
        return image_data
    
    # If it's a list or tuple
    if isinstance(image_data, (list, tuple, np.ndarray)):
        if len(image_data) > 0 and image_data[0]:
            return str(image_data[0])
        return None
    
    return None

# ========================
# Helper function to get fallback image
# ========================
def get_fallback_image(product_name, brand=None):
    """Generate a fallback image URL when no image is available"""
    import urllib.parse
    clean_name = product_name.replace('"', '').replace("'", "").strip()[:30]
    random_id = random.randint(1, 1000)
    return f"https://picsum.photos/seed/{urllib.parse.quote_plus(clean_name)}_{random_id}/300/300"

# ========================
# Flask setup
# ========================
app = Flask(__name__)

# ========================
# Recommendation Function
# ========================
def recommend_products(category=None, brand=None, features=None, top_n=20):
    timing_info = {}
    start_time = time.time()

    # Build query from available inputs
    query_parts = []
    if category and category.strip():
        query_parts.append(category.strip())
    if brand and brand.strip():
        query_parts.append(brand.strip())
    if features and features.strip():
        query_parts.append(features.strip())
    
    # If no query provided, return top rated products
    if not query_parts:
        query = "top rated products"
    else:
        query = " ".join(query_parts)

    try:
        vectorize_start = time.time()
        query_vector = vectorizer.transform([query])
        timing_info['vectorize_time'] = time.time() - vectorize_start

        knn_start = time.time()
        n_neighbors = min(100, len(df_full))
        distances, indices = knn.kneighbors(query_vector, n_neighbors=n_neighbors)
        timing_info['knn_time'] = time.time() - knn_start

        process_start = time.time()
        results = df_full.iloc[indices[0]].copy()
        results['distance'] = distances[0]

        # Remove duplicates and sort
        results = results.drop_duplicates(subset=['itemName'])
        results = results.sort_values(by=['rating', 'distance'], ascending=[False, True])
        top_results = results.head(top_n)

        timing_info['process_time'] = time.time() - process_start
        timing_info['total_time'] = time.time() - start_time

        # Ensure required columns exist
        required_cols = ['itemName', 'rating', 'price', 'brand', 'distance']
        for col in required_cols:
            if col not in top_results.columns:
                top_results[col] = None
        
        # Process image column - extract first image from list
        if 'image' in top_results.columns:
            top_results['image'] = top_results['image'].apply(extract_first_image)
        else:
            top_results['image'] = None
        
        # For products without images, generate fallback
        top_results['image'] = top_results.apply(
            lambda row: row['image'] if row['image'] and str(row['image']).strip() 
            else get_fallback_image(row.get('itemName', 'Product'), row.get('brand')),
            axis=1
        )

        return top_results, timing_info

    except Exception as e:
        print(f"Erreur lors de la recommandation: {str(e)}")
        empty_df = pd.DataFrame(columns=['itemName', 'rating', 'price', 'brand', 'distance', 'image'])
        timing_info['error'] = str(e)
        return empty_df, timing_info

# ========================
# Get Featured Products (Randomized)
# ========================
def get_featured_products(limit=6):
    """Get random featured products from the model, changes on each page load"""
    try:
        # Get top rated products
        top_rated = df_full.sort_values(by=['rating'], ascending=False)
        
        # Get unique products
        unique_products = top_rated.drop_duplicates(subset=['itemName'])
        
        # Randomly select products (different each time)
        if len(unique_products) > limit:
            featured = unique_products.sample(n=limit, random_state=random.randint(1, 10000))
        else:
            featured = unique_products.head(limit)
        
        # Process image column - extract first image from list
        if 'image' in featured.columns:
            featured['image'] = featured['image'].apply(extract_first_image)
        else:
            featured['image'] = None
        
        # For products without images, generate fallback
        featured['image'] = featured.apply(
            lambda row: row['image'] if row['image'] and str(row['image']).strip() 
            else get_fallback_image(row.get('itemName', 'Product'), row.get('brand')),
            axis=1
        )
        
        # Ensure all required columns exist
        required_cols = ['itemName', 'rating', 'price', 'brand', 'image']
        for col in required_cols:
            if col not in featured.columns:
                featured[col] = None
        
        return featured[required_cols]
    except Exception as e:
        print(f"Erreur lors de la récupération des produits en vedette: {str(e)}")
        return pd.DataFrame(columns=['itemName', 'rating', 'price', 'brand', 'image'])

# ========================
# Home Route
# ========================
@app.route('/', methods=['GET', 'POST'])
def home():
    recommendations = None
    timing_info = None
    form_data = {}

    try:
        if request.method == 'POST':
            form_start = time.time()

            form_data = {
                'category': request.form.get('category', '').strip(),
                'brand': request.form.get('brand', '').strip(),
                'features': request.form.get('features', '').strip()
            }

            recommendations, rec_timing = recommend_products(
                category=form_data['category'] if form_data['category'] else None,
                brand=form_data['brand'] if form_data['brand'] else None,
                features=form_data['features'] if form_data['features'] else None,
                top_n=20
            )

            total_time = time.time() - form_start
            timing_info = {
                'total': str(timedelta(seconds=total_time)).split(".")[0],
                'details': {
                    'query_processing': f"{rec_timing.get('vectorize_time', 0):.3f}s",
                    'model_prediction': f"{rec_timing.get('knn_time', 0):.3f}s",
                    'results_processing': f"{rec_timing.get('process_time', 0):.3f}s",
                    'recommendation_total': f"{rec_timing.get('total_time', 0):.3f}s"
                }
            }
            
            if 'error' in rec_timing:
                timing_info['error'] = rec_timing['error']
    except Exception as e:
        print(f"Error in home route: {str(e)}")
        timing_info = {'error': str(e)}

    # Get featured products (randomized each time)
    featured_products = get_featured_products()
    
    return render_template(
        'index.html',
        recommendations=recommendations,
        timing_info=timing_info,
        form_data=form_data,
        featured_products=featured_products
    )

# ========================
# Error Handlers
# ========================
@app.errorhandler(404)
def not_found(error):
    try:
        return render_template('404.html'), 404
    except:
        return "<h1>404 - Page Not Found</h1><p>The page you are looking for does not exist.</p><a href='/'>Go Home</a>", 404

@app.errorhandler(500)
def internal_error(error):
    try:
        return render_template('500.html'), 500
    except:
        return "<h1>500 - Internal Server Error</h1><p>Something went wrong on our end.</p><a href='/'>Go Home</a>", 500

# ========================
# Run the App
# ========================
if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(debug=True, host='0.0.0.0', port=port)