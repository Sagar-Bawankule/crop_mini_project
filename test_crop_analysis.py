"""
Quick test of the crop analysis API endpoint
"""
import requests
import json

API_BASE_URL = "http://localhost:8000"

print("🧪 Testing Crop Analysis API...")
print("=" * 60)

# Test data
test_data = {
    "selected_crop": "rice",
    "soil_parameters": {
        "N": 90,
        "P": 42,
        "K": 43,
        "temperature": 20.8,
        "humidity": 82.0,
        "ph": 6.5,
        "rainfall": 202.9
    }
}

try:
    # Test 1: Health check
    print("\n1️⃣ Testing backend health...")
    health_response = requests.get(f"{API_BASE_URL}/health", timeout=5)
    if health_response.status_code == 200:
        print("✅ Backend is healthy!")
    else:
        print(f"⚠️  Backend returned status: {health_response.status_code}")
    
    # Test 2: Crop analysis
    print("\n2️⃣ Testing crop analysis endpoint...")
    print(f"Request data: {json.dumps(test_data, indent=2)}")
    
    analysis_response = requests.post(
        f"{API_BASE_URL}/api/analyze-crop",
        json=test_data,
        headers={"Content-Type": "application/json"},
        timeout=30
    )
    
    print(f"\nStatus Code: {analysis_response.status_code}")
    
    if analysis_response.status_code == 200:
        result = analysis_response.json()
        print("\n✅ Crop Analysis Response:")
        print(json.dumps(result, indent=2))
        print("\n🎉 API is working correctly!")
    else:
        print(f"\n❌ Error: {analysis_response.status_code}")
        print(f"Response: {analysis_response.text}")
        
except requests.exceptions.ConnectionError:
    print("\n❌ Cannot connect to backend!")
    print("Please make sure the backend is running:")
    print("  cd backend")
    print("  python main.py")
except Exception as e:
    print(f"\n❌ Error: {e}")

print("\n" + "=" * 60)
