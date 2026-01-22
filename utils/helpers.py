from faker import Faker

fake = Faker()


def generate_email():
    """Генерация уникального email для тестов"""
    return fake.email()


def generate_password():
    """Генерация пароля для тестов"""
    return fake.password(length=10, special_chars=True, digits=True, upper_case=True, lower_case=True)
