# 🎬 Movie Recommendation System

A **Content-Based Movie Recommendation System** built using Python, Scikit-learn, and Streamlit.

The application recommends the **Top 10 movies** similar to a selected movie using **Cosine Similarity** and fetches movie posters dynamically using the **TMDB API**.

## 🚀 Live Demo

👉 https://movie-recommendation-system-kk5vtwl6zma3vfimutfvzn.streamlit.app/

## 📊 Dataset

The project uses the **TMDB 5000 Movie Dataset**.

- Kaggle: https://www.kaggle.com/datasets/tmdb/tmdb-movie-metadata
- TMDB: https://www.themoviedb.org/

The dataset contains movie information including titles, genres, keywords, cast, crew, and movie IDs.

## 🛠️ Technologies Used

- Python
- Pandas
- NumPy
- Scikit-learn
- Streamlit
- TMDB API
- Requests
- Pickle
- Git & GitHub
- Git LFS

## 📐 Recommendation Method

The system uses **Content-Based Filtering**.

Movie features are processed into vectors and **Cosine Similarity** is used to measure similarity between movies. The highest similarity scores are used to generate the Top 10 recommendations.

## 📂 Project Structure

```text
Movie-Recommendation-System
├── app.py
├── movie_data.pkl
├── requirements.txt
├── tmdb_5000_movies.csv
├── tmdb_5000_credits.csv
├── .gitattributes
└── README.md
```

## 📦 Large File - Git LFS

The `movie_data.pkl` file is approximately **187 MB**.

Because of its large size, it is managed using **Git Large File Storage (Git LFS)**.

The file contains the processed movie data and precomputed similarity information required by the recommendation system.

To install and use Git LFS:

```bash
git lfs install
git lfs pull
```

## 💻 Run Locally

### 1. Clone the repository

```bash
git clone https://github.com/aarushpurohit/Movie-Recommendation-System.git
cd Movie-Recommendation-System
```

### 2. Download Git LFS files

```bash
git lfs install
git lfs pull
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure TMDB API Key

Create:

```text
.streamlit/secrets.toml
```

Add:

```toml
TMDB_API_KEY = "YOUR_TMDB_API_KEY"
```

The API key is accessed securely through Streamlit Secrets.

### 5. Run the application

```bash
streamlit run app.py
```

Open:

```text
http://localhost:8501
```


> Place the output screenshots inside the `results` folder using the filenames shown above.

## ☁️ Deployment

The application is deployed using **Streamlit Community Cloud**.

👉 **Live Application:**  
https://movie-recommendation-system-kk5vtwl6zma3vfimutfvzn.streamlit.app/

The deployed application uses the `movie_data.pkl` file managed through Git LFS and accesses the TMDB API key through Streamlit Secrets.

## 🔐 API Security

The TMDB API key is not stored directly in the source code or GitHub repository.

The application uses Streamlit Secrets:

```python
api_key = st.secrets["TMDB_API_KEY"]
```



## 📌 Project

A Streamlit-based movie recommendation application demonstrating **machine learning, content-based filtering, cosine similarity, API integration, and cloud deployment**.

## 🔗 Project Links

- 🎬 Live Demo: https://movie-recommendation-system-kk5vtwl6zma3vfimutfvzn.streamlit.app/
- 💻 GitHub Repository: https://github.com/aarushpurohit/Movie-Recommendation-System
- 📊 Dataset: https://www.kaggle.com/datasets/tmdb/tmdb-movie-metadata
