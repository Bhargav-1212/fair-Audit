import firebase_admin
from firebase_admin import credentials
import os

def initialize_firebase():
    if not firebase_admin._apps:
        # Check standard GOOGLE_APPLICATION_CREDENTIALS
        cred_path = os.getenv("GOOGLE_APPLICATION_CREDENTIALS")
        if cred_path and os.path.exists(cred_path):
            cred = credentials.Certificate(cred_path)
            firebase_admin.initialize_app(cred)
        else:
            # Fallback to default if no explicit JSON path provided, will use Application Default Credentials
            try:
                firebase_admin.initialize_app()
            except Exception as e:
                print(f"Warning: Could not initialize firebase admin cleanly: {e}")

initialize_firebase()
