from PIL import Image, ImageChops, ImageEnhance
import os

def convert_to_ela_image(path, quality):
    """
    Generates an Error Level Analysis (ELA) image.
    1. Saves the image at a specific quality (compression).
    2. Calculates the difference between the original and compressed version.
    3. Enhances the difference so it is visible.
    """
    filename = path
    resaved_filename = 'temp_resaved.jpg'
    ELA_filename = 'temp_ela.jpg'
    
    try:
        im = Image.open(filename).convert('RGB')
        
        im.save(resaved_filename, 'JPEG', quality=quality)
        resaved_im = Image.open(resaved_filename)
        
        ela_im = ImageChops.difference(im, resaved_im)
        
        extrema = ela_im.getextrema()
        max_diff = max([ex[1] for ex in extrema])
        if max_diff == 0:
            max_diff = 1
        scale = 255.0 / max_diff
        
        ela_im = ImageEnhance.Brightness(ela_im).enhance(scale)
        
        return ela_im
        
    except Exception as e:
        print(f"Error converting image: {e}")
        return None