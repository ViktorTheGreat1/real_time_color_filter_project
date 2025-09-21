import cv2
import numpy as np

count = 0
redOffset = 0
greenOffset = 0
blueOffset = 0
def apply_color_filter(image, filter_type):

    """Apply the specified color filter to the image."""
    #Create a copy of the image to avoid modifying the original
    filtered_image = image.copy()
    if filter_type == "red_tint":
        #Remove blue and green channels for red tint
        filtered_image[:, :, 1] = 0 #Green channel to 0
        filtered_image[:, :, 0] = 0 #Blue channel to 0
    elif filter_type == "blue_tint":
        #Remove red and green channels for blue tint
        filtered_image[:, :, 2] = 0 #Red channel to 0
        filtered_image[:, :, 1] = 0 #Green channel to 0
    elif filter_type == "green_tint":
        #Remove red and blue channels for green tint
        filtered_image[:, :, 2] = 0 #Red channel to 0
        filtered_image[:, :, 0] = 0 #Blue channel to 0
    elif filter_type == "increase_red":
        #Increase the intensity of the red channel
        filtered_image[:, :, 2] = cv2.add(filtered_image[:, :, 2], redOffset)
    elif filter_type == "decrease_blue":
        #Decrease the intensity of the blue channel
        filtered_image[:, :, 0] = cv2.subtract(filtered_image[:, :, 0], blueOffset)
    elif filter_type == "increase_green":
        #Increase the intensity of the green channel
        filtered_image[:, :, 1] = cv2.add(filtered_image[:, :, 1], greenOffset)
    elif filter_type == "decrease_red":
        #Decrease the intensity of the red channel
        filtered_image[:, :, 2] = cv2.subtract(filtered_image[:, :, 2], redOffset)
    elif filter_type == "original":
        pass
    return filtered_image

#Load the image
image_path = "example.jpg"
image = cv2.imread(image_path)

if image is None:
    print("Error: Image not found!")
else:
    filter_type = "original" #Default filter type

    print("Press the following keys to apply filters:")
    print("r - Red Tint")
    print("b - Blue Tint")
    print("g - Green Tint")
    print("i - Increase Red Intensity")
    print("d - Decrease Blue Intensity")
    print("w - Increase Green Intensity")
    print("s - Decrease Red Intensity")
    print("o - original photo")
    print("z - Save Image")
    print("q - Quit")
    while True:
        if redOffset == 250:
            redOffset = 0
        elif blueOffset == -250:
            blueOffset = 0
        elif greenOffset == 250:
            greenOffset = 0
        #Apply the selected filter
        filtered_image = apply_color_filter(image, filter_type)
        #Display the filtered image
        cv2.imshow("Filtered Image", filtered_image)
        #Wait for key press
        key = cv2.waitKey(0)

        #Map key presses to filters
        if key == ord('r'):
            filter_type = "red_tint"
        elif key == ord('b'):
            filter_type = "blue_tint"
        elif key == ord("g"):
            filter_type = "green_tint"
        elif key == ord('i'):
            redOffset += 50
            filter_type = "increase_red"
        elif key == ord("d"):
            blueOffset -= 50
            filter_type = "decrease_blue"
        elif key == ord('o'):
            filter_type = "original"
        elif key == ord('w'):
            greenOffset += 10
            filter_type = "increase_green"
        elif key == ord('s'):
            redOffset -= 10
            filter_type = "decrease_red"
        elif key == ord('z'):
            count += 1
            cv2.imwrite(r"saved_images"+'/'+f"saved{count}.jpg", filtered_image)
        elif key == ord('q'):
            print("Exiting...")
            break   
        else:

            print("Invalid key! Please us 'r', 'b', 'g', 'i', 'd', or 'q', 'w', 's', 'o', 'z'.")

cv2.destroyAllWindows()
