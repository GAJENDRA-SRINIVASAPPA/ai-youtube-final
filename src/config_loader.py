"""Configuration loader for YouTube automation system."""
import json
import os
from pathlib import Path
from typing import Dict, Any
from loguru import logger
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()


class ConfigLoader:
    """Loads and validates configuration from JSON file."""
    
    def __init__(self, config_path: str = "config.json"):
        """Initialize config loader.
        
        Args:
            config_path: Path to configuration file
        """
        self.config_path = Path(config_path)
        self.config: Dict[str, Any] = {}
        self._load_config()
        self._validate_config()
    
    def _load_config(self) -> None:
        """Load configuration from JSON file."""
        if not self.config_path.exists():
            logger.error(f"Config file not found: {self.config_path}")
            logger.info("Please copy config.example.json to config.json and fill in your details")
            raise FileNotFoundError(f"Configuration file not found: {self.config_path}")
        
        try:
            with open(self.config_path, 'r', encoding='utf-8') as f:
                self.config = json.load(f)
            
            # Override with environment variables if present
            self._load_from_env()
            
            logger.info(f"Configuration loaded from {self.config_path}")
        except json.JSONDecodeError as e:
            logger.error(f"Invalid JSON in config file: {e}")
            raise
    
    def _load_from_env(self) -> None:
        """Load configuration from environment variables (.env file)."""
        # OpenAI
        if os.getenv('OPENAI_API_KEY'):
            if 'openai' not in self.config:
                self.config['openai'] = {}
            self.config['openai']['api_key'] = os.getenv('OPENAI_API_KEY')
            logger.info("✓ Loaded OPENAI_API_KEY from environment")
        
        # YouTube
        if os.getenv('YOUTUBE_CHANNEL_ID'):
            if 'youtube' not in self.config:
                self.config['youtube'] = {}
            self.config['youtube']['channel_id'] = os.getenv('YOUTUBE_CHANNEL_ID')
            logger.info("✓ Loaded YOUTUBE_CHANNEL_ID from environment")
        
        # NewsAPI
        if os.getenv('NEWS_API_KEY'):
            if 'news_api' not in self.config:
                self.config['news_api'] = {}
            self.config['news_api']['api_key'] = os.getenv('NEWS_API_KEY')
            logger.info("✓ Loaded NEWS_API_KEY from environment")
        
        # Pexels
        if os.getenv('PEXELS_API_KEY'):
            if 'pexels' not in self.config:
                self.config['pexels'] = {}
            self.config['pexels']['api_key'] = os.getenv('PEXELS_API_KEY')
            logger.info("✓ Loaded PEXELS_API_KEY from environment")
        
        # ElevenLabs
        if os.getenv('ELEVENLABS_API_KEY'):
            if 'elevenlabs' not in self.config:
                self.config['elevenlabs'] = {}
            self.config['elevenlabs']['api_key'] = os.getenv('ELEVENLABS_API_KEY')
            logger.info("✓ Loaded ELEVENLABS_API_KEY from environment")
        
        if os.getenv('ELEVENLABS_VOICE_ID'):
            if 'elevenlabs' not in self.config:
                self.config['elevenlabs'] = {}
            self.config['elevenlabs']['voice_id'] = os.getenv('ELEVENLABS_VOICE_ID')
            logger.info("✓ Loaded ELEVENLABS_VOICE_ID from environment")
    
    def _validate_config(self) -> None:
        """Validate required configuration fields."""
        required_fields = [
            "youtube.channel_id"
        ]
        
        for field in required_fields:
            value = self._get_nested_value(field)
            if value is None:
                logger.error(f"Missing required configuration: {field}")
                raise ValueError(f"Missing required configuration: {field}")
        
        logger.info("Configuration validated successfully")
    
    def _get_nested_value(self, key_path: str) -> Any:
        """Get nested configuration value using dot notation.
        
        Args:
            key_path: Dot-separated path to config value (e.g., "youtube.api_key")
            
        Returns:
            Configuration value or None if not found
        """
        keys = key_path.split('.')
        value = self.config
        
        for key in keys:
            if isinstance(value, dict):
                value = value.get(key)
            else:
                return None
        
        return value
    
    def get(self, key_path: str, default: Any = None) -> Any:
        """Get configuration value.
        
        Args:
            key_path: Dot-separated path to config value
            default: Default value if key not found
            
        Returns:
            Configuration value or default
        """
        value = self._get_nested_value(key_path)
        return value if value is not None else default
    
    def get_youtube_config(self) -> Dict[str, Any]:
        """Get YouTube API configuration."""
        return self.config.get("youtube", {})
    
    def get_subscribed_channels(self) -> list:
        """Get list of subscribed channel IDs."""
        return self.config.get("subscribed_channels", [])
    
    def get_video_processing_config(self) -> Dict[str, Any]:
        """Get video processing configuration."""
        return self.config.get("video_processing", {})
    
    def get_upload_settings(self) -> Dict[str, Any]:
        """Get upload settings."""
        return self.config.get("upload_settings", {})
    
    def get_scheduling_config(self) -> Dict[str, Any]:
        """Get scheduling configuration."""
        return self.config.get("scheduling", {})
    
    def get_storage_config(self) -> Dict[str, Any]:
        """Get storage configuration."""
        return self.config.get("storage", {})
    
    def ensure_directories(self) -> None:
        """Create necessary directories if they don't exist."""
        temp_dir = Path(self.get("storage.temp_directory", "./temp_videos"))
        temp_dir.mkdir(parents=True, exist_ok=True)
        logger.info(f"Ensured temp directory exists: {temp_dir}")
        
        # Create logs directory
        logs_dir = Path("logs")
        logs_dir.mkdir(exist_ok=True)
        logger.info(f"Ensured logs directory exists: {logs_dir}")


# Global config instance
_config_instance = None


def get_config(config_path: str = "config.json") -> ConfigLoader:
    """Get global configuration instance.
    
    Args:
        config_path: Path to configuration file
        
    Returns:
        ConfigLoader instance
    """
    global _config_instance
    if _config_instance is None:
        _config_instance = ConfigLoader(config_path)
    return _config_instance

# Made with Bob
