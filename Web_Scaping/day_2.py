import csv
from bs4 import BeautifulSoup
import requests
FILENAME="hacker_news.csv"
url="https://news.ycombinator.com/"

def fetch_data(url):
    headers={
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"
    }

    try:
        response=requests.get(url,timeout=10)
        response.raise_for_status()
    except requests.RequestException as e:
        print(f"Error occurs during file loading \n {e}")
        return []
    soup=BeautifulSoup(response.text,'html.parser')
    post_link=soup.select("span.titleline > a")
    # print(post_link)

    post=[]
    for link in post_link[:20]:
        post_title=link.get_text().strip()
        post_url=link.get('href').strip()
        print(f"Title: {post_title} \n URL: {post_url}\n")
        post.append({'title':post_title,'url':post_url})
    return post

def save_to_csv(data,):
    if not data:
        print("Nothing to save..")
        return
    with open(FILENAME,"w",newline="",encoding="utf-8") as f:
        writer=csv.DictWriter(f,fieldnames=["title","url"])
        writer.writeheader()
        writer.writerows(data)
    print("✔ Save Hacker news to CSV successfully.....")

def main():
    data=fetch_data(url)
    print("Scrapping the HN portal....")   
    print("Collected all data...")
    save_to_csv(data)

if __name__ == "__main__":
    main()


        
