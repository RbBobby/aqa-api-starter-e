import json

import allure
import pytest
from requests import Response
from tests.factories.user_factory import generate_user_data
from api.client import ApiClient
from api.sevices.brands_service import BrandsService
from api.sevices.products_service import ProductsService
from api.sevices.user_service import UsersService

def pytest_collection_modifyitems(items):
    for item in items:
        if item.get_closest_marker("api") or item.get_closest_marker("ui"):
            continue
        if "ui" in item.path.parts:
            item.add_marker(pytest.mark.ui)
        else:
            item.add_marker(pytest.mark.api)

def _attach_http(response: Response) -> None:
    request = response.request
    request_lines = [f"{request.method} {request.url}"]
    if request.body:
        body = request.body
        if isinstance(body, bytes):
            body = body.decode("utf-8", errors="replace")
        request_lines.extend(["", str(body)])

    allure.attach(
        "\n".join(request_lines),
        name="Request",
        attachment_type=allure.attachment_type.TEXT,
    )

    try:
        payload = json.dumps(response.json(), indent=2, ensure_ascii=False)
        attachment_type = allure.attachment_type.JSON
    except ValueError:
        payload = response.text
        attachment_type = allure.attachment_type.TEXT

    allure.attach(
        payload,
        name=f"Response [{response.status_code}]",
        attachment_type=attachment_type,
    )


class AllureApiClient(ApiClient):
    def get(self, path: str, **kwargs) -> Response:
        with allure.step(f"GET {path}"):
            response = super().get(path, **kwargs)
            _attach_http(response)
            return response

    def post(self, path: str, **kwargs) -> Response:
        with allure.step(f"POST {path}"):
            response = super().post(path, **kwargs)
            _attach_http(response)
            return response

    def put(self, path: str, **kwargs) -> Response:
        with allure.step(f"PUT {path}"):
            response = super().put(path, **kwargs)
            _attach_http(response)
            return response

    def delete(self, path: str, **kwargs) -> Response:
        with allure.step(f"DELETE {path}"):
            response = super().put(path, **kwargs)
            _attach_http(response)
            return response

@pytest.fixture(scope="session")
def api_client():
    client = AllureApiClient()
    yield client
    client.close()


@pytest.fixture
def brands_service(api_client: ApiClient) -> BrandsService:
    return BrandsService(api_client)

@pytest.fixture
def users_service(api_client: ApiClient) -> UsersService:
    return UsersService(api_client)

@pytest.fixture
def products_service(api_client: ApiClient) -> ProductsService:
    return ProductsService(api_client)

@pytest.fixture(scope="function")
def created_user(users_service):
    data = generate_user_data()

    with allure.step("Создаём тестового пользователя"):
        create_response = users_service.create_account(**data)
        assert create_response.get("responseCode") == 201, f"Не удалось создать: {create_response}"

    yield {"data": data}

    with allure.step("Удаляем тестового пользователя"):
        try:
            users_service.delete_account(data["email"], data["password"])
        except Exception:
            pass