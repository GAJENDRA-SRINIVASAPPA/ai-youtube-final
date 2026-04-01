"""Thumbnail Generator - Creates eye-catching YouTube thumbnails."""
import random
from pathlib import Path
from typing import Dict, Any, Optional, Tuple
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
from loguru import logger


class ThumbnailGenerator:
    """Generates viral YouTube thumbnails."""
    
    # Color schemes for different categories
    COLOR_SCHEMES = {
        'global_news': [(255, 59, 48), (255, 204, 0)],      # Red & Yellow
        'technology': [(0, 122, 255), (88, 86, 214)],       # Blue & Purple
        'gaming': [(255, 45, 85), (255, 149, 0)],           # Pink & Orange
        'celebrity': [(255, 204, 0), (255, 149, 0)],        # Gold & Orange
        'fashion': [(255, 45, 85), (175, 82, 222)],         # Pink & Purple
        'sports': [(52, 199, 89), (0, 122, 255)],           # Green & Blue
        'viral_moments': [(255, 59, 48), (255, 149, 0)],    # Red & Orange
        'general': [(255, 149, 0), (255, 59, 48)]           # Orange & Red
    }
    
    def __init__(self, config: Dict[str, Any]):
        """Initialize thumbnail generator.
        
        Args:
            config: Configuration dictionary
        """
        self.config = config
        self.viral_optimization = config.get('viral_optimization', {})
        self.thumbnail_style = self.viral_optimization.get('thumbnail_style', 'high_contrast')
        
        # Thumbnail dimensions (YouTube standard)
        self.width = 1280
        self.height = 720
        
        logger.info("Thumbnail generator initialized")
    
    def generate_thumbnail(self, topic: Dict[str, Any], title: str, 
                          output_path: str) -> Optional[str]:
        """Generate thumbnail for video.
        
        Args:
            topic: Topic dictionary
            title: Video title
            output_path: Path to save thumbnail
            
        Returns:
            Path to generated thumbnail or None if failed
        """
        try:
            logger.info(f"Generating thumbnail for: {title}")
            
            category = topic.get('category', 'general')
            
            # Create base image
            img = self._create_base_image(category)
            
            # Add text
            img = self._add_text(img, title, category)
            
            # Add effects
            img = self._add_effects(img)
            
            # Ensure output directory exists
            Path(output_path).parent.mkdir(parents=True, exist_ok=True)
            
            # Save thumbnail
            img.save(output_path, 'JPEG', quality=95)
            
            logger.info(f"Thumbnail generated: {output_path}")
            return output_path
            
        except Exception as e:
            logger.error(f"Error generating thumbnail: {e}")
            return None
    
    def _create_base_image(self, category: str) -> Image.Image:
        """Create base thumbnail image with gradient.
        
        Args:
            category: Content category
            
        Returns:
            Base image
        """
        # Get color scheme
        colors = self.COLOR_SCHEMES.get(category, self.COLOR_SCHEMES['general'])
        color1, color2 = colors
        
        # Create gradient
        img = Image.new('RGB', (self.width, self.height))
        draw = ImageDraw.Draw(img)
        
        # Draw gradient
        for y in range(self.height):
            # Calculate color for this row
            ratio = y / self.height
            r = int(color1[0] * (1 - ratio) + color2[0] * ratio)
            g = int(color1[1] * (1 - ratio) + color2[1] * ratio)
            b = int(color1[2] * (1 - ratio) + color2[2] * ratio)
            
            draw.line([(0, y), (self.width, y)], fill=(r, g, b))
        
        # Add noise/texture
        img = self._add_texture(img)
        
        return img
    
    def _add_texture(self, img: Image.Image) -> Image.Image:
        """Add subtle texture to image.
        
        Args:
            img: Input image
            
        Returns:
            Image with texture
        """
        # Create noise layer
        noise = Image.new('RGB', img.size)
        pixels = noise.load()
        
        for i in range(img.width):
            for j in range(img.height):
                # Random noise
                val = random.randint(-20, 20)
                pixels[i, j] = (val, val, val)
        
        # Blend with original
        img = Image.blend(img, noise, 0.05)
        
        return img
    
    def _add_text(self, img: Image.Image, title: str, category: str) -> Image.Image:
        """Add text to thumbnail.
        
        Args:
            img: Base image
            title: Video title
            category: Content category
            
        Returns:
            Image with text
        """
        draw = ImageDraw.Draw(img)
        
        # Extract key words from title (max 3-4 words)
        words = self._extract_key_words(title)
        text = ' '.join(words[:4]).upper()
        
        # Try to load custom font, fallback to default
        try:
            # Try different font sizes
            font_size = 120
            font = ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", font_size)
        except:
            try:
                font = ImageFont.truetype("arial.ttf", 120)
            except:
                font = ImageFont.load_default()
        
        # Calculate text size and position
        bbox = draw.textbbox((0, 0), text, font=font)
        text_width = bbox[2] - bbox[0]
        text_height = bbox[3] - bbox[1]
        
        # Adjust font size if text is too wide
        while text_width > self.width * 0.9 and font_size > 60:
            font_size -= 10
            try:
                font = ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", font_size)
            except:
                try:
                    font = ImageFont.truetype("arial.ttf", font_size)
                except:
                    font = ImageFont.load_default()
            bbox = draw.textbbox((0, 0), text, font=font)
            text_width = bbox[2] - bbox[0]
            text_height = bbox[3] - bbox[1]
        
        # Center text
        x = (self.width - text_width) // 2
        y = (self.height - text_height) // 2
        
        # Draw text shadow (multiple layers for depth)
        shadow_offset = 8
        for offset in range(shadow_offset, 0, -2):
            shadow_color = (0, 0, 0, int(255 * (offset / shadow_offset)))
            draw.text((x + offset, y + offset), text, font=font, fill=(0, 0, 0))
        
        # Draw main text with stroke
        stroke_width = 6
        draw.text((x, y), text, font=font, fill='white', stroke_width=stroke_width, stroke_fill='black')
        
        # Add category badge
        self._add_category_badge(draw, category)
        
        return img
    
    def _extract_key_words(self, title: str) -> list:
        """Extract key words from title.
        
        Args:
            title: Video title
            
        Returns:
            List of key words
        """
        # Remove common words
        stop_words = {'the', 'a', 'an', 'and', 'or', 'but', 'in', 'on', 'at', 'to', 'for', 
                     'of', 'with', 'is', 'are', 'was', 'were', 'this', 'that', 'these', 'those'}
        
        # Split and filter
        words = title.split()
        key_words = [w for w in words if w.lower() not in stop_words and len(w) > 2]
        
        # If no key words, use first words
        if not key_words:
            key_words = words[:4]
        
        return key_words
    
    def _add_category_badge(self, draw: ImageDraw.Draw, category: str) -> None:
        """Add category badge to thumbnail.
        
        Args:
            draw: ImageDraw object
            category: Content category
        """
        # Category labels
        labels = {
            'global_news': 'NEWS',
            'technology': 'TECH',
            'gaming': 'GAMING',
            'celebrity': 'CELEB',
            'fashion': 'FASHION',
            'sports': 'SPORTS',
            'viral_moments': 'VIRAL',
            'general': 'TRENDING'
        }
        
        label = labels.get(category, 'TRENDING')
        
        # Badge position (top right)
        badge_x = self.width - 200
        badge_y = 30
        badge_width = 180
        badge_height = 60
        
        # Draw badge background
        draw.rectangle(
            [(badge_x, badge_y), (badge_x + badge_width, badge_y + badge_height)],
            fill=(0, 0, 0, 200),
            outline='white',
            width=3
        )
        
        # Draw badge text
        try:
            badge_font = ImageFont.truetype("/System/Library/Fonts/Helvetica.ttc", 36)
        except:
            try:
                badge_font = ImageFont.truetype("arial.ttf", 36)
            except:
                badge_font = ImageFont.load_default()
        
        # Center text in badge
        bbox = draw.textbbox((0, 0), label, font=badge_font)
        text_width = bbox[2] - bbox[0]
        text_height = bbox[3] - bbox[1]
        
        text_x = badge_x + (badge_width - text_width) // 2
        text_y = badge_y + (badge_height - text_height) // 2
        
        draw.text((text_x, text_y), label, font=badge_font, fill='white')
    
    def _add_effects(self, img: Image.Image) -> Image.Image:
        """Add visual effects to thumbnail.
        
        Args:
            img: Input image
            
        Returns:
            Image with effects
        """
        # Increase contrast
        enhancer = ImageEnhance.Contrast(img)
        img = enhancer.enhance(1.3)
        
        # Increase saturation
        enhancer = ImageEnhance.Color(img)
        img = enhancer.enhance(1.2)
        
        # Slight sharpening
        img = img.filter(ImageFilter.SHARPEN)
        
        # Add vignette effect
        img = self._add_vignette(img)
        
        return img
    
    def _add_vignette(self, img: Image.Image) -> Image.Image:
        """Add vignette effect to image.
        
        Args:
            img: Input image
            
        Returns:
            Image with vignette
        """
        # Create vignette mask
        mask = Image.new('L', img.size, 0)
        draw = ImageDraw.Draw(mask)
        
        # Draw radial gradient
        center_x, center_y = img.width // 2, img.height // 2
        max_radius = max(img.width, img.height) // 2
        
        for radius in range(max_radius, 0, -5):
            # Calculate opacity
            opacity = int(255 * (radius / max_radius))
            
            # Draw ellipse
            draw.ellipse(
                [(center_x - radius, center_y - radius),
                 (center_x + radius, center_y + radius)],
                fill=opacity
            )
        
        # Apply vignette
        vignette = Image.new('RGB', img.size, (0, 0, 0))
        img = Image.composite(img, vignette, mask)
        
        return img
    
    def create_thumbnail_variants(self, topic: Dict[str, Any], title: str,
                                  output_dir: str, count: int = 3) -> list:
        """Create multiple thumbnail variants.
        
        Args:
            topic: Topic dictionary
            title: Video title
            output_dir: Directory to save thumbnails
            count: Number of variants to create
            
        Returns:
            List of thumbnail paths
        """
        thumbnails = []
        
        Path(output_dir).mkdir(parents=True, exist_ok=True)
        
        for i in range(count):
            output_path = Path(output_dir) / f"thumbnail_variant_{i+1}.jpg"
            thumbnail = self.generate_thumbnail(topic, title, str(output_path))
            
            if thumbnail:
                thumbnails.append(thumbnail)
        
        logger.info(f"Generated {len(thumbnails)} thumbnail variants")
        return thumbnails

# Made with Bob
