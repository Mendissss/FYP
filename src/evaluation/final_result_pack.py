import os


def main():
    output_path = os.path.join("results", "metrics", "final_experimental_result_pack.txt")

    # Core known results from your completed weeks
    payload_characters = 55
    payload_bits = 440

    baseline_single_psnr = 85.5362
    baseline_single_ssim = 1.000000

    adaptive_single_psnr = 82.9540
    adaptive_single_ssim = 1.000000

    multi_image_names = ["img1.png", "img2.png", "img3.png", "img4.png"]
    multi_baseline_psnr = [85.5362, 84.3795, 92.0039, 91.9428]
    multi_adaptive_psnr = [82.9540, 80.5461, 90.1143, 87.8388]
    multi_extraction_success = [True, True, True, True]

    avg_baseline_psnr = sum(multi_baseline_psnr) / len(multi_baseline_psnr)
    avg_adaptive_psnr = sum(multi_adaptive_psnr) / len(multi_adaptive_psnr)
    avg_difference = avg_baseline_psnr - avg_adaptive_psnr
    success_count = sum(1 for x in multi_extraction_success if x)
    total_count = len(multi_extraction_success)

    with open(output_path, "w", encoding="utf-8") as file:
        file.write("Final Experimental Result Pack\n")
        file.write("==============================\n\n")

        file.write("1. Project Result Overview\n")
        file.write("--------------------------\n")
        file.write("This result pack summarizes the development and testing outcomes of the project ")
        file.write("'Adaptive Region-Aware Steganography (Content-Aware AI)'. ")
        file.write("The system includes both a baseline LSB method and a proposed adaptive region-aware method.\n\n")

        file.write("2. Payload Information\n")
        file.write("----------------------\n")
        file.write(f"Payload (characters): {payload_characters}\n")
        file.write(f"Payload (bits): {payload_bits}\n\n")

        file.write("3. Single-Image Comparison Summary\n")
        file.write("----------------------------------\n")
        file.write("Baseline LSB:\n")
        file.write(f"  PSNR: {baseline_single_psnr:.4f} dB\n")
        file.write(f"  SSIM: {baseline_single_ssim:.6f}\n\n")

        file.write("Adaptive Method:\n")
        file.write(f"  PSNR: {adaptive_single_psnr:.4f} dB\n")
        file.write(f"  SSIM: {adaptive_single_ssim:.6f}\n\n")

        file.write("4. Multi-Image Testing Summary\n")
        file.write("------------------------------\n")
        for i in range(len(multi_image_names)):
            file.write(f"{multi_image_names[i]}:\n")
            file.write(f"  Baseline PSNR: {multi_baseline_psnr[i]:.4f} dB\n")
            file.write(f"  Adaptive PSNR: {multi_adaptive_psnr[i]:.4f} dB\n")
            file.write(f"  Adaptive extraction success: {multi_extraction_success[i]}\n\n")

        file.write("5. Average Results\n")
        file.write("------------------\n")
        file.write(f"Average baseline PSNR: {avg_baseline_psnr:.4f} dB\n")
        file.write(f"Average adaptive PSNR: {avg_adaptive_psnr:.4f} dB\n")
        file.write(f"Average PSNR difference (baseline - adaptive): {avg_difference:.4f} dB\n")
        file.write(f"Adaptive extraction success count: {success_count}/{total_count}\n\n")

        file.write("6. Interpretation of Results\n")
        file.write("----------------------------\n")
        file.write("The baseline method achieved slightly higher PSNR values in the current tests, which is expected ")
        file.write("because it uses simpler and lighter embedding. ")
        file.write("However, the proposed adaptive method successfully embedded and extracted the hidden message while ")
        file.write("introducing content-aware and region-aware behavior through edge, texture, and saliency analysis. ")
        file.write("This makes the adaptive method more aligned with the research objective even when the baseline method ")
        file.write("shows slightly higher image-quality values in some cases.\n\n")

        file.write("7. Key Supporting Result Files\n")
        file.write("------------------------------\n")
        file.write("results\\metrics\\baseline_evaluation.txt\n")
        file.write("results\\metrics\\adaptive_embedding.txt\n")
        file.write("results\\metrics\\baseline_vs_adaptive_comparison.txt\n")
        file.write("results\\metrics\\multi_image_test_results.txt\n")
        file.write("results\\metrics\\week12_result_summary.txt\n")
        file.write("results\\plots\\baseline_vs_adaptive_psnr.png\n")
        file.write("results\\plots\\adaptive_extraction_success.png\n")
        file.write("results\\screenshots\\img1_edge_map.png\n")
        file.write("results\\screenshots\\img1_texture_map.png\n")
        file.write("results\\screenshots\\img1_saliency_map.png\n")
        file.write("results\\screenshots\\img1_suitability_map.png\n\n")

        file.write("8. Conclusion\n")
        file.write("-------------\n")
        file.write("The experimental results confirm that the proposed adaptive region-aware steganography system is operational, ")
        file.write("able to recover the hidden message correctly, and capable of using content-based region selection for embedding. ")
        file.write("This provides a strong prototype foundation for further refinement, broader testing, and final report discussion.\n")

    print("Week 13 final result pack created successfully!")
    print(f"Result pack saved to: {output_path}")


if __name__ == "__main__":
    main()