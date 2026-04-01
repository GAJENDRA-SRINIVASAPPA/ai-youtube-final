"""Voice Generator - Converts text to speech for videos."""
import os
from pathlib import Path
from typing import Dict, Any, Optional
from gtts import gTTS
from pydub import AudioSegment
from loguru import logger


class VoiceGenerator:
    """Generates voice audio from text scripts."""
    
    def __init__(self, config: Dict[str, Any]):
        """Initialize voice generator.
        
        Args:
            config: Configuration dictionary
        """
        self.config = config
        self.voice_settings = config.get('voice_settings', {})
        self.provider = self.voice_settings.get('provider', 'gtts')
        self.language = self.voice_settings.get('language', 'en')
        self.speed = self.voice_settings.get('speed', 1.1)
        
        # Check for ElevenLabs
        elevenlabs_config = config.get('elevenlabs', {})
        self.elevenlabs_key = elevenlabs_config.get('api_key')
        self.elevenlabs_voice_id = elevenlabs_config.get('voice_id')
        
        if self.elevenlabs_key and self.elevenlabs_key != "YOUR_ELEVENLABS_KEY":
            try:
                from elevenlabs import generate, set_api_key
                set_api_key(self.elevenlabs_key)
                self.use_elevenlabs = True
                logger.info("ElevenLabs voice generation enabled")
            except ImportError:
                self.use_elevenlabs = False
                logger.warning("ElevenLabs not installed, using gTTS")
        else:
            self.use_elevenlabs = False
            logger.info("Using gTTS for voice generation")
    
    def generate_voice(self, script: str, output_path: str) -> Optional[str]:
        """Generate voice audio from script.
        
        Args:
            script: Text script to convert
            output_path: Path to save audio file
            
        Returns:
            Path to generated audio file or None if failed
        """
        try:
            # Ensure output directory exists
            Path(output_path).parent.mkdir(parents=True, exist_ok=True)
            
            if self.use_elevenlabs:
                return self._generate_elevenlabs(script, output_path)
            else:
                return self._generate_gtts(script, output_path)
                
        except Exception as e:
            logger.error(f"Error generating voice: {e}")
            return None
    
    def _generate_gtts(self, script: str, output_path: str) -> Optional[str]:
        """Generate voice using Google Text-to-Speech (free).
        
        Args:
            script: Text script
            output_path: Output file path
            
        Returns:
            Path to generated audio file
        """
        try:
            # Clean script for TTS
            clean_script = self._clean_script_for_tts(script)
            
            # Generate speech
            tts = gTTS(text=clean_script, lang=self.language, slow=False)
            
            # Save to temporary file
            temp_path = output_path.replace('.mp3', '_temp.mp3')
            tts.save(temp_path)
            
            # Adjust speed if needed
            if self.speed != 1.0:
                audio = AudioSegment.from_mp3(temp_path)
                
                # Change speed
                if self.speed > 1.0:
                    # Speed up
                    audio = audio.speedup(playback_speed=self.speed)
                else:
                    # Slow down
                    audio = audio._spawn(audio.raw_data, overrides={
                        "frame_rate": int(audio.frame_rate * self.speed)
                    })
                
                # Export
                audio.export(output_path, format='mp3')
                
                # Remove temp file
                os.remove(temp_path)
            else:
                # Just rename temp file
                os.rename(temp_path, output_path)
            
            logger.info(f"Generated gTTS voice: {output_path}")
            return output_path
            
        except Exception as e:
            logger.error(f"Error generating gTTS voice: {e}")
            return None
    
    def _generate_elevenlabs(self, script: str, output_path: str) -> Optional[str]:
        """Generate voice using ElevenLabs (premium quality).
        
        Args:
            script: Text script
            output_path: Output file path
            
        Returns:
            Path to generated audio file
        """
        try:
            from elevenlabs import generate
            
            # Clean script
            clean_script = self._clean_script_for_tts(script)
            
            # Generate audio
            audio = generate(
                text=clean_script,
                voice=self.elevenlabs_voice_id,
                model="eleven_monolingual_v1"
            )
            
            # Save audio
            with open(output_path, 'wb') as f:
                f.write(audio)
            
            logger.info(f"Generated ElevenLabs voice: {output_path}")
            return output_path
            
        except Exception as e:
            logger.error(f"Error generating ElevenLabs voice: {e}")
            # Fallback to gTTS
            return self._generate_gtts(script, output_path)
    
    def _clean_script_for_tts(self, script: str) -> str:
        """Clean script for better TTS output.
        
        Args:
            script: Original script
            
        Returns:
            Cleaned script
        """
        # Remove multiple spaces
        script = ' '.join(script.split())
        
        # Replace emphasis markers with pauses
        script = script.replace('...', ',')
        
        # Remove special characters that TTS doesn't handle well
        script = script.replace('#', '')
        script = script.replace('@', '')
        script = script.replace('&', 'and')
        
        # Ensure proper spacing after punctuation
        for punct in ['.', '!', '?', ',']:
            script = script.replace(f'{punct} ', f'{punct} ')
        
        return script.strip()
    
    def get_audio_duration(self, audio_path: str) -> float:
        """Get duration of audio file in seconds.
        
        Args:
            audio_path: Path to audio file
            
        Returns:
            Duration in seconds
        """
        try:
            audio = AudioSegment.from_file(audio_path)
            duration = len(audio) / 1000.0  # Convert ms to seconds
            return duration
        except Exception as e:
            logger.error(f"Error getting audio duration: {e}")
            return 0.0
    
    def adjust_audio_speed(self, audio_path: str, target_duration: float, 
                          output_path: str = None) -> Optional[str]:
        """Adjust audio speed to match target duration.
        
        Args:
            audio_path: Path to input audio
            target_duration: Target duration in seconds
            output_path: Path to save adjusted audio (optional)
            
        Returns:
            Path to adjusted audio file
        """
        try:
            if output_path is None:
                output_path = audio_path.replace('.mp3', '_adjusted.mp3')
            
            audio = AudioSegment.from_file(audio_path)
            current_duration = len(audio) / 1000.0
            
            # Calculate required speed
            speed_factor = current_duration / target_duration
            
            # Limit speed adjustment to reasonable range
            speed_factor = max(0.8, min(speed_factor, 1.5))
            
            if abs(speed_factor - 1.0) < 0.05:
                # No adjustment needed
                return audio_path
            
            # Adjust speed
            if speed_factor > 1.0:
                adjusted_audio = audio.speedup(playback_speed=speed_factor)
            else:
                adjusted_audio = audio._spawn(audio.raw_data, overrides={
                    "frame_rate": int(audio.frame_rate * speed_factor)
                })
            
            # Export
            adjusted_audio.export(output_path, format='mp3')
            
            logger.info(f"Adjusted audio speed by {speed_factor:.2f}x")
            return output_path
            
        except Exception as e:
            logger.error(f"Error adjusting audio speed: {e}")
            return audio_path
    
    def add_background_music(self, voice_path: str, music_path: str, 
                            output_path: str, music_volume: float = 0.2) -> Optional[str]:
        """Add background music to voice audio.
        
        Args:
            voice_path: Path to voice audio
            music_path: Path to background music
            output_path: Path to save mixed audio
            music_volume: Volume of background music (0.0-1.0)
            
        Returns:
            Path to mixed audio file
        """
        try:
            # Load audio files
            voice = AudioSegment.from_file(voice_path)
            music = AudioSegment.from_file(music_path)
            
            # Adjust music volume
            music = music - (20 * (1 - music_volume))  # Reduce volume
            
            # Loop music if needed
            if len(music) < len(voice):
                loops_needed = (len(voice) // len(music)) + 1
                music = music * loops_needed
            
            # Trim music to voice length
            music = music[:len(voice)]
            
            # Mix audio
            mixed = voice.overlay(music)
            
            # Export
            mixed.export(output_path, format='mp3')
            
            logger.info(f"Added background music: {output_path}")
            return output_path
            
        except Exception as e:
            logger.error(f"Error adding background music: {e}")
            return voice_path
    
    def normalize_audio(self, audio_path: str, output_path: str = None) -> Optional[str]:
        """Normalize audio levels.
        
        Args:
            audio_path: Path to input audio
            output_path: Path to save normalized audio (optional)
            
        Returns:
            Path to normalized audio file
        """
        try:
            if output_path is None:
                output_path = audio_path.replace('.mp3', '_normalized.mp3')
            
            audio = AudioSegment.from_file(audio_path)
            
            # Normalize to -20 dBFS
            change_in_dBFS = -20.0 - audio.dBFS
            normalized_audio = audio.apply_gain(change_in_dBFS)
            
            # Export
            normalized_audio.export(output_path, format='mp3')
            
            logger.info(f"Normalized audio: {output_path}")
            return output_path
            
        except Exception as e:
            logger.error(f"Error normalizing audio: {e}")
            return audio_path

# Made with Bob
