import cv2
import os
import numpy as np


def load_image(image_path: str):
    """Load image from path."""
    image = cv2.imread(image_path)
    if image is None:
        raise FileNotFoundError(f"Could not load image: {image_path}")
    return image


def generate_saliency_map(image):
    """Generate saliency map using OpenCV spectral residual method."""
    saliency = cv2.saliency.StaticSaliencySpectralResidual_create()
    success, saliency_map = saliency.computeSaliency(image)

    if not success:
        raise RuntimeError("Saliency map generation failed.")

    saliency_map = (saliency_map * 255).astype("uint8")
    return saliency_map


def calculate_saliency_statistics(saliency_map):
    """Calculate basic saliency statistics."""
    mean_saliency = float(np.mean(saliency_map))
    max_saliency = float(np.max(saliency_map))
    min_saliency = float(np.min(saliency_map))
    std_saliency = float(np.std(saliency_map))
    return mean_saliency, max_saliency, min_saliency, std_saliency


def save_saliency_statistics(output_path, mean_saliency, max_saliency, min_saliency, std_saliency):
    """Save saliency statistics to a text file."""
    with open(output_path, "w", encoding="utf-8") as file:
        file.write("Saliency Analysis Results\n")
        file.write("=========================\n")
        file.write(f"Mean saliency: {mean_saliency:.6f}\n")
        file.write(f"Max saliency: {max_saliency:.6f}\n")
        file.write(f"Min saliency: {min_saliency:.6f}\n")
        file.write(f"Saliency standard deviation: {std_saliency:.6f}\n")


def main():
    image_path = os.path.join("data", "cover_images", "img1.png")
    saliency_output_path = os.path.join("results", "screenshots", "img1_saliency_map.png")
    stats_output_path = os.path.join("results", "metrics", "saliency_analysis.txt")

    image = load_image(image_path)
    saliency_map = generate_saliency_map(image)

    mean_saliency, max_saliency, min_saliency, std_saliency = calculate_saliency_statistics(saliency_map)

    cv2.imwrite(saliency_output_path, saliency_map)

    print("Saliency analysis completed successfully!")
    print(f"Saliency map saved to: {saliency_output_path}")
    print(f"Mean saliency: {mean_saliency:.6f}")
    print(f"Max saliency: {max_saliency:.6f}")
    print(f"Min saliency: {min_saliency:.6f}")
    print(f"Saliency standard deviation: {std_saliency:.6f}")

    save_saliency_statistics(stats_output_path, mean_saliency, max_saliency, min_saliency, std_saliency)
    print(f"Statistics saved to: {stats_output_path}")


if __name__ == "__main__":
    main()