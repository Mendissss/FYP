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
    """Detect edges using Canny edge detector."""
    edges = cv2.Canny(gray_image, low_threshold, high_threshold)
    return edges


def calculate_edge_statistics(edges):
    """Calculate simple edge statistics."""
    total_pixels = edges.shape[0] * edges.shape[1]
    edge_pixels = np.count_nonzero(edges)
    edge_ratio = edge_pixels / total_pixels
    return total_pixels, edge_pixels, edge_ratio


def save_edge_statistics(output_path, total_pixels, edge_pixels, edge_ratio):
    """Save edge statistics to text file."""
    with open(output_path, "w", encoding="utf-8") as file:
        file.write("Edge Analysis Results\n")
        file.write("=====================\n")
        file.write(f"Total pixels: {total_pixels}\n")
        file.write(f"Edge pixels: {edge_pixels}\n")
        file.write(f"Edge ratio: {edge_ratio:.6f}\n")


def main():
    image_path = os.path.join("data", "cover_images", "img1.png")
    edge_output_path = os.path.join("results", "screenshots", "img1_edge_map.png")
    stats_output_path = os.path.join("results", "metrics", "edge_analysis.txt")

    image = load_image(image_path)
    gray_image = convert_to_grayscale(image)
    edges = detect_edges(gray_image)

    total_pixels, edge_pixels, edge_ratio = calculate_edge_statistics(edges)

    cv2.imwrite(edge_output_path, edges)

    print("Edge analysis completed successfully!")
    print(f"Edge map saved to: {edge_output_path}")
    print(f"Total pixels: {total_pixels}")
    print(f"Edge pixels: {edge_pixels}")
    print(f"Edge ratio: {edge_ratio:.6f}")

    save_edge_statistics(stats_output_path, total_pixels, edge_pixels, edge_ratio)
    print(f"Statistics saved to: {stats_output_path}")


if __name__ == "__main__":
    main()