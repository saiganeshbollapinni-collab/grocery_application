class Product:

    def __init__(self, name, price):
        self.name = name
        self.price = price


class GroceryStore:

    def __init__(self):
        self.products = []
        self.cart = []

    def add_product(self, name, price):
        product = Product(name, price)
        self.products.append(product)

    def show_products(self):
        print('\nAvailable products')
        for i, product in enumerate(self.products, start=1):
            print(f'{i}.{product.name}-Rs{product.price}')

    def add_to_cart(self, index, quantity):
        product = self.products[index - 1]
        self.cart.append((product, quantity))
        print(f'{product.name} added to cart.')

    def view_cart(self):
        print('\nyour cart')
        total = 0

        for product, quantity in self.cart:
            cost = product.price * quantity
            total += cost
            print(f'{product.name}*{quantity}=Rs{cost}')

    def check_out(self):
        self.view_cart()
        self.cart.clear()
        print('Thank you for shopping!')


def main():
    store = GroceryStore()

    store.add_product('apple', 100)
    store.add_product('milk', 60)
    store.add_product('bread', 80)
    store.add_product('eggs', 200)

    while True:
        print('\n=====Grocery App======')

        print('1.show products')
        print('2.Add to cart')
        print('3.View cart')
        print('4.check out')
        print('5.Exit')

        choice = input('Enter the choice:')

        if choice == '1':
            store.show_products()
        elif choice == '2':
            store.show_products()

            try:
                index = int(input('Enter the product number:'))
                quantity = int(input('Enter quantity:'))
                store.add_to_cart(index, quantity)
            except Exception:
                print('Invalid input!')

        elif choice == '3':
            store.view_cart()

        elif choice == '4':
            store.check_out()

        elif choice == '5':
            print('Exiting app')
            break
        else:
            print('Invalid choice!')


if __name__ == '__main__':
    main()