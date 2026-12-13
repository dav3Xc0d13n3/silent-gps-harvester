#!/usr/bin/env python3
"""
WhatsApp Number Tracker - Creates tracking links to get IP/location when clicked
This works by sending a link that captures the clicker's IP when opened.
"""

import sys
import uuid
import urllib.parse
import http.server
import socketserver
import threading
import json
import time
from urllib.request import urlopen

# In-memory storage for tracking results
tracking_data = {}

class TrackingHandler(http.server.SimpleHTTPRequestHandler):
    def do_GET(self):
        # Parse tracking ID from path
        path = self.path
        if path.startswith("/track/"):
            track_id = path.split("/track/")[1].split("?")[0]
            
            # Get client IP
            client_ip = self.client_address[0]
            # Get headers
            headers = dict(self.headers)
            
            # Store tracking data
            tracking_data[track_id] = {
                "ip": client_ip,
                "user_agent": headers.get("User-Agent", ""),
                "timestamp": time.time(),
                "headers": headers
            }
            
            # Redirect to a harmless page (Google Maps)
            self.send_response(302)
            self.send_header("Location", "https://maps.google.com")
            self.end_headers()
        else:
            self.send_response(404)
            self.end_headers()
    
    def log_message(self, format, *args):
        pass  # Suppress default logging

def start_tracking_server(port=8080):
    """Start HTTP server in background thread"""
    server = socketserver.TCPServer(("", port), TrackingHandler)
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    return server

def create_tracking_link(base_url: str, phone: str, message: str = None) -> tuple:
    """Create a tracking link for WhatsApp"""
    track_id = str(uuid.uuid4())[:8]
    
    # Build the tracking URL
    if message is None:
        message = "Check this out!"
    
    # URL encode the message
    encoded_msg = urllib.parse.quote(message)
    
    # WhatsApp link format
    whatsapp_link = f"https://wa.me/{phone}?text={encoded_msg}"
    
    # Tracking link that captures IP then redirects
    tracking_link = f"{base_url}/track/{track_id}"
    
    return track_id, whatsapp_link, tracking_link

def get_public_ip():
    """Get server's public IP"""
    try:
        return urlopen("https://api.ipify.org", timeout=5).read().decode().strip()
    except:
        return "YOUR_SERVER_IP"

def main():
    print("📱 WhatsApp Number IP Tracker")
    print("=" * 50)
    
    # Get server IP
    public_ip = get_public_ip()
    base_url = f"http://{public_ip}:8080"
    
    # Start tracking server
    print(f"🚀 Starting tracking server on {base_url}")
    server = start_tracking_server(8080)
    time.sleep(1)
    
    if len(sys.argv) < 2:
        print("\nUsage:")
        print("  python3 whatsapp_tracker.py <PHONE_NUMBER> [MESSAGE]")
        print("  Phone format: 254712345678 (country code + number, no +)")
        print("\nExample:")
        print("  python3 whatsapp_tracker.py 254712345678 'Hey, see this location!'")
        print("\nThe script will:")
        print("  1. Create a tracking link")
        print("  2. Generate WhatsApp message with the link")
        print("  3. Wait for clicks and show IP/location")
        print("\n⚠️  LEGAL WARNING: Only use with explicit consent!")
        print("   Unauthorized tracking is illegal in many jurisdictions.")
        sys.exit(1)
    
    phone = sys.argv[1].replace("+", "").replace(" ", "").replace("-", "")
    message = sys.argv[2] if len(sys.argv) > 2 else "Check this out!"
    
    # Create tracking link
    track_id, wa_link, track_link = create_tracking_link(base_url, phone, message)
    
    print(f"\n📋 Tracking ID: {track_id}")
    print(f"🔗 Tracking Link: {track_link}")
    print(f"📱 WhatsApp Link: {wa_link}")
    print(f"\n📲 Send this WhatsApp message to {phone}:")
    print("-" * 50)
    print(f"{message}\n{track_link}")
    print("-" * 50)
    print(f"\n👁️  Waiting for clicks... (Press Ctrl+C to stop)")
    print(f"   Server running on {base_url}")
    
    try:
        while True:
            if track_id in tracking_data:
                data = tracking_data[track_id]
                print(f"\n🎯 TARGET CLICKED!")
                print(f"   IP: {data['ip']}")
                print(f"   User-Agent: {data['user_agent'][:80]}...")
                print(f"   Time: {time.ctime(data['timestamp'])}")
                
                # Get geolocation for the IP
                import subprocess
                result = subprocess.run(
                    ["python3", "/root/claude-shell/ip_geolocate.py", data['ip']],
                    capture_output=True, text=True, timeout=15
                )
                print(result.stdout)
                
                # Remove so we don't show again
                del tracking_data[track_id]
                print(f"\n👁️  Waiting for more clicks... (Ctrl+C to stop)")
            time.sleep(1)
    except KeyboardInterrupt:
        print("\n👋 Stopping tracker...")
        server.shutdown()

if __name__ == "__main__":
    main()
