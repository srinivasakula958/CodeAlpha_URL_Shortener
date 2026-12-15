
# Simple URL Shortener

A URL Shortener REST API developed using Python and Flask.

## Features
- Shorten long URLs
- Generate random short codes
- Redirect short URLs
- Validate URL input
- Handle missing URLs

## Technologies Used
- Python
- Flask
- REST API

## Installation

pip install -r requirements.txt

## Run Application

python app.py

## API Endpoints

### Home
GET /

### Shorten URL
POST /shorten

Request Body:

{
  "url": "https://www.google.com"
}

### Redirect
GET /<short_code>

## Developer
srinivas
