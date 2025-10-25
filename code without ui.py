import requests
from bs4 import BeautifulSoup

r = requests.get("https://www.amjaincollege.edu.in/")
soup = BeautifulSoup(r.content, 'html.parser')
all_text = soup.get_text(separator='\n', strip=True)
print(all_text)
