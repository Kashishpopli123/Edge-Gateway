import requests
import time

URL = "http://127.0.0.1:8080/api/v1/analyze"
payload = {
    "user_id": "hacker_123",
    "endpoint": "/payments/charge",
    "method": "POST",
    "body": "{'username': 'admin', 'password': '1 OR 1=1 --'}"
}

times = []
print(f"🚀 Starting 10 attacks to calculate average speed...\n")

for i in range(1, 11):
    start = time.perf_counter()
    try:
        response = requests.post(URL, json=payload)
        end = time.perf_counter()
        duration = (end - start) * 1000
        times.append(duration)
        print(f"Attack {i}: {duration:.2f} ms")
    except Exception as e:
        print(f"Error in Attack {i}: {e}")

if times:
    avg_time = sum(times) / len(times)
    min_time = min(times)
    print("\n" + "="*30)
    print(f"🏆 FINAL RESULTS (C++ Gateway)")
    print(f"⚡ Fastest: {min_time:.2f} ms")
    print(f"📊 Average: {avg_time:.2f} ms")
    print("="*30)
    print("👉 Bhai, ye Average wala screenshot PPT mein lagana!")