#!/usr/bin/env python3
"""
Simple OAuth Authentication Script
Only handles YouTube OAuth - no other dependencies
"""

import os
import pickle
from google_auth_oauthlib.flow import InstalledAppFlow
from google.auth.transport.requests import Request

# YouTube API scopes
SCOPES = ['https://www.googleapis.com/auth/youtube.upload',
          'https://www.googleapis.com/auth/youtube',
          'https://www.googleapis.com/auth/youtube.force-ssl']

def authenticate():
    """Authenticate with YouTube and save token."""
    creds = None
    
    # Check if token already exists
    if os.path.exists('token.pickle'):
        print("✅ token.pickle already exists!")
        with open('token.pickle', 'rb') as token:
            creds = pickle.load(token)
        print("✅ OAuth token loaded successfully!")
        return True
    
    # Check if credentials file exists
    if not os.path.exists('client_secrets.json'):
        print("❌ Error: client_secrets.json not found!")
        print("Please create OAuth credentials in Google Cloud Console")
        return False
    
    # If there are no (valid) credentials available, let the user log in
    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            print("🔄 Refreshing expired token...")
            creds.refresh(Request())
        else:
            print("🌐 Opening browser for YouTube authentication...")
            print("Please sign in and click 'Allow' when prompted")
            flow = InstalledAppFlow.from_client_secrets_file(
                'client_secrets.json', SCOPES)
            creds = flow.run_local_server(port=0)  # Use random available port
        
        # Save the credentials for the next run
        with open('token.pickle', 'wb') as token:
            pickle.dump(creds, token)
        
        print("✅ Authentication successful!")
        print("✅ token.pickle created!")
        print("\nYou can now:")
        print("1. Run: ./add_all_secrets.sh")
        print("2. Enable GitHub Actions")
        print("3. System will run automatically!")
        return True
    
    return True

if __name__ == '__main__':
    print("=" * 60)
    print("  YouTube OAuth Authentication")
    print("=" * 60)
    print()
    
    if authenticate():
        print("\n✅ OAuth setup complete!")
    else:
        print("\n❌ OAuth setup failed!")
        exit(1)

# Made with Bob
