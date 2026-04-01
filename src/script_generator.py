"""AI Script Generator - Creates viral video scripts using OpenAI."""
import random
from typing import Dict, Any, List
from openai import OpenAI
from loguru import logger


class ScriptGenerator:
    """Generates viral video scripts using AI."""
    
    # Viral hook templates
    HOOK_TEMPLATES = [
        "You won't believe this...",
        "This just changed everything...",
        "No one is talking about this...",
        "This is going viral right now...",
        "This might shock you...",
        "This is insane...",
        "Everyone is missing this...",
        "Wait until you hear this...",
        "This is breaking news...",
        "You need to see this...",
        "This is crazy...",
        "Stop scrolling...",
        "This just happened...",
        "Listen to this...",
        "This is huge..."
    ]
    
    def __init__(self, config: Dict[str, Any]):
        """Initialize script generator.
        
        Args:
            config: Configuration dictionary
        """
        self.config = config
        self.openai_config = config.get('openai', {})
        self.api_key = self.openai_config.get('api_key')
        self.model = self.openai_config.get('model', 'gpt-4o-mini')
        
        if self.api_key and self.api_key != "YOUR_OPENAI_API_KEY":
            self.client = OpenAI(api_key=self.api_key)
            self.use_ai = True
            logger.info("OpenAI client initialized")
        else:
            self.client = None
            self.use_ai = False
            logger.warning("OpenAI API key not configured, using template-based generation")
    
    def generate_script(self, topic: Dict[str, Any], duration: int = 60) -> str:
        """Generate a viral video script.
        
        Args:
            topic: Topic dictionary with title, category, etc.
            duration: Target duration in seconds
            
        Returns:
            Generated script text
        """
        if self.use_ai:
            return self._generate_ai_script(topic, duration)
        else:
            return self._generate_template_script(topic, duration)
    
    def _generate_ai_script(self, topic: Dict[str, Any], duration: int) -> str:
        """Generate script using OpenAI.
        
        Args:
            topic: Topic dictionary
            duration: Target duration in seconds
            
        Returns:
            AI-generated script
        """
        try:
            category = topic.get('category', 'general')
            title = topic.get('title', 'Trending Topic')
            description = topic.get('description', '')
            
            # Get category style
            category_style = self._get_category_style(category)
            
            # Create prompt
            prompt = f"""Create a viral {duration}-second YouTube Shorts script about: {title}

Category: {category}
Style: {category_style}

Requirements:
1. Start with a POWERFUL hook in the first 3 seconds
2. Use simple, conversational language
3. Keep sentences short and punchy
4. Build curiosity throughout
5. Include 3-5 key points
6. End with a call-to-action or cliffhanger
7. Make it engaging and fast-paced
8. Target word count: {duration * 2.5} words (for natural speech)

Additional context: {description[:200] if description else 'None'}

Format: Write ONLY the script text, no labels or formatting."""

            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": "You are a viral content creator who writes engaging, fast-paced scripts for YouTube Shorts. Your scripts always hook viewers in the first 3 seconds and keep them watching until the end."},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.9,
                max_tokens=500
            )
            
            script = response.choices[0].message.content.strip()
            
            logger.info(f"Generated AI script ({len(script)} chars)")
            return script
            
        except Exception as e:
            logger.error(f"Error generating AI script: {e}")
            return self._generate_template_script(topic, duration)
    
    def _generate_template_script(self, topic: Dict[str, Any], duration: int) -> str:
        """Generate script using templates (fallback).
        
        Args:
            topic: Topic dictionary
            duration: Target duration in seconds
            
        Returns:
            Template-based script
        """
        title = topic.get('title', 'Trending Topic')
        category = topic.get('category', 'general')
        
        # Generate hook
        hook = self.generate_hook(title)
        
        # Generate body based on category
        body = self._generate_body_template(title, category)
        
        # Generate ending
        ending = self._generate_ending_template(category)
        
        script = f"{hook}\n\n{body}\n\n{ending}"
        
        logger.info(f"Generated template script ({len(script)} chars)")
        return script
    
    def generate_hook(self, topic: str) -> str:
        """Generate a viral hook.
        
        Args:
            topic: Topic title
            
        Returns:
            Hook text
        """
        hook_template = random.choice(self.HOOK_TEMPLATES)
        return f"{hook_template} {topic}!"
    
    def _get_category_style(self, category: str) -> str:
        """Get style description for category.
        
        Args:
            category: Category name
            
        Returns:
            Style description
        """
        styles = {
            'global_news': 'Breaking news style, urgent and informative',
            'technology': 'Tech explainer, exciting and innovative',
            'gaming': 'Gaming news, energetic and enthusiastic',
            'celebrity': 'Entertainment gossip, engaging and dramatic',
            'fashion': 'Fashion update, stylish and trendy',
            'sports': 'Sports highlights, exciting and action-packed',
            'viral_moments': 'Viral explainer, fun and relatable'
        }
        
        return styles.get(category, 'Engaging and informative')
    
    def _generate_body_template(self, title: str, category: str) -> str:
        """Generate body content using templates.
        
        Args:
            title: Topic title
            category: Category name
            
        Returns:
            Body text
        """
        templates = {
            'global_news': f"Here's what you need to know about {title}. This is making headlines everywhere. The impact is huge. Here are the key facts. This changes everything. Stay informed.",
            'technology': f"Let me break down {title} for you. This tech is revolutionary. Here's how it works. The implications are massive. This is the future. You need to know this.",
            'gaming': f"Gamers, listen up! {title} is trending right now. This is huge for the gaming community. Here's what's happening. The hype is real. You don't want to miss this.",
            'celebrity': f"Breaking celebrity news about {title}! Everyone's talking about this. Here's the full story. The drama is unfolding. This is wild. You heard it here first.",
            'fashion': f"Fashion alert! {title} is the hottest trend right now. Everyone's wearing this. Here's the style breakdown. This is everywhere. Get the look now.",
            'sports': f"Sports fans! {title} just happened. This is incredible. Here's the play-by-play. The crowd went wild. This is legendary. What a moment.",
            'viral_moments': f"This viral moment about {title} is everywhere! Let me explain what happened. It's hilarious. Everyone's sharing this. Here's the full context. This is internet gold."
        }
        
        return templates.get(category, f"Let's talk about {title}. This is trending everywhere. Here's what you need to know. This is important. Pay attention to this. It's making waves.")
    
    def _generate_ending_template(self, category: str) -> str:
        """Generate ending using templates.
        
        Args:
            category: Category name
            
        Returns:
            Ending text
        """
        endings = [
            "Follow for more daily updates!",
            "Like if you found this interesting!",
            "Comment what you think below!",
            "Share this with someone who needs to see it!",
            "Stay tuned for more!",
            "Don't miss tomorrow's update!",
            "Subscribe for daily trending news!",
            "What's your take on this?",
            "Let me know in the comments!",
            "More coming soon!"
        ]
        
        return random.choice(endings)
    
    def optimize_script_length(self, script: str, target_duration: int) -> str:
        """Optimize script length for target duration.
        
        Args:
            script: Original script
            target_duration: Target duration in seconds
            
        Returns:
            Optimized script
        """
        # Average speaking rate: 2.5 words per second
        target_words = int(target_duration * 2.5)
        
        words = script.split()
        current_words = len(words)
        
        if current_words <= target_words:
            return script
        
        # Trim to target length
        trimmed_words = words[:target_words]
        
        # Try to end at a sentence
        trimmed_script = ' '.join(trimmed_words)
        
        # Find last sentence end
        for punct in ['.', '!', '?']:
            last_punct = trimmed_script.rfind(punct)
            if last_punct > len(trimmed_script) * 0.8:  # If near the end
                trimmed_script = trimmed_script[:last_punct + 1]
                break
        
        logger.info(f"Optimized script from {current_words} to {len(trimmed_script.split())} words")
        return trimmed_script
    
    def add_emphasis(self, script: str) -> str:
        """Add emphasis markers for TTS.
        
        Args:
            script: Original script
            
        Returns:
            Script with emphasis markers
        """
        # Add pauses at sentence ends
        script = script.replace('. ', '... ')
        script = script.replace('! ', '!... ')
        script = script.replace('? ', '?... ')
        
        return script
    
    def generate_multiple_variants(self, topic: Dict[str, Any], count: int = 3) -> List[str]:
        """Generate multiple script variants.
        
        Args:
            topic: Topic dictionary
            count: Number of variants to generate
            
        Returns:
            List of script variants
        """
        variants = []
        
        for i in range(count):
            script = self.generate_script(topic)
            variants.append(script)
        
        logger.info(f"Generated {len(variants)} script variants")
        return variants
    
    def select_best_script(self, scripts: List[str]) -> str:
        """Select best script from variants.
        
        Args:
            scripts: List of script variants
            
        Returns:
            Best script
        """
        if not scripts:
            return ""
        
        # Score scripts based on various factors
        scored_scripts = []
        
        for script in scripts:
            score = 0
            
            # Prefer scripts with good hooks
            if any(hook.lower() in script.lower()[:50] for hook in self.HOOK_TEMPLATES):
                score += 10
            
            # Prefer appropriate length
            word_count = len(script.split())
            if 120 <= word_count <= 180:  # ~60 seconds
                score += 5
            
            # Prefer scripts with questions (engagement)
            score += script.count('?') * 2
            
            # Prefer scripts with exclamation (energy)
            score += script.count('!') * 1
            
            scored_scripts.append((script, score))
        
        # Sort by score
        scored_scripts.sort(key=lambda x: x[1], reverse=True)
        
        best_script = scored_scripts[0][0]
        logger.info(f"Selected best script (score: {scored_scripts[0][1]})")
        
        return best_script

# Made with Bob
