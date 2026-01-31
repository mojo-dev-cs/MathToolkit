import math

def calculate_derivative(func_type, x):
    # Simple power rule simulation for common functions
    if func_type == "x^2": return 2 * x
    if func_type == "x^3": return 3 * (x**2)
    return "Function type not supported yet!"

def trading_calc(entry, exit, lot_size):
    # Standard Gold (XAU/USD) pip calculation
    pips = (exit - entry) * 10
    profit = pips * lot_size
    return pips, profit

def main():
    print("--- MOJO-DEV-CS MATH & TRADING TOOLKIT ---")
    print("1. Math Operations (Calculus/Vectors)")
    print("2. XAU/USD Profit Calculator")
    mode = input("Select mode (1/2): ")

    if mode == '1':
        print("\n--- Math Mode ---")
        print("1. Power Rule Derivative (x^2)")
        print("2. Vector Magnitude (3D)")
        sub_choice = input("Choice: ")
        if sub_choice == '1':
            val = float(input("Enter x value: "))
            print(f"f'(x) of x^2 at {val} is: {calculate_derivative('x^2', val)}")
        elif sub_choice == '2':
            x, y, z = map(float, input("Enter components (x y z): ").split())
            mag = math.sqrt(x**2 + y**2 + z**2)
            print(f"Vector Magnitude: {mag:.2f}")

    elif mode == '2':
        print("\n--- XAU/USD Mode ---")
        ent = float(input("Entry Price: "))
        ext = float(input("Exit Price: "))
        lot = float(input("Lot Size: "))
        pips, profit = trading_calc(ent, ext, lot)
        print(f"Total Pips: {pips:.1f} | Profit: ${profit:.2f}")

if __name__ == "__main__":
    main()