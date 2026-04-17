import cv2
import os
import numpy as np
from skimage.metrics import structural_similarity as ssim


# ---------------------------
# Shared helper functions
# ---------------------------

def text_to_binary(text: str) -> str:
    return ''.join(format(ord(char), '08b') for char in text)


def binary_to_text(binary_data: str) -> str:
    chars = [binary_data[i:i+8] for i in range(0, len(binary_data), 8)]
    text = ''
    for char in chars:
        if len(char) == 8:
            text += chr(int(char, 2))
    return text


def int_to_32bit_binary(value: int) -> str:
    return format(value, '032b')


def load_image(image_path: str):
    image = cv2.imread(image_path)
    if image is None:
        raise FileNotFoundError(f"Could not load image: {image_path}")
    return image


def read_secret_message(file_path: str) -> str:
    with open(file_path, 'r', encoding='utf-8') as file:
        return file.read()


def convert_to_grayscale(image):
    return cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)


def detect_edges(gray_image, low_threshold=100, high_threshold=200):
    return cv2.Canny(gray_image, low_threshold, high_threshold).astype(np.float32)


def calculate_local_std(gray_image, kernel_size=5):
    gray_float = gray_image.astype(np.float32)
    mean = cv2.blur(gray_float, (kernel_size, kernel_size))
    mean_sq = cv2.blur(gray_float ** 2, (kernel_size, kernel_size))
    variance = mean_sq - (mean ** 2)
    variance = np.maximum(variance, 0)
    return np.sqrt(variance)


def generate_saliency_map(image):
    saliency = cv2.saliency.StaticSaliencySpectralResidual_create()
    success, saliency_map = saliency.computeSaliency(image)
    if not success:
        raise RuntimeError("Saliency map generation failed.")
    return (saliency_map * 255).astype(np.float32)


def normalize_map(input_map):
    min_val = np.min(input_map)
    max_val = np.max(input_map)

    if max_val - min_val == 0:
        return np.zeros_like(input_map, dtype=np.float32)

    return ((input_map - min_val) / (max_val - min_val)).astype(np.float32)


def create_suitability_map(edge_map, texture_map, saliency_map):
    edge_norm = normalize_map(edge_map)
    texture_norm = normalize_map(texture_map)
    saliency_norm = normalize_map(saliency_map)

    suitability = (0.4 * edge_norm) + (0.4 * texture_norm) - (0.2 * saliency_norm)
    suitability = normalize_map(suitability)
    return suitability


def classify_pixel(score):
    if score >= 0.66:
        return 2
    elif score >= 0.33:
        return 1
    else:
        return 0


def calculate_psnr(original, compared):
    return cv2.PSNR(original, compared)


def calculate_ssim(original, compared):
    original_gray = cv2.cvtColor(original, cv2.COLOR_BGR2GRAY)
    compared_gray = cv2.cvtColor(compared, cv2.COLOR_BGR2GRAY)
    score, _ = ssim(original_gray, compared_gray, full=True)
    return score


# ---------------------------
# Baseline functions
# ---------------------------

def baseline_embed(image, secret_message):
    end_marker = "#####"
    secret_message += end_marker
    binary_message = text_to_binary(secret_message)

    stego_image = image.copy()
    data_index = 0
    data_length = len(binary_message)

    for row in range(stego_image.shape[0]):
        for col in range(stego_image.shape[1]):
            for channel in range(3):
                if data_index < data_length:
                    pixel_value = int(stego_image[row, col, channel])
                    bit = int(binary_message[data_index])
                    stego_image[row, col, channel] = (pixel_value & ~1) | bit
                    data_index += 1
                else:
                    return stego_image

    return stego_image


# ---------------------------
# Adaptive functions
# ---------------------------

def embed_header(stego_image, header_bits):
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
    return stego_image


def embed_adaptive_payload(stego_image, suitability_map, binary_payload, start_skip_bits=32):
    data_index = 0
    data_length = len(binary_payload)
    rows, cols, channels = stego_image.shape
    absolute_channel_index = 0

    for row in range(rows):
        for col in range(cols):
            score = suitability_map[row, col]
            bits_to_embed = classify_pixel(score)

            if bits_to_embed == 0:
                absolute_channel_index += channels
                continue

            for channel in range(channels):
                if absolute_channel_index < start_skip_bits:
                    absolute_channel_index += 1
                    continue

                if data_index >= data_length:
                    return stego_image

                pixel_value = int(stego_image[row, col, channel])

                if bits_to_embed == 2:
                    if data_index + 2 <= data_length:
                        two_bits = binary_payload[data_index:data_index + 2]
                        stego_image[row, col, channel] = (pixel_value & ~0b11) | int(two_bits, 2)
                        data_index += 2
                    else:
                        one_bit = binary_payload[data_index]
                        stego_image[row, col, channel] = (pixel_value & ~1) | int(one_bit)
                        data_index += 1

                elif bits_to_embed == 1:
                    one_bit = binary_payload[data_index]
                    stego_image[row, col, channel] = (pixel_value & ~1) | int(one_bit)
                    data_index += 1

                absolute_channel_index += 1

                if data_index >= data_length:
                    return stego_image

    return stego_image


