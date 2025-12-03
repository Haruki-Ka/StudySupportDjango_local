import logging
import threading
from typing import Optional, Dict, Any

from django.contrib.auth import get_user_model, authenticate
from django.db import IntegrityError
from rest_framework.authtoken.models import Token

from knowledge_management.http.utils.mail_utils import send_top_actions_email

logger = logging.getLogger(__name__)
if not logger.handlers:
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    )

User = get_user_model()


class AuthResult:
    def __init__(
        self,
        success: bool,
        data: Optional[Dict[str, Any]] = None,
        error: Optional[str] = None,
    ):
        self.success = success
        self.data = data if data is not None else {}
        self.error = error

    def is_success(self) -> bool:
        return self.success


class RegisterUserUseCase:
    @staticmethod
    def execute(username: str, password: str, email: str) -> AuthResult:
        logger.info(f"Attempting to register user: {username}")

        if not username or not password or not email:
            error_msg = "Username, password, and email are required."
            logger.warning("Registration failed for empty fields.")
            return AuthResult(success=False, error=error_msg)

        try:
            user = User.objects.create_user(
                username=username, password=password, email=email
            )
            token, _ = Token.objects.get_or_create(user=user)
            logger.info(
                f"User registered successfully and token created for user: {username}"
            )
            return AuthResult(success=True, data={"token": token.key})
        except IntegrityError:
            error_msg = "Username already exists."
            logger.error(f"Registration failed. User {username} already exists.")
            return AuthResult(success=False, error=error_msg)
        except Exception as e:
            error_msg = str(e)
            logger.exception(
                f"Unexpected error during registration for user {username}"
            )
            return AuthResult(success=False, error=error_msg)


class LoginUserUseCase:
    @staticmethod
    def execute(username: str, password: str) -> AuthResult:
        logger.info(f"Attempting to log in user: {username}")
        if not username or not password:
            error_msg = "Username, password are required."
            logger.warning("Login failed for empty credentials.")
            return AuthResult(success=False, error=error_msg)

        user = authenticate(username=username, password=password)

        if user:
            if user.is_staff:
                threading.Thread(target=send_top_actions_email, args=(user.id,)).start()
            token, _ = Token.objects.get_or_create(user=user)
            logger.info(
                f"User logged in successfully and token retrieved for user: {username}"
            )
            return AuthResult(success=True, data={"token": token.key})
        else:
            error_msg = "Invalid credentials."
            logger.warning(
                f"Login failed for user: {username} due to invalid credentials."
            )
            return AuthResult(success=False, error=error_msg)


class LogoutUserUseCase:
    @staticmethod
    def execute(request) -> AuthResult:
        username = (
            request.user.username if request.user.is_authenticated else "Anonymous"
        )
        logger.info(f"Attempting to log out user: {username}")

        try:
            if request.auth:
                request.auth.delete()
                logger.info(f"User {username} successfully logged out (token deleted).")
                return AuthResult(success=True)

            else:
                error_msg = "Authentication token not found for user."
                logger.warning(
                    f"Logout failed for user {username}: Token not found in request.auth."
                )
                return AuthResult(success=False, error=error_msg)

        except Exception as e:
            error_msg = "An unexpected server error occurred during token deletion."
            logger.exception(f"Internal logout error for user {username}")
            logger.exception(e)
            return AuthResult(success=False, error=error_msg)


class GetCurrentUserUseCase:
    @staticmethod
    def execute(request):
        try:
            user = request.user
            if user and user.is_authenticated:
                user_data = {
                    "id": user.id,
                    "username": user.username,
                    "email": user.email,
                    "first_name": user.first_name,
                    "last_name": user.last_name,
                    "is_staff": user.is_staff,
                    "is_active": user.is_active,
                    "date_joined": (
                        user.date_joined.isoformat() if user.date_joined else None
                    ),
                }
                return AuthResult(success=True, data={"user": user_data})
            else:
                return AuthResult(success=False, error="User not authenticated.")
        except Exception as e:
            return AuthResult(success=False, error=str(e))
