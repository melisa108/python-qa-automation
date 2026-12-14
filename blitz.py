def find_user(users, user_id):
    for user in users:
        if user["id"] == user_id:
            return user
    return None

users = [{"id": 1, "name": "Anna"},
         {"id": 2, "name": "Liza"}]
print(find_user(users, 2))

assert find_user(users, 1) == {"id": 1, "name": "Anna"}
assert find_user(users, 2) == {"id": 2, "name": "Liza"}
assert find_user(users, None) == None
assert find_user([]) == []

