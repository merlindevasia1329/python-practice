def discount_price(price, discount=10):
    return price * (1 - discount / 100)

print(discount_price(1000))
print(discount_price(1000, 25))
print(discount_price(discount=50, price=800))