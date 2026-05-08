# IMDB Movie Recommendation System Using Storylines

## Project Overview

This project is a Content-Based Movie Recommendation System developed using Python, Natural Language Processing (NLP), Machine Learning, and Streamlit.
The system recommends movies based on storyline similarity. It analyzes movie storylines using TF-IDF Vectorization and Cosine Similarity to identify and suggest the top 5 similar movies.
The application provides an interactive web interface built with Streamlit where users can select a movie and receive similar movie recommendations.

## Features

* Movie recommendation based on storyline similarity
* Content-based filtering approach
* NLP-based text preprocessing
* TF-IDF vectorization for text representation
* Cosine similarity for recommendation generation
* Interactive Streamlit web application
* User-friendly interface

## Technologies Used

### Programming Language

* Python

### Libraries and Tools

* Pandas
* Scikit-learn
* Streamlit
* NLTK

### Machine Learning Techniques

* TF-IDF Vectorization
* Cosine Similarity

## Project Workflow

### 1. Dataset Loading

The IMDb movie dataset containing movie names and storylines is loaded using Pandas.

### 2. Text Preprocessing

The storyline text is cleaned by:

* Converting text to lowercase
* Removing punctuation
* Removing stopwords
* Tokenizing text

### 3. TF-IDF Vectorization

TF-IDF converts storyline text into numerical vectors based on word importance.

### 4. Cosine Similarity

Cosine similarity measures similarity between movie vectors and identifies movies with related storylines.

### 5. Recommendation Generation

The system retrieves the top 5 most similar movies based on similarity scores.

### 6. Streamlit Interface

A Streamlit web application is used to provide an interactive recommendation system for users.

## Recommendation Logic

The recommendation system follows these steps:

1. Convert movie storylines into TF-IDF vectors
2. Compute cosine similarity between all movie vectors
3. Identify the similarity scores for the selected movie
4. Sort movies based on similarity score
5. Return the top 5 most similar movies

## Sample Output

Input Movie:

```bash
The Substance
```

Recommended Movies:

```bash
The Opera! Arie per un'eclissi
Look to the Light
A Good Man 2
The Trainer
The Kingdom
```

---

## Future Enhancements

* Add movie posters
* Add IMDb ratings
* Add genre-based filtering
* Deploy application online
* Improve recommendation accuracy using advanced NLP models

---

## Conclusion

This project demonstrates how Natural Language Processing and Machine Learning ca
