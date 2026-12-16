# 01. Поиск пользователя
def find_user(users, user_id):
    # print(f"Input users: {users}")
    # print(f"Target user ID: {user_id}")

    for user in users:
        # print(f"Current user: {user}")

        matches = user["id"] == user_id
        # print(f"ID matches: {matches}")

        if matches:
            # print(f"Returning user: {user}")
            return user

    # print("Returning None: no matching user found")
    return None


users = [{"id": 1, "name": "Anna"},
         {"id": 2, "name": "Liza"}]

assert find_user(users, 1) == {"id": 1, "name": "Anna"}
assert find_user(users, 2) == {"id": 2, "name": "Liza"}
assert find_user(users, None) is None
assert find_user([], 2) is None

# print(f"Result: {find_user(users, 2)}")
find_user(users, 2)


#  02. Количество заказов по статусам
def count_by_status(orders):
    counts = {}
    for order in orders:
        status = order["status"]
        # print(f"status: {status}")
        if status not in counts:
            counts[status] = 1
            # print(f"counts: {counts}")
        elif status in counts:
            counts[status] += 1
            # print(f"counts: {counts}")
    return counts


orders = [{"status": "PAID"}, {"status": "NEW"},
          {"status": "PAID"}]

count_by_status(orders)
# print(count_by_status(orders))
assert count_by_status(orders) == {'PAID': 2, 'NEW': 1}
assert count_by_status([{"status": "PAID"}, {"status": "PAID"}, {"status": "PAID"}]) == {'PAID': 3}
assert count_by_status([]) == {}


# 03. Проверка email в ответе API
def has_email(user):
    if "email" not in user or user["email"] == "":
        return False
    return True


# print(has_email({"email": "a@example.com"}))
# print(has_email({"email": ""}))
# print(has_email({"id": 15}))

assert has_email({"email": "a@example.com"}) == True
assert has_email({"email": ""}) == False
assert has_email({"id": 15}) == False


# 04. Проверка полей заказа
def validate_order(order):
    errors = []
    if order["quantity"] < 1:
        errors.append("invalid_quantity")
        # print(errors)
    if order["address"] == "":
        errors.append("address_required")
        # print(errors)
    return errors


order = {"quantity": 0, "address": ""}
validate_order(order)

assert validate_order(order) == ['invalid_quantity', 'address_required']
assert validate_order({"quantity": 0, "address": "via Jacopo 22"}) == ['invalid_quantity']
assert validate_order({"quantity": 5, "address": ""}) == ['address_required']


# 05. Стоимость товаров в корзине
def cart_total(cart, products):
    total = 0

    for item in cart:
        # print(f"Cart item: {item}")

        for product in products:
            # print(f"Checking product: {product}")

            if product["id"] == item["product_id"]:
                total += product["price"] * item["quantity"]
                # print(f"Match found. Total: {total}")
                break

    return total


products = [{"id": 1, "price": 100},
            {"id": 2, "price": 300}]
cart = [{"product_id": 2, "quantity": 2},
        {"product_id": 1, "quantity": 1}]
cart_total(cart, products)

assert cart_total(cart, products) == 700
assert cart_total([{"product_id": 2, "quantity": 2},
                   {"product_id": 1, "quantity": 1}],
                  [{"id": 1, "price": 100},
                   {"id": 2, "price": 300}]
                  ) == 700
assert cart_total([], [{"id": 1, "price": 100},
            {"id": 2, "price": 300}] ) == 0

# 06. Повторяющиеся ID товаров
def duplicate_ids(ids):
    seen = []
    duplicates = []
    for product_id in ids:
        # print(f"Current ID: {product_id}")
        if product_id in seen:
            if product_id not in duplicates:
                duplicates.append(product_id)
            # print(f"Added to duplicates: {product_id}")
        else:
            seen.append(product_id)
            # print(f"First occurrence, added to seen: {product_id}")

        # print(f"Seen: {seen}")
        # print(f"Duplicates: {duplicates}")

    # print(f"Returning: {duplicates}")
    return duplicates

ids = [11, 12, 11, 13, 11, 12]
duplicate_ids(ids)

# assert duplicate_ids(ids) == [11, 12]
# assert duplicate_ids([11, 11, 11, 11]) == [11]
# assert duplicate_ids([11, 12, 13, 14]) ==[]
