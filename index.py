from bs4 import BeautifulSoup
import requests




html_doc = """
<html>
<head>
<title>WebScrapping Demo</title>
</head>
<body>
<h2>Welcome to webscreappping demo</h2>
<p>This is a simple example of web scraping using BeautifulSoup.</p>
</body>
</html>
"""


soup = BeautifulSoup(html_doc, 'html.parser')

print("Title of the document:", soup.title.string)
print(soup.find('h2'))
print(soup.find('h2').text)




url = "https://github.com/microsoft/pylance-release/blob/main/docs/diagnostics/reportMissingModuleSource.md"

response = requests.get(url)

html = response.text 

print(html)
print()
soup1 = BeautifulSoup(html, 'html.parser')
print(soup1.find_all('div' ))
print(soup1.select('.hycJXc'))