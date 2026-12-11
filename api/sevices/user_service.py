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
        response = self.api_client.post(ENDPOINT_VERIFY_LOGIN , json={"email": email, "password": password})
        assert response.status_code == 200, f"Статус код = {response.status_code}"
        return response.json()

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
    birth_date: str,
    birth_month: str, 
    birth_year: str, 
    firstname: str,
    lastname: str,
    company: str, 
    address1: str, 
    address2: str, 
    country: str, 
    state: str, 
    city: str, 
    zipcode: str,
    mobile_number: str = "1234567890"
    ):
        payload = {
                "title": title,
                "name": name,
                "email": email,
                "password": password,
                "birth_date": birth_date,
                "birth_month": birth_month,
                "birth_year": birth_year,
                "firstname": firstname,
                "lastname": lastname,
                "company": company,
                "address1": address1,
                "address2": address2,
                "country": country,
                "state": state,
                "city": city,
                "zipcode": zipcode,
                "mobile_number": mobile_number}
        responce = self.api_client.post(ENDPOINT_CREATE_ACCOUNT, data=payload)
        assert responce.status_code in [200, 201], f"Статус код = {responce.status_code}"
        return responce.json()

    def delete_account(self, email: str, password: str):
        with allure.step(f"POST /deleteAccount (email: {email})"):
            response = self.api_client.post("/deleteAccount", data={"email": email, "password": password})

            if hasattr(response, 'json'):
                return response.json()
            return response