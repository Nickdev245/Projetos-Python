import requests

while True:

    cidade = input("digite o nome da cidade:").strip().replace(" ","+")

    url = requests.get(f'https://geocoding-api.open-meteo.com/v1/search?name={cidade}')

    dados = url.json()

    if "results" in dados:
        nomecidade = dados["results"][0]["name"]
        longitude = dados["results"][0]["longitude"]
        latitude = dados["results"][0]["latitude"]
        pais = dados["results"][0]["country"]
        input(f"a latitude é {latitude},a longitude é {longitude} e o país é {pais} digite enter para avançar")
        url2 = requests.get(f"https://api.open-meteo.com/v1/forecast?latitude={latitude}&longitude={longitude}&current=temperature_2m,wind_speed_10m")
        dados2 = url2.json()
        temp = dados2["current"]["temperature_2m"]
        vento = dados2["current"]["wind_speed_10m"]
        input(f"A temperatura atual é {temp} em graus celsius,a velocidade do vento é {vento} km/h")
    

    else:
        print("cidade não encontrada")
