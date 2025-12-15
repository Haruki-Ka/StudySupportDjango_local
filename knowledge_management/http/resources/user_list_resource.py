class UserListResource:
    def parse_response(self, users):
        """
        ユーザー一覧のレスポンスを整形する
        """
        user_list = []

        for user in users:
            user_data = {
                "id": user.id,
                "username": user.username,
                "email": user.email,
                "first_name": user.first_name,
                "last_name": user.last_name,
                "is_active": user.is_active,
                "is_staff": user.is_staff,
                "is_superuser": user.is_superuser,
                "date_joined": (
                    user.date_joined.isoformat() if user.date_joined else None
                ),
                "last_login": user.last_login.isoformat() if user.last_login else None,
            }

            # フルネーム
            full_name = f"{user.first_name} {user.last_name}".strip()
            if full_name:
                user_data["full_name"] = full_name

            user_list.append(user_data)

        return {"success": True, "users": user_list}
