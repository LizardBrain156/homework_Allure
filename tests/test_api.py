import allure
from api.api_client import EchoAPI
api = EchoAPI('https://postman-echo.com')

@allure.title('Отправка GET-запроса с аргументами на Postman Echo API')
@allure.description('Пользователь должен получить код 200 и ответ с параметрами из запроса')
def test_get():
    params = {'foo1': 'bar1', 'foo2': 'bar2'}
    response = api.echo_get(params)
    assert response.status_code == 200
    assert response.json()['args'] == params

@allure.title('Отправка POST-запроса с аргументами на Postman Echo API')
@allure.description('Пользователь должен получить код 200 и ответ с параметрами из запроса')
def test_post():
    params = {'foo1': 'bar1', 'foo2': 'bar2'}
    response = api.echo_post(params)
    assert response.status_code == 200
    assert response.json()['args'] == params

@allure.title('Отправка PUT-запроса с телом на Postman Echo API')
@allure.description('Пользователь должен получить код 200 и ответ с текстом из тела запроса')
def test_put():
    json = 'Sample text'
    response = api.echo_put(json)
    assert response.status_code == 200
    assert response.json()['data'] == f'"{json}"'

@allure.title('Отправка POST-запроса на PUT-адрес')
@allure.description('Пользователь должен получить код 404')
def test_wrong_method():
    response = api.echo_mismatch()
    assert response.status_code == 404