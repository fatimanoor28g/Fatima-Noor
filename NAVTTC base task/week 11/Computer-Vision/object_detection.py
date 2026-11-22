
import os
import sys
from pathlib import Path

from dotenv import load_dotenv
from azure.ai.vision.imageanalysis import ImageAnalysisClient
from azure.ai.vision.imageanalysis.models import VisualFeatures
from azure.core.credentials import AzureKeyCredential
from azure.core.exceptions import HttpResponseError

load_dotenv()

VISION_ENDPOINT = os.getenv("VISION_ENDPOINT")
VISION_KEY = os.getenv("VISION_KEY")


def detect_objects(image_path):

    if not VISION_ENDPOINT or not VISION_KEY:
        print("Azure Vision credentials are not configured.")
        print("Object detection will run after resource setup.")
        return

    image_file = Path(image_path)

    if not image_file.is_file():
        print("Image file not found:", image_file)
        return

    try:
        client = ImageAnalysisClient(
            endpoint=VISION_ENDPOINT,
            credential=AzureKeyCredential(VISION_KEY)
        )

        with open(image_file, "rb") as image:
            image_data = image.read()

        result = client.analyze(
            image_data=image_data,
            visual_features=[VisualFeatures.OBJECTS]
        )

        print("Object Detection Results:")

        if result.objects and result.objects.list:
            for obj in result.objects.list:
                tag = obj.tags[0]
                box = obj.bounding_box

                print("\nObject:", tag.name)
                print("Confidence:", round(tag.confidence, 2))
                print(
                    f"Location: x={box.x}, y={box.y}, "
                    f"width={box.width}, height={box.height}"
                )
        else:
            print("No objects detected.")

        client.close()

    except HttpResponseError as error:
        print("Azure API Error:", error.message)

    except Exception as error:
        print("Error:", error)


if __name__ == "__main__":

    if len(sys.argv) < 2:
        print("Usage: python object_detection.py <image_path>")
    else:
        detect_objects(sys.argv[1])
