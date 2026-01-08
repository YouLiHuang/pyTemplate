import requests

def main():
    r = requests.get("https://example.com", timeout=10)
    print("status:", r.status_code)
    print("len:", len(r.text))

if __name__ == "__main__":
    main()

