import requests

def ip_lookup(ip: str) -> dict:
    """
    Verilen IP adresi hakkında gerçek zamanlı bilgi çeker.
    Kaynak: ipinfo.io (ücretsiz, açık API)
    """
    try:
        response = requests.get(f"https://ipinfo.io/{ip}/json", timeout=5)
        data = response.json()

        return {
            "ip": data.get("ip", "Bilinmiyor"),
            "hostname": data.get("hostname", "Bilinmiyor"),
            "city": data.get("city", "Bilinmiyor"),
            "region": data.get("region", "Bilinmiyor"),
            "country": data.get("country", "Bilinmiyor"),
            "location": data.get("loc", "Bilinmiyor"),
            "org": data.get("org", "Bilinmiyor"),
            "timezone": data.get("timezone", "Bilinmiyor"),
        }

    except Exception as e:
        return {"error": str(e)}


if __name__ == "__main__":
    test_ip = "8.8.8.8"  # Google DNS
    result = ip_lookup(test_ip)
    print(f"\n🔍 Helios IP Analizi — {test_ip}")
    print("-" * 40)
    for key, value in result.items():
        print(f"  {key:<12}: {value}")