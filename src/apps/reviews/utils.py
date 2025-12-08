import requests

def is_valid_image_url(url):
    try:
        response = requests.get(url, timeout=5)
        if response.status_code == 200 and "image" in response.headers.get("Content-Type", ""):
            return True
    except:
        pass
    return False
