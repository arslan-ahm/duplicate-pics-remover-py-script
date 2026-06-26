import os
import hashlib
from PIL import Image

def deduplicate_images(target_dir):
    # Supported image formats
    valid_extensions = ('.png', '.jpg', '.jpeg', '.bmp', '.webp')
    
    seen_hashes = set()
    unique_images = []
    duplicate_count = 0

    # Step 1: Scan and delete duplicates based on exact pixel data
    print("Scanning directory for duplicate pixels...")
    for filename in os.listdir(target_dir):
        if not filename.lower().endswith(valid_extensions):
            continue
            
        file_path = os.path.join(target_dir, filename)
        
        try:
            with Image.open(file_path) as img:
                # Convert to RGB to ensure identical structure, then get raw pixel bytes
                pixel_bytes = img.convert('RGB').tobytes()
                
                # Generate a unique hash based strictly on the pixel contents
                img_hash = hashlib.md5(pixel_bytes).hexdigest()
                
            if img_hash in seen_hashes:
                # Duplicate found -> delete it immediately
                os.remove(file_path)
                duplicate_count += 1
            else:
                # Unique image found -> remember it
                seen_hashes.add(img_hash)
                unique_images.append(file_path)
                
        except Exception as e:
            print(f"Skipping broken file {filename}: {e}")

    print(f"Removed {duplicate_count} duplicate images.")

    # Step 2: Rename the remaining unique images sequentially
    print("Renaming unique images...")
    for index, old_path in enumerate(unique_images, start=1):
        ext = os.path.splitext(old_path)[1]
        new_name = f"character_{index:03d}{ext}"  # Generates character_001.png, character_002.png...
        new_path = os.path.join(target_dir, new_name)
        
        # Avoid renaming if the file already matches the target name
        if old_path != new_path:
            # If the target name accidentally exists, append a temporary tag
            if os.path.exists(new_path):
                new_path = os.path.join(target_dir, f"temp_{index:03d}{ext}")
            os.rename(old_path, new_path)

    print("Deduplication and renaming complete!")

# Run the algorithm (Replace with your actual folder path)
deduplicate_images("./photo")
