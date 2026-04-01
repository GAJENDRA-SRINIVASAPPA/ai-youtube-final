"""Title Generator - Creates viral YouTube titles."""
import random
from typing import Dict, Any, List
from groq import Groq
from loguru import logger


class TitleGenerator:
    """Generates viral YouTube titles."""
    
    # Viral title templates
    TITLE_TEMPLATES = [
        "You Won't Believe {topic}",
        "{topic} is Going Viral Right Now",
        "This Just Happened: {topic}",
        "{topic} Explained in 60 Seconds",
        "The Truth About {topic}",
        "Why Everyone is Talking About {topic}",
        "{topic} - This is Insane",
        "Breaking: {topic}",
        "{topic} Changed Everything",
        "What You Need to Know About {topic}",
        "{topic} - No One is Talking About This",
        "This {topic} Moment is Everywhere",
        "{topic}: The Full Story",
        "Wait Until You See This {topic}",
        "{topic} - This Might Shock You"
    ]
    
    # Power words for engagement
    POWER_WORDS = [
        "Shocking", "Insane", "Crazy", "Unbelievable", "Breaking",
        "Viral", "Trending", "Explosive", "Massive", "Huge",
        "Secret", "Hidden", "Revealed", "Exposed", "Truth"
    ]
    
    def __init__(self, config: Dict[str, Any]):
        """Initialize title generator.
        
        Args:
            config: Configuration dictionary
        """
        self.config = config
        self.viral_optimization = config.get('viral_optimization', {})
        self.use_ai_titles = self.viral_optimization.get('use_ai_titles', True)
        self.max_length = self.viral_optimization.get('max_title_length', 60)
        
        # Initialize Groq if available
        groq_config = config.get('groq', {})
        api_key = groq_config.get('api_key') or config.get('ai_provider', {}).get('groq_api_key')
        
        if api_key and api_key != "YOUR_GROQ_API_KEY" and self.use_ai_titles:
            self.client = Groq(api_key=api_key)
            self.use_ai = True
            logger.info("AI title generation enabled with Groq")
        else:
            self.client = None
            self.use_ai = False
            logger.info("Using template-based title generation")
    
    def generate_title(self, topic: Dict[str, Any]) -> str:
        """Generate a viral title for the topic.
        
        Args:
            topic: Topic dictionary
            
        Returns:
            Generated title
        """
        if self.use_ai:
            title = self._generate_ai_title(topic)
        else:
            title = self._generate_template_title(topic)
        
        # Ensure title is within length limit
        title = self._optimize_length(title)
        
        return title
    
    def _generate_ai_title(self, topic: Dict[str, Any]) -> str:
        """Generate title using AI.
        
        Args:
            topic: Topic dictionary
            
        Returns:
            AI-generated title
        """
        try:
            topic_title = topic.get('title', 'Trending Topic')
            category = topic.get('category', 'general')
            
            prompt = f"""Create a viral YouTube Shorts title for: {topic_title}

Category: {category}

Requirements:
1. Maximum {self.max_length} characters
2. Create curiosity and urgency
3. Use power words
4. Make it clickable
5. Include relevant keywords
6. Make it engaging for {category} audience

Generate 1 perfect title:"""

            response = self.client.chat.completions.create(
                model="llama-3.3-70b-versatile",
                messages=[
                    {"role": "system", "content": "You are a viral content expert who creates highly engaging YouTube titles that maximize click-through rates."},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.9,
                max_tokens=100
            )
            
            title = response.choices[0].message.content.strip()
            
            # Remove quotes if present
            title = title.strip('"\'')
            
            logger.info(f"Generated AI title: {title}")
            return title
            
        except Exception as e:
            logger.error(f"Error generating AI title: {e}")
            return self._generate_template_title(topic)
    
    def _generate_template_title(self, topic: Dict[str, Any]) -> str:
        """Generate title using templates.
        
        Args:
            topic: Topic dictionary
            
        Returns:
            Template-based title
        """
        topic_title = topic.get('title', 'Trending Topic')
        category = topic.get('category', 'general')
        
        # Shorten topic if too long
        if len(topic_title) > 30:
            topic_title = topic_title[:27] + "..."
        
        # Select template
        template = random.choice(self.TITLE_TEMPLATES)
        
        # Generate title
        title = template.format(topic=topic_title)
        
        # Add power word occasionally
        if random.random() < 0.3:
            power_word = random.choice(self.POWER_WORDS)
            title = f"{power_word}: {title}"
        
        # Add hashtag for category
        category_hashtags = {
            'global_news': '#News',
            'technology': '#Tech',
            'gaming': '#Gaming',
            'celebrity': '#Celebrity',
            'fashion': '#Fashion',
            'sports': '#Sports',
            'viral_moments': '#Viral'
        }
        
        hashtag = category_hashtags.get(category, '#Trending')
        
        # Add hashtag if space allows
        if len(title) + len(hashtag) + 1 <= self.max_length:
            title = f"{title} {hashtag}"
        
        logger.info(f"Generated template title: {title}")
        return title
    
    def _optimize_length(self, title: str) -> str:
        """Optimize title length.
        
        Args:
            title: Original title
            
        Returns:
            Optimized title
        """
        if len(title) <= self.max_length:
            return title
        
        # Truncate and add ellipsis
        truncated = title[:self.max_length-3] + "..."
        
        # Try to end at a word boundary
        last_space = truncated.rfind(' ')
        if last_space > self.max_length * 0.8:
            truncated = truncated[:last_space] + "..."
        
        return truncated
    
    def generate_multiple_titles(self, topic: Dict[str, Any], count: int = 5) -> List[str]:
        """Generate multiple title options.
        
        Args:
            topic: Topic dictionary
            count: Number of titles to generate
            
        Returns:
            List of title options
        """
        titles = []
        
        for i in range(count):
            title = self.generate_title(topic)
            if title not in titles:
                titles.append(title)
        
        logger.info(f"Generated {len(titles)} title options")
        return titles
    
    def select_best_title(self, titles: List[str]) -> str:
        """Select best title from options.
        
        Args:
            titles: List of title options
            
        Returns:
            Best title
        """
        if not titles:
            return "Trending Now"
        
        # Score titles
        scored_titles = []
        
        for title in titles:
            score = 0
            
            # Prefer titles with power words
            for word in self.POWER_WORDS:
                if word.lower() in title.lower():
                    score += 5
            
            # Prefer titles with numbers
            if any(char.isdigit() for char in title):
                score += 3
            
            # Prefer titles with questions
            if '?' in title:
                score += 4
            
            # Prefer titles with exclamation
            if '!' in title:
                score += 2
            
            # Prefer optimal length (45-55 chars)
            if 45 <= len(title) <= 55:
                score += 5
            
            # Prefer titles with hashtags
            if '#' in title:
                score += 2
            
            scored_titles.append((title, score))
        
        # Sort by score
        scored_titles.sort(key=lambda x: x[1], reverse=True)
        
        best_title = scored_titles[0][0]
        logger.info(f"Selected best title (score: {scored_titles[0][1]}): {best_title}")
        
        return best_title
    
    def add_trending_keywords(self, title: str, keywords: List[str]) -> str:
        """Add trending keywords to title if space allows.
        
        Args:
            title: Original title
            keywords: List of trending keywords
            
        Returns:
            Title with keywords
        """
        if not keywords:
            return title
        
        # Select top keyword
        keyword = keywords[0]
        
        # Check if keyword already in title
        if keyword.lower() in title.lower():
            return title
        
        # Try to add keyword
        new_title = f"{title} | {keyword}"
        
        if len(new_title) <= self.max_length:
            return new_title
        
        return title
    
    def optimize_for_seo(self, title: str, category: str) -> str:
        """Optimize title for SEO.
        
        Args:
            title: Original title
            category: Content category
            
        Returns:
            SEO-optimized title
        """
        # Add year if not present
        import datetime
        current_year = datetime.datetime.now().year
        
        if str(current_year) not in title and len(title) + 7 <= self.max_length:
            title = f"{title} {current_year}"
        
        # Ensure category keyword is present
        category_keywords = {
            'global_news': 'news',
            'technology': 'tech',
            'gaming': 'gaming',
            'celebrity': 'celebrity',
            'fashion': 'fashion',
            'sports': 'sports',
            'viral_moments': 'viral'
        }
        
        keyword = category_keywords.get(category, 'trending')
        
        if keyword.lower() not in title.lower() and len(title) + len(keyword) + 3 <= self.max_length:
            title = f"{title} | {keyword.title()}"
        
        return title

# Made with Bob
