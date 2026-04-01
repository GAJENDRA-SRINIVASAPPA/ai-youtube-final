"""Video Builder - Creates videos from voice and stock footage."""
import os
import random
import requests
from pathlib import Path
from typing import Dict, Any, List, Optional
# MoviePy 2.2.1+ imports directly from moviepy
from moviepy import (
    VideoFileClip, AudioFileClip, ImageClip, TextClip,
    CompositeVideoClip, concatenate_videoclips, ColorClip
)
from loguru import logger
import numpy as np


class VideoBuilder:
    """Builds videos from voice audio and stock footage."""
    
    def __init__(self, config: Dict[str, Any]):
        """Initialize video builder.
        
        Args:
            config: Configuration dictionary
        """
        self.config = config
        self.video_settings = config.get('video_settings', {})
        self.pexels_config = config.get('pexels', {})
        self.pexels_api_key = self.pexels_config.get('api_key')
        
        # Video settings
        self.duration = self.video_settings.get('duration_seconds', 60)
        self.resolution = self.video_settings.get('resolution', '1080p')
        self.fps = self.video_settings.get('fps', 30)
        self.format = self.video_settings.get('format', 'vertical')
        
        # Resolution mapping
        self.resolutions = {
            '720p': (720, 1280) if self.format == 'vertical' else (1280, 720),
            '1080p': (1080, 1920) if self.format == 'vertical' else (1920, 1080),
            '1440p': (1440, 2560) if self.format == 'vertical' else (2560, 1440)
        }
        
        self.target_size = self.resolutions.get(self.resolution, (1080, 1920))
        
        logger.info(f"Video builder initialized: {self.resolution} {self.format}")
    
    def create_video(self, voice_path: str, topic: Dict[str, Any], 
                    output_path: str) -> Optional[str]:
        """Create complete video with voice and visuals.
        
        Args:
            voice_path: Path to voice audio file
            topic: Topic dictionary with category info
            output_path: Path to save output video
            
        Returns:
            Path to created video or None if failed
        """
        try:
            logger.info(f"Creating video for topic: {topic.get('title', 'Unknown')}")
            
            # Get audio duration
            audio = AudioFileClip(voice_path)
            video_duration = audio.duration
            
            # Get stock clips
            category = topic.get('category', 'general')
            clips = self._get_stock_clips(category, video_duration)
            
            if not clips:
                # Fallback to color background
                logger.warning("No stock clips available, using color background")
                clips = [self._create_color_clip(video_duration)]
            
            # Create video from clips
            video = self._combine_clips(clips, video_duration)
            
            # Add audio - MoviePy 2.2.1+ uses with_audio()
            video = video.with_audio(audio)
            
            # Ensure output directory exists
            Path(output_path).parent.mkdir(parents=True, exist_ok=True)
            
            # Export video
            video.write_videofile(
                output_path,
                fps=self.fps,
                codec='libx264',
                audio_codec='aac',
                preset='medium',
                threads=4,
                logger=None  # Suppress moviepy logs
            )
            
            # Cleanup
            video.close()
            audio.close()
            
            logger.info(f"Video created successfully: {output_path}")
            return output_path
            
        except Exception as e:
            logger.error(f"Error creating video: {e}")
            return None
    
    def _get_stock_clips(self, category: str, duration: float) -> List[VideoFileClip]:
        """Get stock video clips for category.
        
        Args:
            category: Content category
            duration: Total duration needed
            
        Returns:
            List of video clips
        """
        clips = []
        
        # Try to download from Pexels
        if self.pexels_api_key and self.pexels_api_key != "YOUR_PEXELS_API_KEY":
            pexels_clips = self._download_pexels_videos(category, duration)
            clips.extend(pexels_clips)
        
        # Check local assets
        assets_dir = Path(self.config.get('storage', {}).get('assets_directory', './assets'))
        local_clips = self._get_local_clips(assets_dir, category)
        clips.extend(local_clips)
        
        return clips
    
    def _download_pexels_videos(self, category: str, duration: float) -> List[VideoFileClip]:
        """Download videos from Pexels API.
        
        Args:
            category: Content category
            duration: Total duration needed
            
        Returns:
            List of downloaded video clips
        """
        try:
            # Map category to search query
            search_queries = {
                'global_news': 'news world city',
                'technology': 'technology computer digital',
                'gaming': 'gaming esports controller',
                'celebrity': 'red carpet event celebrity',
                'fashion': 'fashion runway style',
                'sports': 'sports stadium athlete',
                'viral_moments': 'people social media',
                'general': 'abstract motion background'
            }
            
            query = search_queries.get(category, 'abstract background')
            
            # Search Pexels
            url = f"https://api.pexels.com/videos/search"
            headers = {"Authorization": self.pexels_api_key}
            params = {
                "query": query,
                "per_page": 5,
                "orientation": "portrait" if self.format == 'vertical' else "landscape"
            }
            
            response = requests.get(url, headers=headers, params=params, timeout=10)
            
            if response.status_code != 200:
                logger.warning(f"Pexels API error: {response.status_code}")
                return []
            
            data = response.json()
            videos = data.get('videos', [])
            
            if not videos:
                logger.warning(f"No Pexels videos found for: {query}")
                return []
            
            # Download videos
            clips = []
            temp_dir = Path(self.config.get('storage', {}).get('temp_directory', './temp'))
            temp_dir.mkdir(parents=True, exist_ok=True)
            
            for i, video in enumerate(videos[:3]):  # Limit to 3 videos
                try:
                    # Get video file URL (prefer HD)
                    video_files = video.get('video_files', [])
                    video_file = None
                    
                    for vf in video_files:
                        if vf.get('quality') == 'hd':
                            video_file = vf
                            break
                    
                    if not video_file and video_files:
                        video_file = video_files[0]
                    
                    if not video_file:
                        continue
                    
                    video_url = video_file.get('link')
                    
                    # Download video
                    video_path = temp_dir / f"pexels_{category}_{i}.mp4"
                    
                    logger.info(f"Downloading Pexels video {i+1}/3...")
                    video_response = requests.get(video_url, timeout=30)
                    
                    with open(video_path, 'wb') as f:
                        f.write(video_response.content)
                    
                    # Load clip
                    clip = VideoFileClip(str(video_path))
                    clips.append(clip)
                    
                except Exception as e:
                    logger.warning(f"Error downloading Pexels video {i}: {e}")
                    continue
            
            logger.info(f"Downloaded {len(clips)} Pexels videos")
            return clips
            
        except Exception as e:
            logger.error(f"Error fetching Pexels videos: {e}")
            return []
    
    def _get_local_clips(self, assets_dir: Path, category: str) -> List[VideoFileClip]:
        """Get video clips from local assets directory.
        
        Args:
            assets_dir: Assets directory path
            category: Content category
            
        Returns:
            List of local video clips
        """
        clips = []
        
        if not assets_dir.exists():
            return clips
        
        # Look for category-specific clips
        category_dir = assets_dir / 'clips' / category
        if category_dir.exists():
            for video_file in category_dir.glob('*.mp4'):
                try:
                    clip = VideoFileClip(str(video_file))
                    clips.append(clip)
                except Exception as e:
                    logger.warning(f"Error loading local clip {video_file}: {e}")
        
        # Look for general clips
        general_dir = assets_dir / 'clips' / 'general'
        if general_dir.exists() and len(clips) < 3:
            for video_file in list(general_dir.glob('*.mp4'))[:3]:
                try:
                    clip = VideoFileClip(str(video_file))
                    clips.append(clip)
                except Exception as e:
                    logger.warning(f"Error loading general clip {video_file}: {e}")
        
        return clips
    
    def _combine_clips(self, clips: List[VideoFileClip], target_duration: float) -> VideoFileClip:
        """Combine multiple clips into one video.
        
        Args:
            clips: List of video clips
            target_duration: Target total duration
            
        Returns:
            Combined video clip
        """
        if not clips:
            return self._create_color_clip(target_duration)
        
        processed_clips = []
        total_duration = 0
        
        # Process each clip
        for clip in clips:
            # Resize to target size
            resized_clip = self._resize_clip(clip)
            
            # Determine clip duration
            clip_duration = min(resized_clip.duration, target_duration - total_duration)
            
            if clip_duration <= 0:
                break
            
            # Trim clip - MoviePy 2.2.1+ uses subclipped()
            trimmed_clip = resized_clip.subclipped(0, clip_duration)
            processed_clips.append(trimmed_clip)
            
            total_duration += clip_duration
            
            if total_duration >= target_duration:
                break
        
        # If not enough duration, loop clips
        while total_duration < target_duration and processed_clips:
            for clip in processed_clips[:]:
                if total_duration >= target_duration:
                    break
                
                remaining = target_duration - total_duration
                clip_duration = min(clip.duration, remaining)
                
                additional_clip = clip.subclipped(0, clip_duration)
                processed_clips.append(additional_clip)
                total_duration += clip_duration
        
        # Concatenate all clips
        if len(processed_clips) > 1:
            final_video = concatenate_videoclips(processed_clips, method="compose")
        else:
            final_video = processed_clips[0]
        
        return final_video
    
    def _resize_clip(self, clip: VideoFileClip) -> VideoFileClip:
        """Resize clip to target size.
        
        Args:
            clip: Input video clip
            
        Returns:
            Resized video clip
        """
        target_width, target_height = self.target_size
        
        # Calculate scaling
        scale_w = target_width / clip.w
        scale_h = target_height / clip.h
        scale = max(scale_w, scale_h)
        
        # Resize - MoviePy 2.2.1+ uses width/height parameters
        new_width = int(clip.w * scale)
        new_height = int(clip.h * scale)
        
        resized = clip.resized(width=new_width, height=new_height)
        
        # Center crop
        x_center = new_width / 2
        y_center = new_height / 2
        
        cropped = resized.cropped(
            x_center=x_center,
            y_center=y_center,
            width=target_width,
            height=target_height
        )
        
        return cropped
    
    def _create_color_clip(self, duration: float) -> ColorClip:
        """Create a solid color background clip.
        
        Args:
            duration: Clip duration
            
        Returns:
            Color clip
        """
        # Random gradient colors
        colors = [
            (20, 20, 40),      # Dark blue
            (40, 20, 40),      # Dark purple
            (20, 40, 40),      # Dark teal
            (40, 40, 20),      # Dark yellow
            (40, 20, 20),      # Dark red
        ]
        
        color = random.choice(colors)
        
        clip = ColorClip(
            size=self.target_size,
            color=color,
            duration=duration
        )
        
        return clip
    
    def add_text_overlay(self, video: VideoFileClip, text: str, 
                        position: str = 'center') -> VideoFileClip:
        """Add text overlay to video.
        
        Args:
            video: Input video
            text: Text to overlay
            position: Text position
            
        Returns:
            Video with text overlay
        """
        try:
            txt_clip = TextClip(
                text,
                fontsize=70,
                color='white',
                font='Arial-Bold',
                stroke_color='black',
                stroke_width=2
            )
            
            txt_clip = txt_clip.set_position(position).set_duration(video.duration)
            
            video_with_text = CompositeVideoClip([video, txt_clip])
            
            return video_with_text
            
        except Exception as e:
            logger.warning(f"Error adding text overlay: {e}")
            return video

# Made with Bob
