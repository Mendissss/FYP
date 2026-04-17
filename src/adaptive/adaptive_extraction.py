import cv2
import os
import numpy as np


def binary_to_text(binary_data: str) -> str:
    """Convert binary string back to text."""
    chars = [binary_data[i:i+8] for i in range(0, len(binary_data), 8)]
    text = ''
    for char in chars:
        if len(char) == 8:
            text += chr(int(char, 2))
    return text


def read_original_message(file_path: str) -> str:
    """Read original secret message from file."""
    with open(file_path, 'r', encoding='utf-8') as file:
        return file.read()


def save_extracted_message(message: str, output_path: str) -> None:
    """Save extracted message to file."""
    with open(output_path, 'w', encoding='utf-8') as file:
        file.write(message)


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
    return cv2.Canny(gray_image, low_threshold, high_threshold).astype(np.float32)


def calculate_local_std(gray_image, kernel_size=5):
    """Generate texture map using local standard deviation."""
    gray_float = gray_image.astype(np.float32)
    mean = cv2.blur(gray_float, (kernel_size, kernel_size))
    mean_sq = cv2.blur(gray_float ** 2, (kernel_size, kernel_size))
    variance = mean_sq - (mean ** 2)
    variance = np.maximum(variance, 0)
    return np.sqrt(variance)


def generate_saliency_map(image):
    """Generate saliency map using OpenCV spectral residual method."""
    saliency = cv2.saliency.StaticSaliencySpectralResidual_create()
    success, saliency_map = saliency.computeSaliency(image)
    if not success:
        raise RuntimeError("Saliency map generation failed.")
    return (saliency_map * 255).astype(np.float32)


def normalize_map(input_map):
    """Normalize map to 0-1."""
    min_val = np.min(input_map)
    max_val = np.max(input_map)

    if max_val - min_val == 0:
        return np.zeros_like(input_map, dtype=np.float32)

    return ((input_map - min_val) / (max_val - min_val)).astype(np.float32)


def create_suitability_map(edge_map, texture_map, saliency_map):
    """Combine edge, texture, saliency into one suitability map."""
    edge_norm = normalize_map(edge_map)
    texture_norm = normalize_map(texture_map)
    saliency_norm = normalize_map(saliency_map)

    suitability = (0.4 * edge_norm) + (0.4 * texture_norm) - (0.2 * saliency_norm)
    suitability = normalize_map(suitability)
    return suitability


def classify_pixel(score):
    """Return extraction capacity based on suitability score."""
    if score >= 0.66:
        return 2
    elif score >= 0.33:
        return 1
    else:
        return 0


def extract_header(stego_image, header_length=32):
    """Extract 32-bit payload-length header using simple 1-bit LSB."""
    header_bits = ""
    rows, cols, channels = stego_image.shape
    count = 0

    for row in range(rows):
        for col in range(cols):
            for channel in range(channels):
                if count < header_length:
                    pixel_value = int(stego_image[row, col, channel])
                    header_bits += str(pixel_value & 1)
                    count += 1
                else:
                    return header_bits

    raise ValueError("Could not extract full 32-bit header.")


def extract_adaptive_payload(stego_image, suitability_map, payload_length, start_skip_bits=32):
    """Extract payload adaptively using the known payload length."""
    binary_data = ""
    rows, cols, channels = stego_image.shape
    absolute_channel_index = 0

    for row in range(rows):
        for col in range(cols):
            score = suitability_map[row, col]
            bits_to_extract = classify_pixel(score)

            if bits_to_extract == 0:
                absolute_channel_index += channels
                continue

            for channel in range(channels):
                # Skip first 32 positions used by header
                if absolute_channel_index < start_skip_bits:
                    absolute_channel_index += 1
                    continue

                if len(binary_data) >= payload_length:
                    return binary_data[:payload_length]

                pixel_value = int(stego_image[row, col, channel])

                if bits_to_extract == 2:
                    remaining = payload_length - len(binary_data)
                    if remaining >= 2:
                        two_bits = format(pixel_value & 0b11, '02b')
                        binary_data += two_bits
                    else:
                        # If only 1 bit remains, take only the LSB
                        binary_data += str(pixel_value & 1)

                elif bits_to_extract == 1:
                    one_bit = str(pixel_value & 1)
                    binary_data += one_bit

                absolute_channel_index += 1

                if len(binary_data) >= payload_length:
                    return binary_data[:payload_length]

    return binary_data[:payload_length]


def main():
    cover_image_path = os.path.join("data", "cover_images", "img1.png")
    stego_image_path = os.path.join("data", "stego_images", "adaptive_stego_img1.png")
    original_secret_path = os.path.join("data", "test_messages", "secret1.txt")
    extracted_output_path = os.path.join("data", "extracted_messages", "adaptive_extracted_secret1.txt")

    # Load original cover image to rebuild the same suitability map
    cover_image = load_image(cover_image_path)
    cover_gray = convert_to_grayscale(cover_image)

    # Load adaptive stego image to read embedded bits
    stego_image = load_image(stego_image_path)

    # Rebuild suitability map from original cover image
    edge_map = detect_edges(cover_gray)
    texture_map = calculate_local_std(cover_gray, kernel_size=5)
    saliency_map = generate_saliency_map(cover_image)
    suitability_map = create_suitability_map(edge_map, texture_map, saliency_map)

    # Step 1: extract 32-bit header
    header_bits = extract_header(stego_image, header_length=32)
    payload_length = int(header_bits, 2)

    # Step 2: extract exact payload length
    binary_payload = extract_adaptive_payload(
        stego_image,
        suitability_map,
        payload_length,
        start_skip_bits=32
    )

    extracted_message = binary_to_text(binary_payload)
    original_message = read_original_message(original_secret_path)

    save_extracted_message(extracted_message, extracted_output_path)

    print("Adaptive extraction completed successfully!")
    print(f"Extracted message saved to: {extracted_output_path}")
    print(f"Payload length from header: {payload_length} bits")
    print("\nExtracted message:")
    print(extracted_message)

    if extracted_message == original_message:
        print("\nSuccess: Extracted adaptive message matches the original message.")
    else:
        print("\nWarning: Extracted adaptive message does not match the original message.")


if __name__ == "__main__":
    main()