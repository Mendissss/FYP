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


def detect_edges(gray_image, low_threshold=100, high_threshold=200):
    """Generate edge map using Canny."""
    edges = cv2.Canny(gray_image, low_threshold, high_threshold).astype(np.float32)
    return edges


def calculate_local_std(gray_image, kernel_size=5):
    """Generate texture map using local standard deviation."""
    gray_float = gray_image.astype(np.float32)

    mean = cv2.blur(gray_float, (kernel_size, kernel_size))
    mean_sq = cv2.blur(gray_float ** 2, (kernel_size, kernel_size))
    variance = mean_sq - (mean ** 2)
    variance = np.maximum(variance, 0)

    std_dev = np.sqrt(variance)
    return std_dev


def generate_saliency_map(image):
    """Generate saliency map using OpenCV spectral residual method."""
    saliency = cv2.saliency.StaticSaliencySpectralResidual_create()
    success, saliency_map = saliency.computeSaliency(image)

    if not success:
        raise RuntimeError("Saliency map generation failed.")

    saliency_map = (saliency_map * 255).astype(np.float32)
    return saliency_map


def normalize_map(input_map):
    """Normalize a map to range 0 to 1."""
    min_val = np.min(input_map)
    max_val = np.max(input_map)

    if max_val - min_val == 0:
        return np.zeros_like(input_map, dtype=np.float32)

    normalized = (input_map - min_val) / (max_val - min_val)
    return normalized.astype(np.float32)


def create_suitability_map(edge_map, texture_map, saliency_map):
    """Create combined suitability score map."""
    edge_norm = normalize_map(edge_map)
    texture_norm = normalize_map(texture_map)
    saliency_norm = normalize_map(saliency_map)

    suitability = (0.4 * edge_norm) + (0.4 * texture_norm) - (0.2 * saliency_norm)

    # Normalize final suitability map again to range 0 to 1
    suitability = normalize_map(suitability)
    return suitability


def classify_suitability(suitability_map):
    """Classify suitability into high, medium, low."""
    high_mask = suitability_map >= 0.66
    medium_mask = (suitability_map >= 0.33) & (suitability_map < 0.66)
    low_mask = suitability_map < 0.33

    high_count = np.count_nonzero(high_mask)
    medium_count = np.count_nonzero(medium_mask)
    low_count = np.count_nonzero(low_mask)

    return high_count, medium_count, low_count


def save_suitability_statistics(output_path, mean_score, max_score, min_score, high_count, medium_count, low_count):
    """Save suitability statistics to a text file."""
    with open(output_path, "w", encoding="utf-8") as file:
        file.write("Region Suitability Analysis Results\n")
        file.write("==================================\n")
        file.write(f"Mean suitability score: {mean_score:.6f}\n")
        file.write(f"Max suitability score: {max_score:.6f}\n")
        file.write(f"Min suitability score: {min_score:.6f}\n")
        file.write(f"High suitability pixels: {high_count}\n")
        file.write(f"Medium suitability pixels: {medium_count}\n")
        file.write(f"Low suitability pixels: {low_count}\n")


def main():
    image_path = os.path.join("data", "cover_images", "img1.png")
    suitability_output_path = os.path.join("results", "screenshots", "img1_suitability_map.png")
    stats_output_path = os.path.join("results", "metrics", "region_suitability.txt")

    image = load_image(image_path)
    gray_image = convert_to_grayscale(image)

    edge_map = detect_edges(gray_image)
    texture_map = calculate_local_std(gray_image, kernel_size=5)
    saliency_map = generate_saliency_map(image)

    suitability_map = create_suitability_map(edge_map, texture_map, saliency_map)

    mean_score = float(np.mean(suitability_map))
    max_score = float(np.max(suitability_map))
    min_score = float(np.min(suitability_map))

    high_count, medium_count, low_count = classify_suitability(suitability_map)

    # Save as visual image
    suitability_visual = (suitability_map * 255).astype(np.uint8)
    cv2.imwrite(suitability_output_path, suitability_visual)

    print("Region suitability analysis completed successfully!")
    print(f"Suitability map saved to: {suitability_output_path}")
    print(f"Mean suitability score: {mean_score:.6f}")
    print(f"Max suitability score: {max_score:.6f}")
    print(f"Min suitability score: {min_score:.6f}")
    print(f"High suitability pixels: {high_count}")
    print(f"Medium suitability pixels: {medium_count}")
    print(f"Low suitability pixels: {low_count}")

    save_suitability_statistics(
        stats_output_path,
        mean_score,
        max_score,
        min_score,
        high_count,
        medium_count,
        low_count
    )

    print(f"Statistics saved to: {stats_output_path}")


if __name__ == "__main__":
    main()