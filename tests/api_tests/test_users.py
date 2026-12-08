import allure
import pytest
from api.constants import USER_EMAIL, USER_EXISTS
#from api.models.products import Product, ErrorResponse

@allure.epic("API")
@allure.feature("Users")
@pytest.mark.api
class TestsUsersService:

    @allure.story("GET /verifyLogin")
    @allure.title("Возвращаются данные пользователя")
    @allure.severity(allure.severity_level.CRITICAL)
    @allure.tag("smoke", "users")
    def test_verify_login_with_valid_details(self, users_service):
        responce = users_service.get_user_account_detail_by_email(USER_EMAIL)
        # assert responce["message"] == USER_EXISTS
        assert responce["id"] == 3336347
        assert responce["name"] == "Alex"
        assert responce["email"] == "qwertyfwebwqhfb@frjqew.ewr"
        assert responce["title"] == "Mr"
        assert responce["birth_day"] == "3"
        assert responce["birth_month"] == "4"
        assert responce["birth_year"] == "2000"
        assert responce["first_name"] == "Alex"
        assert responce["last_name"] == "Alex_Last name"
        assert responce["company"] == "Alex_Company"

    def test_create_account(self, users_service):
        responce = users_service.create_account(
            title="Mr",
            name="Alex",
            email="qwertyfwebwqhfb@frjqew.ewr",
            password="1234567890",
            birth_day="3",
            birth_month="4",
            birth_year="2000",
        )
        assert responce["message"] == "User exists!"
        assert responce["id"] == 3336347
        assert responce["name"] == "Alex"
        assert responce["email"] == "qwertyfwebwqhfb@frjqew.ewr"
        assert responce["title"] == "Mr"
        assert responce["birth_day"] == "3"
        assert responce["birth_month"] == "4"
        assert responce["birth_year"] == "2000"
        assert responce["first_name"] == "Alex"
        assert responce["last_name"] == "Alex_Last name"
        assert responce["company"] == "Alex_Company"