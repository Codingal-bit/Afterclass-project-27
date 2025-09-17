import requests
from PIL import Image
from io import BytesIO
HF_API_KEY = ""
def generate_inpainting_image(prompt, image_path, mask_path):
    API_URL = "https://api-inference.huggingface.co/models/stabilityai/stable-diffusion-inpainting"
    headers = {"Authorization": f"Bearer {HF_API_KEY}"}
    with open(image_path, "rb") as img_file:
        image_data = img_file.read()
    with open(mask_path, "rb") as mask_file:
        mask_data = mask_file.read()
    payload = {"inputs": prompt}
    files = {
        "image": ("image.png", image_data, "image/png"),
        "mask": ("mask.png", mask_data, "image/png")
    }
    response = requests.post(API_URL, headers=headers, data=payload, files=files)
    if response.status_code == 200:
        inpainted_image = Image.open(BytesIO(response.content))
        return inpainted_image
    else:
        raise Exception(f"Request failed with status code {response.status_code}: {response.text}")
def main():
    print("Welcome to the Inpainting and Restoration Challenge!")
    print("This activity allows you to restore ot transform parts of an existing image.")
    print("Provide a base image, a mask indicating the areas to modify, and a text prompt describing the the desired change")
    print("Type 'exit' at any prompt to quit")
    while True:
        prompt = input("Enter a description for the painting (or 'exit' to quit):\n")
        if prompt.lower() == "exit":
            print("Goodbye!")
            break
        image_path = input("Enter the path to the base image (eg., base_image.png)\n")
        if image_path.lower() == 'exit':
            break
        mask_path = input("Enter the path to the mask image (eg., mask_image.png)\n")
        if mask_path.lower() == "exit":
            break
        try:
            print("\nProcessing inpainting...")
            result_image = generate_inpainting_image(prompt, image_path, mask_path)
            result_image.show()
            save_option = input("Do you want to save the inpainted image? (yes/no): ").strip().lower()
            if save_option == "yes":
                file_name = input("Enter the name for the image file (without extension): ").strip()
                result_image.save(f"{file_name}.png")
                print(f"Image saved as {file_name}.png\n")
            print("-" * 80 + "\n")
        except Exception as e:
            print(f"An error occured: {e}\n")
if __name__ == "__main__":
    main()