def extract_header(stego_image, header_length=32):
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

    return header_bits


def extract_adaptive_payload(stego_image, suitability_map, payload_length, start_skip_bits=32):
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
                if absolute_channel_index < start_skip_bits:
                    absolute_channel_index += 1
                    continue

                if len(binary_data) >= payload_length:
                    return binary_data[:payload_length]

                pixel_value = int(stego_image[row, col, channel])

                if bits_to_extract == 2:
                    remaining = payload_length - len(binary_data)
                    if remaining >= 2:
                        binary_data += format(pixel_value & 0b11, '02b')
                    else:
                        binary_data += str(pixel_value & 1)

                elif bits_to_extract == 1:
                    binary_data += str(pixel_value & 1)

                absolute_channel_index += 1

                if len(binary_data) >= payload_length:
                    return binary_data[:payload_length]

    return binary_data[:payload_length]


# ---------------------------
# Main multi-image test
# ---------------------------

def main():
    cover_folder = os.path.join("data", "cover_images")
    secret_file_path = os.path.join("data", "test_messages", "secret1.txt")
    output_report_path = os.path.join("results", "metrics", "multi_image_test_results.txt")

    secret_message = read_secret_message(secret_file_path)
    binary_payload = text_to_binary(secret_message)
    payload_length = len(binary_payload)
    header_bits = int_to_32bit_binary(payload_length)

    image_files = sorted([
        f for f in os.listdir(cover_folder)
        if f.lower().endswith((".png", ".jpg", ".jpeg"))
    ])

    lines = []
    lines.append("Multi-Image Test Results")
    lines.append("========================")
    lines.append(f"Payload characters: {len(secret_message)}")
    lines.append(f"Payload bits: {payload_length}")
    lines.append("")

    for image_name in image_files:
        image_path = os.path.join(cover_folder, image_name)
        original_image = load_image(image_path)

        # Baseline
        baseline_stego = baseline_embed(original_image, secret_message)
        baseline_psnr = calculate_psnr(original_image, baseline_stego)
        baseline_ssim = calculate_ssim(original_image, baseline_stego)

        # Adaptive embed
        gray_image = convert_to_grayscale(original_image)
        edge_map = detect_edges(gray_image)
        texture_map = calculate_local_std(gray_image, kernel_size=5)
        saliency_map = generate_saliency_map(original_image)
        suitability_map = create_suitability_map(edge_map, texture_map, saliency_map)

        adaptive_stego = original_image.copy()
        adaptive_stego = embed_header(adaptive_stego, header_bits)
        adaptive_stego = embed_adaptive_payload(adaptive_stego, suitability_map, binary_payload, start_skip_bits=32)

        adaptive_psnr = calculate_psnr(original_image, adaptive_stego)
        adaptive_ssim = calculate_ssim(original_image, adaptive_stego)

        # Adaptive extract
        extracted_header = extract_header(adaptive_stego, 32)
        extracted_payload_length = int(extracted_header, 2)
        extracted_payload = extract_adaptive_payload(
            adaptive_stego,
            suitability_map,
            extracted_payload_length,
            start_skip_bits=32
        )
        extracted_message = binary_to_text(extracted_payload)
        extraction_success = (extracted_message == secret_message)

        lines.append(f"Image: {image_name}")
        lines.append("------------------------------")
        lines.append(f"Baseline PSNR: {baseline_psnr:.4f} dB")
        lines.append(f"Baseline SSIM: {baseline_ssim:.6f}")
        lines.append(f"Adaptive PSNR: {adaptive_psnr:.4f} dB")
        lines.append(f"Adaptive SSIM: {adaptive_ssim:.6f}")
        lines.append(f"Adaptive extraction success: {extraction_success}")
        lines.append("")

        print(f"Processed: {image_name}")
        print(f"  Baseline PSNR: {baseline_psnr:.4f}")
        print(f"  Adaptive PSNR: {adaptive_psnr:.4f}")
        print(f"  Adaptive extraction success: {extraction_success}")
        print()

    with open(output_report_path, "w", encoding="utf-8") as file:
        file.write("\n".join(lines))

    print(f"Multi-image test completed successfully!")
    print(f"Results saved to: {output_report_path}")


if __name__ == "__main__":
    main()