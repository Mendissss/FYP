import cv2
import os
import numpy as np


def load_image(image_path: str):
    """Load image from path."""
    image = cv2.imread(image_path)
    if image is None:
        raise FileNotFoundError(f"Could not load image: {image_path}")
    return image


def convert_to_grayscale(image):
    """Convert BGR image to grayscale."""
    return cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)


def calculate_local_std(gray_image, kernel_size=5):
    """Calculate local standard deviation as a texture measure."""
    gray_float = gray_image.astype(np.float32)

    mean = cv2.blur(gray_float, (kernel_size, kernel_size))
    mean_sq = cv2.blur(gray_float ** 2, (kernel_size, kernel_size))
    variance = mean_sq - (mean ** 2)

    # Avoid negative values from floating point rounding
    variance = np.maximum(variance, 0)

    std_dev = np.sqrt(variance)
    return std_dev


def normalize_texture_map(texture_map):
    """Normalize texture map to 0-255 for saving as image."""
    normalized = cv2.normalize(texture_map, None, 0, 255, cv2.NORM_MINMAX)
    return normalized.astype(np.uint8)


def calculate_texture_statistics(texture_map):
    """Calculate basic texture statistics."""
    mean_texture = float(np.mean(texture_map))
    max_texture = float(np.max(texture_map))
    min_texture = float(np.min(texture_map))
    std_texture = float(np.std(texture_map))
    return mean_texture, max_texture, min_texture, std_texture


def save_texture_statistics(output_path, mean_texture, max_texture, min_texture, std_texture):
    """Save texture statistics to a text file."""
    with open(output_path, "w", encoding="utf-8") as file:
        file.write("Texture Analysis Results\n")
        file.write("========================\n")
        file.write(f"Mean texture: {mean_texture:.6f}\n")
        file.write(f"Max texture: {max_texture:.6f}\n")
        file.write(f"Min texture: {min_texture:.6f}\n")
        file.write(f"Texture standard deviation: {std_texture:.6f}\n")


def main():
    image_path = os.path.join("data", "cover_images", "img1.png")
    texture_output_path = os.path.join("results", "screenshots", "img1_texture_map.png")
    stats_output_path = os.path.join("results", "metrics", "texture_analysis.txt")

    image = load_image(image_path)
    gray_image = convert_to_grayscale(image)
    texture_map = calculate_local_std(gray_image, kernel_size=5)
    texture_map_visual = normalize_texture_map(texture_map)

    mean_texture, max_texture, min_texture, std_texture = calculate_texture_statistics(texture_map)

    cv2.imwrite(texture_output_path, texture_map_visual)

    print("Texture analysis completed successfully!")
    print(f"Texture map saved to: {texture_output_path}")
    print(f"Mean texture: {mean_texture:.6f}")
    print(f"Max texture: {max_texture:.6f}")
    print(f"Min texture: {min_texture:.6f}")
    print(f"Texture standard deviation: {std_texture:.6f}")

    save_texture_statistics(stats_output_path, mean_texture, max_texture, min_texture, std_texture)
    print(f"Statistics saved to: {stats_output_path}")


if __name__ == "__main__":
    main()