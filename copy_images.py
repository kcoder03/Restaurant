import os
import shutil
import glob

workspace = '/home/karthik/Restaurants'
artifact_dir = '/home/karthik/.gemini/antigravity/brain/b32c3410-88c1-40be-8c10-998e982ceba6'
images_dir = os.path.join(workspace, 'images')

os.makedirs(images_dir, exist_ok=True)

mappings = {
    'hero_bg_*.png': 'hero.png',
    'about_img_*.png': 'about.png',
    'dish_biryani_*.png': 'biryani.png',
    'dish_parotta_*.png': 'parotta.png',
    'ambiance_1_*.png': 'ambiance.png',
    'dish_morocco_bbq_*.png': 'morocco_bbq.png',
    'dish_squid_masala_*.png': 'squid_masala.png'
}

for pattern, dest_name in mappings.items():
    matches = glob.glob(os.path.join(artifact_dir, pattern))
    if matches:
        source_file = matches[0]
        dest_file = os.path.join(images_dir, dest_name)
        shutil.copy2(source_file, dest_file)
        print(f"Copied {source_file} to {dest_file}")
    else:
        print(f"Warning: No match found for {pattern}")
