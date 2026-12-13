#!/usr/bin/env python3
"""
IP Geolocation Script - Get real geographical location from IP address
Uses free APIs: ip-api.com, ipinfo.io, ipgeolocation.io
"""

import sys
import json
import urllib.request
import urllib.error

APIS = [
    {
        "name": "ip-api.com",
        "url": "http://ip-api.com/json/{ip}?fields=status,message,continent,continentCode,country,countryCode,region,regionName,city,district,zip,lat,lon,timezone,offset,currency,isp,org,as,asname,reverse,mobile,proxy,hosting,query",
        "parser": lambda d: d if d.get("status") == "success" else None
    },
    {
        "name": "ipinfo.io",
        "url": "https://ipinfo.io/{ip}/json",
        "parser": lambda d: {
            "status": "success",
            "continent": d.get("continent", ""),
            "country": d.get("country", ""),
            "region": d.get("region", ""),
            "city": d.get("city", ""),
            "district": d.get("district", ""),
            "zip": d.get("postal", ""),
            "lat": float(d.get("loc", "0,0").split(",")[0]) if d.get("loc") else 0,
            "lon": float(d.get("loc", "0,0").split(",")[1]) if d.get("loc") else 0,
            "timezone": d.get("timezone", ""),
            "isp": d.get("org", "").split(" ")[0] if d.get("org") else "",
            "org": d.get("org", ""),
            "query": d.get("ip", "")
        } if d.get("ip") else None
    },
    {
        "name": "ipgeolocation.io",
        "url": "https://api.ipgeolocation.io/ipgeo?apiKey=free&ip={ip}",
        "parser": lambda d: d if not d.get("message") else None
    }
]

def fetch_ip_info(ip: str) -> dict:
    """Try multiple APIs until one works"""
    for api in APIS:
        try:
            url = api["url"].format(ip=ip)
            req = urllib.request.Request(url, headers={"User-Agent": "IP-Geolocate/1.0"})
            with urllib.request.urlopen(req, timeout=10) as response:
                data = json.loads(response.read().decode())
                result = api["parser"](data)
                if result:
                    result["source"] = api["name"]
                    return result
        except Exception as e:
            continue
    return {"error": "All APIs failed", "ip": ip}

def format_output(data: dict) -> str:
    """Format geolocation data for display"""
    if "error" in data:
        return f"❌ Error: {data['error']} for IP {data.get('ip', 'unknown')}"
    
    lines = [
        f"📍 **IP Geolocation Results**",
        f"━━━━━━━━━━━━━━━━━━━━━━━━━━━",
        f"🔍 **IP:** {data.get('query', 'N/A')}",
        f"🌍 **Continent:** {data.get('continent', 'N/A')} ({data.get('continentCode', 'N/A')})",
        f"🏳️ **Country:** {data.get('country', 'N/A')} ({data.get('countryCode', 'N/A')})",
        f"🏙️ **Region/State:** {data.get('regionName', data.get('region', 'N/A'))}",
        f"🏘️ **City:** {data.get('city', 'N/A')}",
        f"📍 **District:** {data.get('district', 'N/A')}",
        f"📮 **ZIP/Postal:** {data.get('zip', 'N/A')}",
        f"📐 **Coordinates:** {data.get('lat', 'N/A')}, {data.get('lon', 'N/A')}",
        f"🕐 **Timezone:** {data.get('timezone', 'N/A')}",
        f"💰 **Currency:** {data.get('currency', 'N/A')}",
        f"🏢 **ISP:** {data.get('isp', 'N/A')}",
        f"🏢 **Organization:** {data.get('org', 'N/A')}",
        f"🔢 **ASN:** {data.get('as', 'N/A')}",
        f"📡 **Source:** {data.get('source', 'N/A')}",
    ]
    
    # Add Google Maps link
    lat, lon = data.get('lat'), data.get('lon')
    if lat and lon:
        lines.append(f"🗺️ **Maps:** https://maps.google.com/?q={lat},{lon}")
    
    return "\n".join(lines)

def main():
    if len(sys.argv) < 2:
        # Get own IP if none provided
        try:
            with urllib.request.urlopen("https://api.ipify.org?format=json", timeout=5) as r:
                ip = json.loads(r.read().decode()).get("ip")
                print(f"🔍 No IP provided. Detecting your IP: {ip}\n")
        except:
            print("Usage: python3 ip_geolocate.py <IP_ADDRESS>")
            print("Example: python3 ip_geolocate.py 8.8.8.8")
            sys.exit(1)
    else:
        ip = sys.argv[1]
    
    # Validate IP format (basic)
    parts = ip.split('.')
    if len(parts) != 4 or not all(p.isdigit() and 0 <= int(p) <= 255 for p in parts):
        print(f"❌ Invalid IPv4 address: {ip}")
        sys.exit(1)
    
    print(f"🔍 Looking up {ip}...\n")
    result = fetch_ip_info(ip)
    print(format_output(result))

if __name__ == "__main__":
    main()
