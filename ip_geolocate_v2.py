#!/usr/bin/env python3
"""
Enhanced IP Geolocation - Exact format as specified
"""

import sys
import json
import urllib.request
import urllib.error
import time

APIS = [
    {
        "name": "ip-api.com",
        "url": "http://ip-api.com/json/{ip}?fields=status,message,continent,continentCode,country,countryCode,region,regionName,city,district,zip,lat,lon,timezone,offset,currency,isp,org,as,asname,reverse,mobile,proxy,hosting,query",
        "priority": 1,
        "parser": lambda d: d if d.get("status") == "success" else None
    },
    {
        "name": "ipinfo.io",
        "url": "https://ipinfo.io/{ip}/json",
        "priority": 2,
        "parser": lambda d: {
            "status": "success",
            "continent": d.get("continent", ""),
            "country": d.get("country", ""),
            "countryCode": d.get("country", ""),
            "region": d.get("region", ""),
            "regionName": d.get("region", ""),
            "city": d.get("city", ""),
            "district": d.get("district", ""),
            "zip": d.get("postal", ""),
            "lat": float(d.get("loc", "0,0").split(",")[0]) if d.get("loc") else 0,
            "lon": float(d.get("loc", "0,0").split(",")[1]) if d.get("loc") else 0,
            "timezone": d.get("timezone", ""),
            "offset": "",
            "currency": "",
            "isp": d.get("org", "").split(" ")[0] if d.get("org") else "",
            "org": d.get("org", ""),
            "as": d.get("asn", {}).get("asn", "") if isinstance(d.get("asn"), dict) else d.get("org", ""),
            "query": d.get("ip", ""),
            "mobile": d.get("mobile", False),
            "proxy": d.get("proxy", False),
            "hosting": d.get("hosting", False)
        } if d.get("ip") else None
    },
    {
        "name": "ipwhois.app",
        "url": "https://ipwhois.app/json/{ip}",
        "priority": 3,
        "parser": lambda d: d if d.get("success", True) != False else None
    },
    {
        "name": "ipgeolocation.io",
        "url": "https://api.ipgeolocation.io/ipgeo?apiKey=free&ip={ip}",
        "priority": 4,
        "parser": lambda d: d if not d.get("message") else None
    },
    {
        "name": "freeipapi.com",
        "url": "https://freeipapi.com/api/json/{ip}",
        "priority": 5,
        "parser": lambda d: {
            "status": "success",
            "country": d.get("countryName", ""),
            "countryCode": d.get("countryCode", ""),
            "region": d.get("regionName", ""),
            "regionName": d.get("regionName", ""),
            "city": d.get("cityName", ""),
            "district": "",
            "zip": d.get("zipCode", ""),
            "lat": d.get("latitude", 0),
            "lon": d.get("longitude", 0),
            "timezone": d.get("timeZone", ""),
            "currency": d.get("currency", ""),
            "isp": d.get("isp", ""),
            "org": d.get("organization", ""),
            "query": d.get("ipAddress", "")
        } if d.get("ipAddress") else None
    }
]

def fetch_single_api(ip: str, api: dict) -> dict:
    try:
        url = api["url"].format(ip=ip)
        req = urllib.request.Request(url, headers={
            "User-Agent": "Mozilla/5.0 (compatible; IP-Geolocate/2.0)",
            "Accept": "application/json"
        })
        with urllib.request.urlopen(req, timeout=8) as response:
            data = json.loads(response.read().decode())
            result = api["parser"](data)
            if result:
                result["source"] = api["name"]
                result["api_priority"] = api["priority"]
                return result
    except Exception as e:
        pass
    return None

def cross_validate(results: list) -> dict:
    if not results:
        return {"error": "All APIs failed"}
    
    results.sort(key=lambda x: x.get("api_priority", 999))
    best = results[0].copy()
    
    fields_to_validate = ["country", "countryCode", "city", "lat", "lon", "isp"]
    
    for field in fields_to_validate:
        values = [r.get(field) for r in results if r.get(field)]
        if len(values) >= 2:
            from collections import Counter
            most_common = Counter(str(v) for v in values).most_common(1)
            if most_common and most_common[0][1] > len(values) / 2:
                best[field] = most_common[0][0]
    
    # Use first source only
    best["source"] = results[0].get("source")
    best["validation_count"] = len(results)
    
    return best

def fetch_ip_info(ip: str) -> dict:
    results = []
    for api in APIS:
        result = fetch_single_api(ip, api)
        if result:
            results.append(result)
    
    if not results:
        return {"error": "All APIs failed", "ip": ip}
    
    return cross_validate(results)

def format_output(data: dict, verbose: bool = True) -> str:
    if "error" in data:
        return f"Error: {data['error']} for IP {data.get('ip', 'unknown')}"
    
    lines = [
        f"🔍 Looking up {data.get('query', 'N/A')}...",
        f"",
        f"📍 IP Geolocation Results",
        f"━━━━━━━━━━━━━━━━━━━━━━━━━━━",
        f"🔍 IP: {data.get('query', 'N/A')}",
        f"🌍 Continent: {data.get('continent', 'N/A')} ({data.get('continentCode', 'N/A')})",
        f"🏳️ Country: {data.get('country', 'N/A')} ({data.get('countryCode', 'N/A')})",
        f"🏙️ Region/State: {data.get('regionName', data.get('region', 'N/A'))}",
        f"🏘️ City: {data.get('city', 'N/A')}",
        f"📍 District: {data.get('district', 'N/A')}",
        f"📮 ZIP/Postal: {data.get('zip', 'N/A')}",
        f"📐 Coordinates: {data.get('lat', 'N/A')}, {data.get('lon', 'N/A')}",
        f"🕐 Timezone: {data.get('timezone', 'N/A')}",
        f"💰 Currency: {data.get('currency', 'N/A')}",
        f"🏢 ISP: {data.get('isp', 'N/A')}",
        f"🏢 Organization: {data.get('org', 'N/A')}",
        f"🔢 ASN: {data.get('as', 'N/A')}",
        f"📡 Source: {data.get('source', 'N/A')}",
        f"🗺️ Maps: https://maps.google.com/?q={data.get('lat', 'N/A')},{data.get('lon', 'N/A')}",
    ]
    
    return "\n".join(lines)

def main():
    if len(sys.argv) < 2:
        try:
            with urllib.request.urlopen("https://api.ipify.org?format=json", timeout=5) as r:
                ip = json.loads(r.read().decode()).get("ip")
                print(f"🔍 No IP provided. Detecting your IP: {ip}\n")
        except:
            print("Usage: python3 ip_geolocate_v2.py <IP_ADDRESS> [--brief]")
            sys.exit(1)
    else:
        ip = sys.argv[1]
    
    verbose = "--brief" not in sys.argv
    
    parts = ip.split('.')
    if len(parts) != 4 or not all(p.isdigit() and 0 <= int(p) <= 255 for p in parts):
        print(f"❌ Invalid IPv4 address: {ip}")
        sys.exit(1)
    
    start = time.time()
    result = fetch_ip_info(ip)
    elapsed = time.time() - start
    
    print(format_output(result, verbose))
    print(f"\n⏱️  Lookup completed in {elapsed:.2f}s")

if __name__ == "__main__":
    main()
