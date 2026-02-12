# import requests
# from bs4 import BeautifulSoup
# url="https://en.wikipedia.org/wiki/Python_(programming_language)"

# def fetch_page(url):
#     headers = {
#         "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"
#     }
      
#     try:
#         response=requests.get(url,timeout=10,headers=headers)
#         response.raise_for_status()
#     except requests.RequestException as e:
#         print(f"Error fetching page: {e}")
#         return []
    
#     soup=BeautifulSoup(response.text,'html.parser')
#     h2_tags=soup.find_all('h2')
#     print(h2_tags)
#     headers=[]
#     for tag in h2_tags:
#         header_text=tag.get_text(strip=True)
#         headers.append(header_text)
#     print(headers)

# fetch_page(url)

import requests
from bs4 import BeautifulSoup
url="https://en.wikipedia.org/wiki/Python_(programming_language)"

def fetch_page(url):
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"
    }

    try:
        response=requests.get(url,timeout=10,headers=headers)
        response.raise_for_status()
    except requests.RequestException as e:
        print(f"Error fetching page: {e}")
        return []
    
    soup=BeautifulSoup(response.text,'html.parser')
    h2_tags=soup.find_all('h2')
    print(h2_tags)
    headers=[]
    for tag in h2_tags:
        header_text=tag.get_text(strip=True)
        if header_text!="Contents":
            headers.append(header_text)
    print(headers)
fetch_page(url)