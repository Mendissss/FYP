import os


def main():
    output_path = os.path.join("results", "metrics", "chapter4_results_discussion_support.txt")

    payload_characters = 55
    payload_bits = 440

    baseline_single_psnr = 85.5362
    baseline_single_ssim = 1.000000

    adaptive_single_psnr = 82.9540
    adaptive_single_ssim = 1.000000

    image_names = ["img1.png", "img2.png", "img3.png", "img4.png"]
    baseline_psnr = [85.5362, 84.3795, 92.0039, 91.9428]
    adaptive_psnr = [82.9540, 80.5461, 90.1143, 87.8388]
    extraction_success = [True, True, True, True]

    avg_baseline_psnr = sum(baseline_psnr) / len(baseline_psnr)
    avg_adaptive_psnr = sum(adaptive_psnr) / len(adaptive_psnr)
    avg_difference = avg_baseline_psnr - avg_adaptive_psnr
    success_count = sum(1 for x in extraction_success if x)
    total_count = len(extraction_success)

    with open(output_path, "w", encoding="utf-8") as file:
        file.write("Chapter 4 Results and Discussion Support Pack\n")
        file.write("=============================================\n\n")

        file.write("1. Overview of Experimental Evaluation\n")
        file.write("--------------------------------------\n")
        file.write("The prototype was evaluated using both a baseline LSB method and a proposed adaptive region-aware method. ")
        file.write("The evaluation focused on payload capacity, PSNR, SSIM, and message extraction success. ")
        file.write("Testing was conducted first on a single image and later extended to multiple images.\n\n")

        file.write("2. Payload Used in the Experiments\n")
        file.write("----------------------------------\n")
        file.write(f"Payload characters: {payload_characters}\n")
        file.write(f"Payload bits: {payload_bits}\n\n")

        file.write("3. Single-Image Result Summary\n")
        file.write("------------------------------\n")
        file.write("Baseline LSB method:\n")
        file.write(f"  PSNR: {baseline_single_psnr:.4f} dB\n")
        file.write(f"  SSIM: {baseline_single_ssim:.6f}\n\n")

        file.write("Adaptive region-aware method:\n")
        file.write(f"  PSNR: {adaptive_single_psnr:.4f} dB\n")
        file.write(f"  SSIM: {adaptive_single_ssim:.6f}\n\n")

        file.write("Interpretation:\n")
        file.write("The baseline method achieved slightly higher PSNR in the single-image test. ")
        file.write("This is expected because baseline LSB applies lighter and simpler embedding. ")
        file.write("However, the adaptive method still maintained very high structural similarity while introducing content-aware embedding behavior.\n\n")

        file.write("4. Multi-Image Testing Summary\n")
        file.write("------------------------------\n")
        for i in range(len(image_names)):
            file.write(f"{image_names[i]}:\n")
            file.write(f"  Baseline PSNR: {baseline_psnr[i]:.4f} dB\n")
            file.write(f"  Adaptive PSNR: {adaptive_psnr[i]:.4f} dB\n")
            file.write(f"  Adaptive extraction success: {extraction_success[i]}\n\n")

        file.write("5. Average Multi-Image Results\n")
        file.write("------------------------------\n")
        file.write(f"Average baseline PSNR: {avg_baseline_psnr:.4f} dB\n")
        file.write(f"Average adaptive PSNR: {avg_adaptive_psnr:.4f} dB\n")
        file.write(f"Average PSNR difference (baseline - adaptive): {avg_difference:.4f} dB\n")
        file.write(f"Adaptive extraction success count: {success_count}/{total_count}\n\n")

        file.write("6. Discussion of Findings\n")
        file.write("-------------------------\n")
        file.write("The experimental results show that the baseline method generally achieved slightly higher PSNR values than the adaptive method. ")
        file.write("This result is reasonable because the baseline uses a simpler embedding strategy and modifies image data more conservatively. ")
        file.write("By contrast, the proposed adaptive method intentionally varies embedding behavior according to region suitability, ")
        file.write("which can introduce slightly greater local modification in highly suitable regions.\n\n")

        file.write("Even so, the adaptive method successfully recovered the hidden message in the conducted tests and maintained high image quality overall. ")
        file.write("This is significant because the main contribution of the proposed method is not only image quality, ")
        file.write("but also intelligent region-aware embedding guided by edge, texture, and saliency information.\n\n")

        file.write("The results therefore suggest that the adaptive method offers a stronger research contribution than plain LSB, ")
        file.write("even in cases where the baseline method produces slightly better PSNR values. ")
        file.write("The adaptive method is more aligned with the project objective because it introduces content-aware decision-making into the embedding process.\n\n")

        file.write("7. Strength of the Current Results\n")
        file.write("---------------------------------\n")
        file.write("The results provide evidence that:\n")
        file.write("- The baseline method works correctly.\n")
        file.write("- The adaptive method works correctly.\n")
        file.write("- The adaptive method can recover the secret message successfully.\n")
        file.write("- The system operates across multiple cover images.\n")
        file.write("- The proposed method is experimentally defendable as a region-aware prototype.\n\n")

        file.write("8. Limitations of the Current Results\n")
        file.write("------------------------------------\n")
        file.write("The current results are still limited by the following factors:\n")
        file.write("- Only a small number of test images were used.\n")
        file.write("- Evaluation focused mainly on PSNR, SSIM, and extraction success.\n")
        file.write("- The suitability weights were manually chosen.\n")
        file.write("- The current adaptive logic is pixel-based rather than block-based.\n\n")

        file.write("9. Discussion-Oriented Conclusion\n")
        file.write("---------------------------------\n")
        file.write("Overall, the experimental findings support the feasibility of the proposed adaptive region-aware steganography system. ")
        file.write("Although the baseline method produced slightly higher PSNR values in current tests, the adaptive method demonstrated successful embedding, successful extraction, ")
        file.write("and meaningful content-aware behavior. ")
        file.write("These findings provide a solid basis for Chapter 4 discussion and later refinement of the system.\n")

    print("Week 17 Chapter 4 support pack created successfully!")
    print(f"Support pack saved to: {output_path}")


if __name__ == "__main__":
    main()