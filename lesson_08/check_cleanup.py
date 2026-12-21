from api_client import YouGileAPI


api = YouGileAPI()

response = api.create_project({
    "title": "TEST_API_CLEANUP_CHECK"
})

print("Создание:", response.status_code)
print("Ответ:", response.text)

if response.status_code == 201:
    project_id = response.json()["id"]

    cleanup_response = api.archive_project(project_id)

    print("Очистка:", cleanup_response.status_code)
    print("Ответ очистки:", cleanup_response.text)

api.session.close()
