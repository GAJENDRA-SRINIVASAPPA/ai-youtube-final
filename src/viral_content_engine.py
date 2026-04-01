"""
Viral Content Engine - Creates TRULY VIRAL, PROFESSIONAL content
Focuses on: Celebrities, Breaking News, Shocking Moments, Real Trends
"""

import requests
from typing import Dict, Any, List, Optional
from datetime import datetime
from loguru import logger


class ViralContentEngine:
    """Creates viral, professional, valuable content that people LOVE to watch."""
    
    # VIRAL CONTENT SOURCES - Real trending topics
    VIRAL_SOURCES = {
        'celebrity_news': [
            'https://www.reddit.com/r/entertainment/hot.json',
            'https://www.reddit.com/r/celebrity/hot.json',
            'https://www.reddit.com/r/movies/hot.json'
        ],
        'breaking_news': [
            'https://www.reddit.com/r/worldnews/hot.json',
            'https://www.reddit.com/r/news/hot.json'
        ],
        'viral_moments': [
            'https://www.reddit.com/r/videos/hot.json',
            'https://www.reddit.com/r/PublicFreakout/hot.json',
            'https://www.reddit.com/r/nextfuckinglevel/hot.json'
        ],
        'shocking_tech': [
            'https://www.reddit.com/r/technology/hot.json',
            'https://www.reddit.com/r/Futurology/hot.json'
        ]
    }
    
    # PROFESSIONAL SCRIPT TEMPLATES - Proven viral formats
    VIRAL_SCRIPT_TEMPLATES = {
        'celebrity_scandal': """
🔥 BREAKING: {celebrity_name} just {shocking_action}!

[HOOK - First 3 seconds]
You won't BELIEVE what {celebrity_name} just did...

[BUILD TENSION - 3-10 seconds]
So here's what happened: {brief_context}

[REVEAL - 10-20 seconds]
{main_story_with_details}

[REACTION - 20-30 seconds]
People are going CRAZY over this! {public_reaction}

[IMPACT - 30-40 seconds]
This changes EVERYTHING because {why_it_matters}

[CALL TO ACTION - Last 5 seconds]
What do YOU think? Comment below! 👇

#viral #trending #celebrity #breaking
""",
        
        'breaking_news': """
🚨 BREAKING NEWS: {headline}

[URGENT HOOK - First 3 seconds]
STOP SCROLLING! This just happened...

[WHAT HAPPENED - 3-15 seconds]
{event_description}

[WHY IT MATTERS - 15-30 seconds]
Here's why this is HUGE: {significance}

[EXPERT INSIGHT - 30-45 seconds]
{expert_analysis_or_data}

[WHAT'S NEXT - 45-55 seconds]
What happens next? {future_implications}

[ENGAGEMENT - Last 5 seconds]
Are you shocked? Let me know! 👇

#breaking #news #viral #trending
""",
        
        'shocking_moment': """
😱 THIS IS INSANE: {shocking_title}

[SHOCK HOOK - First 3 seconds]
Wait... WHAT?! You need to see this!

[SETUP - 3-12 seconds]
So this just went viral: {context}

[THE MOMENT - 12-30 seconds]
{detailed_description_of_shocking_moment}

[WHY IT'S VIRAL - 30-45 seconds]
Everyone's talking about this because {viral_reason}

[DEEPER MEANING - 45-55 seconds]
But here's what most people are missing: {insight}

[ENGAGE - Last 5 seconds]
Mind blown? Drop a 🤯 below!

#viral #shocking #trending #mustwatch
""",
        
        'tech_breakthrough': """
🚀 GAME CHANGER: {tech_innovation}

[FUTURE HOOK - First 3 seconds]
The future just arrived and it's INSANE...

[WHAT IT IS - 3-15 seconds]
{technology_explanation}

[WHY IT'S REVOLUTIONARY - 15-35 seconds]
This changes everything: {impact_explanation}

[REAL EXAMPLES - 35-50 seconds]
{practical_applications}

[YOUR OPPORTUNITY - 50-55 seconds]
Here's how YOU can benefit: {actionable_advice}

[CTA - Last 5 seconds]
Ready for the future? Comment YES! 👇

#technology #innovation #future #viral
""",
        
        'viral_trend_explained': """
🔥 EVERYONE'S DOING THIS: {trend_name}

[FOMO HOOK - First 3 seconds]
If you're not doing this yet, you're missing out!

[WHAT'S HAPPENING - 3-15 seconds]
{trend_description}

[WHY IT'S VIRAL - 15-30 seconds]
{viral_reasons_with_stats}

[HOW TO DO IT - 30-50 seconds]
{step_by_step_guide}

[RESULTS - 50-55 seconds]
People are getting {amazing_results}

[JOIN IN - Last 5 seconds]
Try it and tag me! Let's go! 🔥

#trending #viral #challenge #fyp
"""
    }
    
    # ENGAGEMENT BOOSTERS - Keep people watching
    ENGAGEMENT_TECHNIQUES = [
        "Wait for it...",
        "But here's the crazy part...",
        "You won't believe what happens next...",
        "This is where it gets insane...",
        "Hold on, it gets better...",
        "Watch this...",
        "Here's the shocking truth...",
        "Nobody's talking about this...",
        "This will blow your mind...",
        "Pay attention to this..."
    ]
    
    def __init__(self, config: Dict[str, Any]):
        """Initialize viral content engine.
        
        Args:
            config: Configuration dictionary
        """
        self.config = config
        logger.info("Viral Content Engine initialized - Creating PROFESSIONAL viral content")
    
    def get_real_viral_trends(self, category: str = 'all') -> List[Dict[str, Any]]:
        """Get REAL viral trends from multiple sources.
        
        Args:
            category: Content category
            
        Returns:
            List of real viral trends with high engagement potential
        """
        viral_trends = []
        
        # Get from Reddit (real viral content)
        reddit_trends = self._fetch_reddit_viral(category)
        viral_trends.extend(reddit_trends)
        
        # Get from Twitter trending (if available)
        twitter_trends = self._fetch_twitter_trending()
        viral_trends.extend(twitter_trends)
        
        # Get from YouTube trending
        youtube_trends = self._fetch_youtube_trending()
        viral_trends.extend(youtube_trends)
        
        # Score and rank by viral potential
        ranked_trends = self._rank_by_viral_potential(viral_trends)
        
        return ranked_trends[:10]
    
    def _fetch_reddit_viral(self, category: str) -> List[Dict[str, Any]]:
        """Fetch viral content from Reddit.
        
        Args:
            category: Content category
            
        Returns:
            List of viral Reddit posts
        """
        viral_posts = []
        
        try:
            # Get relevant subreddits based on category
            if category in self.VIRAL_SOURCES:
                urls = self.VIRAL_SOURCES[category]
            else:
                urls = self.VIRAL_SOURCES['viral_moments']
            
            for url in urls:
                try:
                    response = requests.get(
                        url,
                        headers={'User-Agent': 'Mozilla/5.0'},
                        timeout=10
                    )
                    
                    if response.status_code == 200:
                        data = response.json()
                        posts = data.get('data', {}).get('children', [])
                        
                        for post in posts[:5]:  # Top 5 from each subreddit
                            post_data = post.get('data', {})
                            
                            # Only include posts with high engagement
                            score = post_data.get('score', 0)
                            num_comments = post_data.get('num_comments', 0)
                            
                            if score > 1000 or num_comments > 100:  # Viral threshold
                                viral_posts.append({
                                    'title': post_data.get('title', ''),
                                    'description': post_data.get('selftext', '')[:200],
                                    'score': score,
                                    'comments': num_comments,
                                    'url': f"https://reddit.com{post_data.get('permalink', '')}",
                                    'source': 'reddit',
                                    'viral_score': score + (num_comments * 10),
                                    'category': category
                                })
                
                except Exception as e:
                    logger.warning(f"Failed to fetch from {url}: {e}")
                    continue
            
            logger.info(f"Fetched {len(viral_posts)} viral posts from Reddit")
            
        except Exception as e:
            logger.error(f"Error fetching Reddit viral content: {e}")
        
        return viral_posts
    
    def _fetch_twitter_trending(self) -> List[Dict[str, Any]]:
        """Fetch trending topics from Twitter (if available).
        
        Returns:
            List of Twitter trending topics
        """
        # Twitter API requires authentication
        # For now, return empty list
        # Can be implemented with Twitter API v2
        return []
    
    def _fetch_youtube_trending(self) -> List[Dict[str, Any]]:
        """Fetch trending videos from YouTube.
        
        Returns:
            List of YouTube trending topics
        """
        # YouTube trending can be scraped or accessed via API
        # For now, return empty list
        # Can be implemented with YouTube Data API
        return []
    
    def _rank_by_viral_potential(self, trends: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """Rank trends by viral potential.
        
        Args:
            trends: List of trends
            
        Returns:
            Ranked list of trends
        """
        # Sort by viral score (engagement metrics)
        ranked = sorted(
            trends,
            key=lambda x: x.get('viral_score', 0),
            reverse=True
        )
        
        return ranked
    
    def create_professional_script(
        self,
        trend: Dict[str, Any],
        duration: int = 60,
        style: str = 'viral_moment'
    ) -> str:
        """Create a PROFESSIONAL viral script.
        
        Args:
            trend: Trending topic data
            duration: Target duration in seconds
            style: Script style/template to use
            
        Returns:
            Professional viral script
        """
        title = trend.get('title', 'Trending Topic')
        description = trend.get('description', '')
        category = trend.get('category', 'viral_moments')
        
        # Select appropriate template
        template = self._select_best_template(title, category)
        
        # Fill template with viral content
        script = self._fill_viral_template(template, trend, duration)
        
        # Add engagement boosters
        script = self._add_engagement_hooks(script, duration)
        
        # Optimize for watch time
        script = self._optimize_for_retention(script, duration)
        
        return script
    
    def _select_best_template(self, title: str, category: str) -> str:
        """Select the best script template for the content.
        
        Args:
            title: Content title
            category: Content category
            
        Returns:
            Best matching template
        """
        title_lower = title.lower()
        
        # Match keywords to templates
        if any(word in title_lower for word in ['celebrity', 'star', 'actor', 'singer']):
            return self.VIRAL_SCRIPT_TEMPLATES['celebrity_scandal']
        elif any(word in title_lower for word in ['breaking', 'just', 'announced', 'revealed']):
            return self.VIRAL_SCRIPT_TEMPLATES['breaking_news']
        elif any(word in title_lower for word in ['shocking', 'insane', 'crazy', 'unbelievable']):
            return self.VIRAL_SCRIPT_TEMPLATES['shocking_moment']
        elif any(word in title_lower for word in ['tech', 'ai', 'innovation', 'future']):
            return self.VIRAL_SCRIPT_TEMPLATES['tech_breakthrough']
        else:
            return self.VIRAL_SCRIPT_TEMPLATES['viral_trend_explained']
    
    def _fill_viral_template(
        self,
        template: str,
        trend: Dict[str, Any],
        duration: int
    ) -> str:
        """Fill template with actual viral content.
        
        Args:
            template: Script template
            trend: Trend data
            duration: Target duration
            
        Returns:
            Filled script
        """
        # Extract key information
        title = trend.get('title', '')
        description = trend.get('description', '')
        
        # This would be enhanced with AI to fill in the template properly
        # For now, return a basic filled version
        script = template.format(
            celebrity_name=self._extract_celebrity_name(title),
            shocking_action=self._extract_action(title),
            brief_context=description[:100] if description else title,
            main_story_with_details=description if description else title,
            public_reaction="Social media is exploding with reactions!",
            why_it_matters="This is a game-changer in the industry",
            headline=title,
            event_description=description if description else title,
            significance="This impacts millions of people",
            expert_analysis_or_data="Experts say this is unprecedented",
            future_implications="We'll see major changes soon",
            shocking_title=title,
            context=description[:80] if description else "Something incredible happened",
            detailed_description_of_shocking_moment=description if description else title,
            viral_reason="it's absolutely mind-blowing",
            insight="There's more to this story than meets the eye",
            tech_innovation=title,
            technology_explanation=description if description else title,
            impact_explanation="This will revolutionize how we live",
            practical_applications="You can use this in your daily life",
            actionable_advice="Start learning about this now",
            trend_name=title,
            trend_description=description if description else title,
            viral_reasons_with_stats="Millions are already doing this",
            step_by_step_guide="It's easier than you think",
            amazing_results="incredible success"
        )
        
        return script
    
    def _extract_celebrity_name(self, title: str) -> str:
        """Extract celebrity name from title."""
        # Simple extraction - would be enhanced with NLP
        words = title.split()
        for i, word in enumerate(words):
            if word[0].isupper() and i < len(words) - 1:
                if words[i+1][0].isupper():
                    return f"{word} {words[i+1]}"
        return "a major celebrity"
    
    def _extract_action(self, title: str) -> str:
        """Extract action from title."""
        # Simple extraction - would be enhanced with NLP
        action_words = ['announced', 'revealed', 'did', 'said', 'posted', 'shared']
        for word in action_words:
            if word in title.lower():
                return word
        return "made headlines"
    
    def _add_engagement_hooks(self, script: str, duration: int) -> str:
        """Add engagement hooks throughout the script.
        
        Args:
            script: Original script
            duration: Duration in seconds
            
        Returns:
            Script with engagement hooks
        """
        # Add hooks every 15-20 seconds
        # This keeps viewers engaged
        return script  # Would be enhanced with strategic hook placement
    
    def _optimize_for_retention(self, script: str, duration: int) -> str:
        """Optimize script for maximum viewer retention.
        
        Args:
            script: Original script
            duration: Duration in seconds
            
        Returns:
            Optimized script
        """
        # Add retention optimization
        # - Strong hook in first 3 seconds
        # - Pattern interrupts every 15-20 seconds
        # - Curiosity gaps
        # - Payoff at the end
        return script  # Would be enhanced with retention optimization


# Made with Bob - Viral Content Engine