import os

endpoint = os.getenv("VISION_ENDPOINT")
key = os.getenv("VISION_KEY")

if not endpoint or not key:
    print("Azure Vision credentials are not configured.")
    print("OCR practical will run after resource setup.")
else:
    from azure.ai.vision.imageanalysis import ImageAnalysisClient
    from azure.ai.vision.imageanalysis.models import VisualFeatures
    from azure.core.credentials import AzureKeyCredential

    image_path = "sample.jpg"

    if not os.path.exists(image_path):
        print("Please place sample.jpg in the week 11 folder.")
    else:
        client = ImageAnalysisClient(
            endpoint=endpoint,
            credential=AzureKeyCredential(key)
        )

        with open(image_path, "rb") as image:
            image_data = image.read()

        result = client.analyze(
            image_data=image_data,
            visual_features=[VisualFeatures.READ]
        )

        print("EXTRACTED TEXT:")

        if result.read:
            for block in result.read.blocks:
                for line in block.lines:
                    print(line.text)
        else:
            print("No text detected.")