sandwich_orders =['chicken','bee','letuce','tuna','tomato']
finished_sandwich = []
while sandwich_orders:
    current_sandwich= sandwich_orders.pop(0)
    print(f"I made your {current_sandwich}sandwich.")
    finished_sandwich.append(current_sandwich)
print("\nFinished sandwich:")
for sandwich in finished_sandwich:print(sandwich)