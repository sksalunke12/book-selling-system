import requests
import json

BASE_URL = "http://127.0.0.1:8080"

def test_admin_profile():
    print("--- Testing Admin Profile API ---")
    
    # 1. Login to get cookie
    print("Testing Login...")
    login_data = {
        "email": "sksalunke935@gmail.com",
        "password": "khandu@123"
    }
    session = requests.Session()
    response = session.post(f"{BASE_URL}/api/admin/login", json=login_data)
    print(f"Login Response: {response.status_code}, {response.json()}")
    
    if response.status_code != 200:
        print("Login failed, skipping profile tests")
        return

    # 2. Get Profile
    print("\nTesting Get Profile...")
    response = session.get(f"{BASE_URL}/api/admin/profile")
    print(f"Get Profile Response: {response.status_code}, {response.json()}")
    admin_id = response.json().get("id")

    # 3. Update Profile
    print("\nTesting Update Profile...")
    update_data = {
        "name": "Super Admin Updated",
        "email": "sksalunke935@gmail.com"
    }
    response = session.put(f"{BASE_URL}/api/admin/profile", json=update_data)
    print(f"Update Profile Response: {response.status_code}, {response.json()}")

    # 4. Verify Update
    print("\nVerifying Update...")
    response = session.get(f"{BASE_URL}/api/admin/profile")
    updated_admin = response.json()
    print(f"Updated Profile: {updated_admin}")
    
    if updated_admin.get("name") == "Super Admin Updated":
        print("\n✅ Admin Profile Persistence Verified!")
    else:
        print("\n❌ Admin Profile Persistence Failed!")

    # 5. Revert Changes
    print("\nReverting Changes...")
    revert_data = {
        "name": "Super Admin",
        "email": "sksalunke935@gmail.com"
    }
    session.put(f"{BASE_URL}/api/admin/profile", json=revert_data)

if __name__ == "__main__":
    try:
        test_admin_profile()
    except Exception as e:
        print(f"Error: {e}")
