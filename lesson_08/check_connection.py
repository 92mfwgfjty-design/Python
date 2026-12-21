from api_client import YouGileAPI


api = YouGileAPI()

response = api.session.get(
    f"{api.BASE_URL}/projects"
)

print("Статус ответа:", response.status_code)
print("Ответ сервера:", response.text)
