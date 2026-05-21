
from my_shop_module import Shop, Discount


print("1")
store = Shop("Rozetka", "Електроніка")


print(store.shop_name)
print(store.store_type)


store.describe_shop()
store.open_shop()



print("2")
shop1 = Shop("Silpo", "Продукти")
shop2 = Shop("Zara", "Одяг")
shop3 = Shop("Yakaboo", "Книги")

shop1.describe_shop()
shop2.describe_shop()
shop3.describe_shop()


print(" 3 & 4")

print(f"Початкова кількість товарів: {store.number_of_units}")


store.number_of_units = 15
print(f"Змінено вручну: {store.number_of_units}")


store.set_number_of_units(50)
print(f"Після set_number_of_units: {store.number_of_units}")


store.increment_number_of_units(10)
print(f"Після increment_number_of_units (+10): {store.number_of_units}")



print("5")

sale_items = ["Ноутбук", "Смартфон", "Навушники"]

store_discount = Discount("Rozetka-Sale", "Техніка зі знижкою", sale_items)

store_discount.get_discounts_products()



print("6")
all_store = Shop("Глобал Маркет", "Супермаркет")
all_store.describe_shop()
