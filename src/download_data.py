import requests
import os

url = "https://gist.githubusercontent.com/nnbphuong/38db511db14542f3ba9ef16e69d3814c/raw/Superstore.csv"
output_path = os.path.join("data", "superstore_sales.csv")

def download_file(url, output_path):
    print(f"Downloading data from {url}...")
    try:
        response = requests.get(url)
        response.raise_for_status()
        
        # Check if the content is actually CSV-like (not an error page)
        content = response.content.decode('utf-8')
        if "Row ID" not in content and "Order Date" not in content:
             print("Warning: The downloaded content might not be the correct CSV. First 200 chars:")
             print(content[:200])
        
        with open(output_path, "w", encoding='utf-8') as f:
            f.write(content)
        print(f"Successfully saved to {output_path}")
        
    except Exception as e:
        print(f"Failed to download: {e}")

if __name__ == "__main__":
    download_file(url, output_path)
