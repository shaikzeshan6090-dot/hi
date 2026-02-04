import requests

APIKEY="0be7486e74f57e28cc0235ef516c5403"  

city=input("enter any city to gets its weather report")
data=requests.get("https://api.openweathermap.org/data/2.5/weather?q="+city+"&appid="+APIKEY )
responsData=data.json()
print(responsData)
print()
print(f"{city} has temperature of =>",responsData["main"]["temp"],"k")
print(f"{city} has humidity of =>",responsData["main"]["humidity"],"%")