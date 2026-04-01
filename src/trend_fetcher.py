"""Trend fetching module - Gets trending topics from multiple sources."""
import requests
from typing import List, Dict, Any
from datetime import datetime, timedelta
from pytrends.request import TrendReq
from newsapi import NewsApiClient
from loguru import logger
import random


class TrendFetcher:
    """Fetches trending topics from multiple sources."""
    
    def __init__(self, config: Dict[str, Any]):
        """Initialize trend fetcher.
        
        Args:
            config: Configuration dictionary
        """
        self.config = config
        self.news_api_key = config.get('news_api', {}).get('api_key')
        self.categories = config.get('content_categories', [])
        
        # Initialize APIs
        self.pytrends = TrendReq(hl='en-US', tz=360)
        if self.news_api_key and self.news_api_key != "YOUR_NEWSAPI_KEY":
            self.newsapi = NewsApiClient(api_key=self.news_api_key)
        else:
            self.newsapi = None
            logger.warning("NewsAPI key not configured, using fallback methods")
    
    def get_trending_topics(self, category: str = None, limit: int = 5) -> List[Dict[str, Any]]:
        """Get trending topics from all sources.
        
        Args:
            category: Specific category to fetch (optional)
            limit: Maximum number of topics to return
            
        Returns:
            List of trending topic dictionaries
        """
        topics = []
        
        # Get from Google Trends
        google_trends = self._get_google_trends(category)
        topics.extend(google_trends)
        
        # Get from News API
        if self.newsapi:
            news_topics = self._get_news_topics(category)
            topics.extend(news_topics)
        
        # Get from Reddit (free, no API key needed)
        reddit_topics = self._get_reddit_trends(category)
        topics.extend(reddit_topics)
        
        # Remove duplicates and sort by relevance
        unique_topics = self._deduplicate_topics(topics)
        
        # Score and rank topics
        ranked_topics = self._rank_topics(unique_topics)
        
        return ranked_topics[:limit]
    
    def _get_google_trends(self, category: str = None) -> List[Dict[str, Any]]:
        """Get trending topics from Google Trends.
        
        Args:
            category: Category filter
            
        Returns:
            List of trending topics
        """
        try:
            # Get trending searches
            trending_searches = self.pytrends.trending_searches(pn='united_states')
            
            topics = []
            for search in trending_searches[0][:10]:
                topic = {
                    'title': search,
                    'source': 'google_trends',
                    'category': self._categorize_topic(search, category),
                    'timestamp': datetime.now().isoformat(),
                    'score': 10  # Base score for Google Trends
                }
                topics.append(topic)
            
            logger.info(f"Fetched {len(topics)} topics from Google Trends")
            return topics
            
        except Exception as e:
            logger.error(f"Error fetching Google Trends: {e}")
            return []
    
    def _get_news_topics(self, category: str = None) -> List[Dict[str, Any]]:
        """Get trending topics from News API.
        
        Args:
            category: Category filter
            
        Returns:
            List of news topics
        """
        if not self.newsapi:
            return []
        
        try:
            # Get top headlines
            headlines = self.newsapi.get_top_headlines(
                language='en',
                page_size=20
            )
            
            topics = []
            for article in headlines.get('articles', []):
                topic = {
                    'title': article['title'],
                    'description': article.get('description', ''),
                    'source': 'news_api',
                    'category': self._categorize_topic(article['title'], category),
                    'timestamp': article.get('publishedAt', datetime.now().isoformat()),
                    'score': 8,  # Base score for news
                    'url': article.get('url', '')
                }
                topics.append(topic)
            
            logger.info(f"Fetched {len(topics)} topics from News API")
            return topics
            
        except Exception as e:
            logger.error(f"Error fetching News API: {e}")
            return []
    
    def _get_reddit_trends(self, category: str = None) -> List[Dict[str, Any]]:
        """Get trending topics from Reddit (no API key needed).
        
        Args:
            category: Category filter
            
        Returns:
            List of Reddit trending topics
        """
        try:
            # Use Reddit's JSON API (no auth required)
            subreddits = ['all', 'news', 'worldnews', 'technology', 'gaming']
            
            topics = []
            for subreddit in subreddits[:3]:  # Limit to avoid rate limits
                url = f'https://www.reddit.com/r/{subreddit}/hot.json?limit=10'
                headers = {'User-Agent': 'TrendingBot/1.0'}
                
                response = requests.get(url, headers=headers, timeout=10)
                
                if response.status_code == 200:
                    data = response.json()
                    
                    for post in data['data']['children']:
                        post_data = post['data']
                        topic = {
                            'title': post_data['title'],
                            'source': 'reddit',
                            'category': self._categorize_topic(post_data['title'], category),
                            'timestamp': datetime.fromtimestamp(post_data['created_utc']).isoformat(),
                            'score': min(post_data['score'] // 1000, 10),  # Normalize score
                            'url': f"https://reddit.com{post_data['permalink']}"
                        }
                        topics.append(topic)
            
            logger.info(f"Fetched {len(topics)} topics from Reddit")
            return topics
            
        except Exception as e:
            logger.error(f"Error fetching Reddit trends: {e}")
            return []
    
    def _categorize_topic(self, title: str, preferred_category: str = None) -> str:
        """Categorize a topic based on keywords.
        
        Args:
            title: Topic title
            preferred_category: Preferred category if specified
            
        Returns:
            Category name
        """
        if preferred_category:
            return preferred_category
        
        title_lower = title.lower()
        
        # Check each category's keywords
        for category in self.categories:
            if not category.get('enabled', True):
                continue
            
            keywords = category.get('keywords', [])
            if any(keyword.lower() in title_lower for keyword in keywords):
                return category['name']
        
        return 'general'
    
    def _deduplicate_topics(self, topics: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """Remove duplicate topics based on title similarity.
        
        Args:
            topics: List of topics
            
        Returns:
            Deduplicated list
        """
        unique_topics = []
        seen_titles = set()
        
        for topic in topics:
            # Normalize title for comparison
            normalized = topic['title'].lower().strip()
            
            # Check if similar title already exists
            is_duplicate = False
            for seen in seen_titles:
                if self._similarity(normalized, seen) > 0.7:
                    is_duplicate = True
                    break
            
            if not is_duplicate:
                unique_topics.append(topic)
                seen_titles.add(normalized)
        
        return unique_topics
    
    def _similarity(self, str1: str, str2: str) -> float:
        """Calculate simple similarity between two strings.
        
        Args:
            str1: First string
            str2: Second string
            
        Returns:
            Similarity score (0-1)
        """
        words1 = set(str1.split())
        words2 = set(str2.split())
        
        if not words1 or not words2:
            return 0.0
        
        intersection = words1.intersection(words2)
        union = words1.union(words2)
        
        return len(intersection) / len(union)
    
    def _rank_topics(self, topics: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """Rank topics by relevance and virality potential.
        
        Args:
            topics: List of topics
            
        Returns:
            Ranked list of topics
        """
        # Add recency bonus
        now = datetime.now()
        for topic in topics:
            try:
                timestamp = datetime.fromisoformat(topic['timestamp'].replace('Z', '+00:00'))
                hours_old = (now - timestamp.replace(tzinfo=None)).total_seconds() / 3600
                
                # Boost recent topics
                if hours_old < 6:
                    topic['score'] += 5
                elif hours_old < 24:
                    topic['score'] += 3
                
            except Exception:
                pass
        
        # Sort by score
        topics.sort(key=lambda x: x.get('score', 0), reverse=True)
        
        return topics
    
    def get_category_topic(self, category_name: str) -> Dict[str, Any]:
        """Get a trending topic for a specific category.
        
        Args:
            category_name: Name of the category
            
        Returns:
            Topic dictionary
        """
        topics = self.get_trending_topics(category=category_name, limit=10)
        
        # Filter by category
        category_topics = [t for t in topics if t['category'] == category_name]
        
        if category_topics:
            return category_topics[0]
        elif topics:
            # Fallback to any topic
            return topics[0]
        else:
            # Generate fallback topic
            return self._generate_fallback_topic(category_name)
    
    def _generate_fallback_topic(self, category: str) -> Dict[str, Any]:
        """Generate a fallback topic when no trends are found.
        
        Args:
            category: Category name
            
        Returns:
            Fallback topic dictionary
        """
        fallback_topics = {
            'global_news': ['Breaking: Major World Event', 'Global Update Today', 'What Happened Today'],
            'technology': ['Latest Tech Innovation', 'AI Breakthrough', 'Tech News Today'],
            'gaming': ['Gaming Update', 'New Game Release', 'Esports Highlights'],
            'celebrity': ['Celebrity News', 'Entertainment Update', 'Hollywood Today'],
            'fashion': ['Fashion Trends', 'Style Update', 'Latest Fashion'],
            'sports': ['Sports Highlights', 'Game Results', 'Athletic Achievement'],
            'viral_moments': ['Viral Moment', 'Internet Trend', 'Trending Now']
        }
        
        topics = fallback_topics.get(category, ['Trending Topic'])
        
        return {
            'title': random.choice(topics),
            'source': 'fallback',
            'category': category,
            'timestamp': datetime.now().isoformat(),
            'score': 1
        }

# Made with Bob
