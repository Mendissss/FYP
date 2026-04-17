import os


def main():
    output_path = os.path.join("results", "metrics", "viva_presentation_support_pack.txt")

    with open(output_path, "w", encoding="utf-8") as file:
        file.write("Viva and Presentation Support Pack\n")
        file.write("==================================\n\n")

        file.write("1. Project Title\n")
        file.write("----------------\n")
        file.write("Adaptive Region-Aware Steganography (Content-Aware AI)\n\n")

        file.write("2. Simple Project Explanation\n")
        file.write("-----------------------------\n")
        file.write("This project focuses on improving image steganography by making the embedding process adaptive and region-aware. ")
        file.write("Instead of hiding data uniformly across the whole image, the system first studies the image content using edge, texture, and saliency analysis. ")
        file.write("It then identifies more suitable regions for embedding and applies adaptive LSB embedding based on that suitability.\n\n")

        file.write("3. Problem Being Addressed\n")
        file.write("--------------------------\n")
        file.write("Traditional LSB steganography is simple, but it treats all image regions equally. ")
        file.write("This may not be optimal because some regions are visually sensitive while others are better able to hide small changes. ")
        file.write("The project addresses this limitation by making the embedding process aware of image content.\n\n")

        file.write("4. Why the Topic is Important\n")
        file.write("-----------------------------\n")
        file.write("The topic is important because it introduces intelligent decision-making into image steganography. ")
        file.write("It helps move beyond plain embedding toward more adaptive and context-sensitive hiding of information. ")
        file.write("This gives the project stronger research value than implementing only standard LSB.\n\n")

        file.write("5. Core Idea of the Proposed Method\n")
        file.write("-----------------------------------\n")
        file.write("The proposed method uses three image-content cues:\n")
        file.write("- Edge information\n")
        file.write("- Texture complexity\n")
        file.write("- Saliency information\n\n")
        file.write("These are combined into a region suitability map. ")
        file.write("This map decides where embedding should be stronger, lighter, or skipped.\n\n")

        file.write("6. What Was Implemented\n")
        file.write("-----------------------\n")
        file.write("- Baseline LSB embedding and extraction\n")
        file.write("- Baseline PSNR/SSIM evaluation\n")
        file.write("- Edge analysis module\n")
        file.write("- Texture analysis module\n")
        file.write("- Saliency analysis module\n")
        file.write("- Region suitability mapping\n")
        file.write("- Adaptive embedding module\n")
        file.write("- Adaptive extraction module\n")
        file.write("- Baseline vs adaptive comparison\n")
        file.write("- Multi-image testing\n")
        file.write("- Result summaries and documentation packs\n\n")

        file.write("7. How the Adaptive System Works\n")
        file.write("-------------------------------\n")
        file.write("1. Load the cover image.\n")
        file.write("2. Analyze edge, texture, and saliency.\n")
        file.write("3. Build the region suitability map.\n")
        file.write("4. Convert the secret message into binary.\n")
        file.write("5. Embed a 32-bit payload-length header.\n")
        file.write("6. Embed the payload adaptively using suitability-based rules.\n")
        file.write("7. Save the adaptive stego image.\n")
        file.write("8. During extraction, rebuild the suitability map from the original cover image and recover the payload using the header.\n\n")

        file.write("8. Key Results\n")
        file.write("--------------\n")
        file.write("- The baseline system worked successfully.\n")
        file.write("- The adaptive system worked successfully.\n")
        file.write("- Adaptive extraction successfully recovered the message.\n")
        file.write("- Multi-image testing showed successful adaptive extraction across the tested images.\n")
        file.write("- Baseline PSNR values were slightly higher in current tests, but the adaptive method added region-aware intelligence.\n\n")

        file.write("9. Main Strength of the Project\n")
        file.write("-------------------------------\n")
        file.write("The main strength of the project is that it does not stop at standard LSB. ")
        file.write("Instead, it introduces an adaptive region-aware logic that is directly aligned with the project objective and gives the work a stronger academic contribution.\n\n")

        file.write("10. Current Limitations\n")
        file.write("-----------------------\n")
        file.write("- Limited number of test images.\n")
        file.write("- Manually selected suitability weights.\n")
        file.write("- Pixel-based adaptive logic instead of block-based design.\n")
        file.write("- Evaluation currently focused mainly on PSNR, SSIM, payload, and extraction success.\n\n")

        file.write("11. Future Improvements\n")
        file.write("-----------------------\n")
        file.write("- Test on more images and different payload sizes.\n")
        file.write("- Explore block-based suitability classification.\n")
        file.write("- Tune suitability weights more systematically.\n")
        file.write("- Add more evaluation metrics or detectability analysis.\n\n")

        file.write("12. Likely Viva Questions and Answer Points\n")
        file.write("-------------------------------------------\n")

        file.write("Q1. Why did you choose this topic?\n")
        file.write("A: Because standard steganography methods like basic LSB are simple but not content-aware. ")
        file.write("This project adds intelligent region selection, which gives stronger research value.\n\n")

        file.write("Q2. What is the difference between baseline and proposed method?\n")
        file.write("A: The baseline embeds data uniformly using simple 1-bit LSB. ")
        file.write("The proposed method first analyzes image content and then adapts embedding based on suitability.\n\n")

        file.write("Q3. Why did baseline PSNR come out slightly higher?\n")
        file.write("A: Because the baseline uses a simpler and lighter embedding strategy. ")
        file.write("The adaptive method intentionally changes embedding behavior based on region suitability, so small extra distortion can appear in highly suitable regions.\n\n")

        file.write("Q4. Then why is the adaptive method still valuable?\n")
        file.write("A: Because the main contribution is not only raw PSNR. ")
        file.write("The main contribution is adaptive, content-aware, and region-aware embedding behavior, which is more aligned with the project objective.\n\n")

        file.write("Q5. Why did you use edge, texture, and saliency?\n")
        file.write("A: Because these three cues help represent image structure, complexity, and visual importance. ")
        file.write("Together they provide a practical basis for selecting suitable embedding regions.\n\n")

        file.write("Q6. Why did you add a 32-bit payload header?\n")
        file.write("A: It makes extraction more reliable because the system knows exactly how many bits to recover. ")
        file.write("This is more robust than relying only on an end marker.\n\n")

        file.write("Q7. What can be improved in the future?\n")
        file.write("A: More images, broader testing, better parameter tuning, block-based design, and stronger evaluation metrics.\n\n")

        file.write("13. Final Speaking Summary\n")
        file.write("--------------------------\n")
        file.write("In summary, the project successfully developed both a baseline and an adaptive image steganography system. ")
        file.write("The adaptive system uses edge, texture, and saliency analysis to guide where and how data is embedded. ")
        file.write("Although the baseline method produced slightly higher PSNR values in current tests, the adaptive system achieved successful extraction and demonstrated the intended region-aware behavior, which is the main contribution of the research.\n")

    print("Week 18 viva/presentation support pack created successfully!")
    print(f"Support pack saved to: {output_path}")


if __name__ == "__main__":
    main()