import firebase_admin
from firebase_admin import credentials, firestore
from datetime import datetime

def test_firestore_connection(credentials_path):
    """Test connection to Firestore and display facility data."""
    
    try:
        # Initialize Firebase
        if not firebase_admin._apps:
            cred = credentials.Certificate(credentials_path)
            firebase_admin.initialize_app(cred)
        
        db = firestore.client()
        print("✅ Successfully connected to Firestore!")
        print("-" * 80)
        
        # Get all facilities
        facilities = db.collection('facilities_final').stream()
        
        facility_list = []
        for doc in facilities:
            facility_list.append((doc.id, doc.to_dict()))
        
        if not facility_list:
            print("❌ No facilities found in the database.")
            return
        
        print(f"✅ Found {len(facility_list)} facilities in Firestore\n")
        
        # Display each facility
        for i, (doc_id, data) in enumerate(facility_list, 1):
            print(f"\n{'='*80}")
            print(f"Facility #{i} - ID: {doc_id}")
            print(f"{'='*80}")
            
            # Display all fields
            for key, value in data.items():
                print(f"  {key}: {value}")
        
        print(f"\n{'='*80}")
        print(f"✅ Successfully retrieved all {len(facility_list)} facilities!")
        print(f"{'='*80}\n")
        
        return facility_list
    
    except FileNotFoundError:
        print(f"❌ Credentials file not found: {credentials_path}")
        print("Make sure you have your Firebase credentials JSON file in the correct path.")
        return None
    
    except Exception as e:
        print(f"❌ Error connecting to Firestore: {e}")
        print(f"Error type: {type(e).__name__}")
        return None


if __name__ == '__main__':
    # Replace this with your actual Firebase credentials file path
    credentials_path = 'firebase_cred.json'
    
    print("🔍 Testing Firestore Connection...\n")
    test_firestore_connection(credentials_path)