import allure
import pytest
from api.constants import USER_EMAIL, USER_EXISTS, USER_PASSWORD


# from api.models.products import Product, ErrorResponse

@allure.epic("API")
@allure.feature("Users")
@pytest.mark.api
class TestsUsersService:

    @allure.story("GET /verifyLogin")
    @allure.title("Возвращаются данные пользователя")
    @allure.severity(allure.severity_level.CRITICAL)
    @allure.tag("smoke", "users")
    def test_get_user_account_detail_by_email(self, users_service):
        response = users_service.get_user_account_detail_by_email(USER_EMAIL)
        with allure.step("Проверяем email"):
            assert response["user"]["email"] == "qwertyfwebwqhfb@frjqew.ewr"
        with allure.step("Проверяем first_name, last_name, company"):
            assert response["user"]["first_name"] == "Alex"
            assert response["user"]["last_name"] == "Alex_Last name"
            assert response["user"]["company"] == "Alex_Company"

        assert response["user"]["title"] == "Mr"
        assert response["user"]["birth_day"] == "3"
        assert response["user"]["birth_month"] == "4"
        assert response["user"]["birth_year"] == "2000"
        assert response["user"]["id"] == 3336347
        assert response["user"]["name"] == "Alex"

    # #def test_create_account(self, users_service):
    #     responce = users_service.create_account(
    #         title="Mr",
    #         name="Alex",
    #         email="qwertyfwebwqhfb@frjqew.ewr",
    #         password="1234567890",
    #         birth_date="3",
    #         birth_month="4",
    #         birth_year="2000",
    #     )
    #     assert responce["message"] == "User exists!"
    #     assert responce["id"] == 3336347
    #     assert responce["name"] == "Alex"
    #     assert responce["email"] == "qwertyfwebwqhfb@frjqew.ewr"
    #     assert responce["title"] == "Mr"
    #     assert responce["birth_date"] == "3"
    #     assert responce["birth_month"] == "4"
    #     assert responce["birth_year"] == "2000"
    #     assert responce["first_name"] == "Alex"
    #     assert responce["last_name"] == "Alex_Last name"
    #     assert responce["company"] == "Alex_Company"

    @allure.story("POST /verifyLogin")
    @allure.title("Позитивный: Успешный вход с корректными данными")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_verify_login_success(self, users_service):
        payload = {
            "email": USER_EMAIL,
            "password": USER_PASSWORD
        }
        with allure.step("Отправляем POST-запрос с JSON-телом"):
            response = users_service.api_client.post("/verifyLogin", json=payload)

        with allure.step("Проверяем HTTP-статус"):
            assert response.status_code == 200

    @allure.story("POST /verifyLogin")
    @allure.title("Негативный: Попытка входа без указания email")
    @allure.severity(allure.severity_level.BLOCKER)
    def test_verify_login_missing_email(self, users_service):
        payload = {
            "password": USER_PASSWORD
        }
        with allure.step("Отправляем POST-запрос без обязательного поля email"):
            response = users_service.api_client.post("/verifyLogin", json=payload)

        with allure.step("Проверяем HTTP-статус ошибки"):
            assert response.status_code == 200


    @allure.story("CRUD")
    @allure.title("Создать → Прочитать → Сравнить → Удалить")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_user_crud(self, created_user, users_service):
        expected = created_user["data"]

        with allure.step("Читаем профиль созданного пользователя"):
            response = users_service.get_user_account_detail_by_email(expected["email"])

        with allure.step("Проверяем успешный ответ и наличие данных"):
            assert response.get("responseCode") == 200, f"Ожидался 200, получено: {response}"
            actual = response["user"]

        with allure.step("Сравниваем 4 поля с исходными данными"):
            assert actual["email"] == expected["email"]
            assert actual["first_name"] == expected["firstname"]
            assert actual["last_name"] == expected["lastname"]
            assert actual["company"] == expected["company"]