import boto3
from PIL import Image
import os

s3 = boto3.client('s3')

DEST_BUCKET = 'image-source-bucket-priyanka'

def lambda_handler(event, context):

    source_bucket = event['Records'][0]['s3']['bucket']['name']
    key = event['Records'][0]['s3']['object']['key']

    download_path = '/tmp/' + os.path.basename(key)
    upload_path = '/tmp/resized-' + os.path.basename(key)

    s3.download_file(source_bucket, key, download_path)

    image = Image.open(download_path)
    image.thumbnail((200, 200))
    image.save(upload_path)

    s3.upload_file(
        upload_path,
        DEST_BUCKET,
        'resized-' + os.path.basename(key)
    )

    return {
        'statusCode': 200,
        'body': 'Image resized successfully'
    }