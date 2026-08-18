"""
AI Usage Disclosure:
Generative AI tools were used during the drafting of this code to provide
the necessary templates and requirements. The final code has been thoroughly
tested, modified, and validated.
"""
import unittest
from abc import ABC, abstractmethod

class DiscountStrategy(ABC):
    """Abstract base class for discount behaviors."""
    @abstractmethod
    def calculate(self, price: float) -> float:
        pass

class StandardDiscount(DiscountStrategy):
    """Strategy that applies a percentage-based discount."""
    def __init__(self, rate: float):
        self.rate = rate

    def calculate(self, price: float) -> float:
        return price - (price * self.rate)

class NoDiscount(DiscountStrategy):
    """Strategy that applies no discount."""
    def calculate(self, price: float) -> float:
        return price

class CheckoutSession:
    """Context class that uses the interchangeable strategies."""
    def __init__(self, strategy: DiscountStrategy):
        self.strategy = strategy

    def process_total(self, price: float) -> float:
        return self.strategy.calculate(price)


#\\

class TestCheckoutSession(unittest.TestCase):
    
    def test_standard_discount_applied_correctly(self):
        # Arrange
        discount = StandardDiscount(0.15) #discount set to 15% ie .15
        cart = CheckoutSession(discount)
        
        # Act
        final_price = cart.process_total(100.0)
        
        # Assert
        self.assertEqual(final_price, 85.0)
        print("Standard discount calculated correctly.")

    def test_no_discount_returns_original_price(self):
        # Arrange
        discount = NoDiscount()
        cart = CheckoutSession(discount)
        
        # Act
        final_price = cart.process_total(150.0)
        
        # Assert
        self.assertEqual(final_price, 150.0)
        print("No discount behavior verified.")

    def test_zero_price_handling(self):
        # Arrange
        discount = StandardDiscount(0.50) #discount set to 50%
        cart = CheckoutSession(discount)
        
        # Act
        final_price = cart.process_total(0.0)
        
        # Assert
        self.assertEqual(final_price, 0.0)
        print("Zero price boundary handled correctly.")


#\\

def interactive_checkout():
    print("\n")
    print("Checkout")
    try:
        # Input: Original Price
        price_input = float(input("Enter the original price of the item: $"))
        
        # Input: Discount Selection
        print("\nSelect Discount Type:")
        print("1. No Discount")
        print("2. Standard Percentage Discount")
        choice = input("Enter choice (1 or 2): ")
        
        if choice == '1':
            strategy = NoDiscount()
        elif choice == '2':
            # Input: Specific Discount Rate
            rate_input = float(input("Enter discount percentage (e.g., 15 for 15%): "))
            rate = rate_input / 100.0
            strategy = StandardDiscount(rate)
        else:
            print("[!] Invalid choice. Defaulting to No Discount.")
            strategy = NoDiscount()
            
        # Processing and Output
        cart = CheckoutSession(strategy)
        final_price = cart.process_total(price_input)
        
        print(f"\nReceipt")
        print(f"Original Price: ${price_input:.2f}")
        print(f"Final Price:    ${final_price:.2f}")
        print("______________________\n")
        
    except ValueError:
        print("\nPlease enter numbers only.\n")


#\\

if __name__ == '__main__':
    print("Menu //")
    print("1. Run Interactive Checkout")
    print("2. Run Automated Unit Tests")
    print("3. Exit")
    
    user_choice = input("\nSelect an option (1 or 2): ")
    
    if user_choice == '1':
        interactive_checkout()
    elif user_choice == '2':
        print("\nRunning Unit Test")
        unittest.main(argv=[''], exit=False, verbosity=2)
    else:
        print("\n[!] Exiting program.")