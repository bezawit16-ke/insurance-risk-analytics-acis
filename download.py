import requests 
import os 
url = "https://drive.google.com/uc?export=download&id=1QMfobFUaoGab4jvyFzNZ5-u5KaFsve92" 
os.makedirs("data/raw", exist_ok=True) 
response = requests.get(url) 
open("data/raw/insurance_data.csv", "wb").write(response.content) 
print("? Data downloaded!") 
