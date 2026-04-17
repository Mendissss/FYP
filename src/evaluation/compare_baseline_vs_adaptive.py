import cv2
import os
from skimage.metrics import structural_similarity as ssim


def calculate_psnr(original, compared):
    """Calculate PSNR."""
    return cv2.PSNR(original, compared)


def calculate_ssim(original, compared):
    """Calculate SSIM using grayscale images."""
    original_gray = cv2.cvtColor(original, cv2.COLOR_BGR2GRAY)
    compared_gray = cv2.cvtColor(compared, cv2.COLOR_BGR2GRAY)
    score, _ = ssim(original_gray, compared_gray, full=True)
    return score


def read_message(file_path):
    """Read original message."""
    with open(file_path, 'r', encoding='utf-8') as file:
        return file.read()


def save_comparison_results(output_path, baseline_psnr, baseline_ssim, adaptive_psnr, adaptive_ssim, payload_chars, payload_bits):
    """Save comparison results to text file."""
    with open(output_path, 'w', encoding='utf-8') as file:
        file.write("Baseline vs Adaptive Comparison Results\n")
        file.write("======================================\n")
        file.write(f"Payload (characters): {payload_chars}\n")
        file.write(f"Payload (bits): {payload_bits}\n\n")

        file.write("Baseline LSB Results\n")
        file.write("--------------------\n")
        file.write(f"PSNR: {baseline_psnr:.4f} dB\n")
        file.write(f"SSIM: {baseline_ssim:.6f}\n\n")

        file.write("Adaptive Method Results\n")
        file.write("-----------------------\n")
        file.write(f"PSNR: {adaptive_psnr:.4f} dB\n")
        file.write(f"SSIM: {adaptive_ssim:.6f}\n\n")

        file.write("Simple Interpretation\n")
        file.write("---------------------\n")
        if adaptive_psnr > baseline_psnr:
            file.write("Adaptive method has higher PSNR than baseline.\n")
        elif adaptive_psnr < baseline_psnr:
            file.write("Baseline has higher PSNR than adaptive method.\n")
        else:
            file.write("Both methods have the same PSNR.\n")

        if adaptive_ssim > baseline_ssim:
            file.write("Adaptive method has higher SSIM than baseline.\n")
        elif adaptive_ssim < baseline_ssim:
            file.write("Baseline has higher SSIM than adaptive method.\n")
        else:
            file.write("Both methods have the same SSIM.\n")


def main():
    original_image_path = os.path.join("data", "cover_images", "img1.png")
    baseline_stego_path = os.path.join("data", "stego_images", "stego_img1.png")
    adaptive_stego_path = os.path.join("data", "stego_images", "adaptive_stego_img1.png")
    secret_file_path = os.path.join("data", "test_messages", "secret1.txt")
    comparison_output_path = os.path.join("results", "metrics", "baseline_vs_adaptive_comparison.txt")

    original_image = cv2.imread(original_image_path)
    baseline_stego = cv2.imread(baseline_stego_path)
    adaptive_stego = cv2.imread(adaptive_stego_path)

    if original_image is None:
        raise FileNotFoundError(f"Could not load original image: {original_image_path}")

    if baseline_stego is None:
        raise FileNotFoundError(f"Could not load baseline stego image: {baseline_stego_path}")

    if adaptive_stego is None:
        raise FileNotFoundError(f"Could not load adaptive stego image: {adaptive_stego_path}")

    secret_message = read_message(secret_file_path)
    payload_chars = len(secret_message)
    payload_bits = payload_chars * 8

    baseline_psnr = calculate_psnr(original_image, baseline_stego)
    baseline_ssim = calculate_ssim(original_image, baseline_stego)

    adaptive_psnr = calculate_psnr(original_image, adaptive_stego)
    adaptive_ssim = calculate_ssim(original_image, adaptive_stego)

    print("Baseline vs Adaptive Comparison Results")
    print("======================================")
    print(f"Payload (characters): {payload_chars}")
    print(f"Payload (bits): {payload_bits}")
    print()
    print("Baseline LSB Results")
    print("--------------------")
    print(f"PSNR: {baseline_psnr:.4f} dB")
    print(f"SSIM: {baseline_ssim:.6f}")
    print()
    print("Adaptive Method Results")
    print("-----------------------")
    print(f"PSNR: {adaptive_psnr:.4f} dB")
    print(f"SSIM: {adaptive_ssim:.6f}")

    save_comparison_results(
        comparison_output_path,
        baseline_psnr,
        baseline_ssim,
        adaptive_psnr,
        adaptive_ssim,
        payload_chars,
        payload_bits
    )

    print(f"\nComparison results saved to: {comparison_output_path}")


if __name__ == "__main__":
    main()