import google.auth
import google.auth.transport.requests
import requests
import sys

def check_gemini_account_email():
    print("Checking for authenticated Google account email via ADC...")
    try:
        # Load Application Default Credentials (ADC)
        # This requires having run `gcloud auth application-default login`
        credentials, project = google.auth.default(scopes=["https://www.googleapis.com/auth/userinfo.email"])

        if not credentials:
             print("Error: No credentials found. Please run 'gcloud auth application-default login'.")
             return

        # Token refresh
        auth_req = google.auth.transport.requests.Request()
        credentials.refresh(auth_req)

        # Retrieve email info
        resp = requests.get(
            "https://www.googleapis.com/oauth2/v1/userinfo",
            headers={"Authorization": f"Bearer {credentials.token}"}
        )
        
        if resp.status_code == 200:
            email = resp.json().get("email")
            print(f"\nSuccessfully identified account email: {email}")
        else:
            print(f"Error fetching user info: {resp.status_code} - {resp.text}")

    except google.auth.exceptions.DefaultCredentialsError:
        print("\n[!] Error: Application Default Credentials not found.")
        print("Please authenticate by running the following command in your terminal:")
        print("    gcloud auth application-default login")
    except Exception as e:
        print(f"\n[!] An unexpected error occurred: {e}")

if __name__ == "__main__":
    check_gemini_account_email()
