import cv2
import os

# Path to the test image
image_path = os.path.join("data", "cover_images", "img1.png")

# Read the image
image = cv2.imread(image_path)

if image is None:
    print("Error: Could not load image. Check filename and path.")
else:
    print("Image loaded successfully!")
    print("Image shape:", image.shape)

    output_path = os.path.join("results", "screenshots", "loaded_test_copy.png")
    cv2.imwrite(output_path, image)

    print("Saved a copy to:", output_path)