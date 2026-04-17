import cv2
import os


def text_to_binary(text: str) -> str:
    """Convert text into a binary string."""
    return ''.join(format(ord(char), '08b') for char in text)


def binary_to_text(binary_data: str) -> str:
    """Convert binary string back to text."""
    chars = [binary_data[i:i+8] for i in range(0, len(binary_data), 8)]
    text = ''
    for char in chars:
        if len(char) == 8:
            text += chr(int(char, 2))
    return text


def read_secret_message(file_path: str) -> str:
    """Read the secret message from a text file."""
    with open(file_path, 'r', encoding='utf-8') as file:
        return file.read()


def embed_message_in_image(image_path: str, secret_message: str, output_path: str) -> None:
    """Embed the secret message into the image using 1-bit LSB."""
    image = cv2.imread(image_path)

    if image is None:
        raise FileNotFoundError(f"Could not load image: {image_path}")

    # Add end marker to know when to stop during extraction
    end_marker = "#####"
    secret_message += end_marker

    binary_message = text_to_binary(secret_message)
    data_index = 0
    data_length = len(binary_message)

    # Copy image so original is not modified
    stego_image = image.copy()

    for row in range(stego_image.shape[0]):
        for col in range(stego_image.shape[1]):
            for channel in range(3):  # B, G, R channels
                if data_index < data_length:
                    pixel_value = stego_image[row, col, channel]
                    pixel_value = int(pixel_value)  # Make sure it's a normal int
                    bit = int(binary_message[data_index])

                    # Replace LSB
                    stego_image[row, col, channel] = (pixel_value & ~1) | bit
                    data_index += 1
                else:
                    break

    if data_index < data_length:
        raise ValueError("Message is too large to fit in the selected image.")

    cv2.imwrite(output_path, stego_image)
    print("Message embedded successfully!")
    print("Stego image saved to:", output_path)


def extract_message_from_image(image_path: str) -> str:
    """Extract the hidden message from the stego image."""
    image = cv2.imread(image_path)

    if image is None:
        raise FileNotFoundError(f"Could not load stego image: {image_path}")

    binary_data = ""

    for row in range(image.shape[0]):
        for col in range(image.shape[1]):
            for channel in range(3):
                pixel_value = int(image[row, col, channel])
                binary_data += str(pixel_value & 1)

    extracted_text = binary_to_text(binary_data)

    # Stop at end marker
    end_marker = "#####"
    if end_marker in extracted_text:
        extracted_text = extracted_text.split(end_marker)[0]

    return extracted_text


def save_extracted_message(message: str, output_path: str) -> None:
    """Save extracted message to a text file."""
    with open(output_path, 'w', encoding='utf-8') as file:
        file.write(message)
    print("Extracted message saved to:", output_path)


def main():
    cover_image_path = os.path.join("data", "cover_images", "img1.png")
    secret_file_path = os.path.join("data", "test_messages", "secret1.txt")
    stego_image_path = os.path.join("data", "stego_images", "stego_img1.png")
    extracted_message_path = os.path.join("data", "extracted_messages", "extracted_secret1.txt")

    secret_message = read_secret_message(secret_file_path)
    print("Original secret message:")
    print(secret_message)

    embed_message_in_image(cover_image_path, secret_message, stego_image_path)

    extracted_message = extract_message_from_image(stego_image_path)
    print("\nExtracted message:")
    print(extracted_message)

    save_extracted_message(extracted_message, extracted_message_path)

    if secret_message == extracted_message:
        print("\nSuccess: Extracted message matches the original message.")
    else:
        print("\nWarning: Extracted message does not match the original message.")


if __name__ == "__main__":
    main()