-- Create database if it doesn't exist
CREATE DATABASE IF NOT EXISTS newsdb;

-- Use it
USE newsdb;

-- Drop table if it already exists
DROP TABLE IF EXISTS news_links;

-- Create table
CREATE TABLE news_links (
    id INT AUTO_INCREMENT PRIMARY KEY,
    category VARCHAR(50) NOT NULL,
    region VARCHAR(50) NOT NULL,
    state VARCHAR(50),
    link TEXT NOT NULL,
    provider VARCHAR(50) NOT NULL
);

-- Insert data
INSERT INTO news_links (category, region, state, link, provider) VALUES
-- 🌍 World (NewsAPI)
('crime', 'world', NULL, 'https://newsapi.org/v2/everything?q=crime&language=en&sortBy=publishedAt', 'newsapi'),
('entertainment', 'world', NULL, 'https://newsapi.org/v2/everything?q=entertainment&language=en&sortBy=publishedAt', 'newsapi'),
('politics', 'world', NULL, 'https://newsapi.org/v2/everything?q=politics&language=en&sortBy=publishedAt', 'newsapi'),
('health', 'world', NULL, 'https://newsapi.org/v2/everything?q=health&language=en&sortBy=publishedAt', 'newsapi'),
('sports', 'world', NULL, 'https://newsapi.org/v2/everything?q=sports&language=en&sortBy=publishedAt', 'newsapi'),

-- 🇮🇳 India (NewsData + GNews)
('crime', 'india', NULL, 'https://newsdata.io/api/1/news?q=crime,violence,criminal&country=in&language=en', 'newsdata'),
('entertainment', 'india', NULL, 'https://newsdata.io/api/1/news?q=bollywood,celebrities,movies&country=in&language=en', 'newsdata'),
('politics', 'india', NULL, 'https://newsdata.io/api/1/news?q=politics,government,elections&country=in&language=en', 'newsdata'),
('health', 'india', NULL, 'https://gnews.io/api/v4/search?q=health&lang=en&country=in', 'gnews'),
('sports', 'india', NULL, 'https://gnews.io/api/v4/search?q=sports&lang=en&country=in', 'gnews'),

-- 🇷🇺 Russia
('crime', 'russia', NULL, 'https://newsdata.io/api/1/news?q=crime,violence,criminal&country=ru&language=en', 'newsdata'),
('entertainment', 'russia', NULL, 'https://newsdata.io/api/1/news?q=celebrities,movies,entertainment&country=ru&language=en', 'newsdata'),
('politics', 'russia', NULL, 'https://newsdata.io/api/1/news?q=politics,government,elections&country=ru&language=en', 'newsdata'),
('health', 'russia', NULL, 'https://gnews.io/api/v4/search?q=health&lang=en&country=ru', 'gnews'),
('sports', 'russia', NULL, 'https://gnews.io/api/v4/search?q=sports&lang=en&country=ru', 'gnews'),

-- 🇫🇷 France
('crime', 'france', NULL, 'https://newsdata.io/api/1/news?q=crime,violence,criminal&country=fr&language=en', 'newsdata'),
('entertainment', 'france', NULL, 'https://newsdata.io/api/1/news?q=celebrities,movies,entertainment&country=fr&language=en', 'newsdata'),
('politics', 'france', NULL, 'https://newsdata.io/api/1/news?q=politics,government,elections&country=fr&language=en', 'newsdata'),
('health', 'france', NULL, 'https://gnews.io/api/v4/search?q=health&lang=en&country=fr', 'gnews'),
('sports', 'france', NULL, 'https://gnews.io/api/v4/search?q=sports&lang=en&country=fr', 'gnews'),

-- 🇨🇳 China
('crime', 'china', NULL, 'https://newsdata.io/api/1/news?q=crime,violence,criminal&country=cn&language=en', 'newsdata'),
('entertainment', 'china', NULL, 'https://newsdata.io/api/1/news?q=celebrities,movies,entertainment&country=cn&language=en', 'newsdata'),
('politics', 'china', NULL, 'https://newsdata.io/api/1/news?q=politics,government,elections&country=cn&language=en', 'newsdata'),
('health', 'china', NULL, 'https://gnews.io/api/v4/search?q=health&lang=en&country=cn', 'gnews'),
('sports', 'china', NULL, 'https://gnews.io/api/v4/search?q=sports&lang=en&country=cn', 'gnews');

