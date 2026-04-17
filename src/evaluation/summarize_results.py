import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt


def save_summary(output_path, image_names, baseline_psnr, adaptive_psnr, extraction_success):
    avg_baseline = sum(baseline_psnr) / len(baseline_psnr)
    avg_adaptive = sum(adaptive_psnr) / len(adaptive_psnr)
    avg_difference = avg_baseline - avg_adaptive
    success_count = sum(1 for value in extraction_success if value)
    total_count = len(extraction_success)

    with open(output_path, "w", encoding="utf-8") as file:
        file.write("Week 12 Result Summary\n")
        file.write("======================\n\n")

        file.write("Per-image results\n")
        file.write("-----------------\n")
        for i in range(len(image_names)):
            file.write(f"Image: {image_names[i]}\n")
            file.write(f"  Baseline PSNR: {baseline_psnr[i]:.4f} dB\n")
            file.write(f"  Adaptive PSNR: {adaptive_psnr[i]:.4f} dB\n")
            file.write(f"  Adaptive extraction success: {extraction_success[i]}\n\n")

        file.write("Overall summary\n")
        file.write("---------------\n")
        file.write(f"Average baseline PSNR: {avg_baseline:.4f} dB\n")
        file.write(f"Average adaptive PSNR: {avg_adaptive:.4f} dB\n")
        file.write(f"Average PSNR difference (baseline - adaptive): {avg_difference:.4f} dB\n")
        file.write(f"Adaptive extraction success count: {success_count}/{total_count}\n\n")

        file.write("Interpretation\n")
        file.write("--------------\n")
        if avg_baseline > avg_adaptive:
            file.write("Baseline method has higher average PSNR than the adaptive method.\n")
        elif avg_baseline < avg_adaptive:
            file.write("Adaptive method has higher average PSNR than the baseline method.\n")
        else:
            file.write("Both methods have the same average PSNR.\n")

        if success_count == total_count:
            file.write("Adaptive extraction succeeded for all tested images.\n")
        else:
            file.write("Adaptive extraction did not succeed for all tested images.\n")


def generate_psnr_graph(output_path, image_names, baseline_psnr, adaptive_psnr):
    plt.figure(figsize=(10, 6))
    x = list(range(len(image_names)))

    plt.plot(x, baseline_psnr, marker='o', label='Baseline PSNR')
    plt.plot(x, adaptive_psnr, marker='s', label='Adaptive PSNR')

    plt.xticks(x, image_names)
    plt.xlabel("Image")
    plt.ylabel("PSNR (dB)")
    plt.title("Baseline vs Adaptive PSNR")
    plt.legend()
    plt.grid(True)
    plt.tight_layout()
    plt.savefig(output_path)
    plt.close()


def generate_extraction_graph(output_path, image_names, extraction_success):
    success_numeric = [1 if value else 0 for value in extraction_success]

    plt.figure(figsize=(10, 6))
    plt.bar(image_names, success_numeric)
    plt.xlabel("Image")
    plt.ylabel("Extraction Success")
    plt.title("Adaptive Extraction Success by Image")
    plt.ylim(0, 1.2)
    plt.grid(axis='y')
    plt.tight_layout()
    plt.savefig(output_path)
    plt.close()


def main():
    image_names = ["img1.png", "img2.png", "img3.png", "img4.png"]
    baseline_psnr = [85.5362, 84.3795, 92.0039, 91.9428]
    adaptive_psnr = [82.9540, 80.5461, 90.1143, 87.8388]
    extraction_success = [True, True, True, True]

    print("Length check:")
    print("image_names:", len(image_names))
    print("baseline_psnr:", len(baseline_psnr))
    print("adaptive_psnr:", len(adaptive_psnr))
    print("extraction_success:", len(extraction_success))

    if not (
        len(image_names) == len(baseline_psnr) == len(adaptive_psnr) == len(extraction_success)
    ):
        raise ValueError("Input lists do not have the same length.")

    summary_output_path = os.path.join("results", "metrics", "week12_result_summary.txt")
    psnr_graph_path = os.path.join("results", "plots", "baseline_vs_adaptive_psnr.png")
    extraction_graph_path = os.path.join("results", "plots", "adaptive_extraction_success.png")

    save_summary(summary_output_path, image_names, baseline_psnr, adaptive_psnr, extraction_success)
    generate_psnr_graph(psnr_graph_path, image_names, baseline_psnr, adaptive_psnr)
    generate_extraction_graph(extraction_graph_path, image_names, extraction_success)

    print("Week 12 summary completed successfully!")
    print(f"Summary saved to: {summary_output_path}")
    print(f"PSNR graph saved to: {psnr_graph_path}")
    print(f"Extraction graph saved to: {extraction_graph_path}")


if __name__ == "__main__":
    main()