"""
API 7: POST To Verify Login with valid details
API URL: https://automationexercise.com/api/verifyLogin
Request Method: POST
Request Parameters: email, password
Response Code: 200
Response Message: User exists!

API 8: POST To Verify Login without email parameter
API URL: https://automationexercise.com/api/verifyLogin
Request Method: POST
Request Parameter: password
Response Code: 400
Response Message: Bad request, email or password parameter is missing in POST request.

API 9: DELETE To Verify Login
API URL: https://automationexercise.com/api/verifyLogin
Request Method: DELETE
Response Code: 405
Response Message: This request method is not supported.

API 10: POST To Verify Login with invalid details
API URL: https://automationexercise.com/api/verifyLogin
Request Method: POST
Request Parameters: email, password (invalid values)
Response Code: 404
Response Message: User not found!

API 14: GET user account detail by email
API URL: https://automationexercise.com/api/getUserDetailByEmail
Request Method: GET
Request Parameters: email
Response Code: 200
Response JSON: User Detail
"""


import allure

from api.client import ApiClient
#from api.constants import MESSAGE_PUT_BRANDS
#from api.models.products import Product, ProductListResponse

ENDPOINT_VERIFY_LOGIN = "/verifyLogin"
ENDPOINT_GET_USER_ACCOUNT_DETAIL_BY_EMAIL = "/getUserDetailByEmail"
ENDPOINT_CREATE_ACCOUNT = "/createAccount"

class UsersService:
    def __init__(self, api_client: ApiClient) -> None:
        self.api_client = api_client


    def verify_login_with_valid_details(self, email: str, password: str):
        responce = self.api_client.post(ENDPOINT_VERIFY_LOGIN , json={"email": email, "password": password})
        assert responce.status_code == 200, f"Статус код = {responce.status_code}"
        return responce.json()

    def get_user_account_detail_by_email(self, email: str):
        responce = self.api_client.get(ENDPOINT_GET_USER_ACCOUNT_DETAIL_BY_EMAIL, params={"email": email})
        assert responce.status_code == 200, f"Статус код = {responce.status_code}"
        return responce.json()

    def create_account(
    self,
    title: str,
    name: str,
    email: str, 
    password: str, 
    birth_day: str,
    birth_month: str, 
    birth_year: str, 
    first_name: str, 
    last_name: str, 
    company: str, 
    address1: str, 
    address2: str, 
    country: str, 
    state: str, 
    city: str, 
    zipcode: str
    ):
        json = {
                "title": title,
                "name": name,
                "email": email,
                "password": password,
                "birth_day": birth_day,
                "birth_month": birth_month,
                "birth_year": birth_year,
                "first_name": first_name,
                "last_name": last_name,
                "company": company,
                "address1": address1,
                "address2": address2,
                "country": country,
                "state": state,
                "city": city,
                "zipcode": zipcode}
        responce = self.api_client.post(ENDPOINT_CREATE_ACCOUNT, json=json)
        assert responce.status_code == 200, f"Статус код = {responce.status_code}"
        return responce.json()