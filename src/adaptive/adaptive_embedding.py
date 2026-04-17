import cv2
import os
import numpy as np


def text_to_binary(text: str) -> str:
    """Convert text into binary string."""
    return ''.join(format(ord(char), '08b') for char in text)


def int_to_32bit_binary(value: int) -> str:
    """Convert integer to 32-bit binary string."""
    return format(value, '032b')


def read_secret_message(file_path: str) -> str:
    """Read secret message from text file."""
    with open(file_path, 'r', encoding='utf-8') as file:
        return file.read()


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
    """Return embedding capacity based on suitability score."""
    if score >= 0.66:
        return 2
    elif score >= 0.33:
        return 1
    else:
        return 0


def embed_header(stego_image, header_bits):
    """
    Embed 32-bit header using simple 1-bit LSB
    into the first pixels/channels in scan order.
    """
    data_index = 0
    rows, cols, channels = stego_image.shape

    for row in range(rows):
        for col in range(cols):
            for channel in range(channels):
                if data_index < len(header_bits):
                    pixel_value = int(stego_image[row, col, channel])
                    bit = int(header_bits[data_index])
                    stego_image[row, col, channel] = (pixel_value & ~1) | bit
                    data_index += 1
                else:
                    return stego_image

    raise ValueError("Could not fully embed 32-bit header.")


def embed_adaptive_payload(stego_image, suitability_map, binary_payload, start_skip_bits=32):
    """
    Embed payload adaptively after skipping first 32 LSB positions
    reserved for the header.
    """
    data_index = 0
    data_length = len(binary_payload)

    high_used = 0
    medium_used = 0
    low_skipped = 0

    rows, cols, channels = stego_image.shape
    absolute_channel_index = 0

    for row in range(rows):
        for col in range(cols):
            score = suitability_map[row, col]
            bits_to_embed = classify_pixel(score)

            if bits_to_embed == 0:
                low_skipped += 1
                absolute_channel_index += channels
                continue

            for channel in range(channels):
                # Skip the first 32 positions used by header
                if absolute_channel_index < start_skip_bits:
                    absolute_channel_index += 1
                    continue

                if data_index >= data_length:
                    return stego_image, high_used, medium_used, low_skipped, data_index

                pixel_value = int(stego_image[row, col, channel])

                if bits_to_embed == 2:
                    if data_index + 2 <= data_length:
                        two_bits = binary_payload[data_index:data_index + 2]
                        new_value = (pixel_value & ~0b11) | int(two_bits, 2)
                        stego_image[row, col, channel] = new_value
                        data_index += 2
                        high_used += 1
                    else:
                        # If only 1 bit remains, store 1 bit safely in LSB
                        one_bit = binary_payload[data_index]
                        new_value = (pixel_value & ~1) | int(one_bit)
                        stego_image[row, col, channel] = new_value
                        data_index += 1
                        medium_used += 1

                elif bits_to_embed == 1:
                    one_bit = binary_payload[data_index]
                    new_value = (pixel_value & ~1) | int(one_bit)
                    stego_image[row, col, channel] = new_value
                    data_index += 1
                    medium_used += 1

                absolute_channel_index += 1

                if data_index >= data_length:
                    return stego_image, high_used, medium_used, low_skipped, data_index

    return stego_image, high_used, medium_used, low_skipped, data_index


def save_embedding_statistics(output_path, payload_bits, embedded_bits, high_used, medium_used, low_skipped):
    """Save adaptive embedding statistics."""
    with open(output_path, "w", encoding="utf-8") as file:
        file.write("Adaptive Embedding Results\n")
        file.write("==========================\n")
        file.write(f"Payload bits: {payload_bits}\n")
        file.write(f"Embedded bits: {embedded_bits}\n")
        file.write(f"High-suitability embedding operations: {high_used}\n")
        file.write(f"Medium-suitability embedding operations: {medium_used}\n")
        file.write(f"Low-suitability skipped pixels: {low_skipped}\n")


def main():
    image_path = os.path.join("data", "cover_images", "img1.png")
    secret_file_path = os.path.join("data", "test_messages", "secret1.txt")
    output_image_path = os.path.join("data", "stego_images", "adaptive_stego_img1.png")
    stats_output_path = os.path.join("results", "metrics", "adaptive_embedding.txt")

    image = load_image(image_path)
    gray_image = convert_to_grayscale(image)

    edge_map = detect_edges(gray_image)
    texture_map = calculate_local_std(gray_image, kernel_size=5)
    saliency_map = generate_saliency_map(image)
    suitability_map = create_suitability_map(edge_map, texture_map, saliency_map)

    secret_message = read_secret_message(secret_file_path)
    binary_payload = text_to_binary(secret_message)

    payload_length = len(binary_payload)
    header_bits = int_to_32bit_binary(payload_length)

    stego_image = image.copy()

    # Step 1: embed 32-bit header
    stego_image = embed_header(stego_image, header_bits)

    # Step 2: embed payload adaptively
    stego_image, high_used, medium_used, low_skipped, embedded_bits = embed_adaptive_payload(
        stego_image, suitability_map, binary_payload, start_skip_bits=32
    )

    if embedded_bits < payload_length:
        raise ValueError("Payload could not be fully embedded. Try a larger image or shorter message.")

    cv2.imwrite(output_image_path, stego_image)

    print("Adaptive embedding completed successfully!")
    print(f"Adaptive stego image saved to: {output_image_path}")
    print(f"Payload bits: {payload_length}")
    print(f"Embedded bits: {embedded_bits}")
    print(f"High-suitability embedding operations: {high_used}")
    print(f"Medium-suitability embedding operations: {medium_used}")
    print(f"Low-suitability skipped pixels: {low_skipped}")

    save_embedding_statistics(
        stats_output_path,
        payload_length,
        embedded_bits,
        high_used,
        medium_used,
        low_skipped
    )

    print(f"Statistics saved to: {stats_output_path}")


if __name__ == "__main__":
    main()