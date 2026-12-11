import time


def generate_user_data(**overrides):
    unique_id = int(time.time() * 1000)

    data = {
        "name": f"Test User {unique_id}",
        "email": f"test_{unique_id}@example.com",
        "password": "SecurePass123!",
        "title": "Mr",
        "birth_date": "1",
        "birth_month": "1",
        "birth_year": "1990",
        "firstname": "Test",
        "lastname": f"User_{unique_id}",
        "company": "Test Company",
        "address1": "123 Test Street",
        "address2": "Apt 1",
        "country": "India",
        "state": "Test State",
        "city": "Test City",
        "zipcode": "12345",
        "mobile_number": "1234567890"
    }

    data.update(overrides)
    return data
