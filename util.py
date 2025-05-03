

import os 

def get_all_images_from_folder(folder_path):
    # Define image file extensions to look for
    image_extensions = ['.jpg', '.jpeg', '.png', '.gif', '.bmp', '.tiff']

    image_paths = []

    for filename in os.listdir(folder_path):
        file_path = os.path.join(folder_path, filename)

        if os.path.isfile(file_path) and any(file_path.lower().endswith(ext) for ext in image_extensions):
            # Normalize to forward slashes
            image_paths.append(file_path.replace("\\", "/"))

    return image_paths
