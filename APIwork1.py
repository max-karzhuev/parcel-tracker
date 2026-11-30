#learning how to use API's

import requests #allows us to work with websites
# website name we using here is https://randomfor.ca

response = requests.get("https://randomfox.ca/floof")  

print(response.status_code)
