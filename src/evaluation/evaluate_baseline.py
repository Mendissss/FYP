import cv2
import os
from skimage.metrics import structural_similarity as ssim


def calculate_psnr(original, stego):
    """Calculate PSNR between original and stego image."""
    return cv2.PSNR(original, stego)


def calculate_ssim(original, stego):
    """Calculate SSIM between original and stego image."""
    # Convert both images to grayscale for SSIM calculation
    original_gray = cv2.cvtColor(original, cv2.COLOR_BGR2GRAY)
    stego_gray = cv2.cvtColor(stego, cv2.COLOR_BGR2GRAY)
    score, _ = ssim(original_gray, stego_gray, full=True)
    return score


def calculate_payload(message):
    """Calculate payload size in characters and bits."""
    char_count = len(message)
    bit_count = char_count * 8
    return char_count, bit_count


def read_secret_message(file_path):
    """Read original secret message from file."""
    with open(file_path, 'r', encoding='utf-8') as file:
        return file.read()


def save_results(output_path, psnr_value, ssim_value, char_count, bit_count):
    """Save evaluation results to a text file."""
    with open(output_path, 'w', encoding='utf-8') as file:
        file.write("Baseline LSB Evaluation Results\n")
        file.write("===============================\n")
        file.write(f"PSNR: {psnr_value:.4f} dB\n")
        file.write(f"SSIM: {ssim_value:.6f}\n")
        file.write(f"Payload (characters): {char_count}\n")
        file.write(f"Payload (bits): {bit_count}\n")


def main():
    original_image_path = os.path.join("data", "cover_images", "img1.png")
    stego_image_path = os.path.join("data", "stego_images", "stego_img1.png")
    secret_file_path = os.path.join("data", "test_messages", "secret1.txt")
    results_output_path = os.path.join("results", "metrics", "baseline_evaluation.txt")

    original_image = cv2.imread(original_image_path)
    stego_image = cv2.imread(stego_image_path)

    if original_image is None:
        raise FileNotFoundError(f"Could not load original image: {original_image_path}")

    if stego_image is None:
        raise FileNotFoundError(f"Could not load stego image: {stego_image_path}")

    secret_message = read_secret_message(secret_file_path)

    psnr_value = calculate_psnr(original_image, stego_image)
    ssim_value = calculate_ssim(original_image, stego_image)
    char_count, bit_count = calculate_payload(secret_message)

    print("Baseline LSB Evaluation Results")
    print("===============================")
    print(f"PSNR: {psnr_value:.4f} dB")
    print(f"SSIM: {ssim_value:.6f}")
    print(f"Payload (characters): {char_count}")
    print(f"Payload (bits): {bit_count}")

    save_results(results_output_path, psnr_value, ssim_value, char_count, bit_count)
    print(f"\nResults saved to: {results_output_path}")


if __name__ == "__main__":
    main()