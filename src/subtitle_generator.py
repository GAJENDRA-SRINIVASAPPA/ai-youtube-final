"""Subtitle Generator - Creates and adds subtitles to videos."""
import os
import json
from pathlib import Path
from typing import Dict, Any, List, Optional, Tuple
try:
    from moviepy.editor import VideoFileClip, TextClip, CompositeVideoClip
except ImportError:
    from moviepy import VideoFileClip, TextClip, CompositeVideoClip
from loguru import logger
import re


class SubtitleGenerator:
    """Generates and adds subtitles to videos."""
    
    def __init__(self, config: Dict[str, Any]):
        """Initialize subtitle generator.
        
        Args:
            config: Configuration dictionary
        """
        self.config = config
        self.subtitle_settings = config.get('subtitle_settings', {})
        self.enabled = self.subtitle_settings.get('enabled', True)
        self.font_size = self.subtitle_settings.get('font_size', 60)
        self.font_color = self.subtitle_settings.get('font_color', 'white')
        self.background = self.subtitle_settings.get('background', True)
        self.position = self.subtitle_settings.get('position', 'center')
        
        # Try to import whisper for advanced transcription
        try:
            import whisper
            self.whisper_model = whisper.load_model("base")
            self.use_whisper = True
            logger.info("Whisper model loaded for subtitle generation")
        except (ImportError, AttributeError) as e:
            self.whisper_model = None
            self.use_whisper = False
            logger.warning(f"Whisper not available ({e}), using script-based subtitles")
    
    def add_subtitles(self, video_path: str, script: str, output_path: str) -> Optional[str]:
        """Add subtitles to video.
        
        Args:
            video_path: Path to input video
            script: Text script for subtitles
            output_path: Path to save output video
            
        Returns:
            Path to video with subtitles or None if failed
        """
        if not self.enabled:
            logger.info("Subtitles disabled, skipping")
            return video_path
        
        try:
            logger.info("Adding subtitles to video...")
            
            # Load video
            video = VideoFileClip(video_path)
            
            # Generate subtitle segments
            if self.use_whisper:
                segments = self._transcribe_with_whisper(video_path)
            else:
                segments = self._generate_segments_from_script(script, video.duration)
            
            # Create subtitle clips
            subtitle_clips = self._create_subtitle_clips(segments, video.size)
            
            # Composite video with subtitles
            final_video = CompositeVideoClip([video] + subtitle_clips)
            
            # Ensure output directory exists
            Path(output_path).parent.mkdir(parents=True, exist_ok=True)
            
            # Export
            final_video.write_videofile(
                output_path,
                codec='libx264',
                audio_codec='aac',
                fps=video.fps,
                preset='medium',
                threads=4,
                logger=None
            )
            
            # Cleanup
            video.close()
            final_video.close()
            
            logger.info(f"Subtitles added successfully: {output_path}")
            return output_path
            
        except Exception as e:
            logger.error(f"Error adding subtitles: {e}")
            return video_path
    
    def _transcribe_with_whisper(self, audio_path: str) -> List[Dict[str, Any]]:
        """Transcribe audio using Whisper.
        
        Args:
            audio_path: Path to audio/video file
            
        Returns:
            List of subtitle segments
        """
        try:
            result = self.whisper_model.transcribe(audio_path)
            
            segments = []
            for segment in result['segments']:
                segments.append({
                    'start': segment['start'],
                    'end': segment['end'],
                    'text': segment['text'].strip()
                })
            
            logger.info(f"Transcribed {len(segments)} segments with Whisper")
            return segments
            
        except Exception as e:
            logger.error(f"Error transcribing with Whisper: {e}")
            return []
    
    def _generate_segments_from_script(self, script: str, duration: float) -> List[Dict[str, Any]]:
        """Generate subtitle segments from script.
        
        Args:
            script: Text script
            duration: Video duration in seconds
            
        Returns:
            List of subtitle segments
        """
        # Split script into sentences
        sentences = self._split_into_sentences(script)
        
        if not sentences:
            return []
        
        # Calculate timing for each sentence
        time_per_sentence = duration / len(sentences)
        
        segments = []
        current_time = 0
        
        for sentence in sentences:
            # Adjust duration based on sentence length
            words = len(sentence.split())
            sentence_duration = min(time_per_sentence * 1.2, duration - current_time)
            
            if sentence_duration <= 0:
                break
            
            segments.append({
                'start': current_time,
                'end': current_time + sentence_duration,
                'text': sentence
            })
            
            current_time += sentence_duration
        
        logger.info(f"Generated {len(segments)} subtitle segments from script")
        return segments
    
    def _split_into_sentences(self, text: str) -> List[str]:
        """Split text into sentences.
        
        Args:
            text: Input text
            
        Returns:
            List of sentences
        """
        # Split on sentence endings
        sentences = re.split(r'[.!?]+', text)
        
        # Clean and filter
        sentences = [s.strip() for s in sentences if s.strip()]
        
        # Break long sentences into chunks
        max_words = 8
        final_sentences = []
        
        for sentence in sentences:
            words = sentence.split()
            
            if len(words) <= max_words:
                final_sentences.append(sentence)
            else:
                # Break into chunks
                for i in range(0, len(words), max_words):
                    chunk = ' '.join(words[i:i+max_words])
                    final_sentences.append(chunk)
        
        return final_sentences
    
    def _create_subtitle_clips(self, segments: List[Dict[str, Any]], 
                              video_size: Tuple[int, int]) -> List[TextClip]:
        """Create subtitle text clips.
        
        Args:
            segments: List of subtitle segments
            video_size: Video dimensions (width, height)
            
        Returns:
            List of text clips
        """
        subtitle_clips = []
        
        for segment in segments:
            try:
                text = segment['text']
                start = segment['start']
                end = segment['end']
                duration = end - start
                
                if duration <= 0:
                    continue
                
                # Create text clip
                txt_clip = TextClip(
                    text,
                    fontsize=self.font_size,
                    color=self.font_color,
                    font='Arial-Bold',
                    stroke_color='black',
                    stroke_width=3,
                    method='caption',
                    size=(video_size[0] * 0.9, None),
                    align='center'
                )
                
                # Add background if enabled
                if self.background:
                    txt_clip = txt_clip.on_color(
                        size=(txt_clip.w + 20, txt_clip.h + 20),
                        color=(0, 0, 0),
                        col_opacity=0.6
                    )
                
                # Set position
                if self.position == 'center':
                    txt_clip = txt_clip.set_position('center')
                elif self.position == 'bottom':
                    txt_clip = txt_clip.set_position(('center', video_size[1] * 0.8))
                elif self.position == 'top':
                    txt_clip = txt_clip.set_position(('center', video_size[1] * 0.1))
                
                # Set timing
                txt_clip = txt_clip.set_start(start).set_duration(duration)
                
                subtitle_clips.append(txt_clip)
                
            except Exception as e:
                logger.warning(f"Error creating subtitle clip: {e}")
                continue
        
        return subtitle_clips
    
    def export_srt(self, segments: List[Dict[str, Any]], output_path: str) -> Optional[str]:
        """Export subtitles as SRT file.
        
        Args:
            segments: List of subtitle segments
            output_path: Path to save SRT file
            
        Returns:
            Path to SRT file or None if failed
        """
        try:
            with open(output_path, 'w', encoding='utf-8') as f:
                for i, segment in enumerate(segments, 1):
                    start = self._format_timestamp(segment['start'])
                    end = self._format_timestamp(segment['end'])
                    text = segment['text']
                    
                    f.write(f"{i}\n")
                    f.write(f"{start} --> {end}\n")
                    f.write(f"{text}\n\n")
            
            logger.info(f"Exported SRT file: {output_path}")
            return output_path
            
        except Exception as e:
            logger.error(f"Error exporting SRT: {e}")
            return None
    
    def _format_timestamp(self, seconds: float) -> str:
        """Format timestamp for SRT format.
        
        Args:
            seconds: Time in seconds
            
        Returns:
            Formatted timestamp (HH:MM:SS,mmm)
        """
        hours = int(seconds // 3600)
        minutes = int((seconds % 3600) // 60)
        secs = int(seconds % 60)
        millis = int((seconds % 1) * 1000)
        
        return f"{hours:02d}:{minutes:02d}:{secs:02d},{millis:03d}"
    
    def generate_word_by_word_subtitles(self, script: str, duration: float) -> List[Dict[str, Any]]:
        """Generate word-by-word subtitles (TikTok style).
        
        Args:
            script: Text script
            duration: Video duration
            
        Returns:
            List of word-level segments
        """
        words = script.split()
        
        if not words:
            return []
        
        time_per_word = duration / len(words)
        
        segments = []
        current_time = 0
        
        for word in words:
            segments.append({
                'start': current_time,
                'end': current_time + time_per_word,
                'text': word
            })
            current_time += time_per_word
        
        return segments

# Made with Bob
