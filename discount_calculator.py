def calculate_discount(price, discount_percent):
    """
    Calculate the final price after applying a discount ONLY if discount_percent >= 20.
    """
    if discount_percent >= 20:
        return price * (1 - discount_percent / 100)
    return price


def main():
    print("=== Discount Calculator ===")
    price = float(input("Enter the original price: "))
    discount = float(input("Enter discount percentage: "))

    final_price = calculate_discount(price, discount)

    if final_price < price:
        print(f"Discount applied: {discount}%")
    else:
        print("No discount applied (discount must be 20% or higher).")

    print(f"Final price: {final_price:.2f}")


if __name__ == "__main__":
    main()
