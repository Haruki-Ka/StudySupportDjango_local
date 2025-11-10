from ..repositories.list_user_repository import UserListRepository


class UserListUseCase:
    def execute(self):
        repository = UserListRepository()
        return repository.get_users()
