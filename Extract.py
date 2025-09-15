import boto3
import pdfplumber
from io import BytesIO


bucket_name = "dynamodb-storage"
file_key = "Voicetype/voicetype.pdf"

s3 = boto3.client("s3", region_name="ap-south-1")

# READ PDF DIRECTLY FROM S3
response = s3.get_object(Bucket=bucket_name, Key=file_key)
pdf_stream = BytesIO(response['Body'].read())   # in-memory file

# EXTRACT TEXT
extracted_text = ""
with pdfplumber.open(pdf_stream) as pdf:
    for page in pdf.pages:
        text = page.extract_text()
        if text:
            extracted_text += text + "\n"

            

print("\n✅ Extracted Resume Text:\n")