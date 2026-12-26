
import numpy as np
import tensorflow as tf
import pytesseract

from tkinter import Tk, filedialog
from tensorflow.keras.models import load_model

from push_notification_4 import send_notification


class Algo:

    def __init__(self):
        self.classes = [
            'Car_Back',
            'Car_Front'
        ]

        # Load model only once
        self.model = load_model("Model/detect_250.h5")

    def cnn_algo(self):

        while True:

            print("\n================================")
            print("     VEHICLE DETECTION SYSTEM")
            print("================================")

            # Select image
            root = Tk()
            root.withdraw()

            filename = filedialog.askopenfilename(
                title="Select Vehicle Image",
                filetypes=[
                    ("Image files", "*.jpg *.jpeg *.png")
                ]
            )

            root.destroy()

            if not filename:
                print("\nNo image selected.")
                print("Exiting Vehicle Detection System.")
                break

            # Preprocess image
            img = tf.keras.utils.load_img(
                filename,
                target_size=(256, 256)
            )

            img_array = tf.keras.utils.img_to_array(img)
            img_array = np.expand_dims(img_array, axis=0)

            # CNN prediction
            predictions = self.model.predict(
                img_array,
                verbose=0
            )

            index = np.argmax(predictions[0])

            predicted_class = self.classes[index]
            confidence = predictions[0][index] * 100

            print("\nPrediction:", predicted_class)
            print(f"Confidence: {confidence:.2f}%")

            # Traffic violation detection
            if predicted_class == 'Car_Back':

                print("\nNo Traffic Violation Detected")

            elif predicted_class == 'Car_Front':

                print("\nTraffic Violation Detected")

                # Tesseract OCR
                print("\nExtracting Number Plate...")

                image = tf.keras.utils.load_img(filename)
                image = tf.keras.utils.img_to_array(image)

                image = tf.cast(image, tf.uint8).numpy()

                extracted_text = pytesseract.image_to_string(
                    image,
                    config='--psm 11'
                )

                extracted_text = extracted_text.strip().upper()

                print("\nExtracted Text:")
                print(extracted_text)

                # Identify vehicle and send notification
                if "BRABUS" in extracted_text:

                    print("\nVehicle 1 Matched")
                    send_notification("BRABUS")

                elif "KL 21 AA 7" in extracted_text:

                    print("\nVehicle 2 Matched")
                    send_notification("KL 21 AA 7")

                else:

                    print("\nVehicle Number Not Matched")
                    print("Notification Not Sent.")

            print("\n================================")
            print("Ready for next vehicle image...")
            print("================================")


if __name__ == "__main__":

    algo = Algo()
    algo.cnn_algo()
