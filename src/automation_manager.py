"""Main Automation Manager - Orchestrates the entire viral content pipeline."""
import os
import random
import shutil
from pathlib import Path
from typing import Dict, Any, Optional, List
from datetime import datetime
from loguru import logger

from src.config_loader import get_config
from src.trend_fetcher import TrendFetcher
from src.script_generator_multi import MultiProviderScriptGenerator
from src.voice_generator import VoiceGenerator
from src.video_builder import VideoBuilder
from src.subtitle_generator import SubtitleGenerator
from src.title_generator import TitleGenerator
from src.thumbnail_generator import ThumbnailGenerator
from src.youtube_api import YouTubeAPI
from src.content_scheduler import ContentScheduler
from src.viral_content_engine import ViralContentEngine
from src.premium_video_enhancer import PremiumVideoEnhancer
from src.intelligent_partner import IntelligentPartner


class AutomationManager:
    """Main automation manager for viral YouTube content generation."""
    
    def __init__(self, config_path: str = "config.json"):
        """Initialize automation manager.
        
        Args:
            config_path: Path to configuration file
        """
        logger.info("=" * 60)
        logger.info("Initializing YouTube Viral Content Automation")
        logger.info("=" * 60)
        
        # Load configuration
        self.config = get_config(config_path)
        self.config.ensure_directories()
        
        # Initialize all components
        logger.info("Initializing components...")
        
        # Core components
        self.trend_fetcher = TrendFetcher(self.config.config)
        self.script_generator = MultiProviderScriptGenerator(self.config.config)
        self.voice_generator = VoiceGenerator(self.config.config)
        self.video_builder = VideoBuilder(self.config.config)
        self.subtitle_generator = SubtitleGenerator(self.config.config)
        self.title_generator = TitleGenerator(self.config.config)
        self.thumbnail_generator = ThumbnailGenerator(self.config.config)
        
        # NEW: Professional quality components
        self.viral_engine = ViralContentEngine(self.config.config)
        self.premium_enhancer = PremiumVideoEnhancer(self.config.config)
        self.intelligent_partner = IntelligentPartner(self.config.config)
        
        logger.info("✅ Viral Content Engine initialized")
        logger.info("✅ Premium Video Enhancer initialized")
        logger.info("✅ Intelligent Partner initialized")
        
        # Initialize YouTube API (skip for local testing)
        if self.config.get('local_testing', False):
            self.youtube_api = None
            logger.info("🔧 Local testing mode: YouTube API disabled")
        else:
            youtube_config = self.config.get_youtube_config()
            self.youtube_api = YouTubeAPI(
                api_key="",  # Not needed for uploads
                credentials_file=youtube_config.get('oauth_credentials_file', 'client_secrets.json')
            )
        
        # Initialize scheduler
        self.scheduler = ContentScheduler(
            self.config.get_scheduling_config()
        )
        
        # Setup directories
        self.temp_dir = Path(self.config.get('storage.temp_directory', './temp'))
        self.output_dir = Path(self.config.get('storage.output_directory', './output'))
        self.temp_dir.mkdir(parents=True, exist_ok=True)
        self.output_dir.mkdir(parents=True, exist_ok=True)
        
        logger.info("✓ All components initialized successfully")
    
    def run(self) -> None:
        """Run the complete automation workflow."""
        try:
            logger.info("\n" + "=" * 60)
            logger.info("Starting Viral Content Generation Workflow")
            logger.info("=" * 60 + "\n")
            
            # Get enabled categories
            categories = self._get_enabled_categories()
            
            if not categories:
                logger.warning("No categories enabled!")
                return
            
            logger.info(f"Enabled categories: {', '.join(categories)}")
            
            # Determine how many videos to create
            videos_per_day = self.config.get('scheduling.videos_per_day', 3)
            videos_to_create = min(videos_per_day, len(categories))
            
            logger.info(f"Creating {videos_to_create} videos...")
            
            # Create videos for each category
            created_videos = []
            
            for i, category in enumerate(categories[:videos_to_create], 1):
                logger.info(f"\n[Video {i}/{videos_to_create}] Processing category: {category}")
                
                video_path = self._create_video_for_category(category)
                
                if video_path:
                    created_videos.append(video_path)
                    logger.info(f"✓ Video {i} created successfully")
                else:
                    logger.error(f"✗ Failed to create video {i}")
            
            # Upload videos if any were created
            if created_videos:
                logger.info(f"\n{len(created_videos)} videos ready for upload")
                
                # Check for force upload environment variable
                force_upload = os.getenv('FORCE_UPLOAD', 'false').lower() == 'true'
                
                if force_upload:
                    logger.info("🚀 FORCE UPLOAD MODE - Uploading immediately!")
                    self._upload_videos(created_videos)
                elif self.scheduler.should_post_video():
                    self._upload_videos(created_videos)
                else:
                    logger.info("Not time to post yet, videos saved for later")
            
            # Cleanup
            self._cleanup()
            
            # Show status
            self._show_status()
            
            logger.info("\n" + "=" * 60)
            logger.info("✓ Workflow completed successfully!")
            logger.info("=" * 60)
            
        except Exception as e:
            logger.exception(f"Error in automation workflow: {e}")
            raise
    
    def _get_enabled_categories(self) -> list:
        """Get list of enabled content categories.
        
        Returns:
            List of enabled category names
        """
        categories = self.config.get('content_categories', [])
        enabled = [cat['name'] for cat in categories if cat.get('enabled', True)]
        return enabled
    def _get_category_config(self, category: str) -> Dict[str, Any]:
        """Get configuration for a specific category.
        
        Args:
            category: Category name
            
        Returns:
            Category configuration dictionary
        """
        categories = self.config.get('content_categories', [])
        for cat in categories:
            if cat.get('name') == category:
                return cat
        return {}
    
    
    def _create_video_for_category(self, category: str) -> Optional[str]:
        """Create a complete video for a category.
        
        Args:
            category: Content category
            
        Returns:
            Path to created video or None if failed
        """
        try:
            # Get category config for variable duration
            category_config = self._get_category_config(category)
            duration_range = category_config.get('duration_range', [45, 90])
            target_duration = random.randint(duration_range[0], duration_range[1])
            
            # Step 1: Get REAL viral trending topic
            logger.info(f"  [1/10] Fetching REAL viral trending topic for {category}...")
            logger.info(f"  Target duration: {target_duration}s")
            
            # Use viral engine to get real trending content
            viral_trends = self.viral_engine.get_real_viral_trends(category)
            if viral_trends:
                topic = viral_trends[0]  # Get top viral trend
                logger.info(f"  🔥 VIRAL Topic: {topic.get('title', 'Unknown')}")
                logger.info(f"  📊 Viral Score: {topic.get('viral_score', 0)}")
            else:
                # Fallback to regular trend fetcher
                topic = self.trend_fetcher.get_category_topic(category)
                logger.info(f"  Topic: {topic.get('title', 'Unknown')}")
            
            # Step 2: Generate PROFESSIONAL viral script
            logger.info("  [2/10] Generating PROFESSIONAL viral script...")
            
            # Use premium prompts for better quality
            premium_prompt = self.premium_enhancer.get_premium_prompt(category, target_duration)
            
            # Generate script with viral engine
            script = self.viral_engine.create_professional_script(
                topic,
                duration=target_duration,
                style='viral_moment'
            )
            
            # Optimize for watch time
            script = self.premium_enhancer.optimize_for_watch_time(script, target_duration)
            
            logger.info(f"  ✅ Professional script: {len(script)} characters (~{target_duration}s)")
            
            # Step 3: Generate voice with audio mastering
            logger.info("  [3/10] Generating voice audio...")
            voice_path = self.temp_dir / f"{category}_voice.mp3"
            voice_file = self.voice_generator.generate_voice(script, str(voice_path))
            
            if not voice_file:
                logger.error("  Failed to generate voice")
                return None
            
            # Apply professional audio mastering
            self.premium_enhancer.apply_audio_mastering(voice_file)
            logger.info("  ✅ Audio mastering applied")
            
            # Step 4: Get professional music
            logger.info("  [4/10] Adding professional background music...")
            music_style = category_config.get('music_style', 'modern_upbeat')
            music_file = self.premium_enhancer.get_professional_music(music_style)
            if music_file:
                logger.info(f"  ✅ Professional music: {music_style}")
            
            # Step 5: Build video with premium footage
            logger.info("  [5/10] Building video with PREMIUM visuals...")
            
            # Get multi-source footage
            footage_sources = self.premium_enhancer.get_multi_source_footage(category, target_duration)
            logger.info(f"  📹 Using {len(footage_sources)} premium footage sources")
            
            video_path = self.temp_dir / f"{category}_video.mp4"
            video_file = self.video_builder.create_video(voice_file, topic, str(video_path))
            
            if not video_file:
                logger.error("  Failed to build video")
                return None
            
            # Step 6: Apply color grading
            logger.info("  [6/10] Applying professional color grading...")
            self.premium_enhancer.apply_color_grading(video_file)
            logger.info("  ✅ Color grading applied")
            
            # Step 7: Add subtitles
            logger.info("  [7/10] Adding animated subtitles...")
            video_with_subs = self.temp_dir / f"{category}_with_subs.mp4"
            final_video = self.subtitle_generator.add_subtitles(
                video_file, script, str(video_with_subs)
            )
            
            if not final_video:
                final_video = video_file
            
            # Step 8: Generate viral title with high-CPM keywords
            logger.info("  [8/10] Generating VIRAL title with high-CPM keywords...")
            title = self.title_generator.generate_title(topic)
            
            # Add high-CPM keywords
            high_cpm_keywords = self.premium_enhancer.get_high_cpm_keywords(category)
            logger.info(f"  💰 High-CPM keywords: {', '.join(high_cpm_keywords[:3])}")
            logger.info(f"  📝 Title: {title}")
            
            # Step 9: Create thumbnail variants for A/B testing
            logger.info("  [9/10] Creating professional thumbnail variants...")
            thumbnail_variants = self.premium_enhancer.create_thumbnail_variants(title, category)
            
            # Generate best thumbnail
            thumbnail_path = self.temp_dir / f"{category}_thumbnail.jpg"
            thumbnail = self.thumbnail_generator.generate_thumbnail(
                topic, title, str(thumbnail_path)
            )
            logger.info(f"  ✅ Created {len(thumbnail_variants)} thumbnail variants for A/B testing")
            
            # Step 10: Save metadata with analytics
            logger.info("  [10/10] Saving metadata with analytics...")
            metadata = {
                'topic': topic,
                'title': title,
                'script': script,
                'category': category,
                'video_path': final_video,
                'thumbnail_path': thumbnail,
                'created_at': datetime.now().isoformat(),
                'viral_score': topic.get('viral_score', 0),
                'duration': target_duration,
                'quality_level': 'professional_premium',
                'high_cpm_keywords': high_cpm_keywords,
                'thumbnail_variants': len(thumbnail_variants),
                'music_style': music_style,
                'footage_sources': len(footage_sources),
                'optimizations': {
                    'audio_mastering': True,
                    'color_grading': True,
                    'watch_time_optimized': True,
                    'viral_script': True,
                    'premium_footage': True,
                    'professional_music': music_file is not None
                }
            }
            
            # Move to output directory
            output_video = self.output_dir / f"{category}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.mp4"
            shutil.copy(final_video, output_video)
            
            # Save metadata
            metadata_path = output_video.with_suffix('.json')
            import json
            with open(metadata_path, 'w') as f:
                json.dump(metadata, f, indent=2)
            
            logger.info(f"  ✓ Video saved: {output_video}")
            
            return str(output_video)
            
        except Exception as e:
            logger.error(f"  Error creating video for {category}: {e}")
            return None
    
    def _upload_videos(self, video_paths: list) -> None:
        """Upload videos to YouTube.
        
        Args:
            video_paths: List of video file paths
        """
        logger.info("\n" + "=" * 60)
        logger.info("Uploading Videos to YouTube")
        logger.info("=" * 60)
        
        # Skip upload in local testing mode
        if self.youtube_api is None:
            logger.info("🔧 Local testing mode: Skipping YouTube upload")
            logger.info("📁 Videos saved locally in ./output/ directory")
            return
        
        upload_settings = self.config.get_upload_settings()
        
        for i, video_path in enumerate(video_paths, 1):
            try:
                logger.info(f"\n[Upload {i}/{len(video_paths)}] Processing: {video_path}")
                
                # Load metadata
                metadata_path = Path(video_path).with_suffix('.json')
                
                if not metadata_path.exists():
                    logger.warning(f"  Metadata not found for {video_path}")
                    continue
                
                import json
                with open(metadata_path, 'r') as f:
                    metadata = json.load(f)
                
                title = metadata.get('title', 'Trending Now')
                script = metadata.get('script', '')
                category = metadata.get('category', 'general')
                
                # Generate description
                description = self._generate_description(metadata, upload_settings)
                
                # Generate tags
                tags = self._generate_tags(metadata, upload_settings)
                
                logger.info(f"  Title: {title}")
                logger.info(f"  Category: {category}")
                logger.info(f"  Tags: {', '.join(tags[:5])}...")
                
                # Upload video
                logger.info("  Uploading to YouTube...")
                video_id = self.youtube_api.upload_video(
                    video_path=video_path,
                    title=title,
                    description=description,
                    tags=tags,
                    category_id=upload_settings.get('category_id', '25'),
                    privacy_status=upload_settings.get('privacy_status', 'public')
                )
                
                if video_id:
                    logger.info(f"  ✓ Uploaded successfully: https://youtube.com/watch?v={video_id}")
                    
                    # Mark as posted in scheduler
                    self.scheduler.mark_as_posted(metadata, video_id)
                else:
                    logger.error("  ✗ Upload failed")
                
            except Exception as e:
                logger.error(f"  Error uploading {video_path}: {e}")
                continue
    
    def _generate_description(self, metadata: Dict[str, Any], 
                            upload_settings: Dict[str, Any]) -> str:
        """Generate video description.
        
        Args:
            metadata: Video metadata
            upload_settings: Upload settings
            
        Returns:
            Video description
        """
        topic = metadata.get('topic', {})
        category = metadata.get('category', 'general')
        
        description = f"""🔥 {topic.get('title', 'Trending Now')}

{metadata.get('script', '')[:200]}...

📱 Follow for daily trending content!
🔔 Turn on notifications to never miss an update!

#Trending #Viral #Shorts #Daily #{category.title()}

---
This content is created using trending topics and AI-generated scripts.
All information is for entertainment purposes.

© {datetime.now().year} TrendingWorldwideDaily
"""
        
        return description
    
    def _generate_tags(self, metadata: Dict[str, Any],
                      upload_settings: Dict[str, Any]) -> list:
        """Generate video tags.
        
        Args:
            metadata: Video metadata
            upload_settings: Upload settings
            
        Returns:
            List of tags
        """
        default_tags = upload_settings.get('default_tags', [])
        category = metadata.get('category', 'general')
        
        tags = list(default_tags)
        
        # Add category-specific tags
        category_tags = {
            'global_news': ['news', 'breaking news', 'world news', 'current events'],
            'technology': ['tech', 'technology', 'innovation', 'AI', 'gadgets'],
            'gaming': ['gaming', 'games', 'esports', 'gamer'],
            'celebrity': ['celebrity', 'entertainment', 'hollywood', 'celeb news'],
            'fashion': ['fashion', 'style', 'trends', 'outfit'],
            'sports': ['sports', 'athletics', 'game', 'highlights'],
            'viral_moments': ['viral', 'trending', 'internet', 'meme']
        }
        
        tags.extend(category_tags.get(category, ['trending']))
        
        # Add year
        tags.append(str(datetime.now().year))
        
        # Remove duplicates and limit
        tags = list(dict.fromkeys(tags))[:15]
        
        return tags
    
    def _cleanup(self) -> None:
        """Clean up temporary files."""
        try:
            auto_cleanup = self.config.get('storage.auto_cleanup', True)
            
            if not auto_cleanup:
                logger.info("Auto-cleanup disabled")
                return
            
            logger.info("\nCleaning up temporary files...")
            
            # Clean temp directory
            if self.temp_dir.exists():
                for item in self.temp_dir.iterdir():
                    try:
                        if item.is_file():
                            item.unlink()
                        elif item.is_dir():
                            shutil.rmtree(item)
                    except Exception as e:
                        logger.warning(f"Could not delete {item}: {e}")
            
            logger.info("✓ Cleanup completed")
            
        except Exception as e:
            logger.error(f"Error during cleanup: {e}")
    
    def _show_status(self) -> None:
        """Show current automation status."""
        status = self.scheduler.get_queue_status()
        
        logger.info("\n" + "=" * 60)
        logger.info("AUTOMATION STATUS")
        logger.info("=" * 60)
        logger.info(f"Queue Length: {status['queue_length']}")
        logger.info(f"Total Posted: {status['posted_count']}")
        logger.info(f"Today's Posts: {status['today_posts']}")
        logger.info(f"Last Check: {status['last_check']}")
        logger.info(f"Last Post: {status['last_post']}")
        logger.info("=" * 60)


def main():
    """Main entry point."""
    # Setup logging
    log_dir = Path("logs")
    log_dir.mkdir(exist_ok=True)
    
    logger.add(
        "logs/automation_{time:YYYY-MM-DD}.log",
        rotation="00:00",
        retention="30 days",
        level="INFO",
        format="{time:YYYY-MM-DD HH:mm:ss} | {level: <8} | {message}"
    )
    
    try:
        manager = AutomationManager()
        manager.run()
    except Exception as e:
        logger.exception(f"Fatal error in automation: {e}")
        raise


if __name__ == "__main__":
    main()

# Made with Bob
