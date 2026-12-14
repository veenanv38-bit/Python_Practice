import boto3;
import base64, json

client = boto3.client("bedrock-runtime", region_name="us-west-2")
body = {
    "taskType": "TEXT_IMAGE",
    "textToImageParams": {
        "text": "A watercolor painting of a robot reading a book in a cozy library"
    },
    "imageGenerationConfig": {
        "numberOfImages": 1,
        "width": 1024,
        "height": 1024,
    },
}
response = client.invoke_model(
    modelId="us.stability.stable-image-core-v1:1",   # paste the ACTIVE ID from step 1
    body=json.dumps(body),
)

result = json.loads(response["body"].read())
image_bytes = base64.b64decode(result["images"][0])
with open("robot.png", "wb") as f:
    f.write(image_bytes)

print("Saved robot.png")