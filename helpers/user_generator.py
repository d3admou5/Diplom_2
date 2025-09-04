import uuid
from faker import Faker

class DataGenerator:
    fake = Faker()

    @staticmethod
    def generate_user():
        """Создаёт данные для нового пользователя с коротким уникальным email"""
        unique_part = uuid.uuid4().hex[:8]
        return {
            "email": f"user_{unique_part}@example.com",
            "password": DataGenerator.fake.password(length=10, special_chars=False),
            "name": DataGenerator.fake.first_name()
        }
