"""
Multi-Provider AI Script Generator
Supports: Ollama (FREE local), Groq (FREE API), OpenAI, HuggingFace
"""

import random
import requests
import os
from typing import Dict, Any, List, Optional
from loguru import logger


class MultiProviderScriptGenerator:
    """Generates viral video scripts using multiple FREE AI providers."""
    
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
        """Initialize with multi-provider support.
        
        Providers (in order of preference):
        1. Ollama - FREE, runs locally, no API key needed
        2. Groq - FREE API, very fast
        3. OpenAI - Paid API
        4. HuggingFace - FREE API
        5. Template fallback - Always works
        """
        self.config = config
        self.provider = None
        self.client = None
        
        # Try to initialize providers in order
        self._init_ollama() or self._init_groq() or self._init_openai() or self._init_huggingface()
        
        if not self.provider:
            logger.warning("No AI provider available, using template-based generation")
    
    def _init_ollama(self) -> bool:
        """Initialize Ollama (FREE local AI)."""
        try:
            ollama_url = os.getenv('OLLAMA_URL', 'http://localhost:11434')
            model = os.getenv('OLLAMA_MODEL', 'llama3.2')
            
            # Test connection
            response = requests.get(f"{ollama_url}/api/tags", timeout=2)
            if response.status_code == 200:
                self.provider = 'ollama'
                self.ollama_url = ollama_url
                self.model = model
                logger.info(f"✅ Using Ollama (FREE) at {ollama_url} with model {model}")
                return True
        except Exception as e:
            logger.debug(f"Ollama not available: {e}")
        return False
    
    def _init_groq(self) -> bool:
        """Initialize Groq (FREE API)."""
        try:
            api_key = os.getenv('GROQ_API_KEY')
            if api_key:
                from groq import Groq
                self.client = Groq(api_key=api_key)
                self.provider = 'groq'
                self.model = os.getenv('GROQ_MODEL', 'llama-3.3-70b-versatile')
                logger.info(f"✅ Using Groq (FREE) with model {self.model}")
                return True
        except Exception as e:
            logger.debug(f"Groq not available: {e}")
        return False
    
    def _init_openai(self) -> bool:
        """Initialize OpenAI (Paid API)."""
        try:
            api_key = self.config.get('openai', {}).get('api_key') or os.getenv('OPENAI_API_KEY')
            if api_key and api_key != "YOUR_OPENAI_API_KEY":
                from openai import OpenAI
                self.client = OpenAI(api_key=api_key)
                self.provider = 'openai'
                self.model = self.config.get('openai', {}).get('model', 'gpt-4o-mini')
                logger.info(f"✅ Using OpenAI with model {self.model}")
                return True
        except Exception as e:
            logger.debug(f"OpenAI not available: {e}")
        return False
    
    def _init_huggingface(self) -> bool:
        """Initialize HuggingFace (FREE API)."""
        try:
            api_key = os.getenv('HUGGINGFACE_API_KEY')
            if api_key:
                self.provider = 'huggingface'
                self.hf_api_key = api_key
                self.model = os.getenv('HUGGINGFACE_MODEL', 'meta-llama/Llama-3.2-3B-Instruct')
                logger.info(f"✅ Using HuggingFace (FREE) with model {self.model}")
                return True
        except Exception as e:
            logger.debug(f"HuggingFace not available: {e}")
        return False
    
    def generate_script(self, topic: Dict[str, Any], duration: int = 60) -> str:
        """Generate viral video script using available provider."""
        if self.provider == 'ollama':
            return self._generate_ollama_script(topic, duration)
        elif self.provider == 'groq':
            return self._generate_groq_script(topic, duration)
        elif self.provider == 'openai':
            return self._generate_openai_script(topic, duration)
        elif self.provider == 'huggingface':
            return self._generate_huggingface_script(topic, duration)
        else:
            return self._generate_template_script(topic, duration)
    
    def _generate_ollama_script(self, topic: Dict[str, Any], duration: int) -> str:
        """Generate script using Ollama (FREE local AI)."""
        try:
            title = topic.get('title', 'Trending Topic')
            category = topic.get('category', 'general')
            
            prompt = self._create_prompt(title, category, duration)
            
            response = requests.post(
                f"{self.ollama_url}/api/generate",
                json={
                    "model": self.model,
                    "prompt": prompt,
                    "stream": False,
                    "options": {
                        "temperature": 0.9,
                        "num_predict": 300
                    }
                },
                timeout=30
            )
            
            if response.status_code == 200:
                script = response.json().get('response', '').strip()
                logger.info(f"Generated Ollama script ({len(script)} chars)")
                return script
            else:
                raise Exception(f"Ollama API error: {response.status_code}")
                
        except Exception as e:
            logger.error(f"Ollama generation failed: {e}")
            return self._generate_template_script(topic, duration)
    
    def _generate_groq_script(self, topic: Dict[str, Any], duration: int) -> str:
        """Generate script using Groq (FREE API)."""
        try:
            title = topic.get('title', 'Trending Topic')
            category = topic.get('category', 'general')
            
            prompt = self._create_prompt(title, category, duration)
            
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": "You are a viral content creator for YouTube Shorts."},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.9,
                max_tokens=500
            )
            
            script = response.choices[0].message.content.strip()
            logger.info(f"Generated Groq script ({len(script)} chars)")
            return script
            
        except Exception as e:
            logger.error(f"Groq generation failed: {e}")
            return self._generate_template_script(topic, duration)
    
    def _generate_openai_script(self, topic: Dict[str, Any], duration: int) -> str:
        """Generate script using OpenAI."""
        try:
            title = topic.get('title', 'Trending Topic')
            category = topic.get('category', 'general')
            
            prompt = self._create_prompt(title, category, duration)
            
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": "You are a viral content creator for YouTube Shorts."},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.9,
                max_tokens=500
            )
            
            script = response.choices[0].message.content.strip()
            logger.info(f"Generated OpenAI script ({len(script)} chars)")
            return script
            
        except Exception as e:
            logger.error(f"OpenAI generation failed: {e}")
            return self._generate_template_script(topic, duration)
    
    def _generate_huggingface_script(self, topic: Dict[str, Any], duration: int) -> str:
        """Generate script using HuggingFace (FREE API)."""
        try:
            title = topic.get('title', 'Trending Topic')
            category = topic.get('category', 'general')
            
            prompt = self._create_prompt(title, category, duration)
            
            response = requests.post(
                f"https://api-inference.huggingface.co/models/{self.model}",
                headers={"Authorization": f"Bearer {self.hf_api_key}"},
                json={"inputs": prompt, "parameters": {"max_new_tokens": 300, "temperature": 0.9}},
                timeout=30
            )
            
            if response.status_code == 200:
                result = response.json()
                script = result[0].get('generated_text', '').strip()
                logger.info(f"Generated HuggingFace script ({len(script)} chars)")
                return script
            else:
                raise Exception(f"HuggingFace API error: {response.status_code}")
                
        except Exception as e:
            logger.error(f"HuggingFace generation failed: {e}")
            return self._generate_template_script(topic, duration)
    
    def _create_prompt(self, title: str, category: str, duration: int) -> str:
        """Create prompt for AI generation."""
        return f"""Create a viral {duration}-second YouTube Shorts script about: {title}

Category: {category}

Requirements:
1. Start with a POWERFUL hook in the first 3 seconds
2. Use simple, conversational language
3. Keep sentences short and punchy
4. Build curiosity throughout
5. Include 3-5 key points
6. End with a call-to-action
7. Target word count: {int(duration * 2.5)} words

Write ONLY the script text, no labels or formatting."""
    
    def _generate_template_script(self, topic: Dict[str, Any], duration: int) -> str:
        """Generate script using templates (always works)."""
        title = topic.get('title', 'Trending Topic')
        category = topic.get('category', 'general')
        
        hook = random.choice(self.HOOK_TEMPLATES) + f" {title}!"
        
        bodies = {
            'global_news': f"Here's what you need to know. This is making headlines everywhere. The impact is huge. Stay informed.",
            'technology': f"Let me break this down. This tech is revolutionary. The implications are massive. This is the future.",
            'gaming': f"Gamers, listen up! This is huge for the community. The hype is real. You don't want to miss this.",
            'celebrity': f"Everyone's talking about this. Here's the full story. The drama is unfolding. This is wild.",
            'viral_moments': f"This is everywhere! Let me explain what happened. Everyone's sharing this. This is internet gold."
        }
        
        body = bodies.get(category, f"Let's talk about this. It's trending everywhere. This is important. It's making waves.")
        
        endings = [
            "Follow for more daily updates!",
            "Like if you found this interesting!",
            "Comment what you think!",
            "Share this with someone!",
            "Subscribe for daily news!"
        ]
        
        ending = random.choice(endings)
        
        script = f"{hook}\n\n{body}\n\n{ending}"
        logger.info(f"Generated template script ({len(script)} chars)")
        return script
    
    def generate_hook(self, topic: str) -> str:
        """Generate viral hook."""
        return random.choice(self.HOOK_TEMPLATES) + f" {topic}!"


# Made with Bob