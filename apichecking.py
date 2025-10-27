import os
from google.cloud import vision

# 1. Set the environment variable to point to your key file
# Replace '/path/to/your/keyfile.json' with the actual path
os.environ['GOOGLE_APPLICATION_CREDENTIALS'] = 'abp-mirgated-8f78aa899c88.json'

print("Attempting to initialize Google Cloud Vision client...")

try:
    # 2. Try to create the client object
    # This action authenticates using the file path set above.
    client = vision.ImageAnnotatorClient()
    
    print("\n✅ Success! The service account key is valid and functional.")
    print("   Client initialized with project:", client._project_id)
    
except Exception as e:
    print(f"\n❌ Failure! The credentials are NOT working.")
    print(f"   Error details: {e}")