import json
import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin

url="https://books.toscrape.com/"
START_URL="catalogue/page-1.html"
OUT_PAGE_URL="books_data.json"
TARGET_COUNT=70

def fetch_page_data(url):
    headers={
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"
    }
    try:
        response=requests.get(url,timeout=10,headers=headers)
        response.raise_for_status()
    except requests.RequestException as e:
        print(f"Failed to fetch url\n{e}")
        return [], None

    soup=BeautifulSoup(response.text,"html.parser")
    books=[]
    for article in soup.select("article.product_pod"):
        title_tag=article.select_one("h3 > a")
        title=title_tag.get("title").strip()
        price=article.select_one("p.price_color").text.strip()
        print(f"Fetched book: {title} - {price}")
        books.append({
            "title":title,
            "price":price
        })

    next_link=soup.select_one("li.next > a")
    next_url=urljoin(url,next_link.get("href")) if next_link else None
    return books,next_url
    
def main():
    colleted=[]
    current_url=urljoin(url,START_URL)
    while len(colleted) < TARGET_COUNT and current_url:
        books,next_url=fetch_page_data(current_url)
        colleted.extend(books)
        current_url=next_url
    colleted=colleted[:TARGET_COUNT]
    with open(OUT_PAGE_URL,"w",encoding="utf-8") as f:
        json.dump(colleted,f,ensure_ascii=False,indent=4)
    print(f"Saved {len(colleted)} books to {OUT_PAGE_URL}")

if __name__=="__main__":
    main()
        
        



