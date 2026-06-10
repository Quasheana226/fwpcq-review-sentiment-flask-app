import requests
from tqdm import tqdm
from bs4 import BeautifulSoup
import pandas as pd
from urllib.parse import urlencode
import json

list_of_urls = []
for i in range(10):
    url_of_review_page = "https://www.amazon.ca/fire-tv-stick-with-3rd-gen-alexa-voice-remote/product-reviews/B08C1TR9X6/ref=cm_cr_getr_d_paging_btm_prev_1?ie=UTF8&reviewerType=all_reviews&pageNumber="+str(i+1)
    list_of_urls.append(url_of_review_page)

names = []
reviews = []
rate = []
data_string = ""

for url in tqdm(list_of_urls):
    response = requests.get(url, headers={"User-Agent": "My User Agent 1.0", "From": "personal@domain.com"})
    soup = BeautifulSoup(response.text, "html.parser")
    soup1 = soup.find_all("div", {"id": "cm_cr-review_list"})
    for soup2 in soup1:
        soup3 = soup2.find_all("div", {"class": "a-section review aok-relative"})
        for soup4 in soup3:
            item = soup4.find("span", class_="a-icon-alt")
            data_string += item.get_text()
            rate.append(data_string)
            data_string = ""
            item = soup4.find("span", class_="a-profile-name")
            data_string += item.get_text()
            names.append(data_string)
            data_string = ""
            item = soup4.find("span", {"data-hook": "review-body"})
            data_string = item.get_text().replace(nl,"").replace(tb,"")
            reviews.append(data_string)
            data_string = ""

reviews_dict = {"Rate": rate, "Reviewer Name": names, "Reviews": reviews}
df = pd.DataFrame.from_dict(reviews_dict, orient="columns")
df.to_json("Dataset.json", orient="records")