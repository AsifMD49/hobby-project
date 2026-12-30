import os
from dotenv import load_dotenv
load_dotenv()
firebase_api_key=os.getenv("FIREBASE_API_KEY")

print(firebase_api_key)