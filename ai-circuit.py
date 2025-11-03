# Circuit Resistance Solver for the specific diagram

def calculate_parallel_resistance(r1, r2):
    """
    Calculates the equivalent resistance of two resistors in parallel.
    Handles the case where one resistance might be zero.
    """
    if r1 == 0 or r2 == 0:
        return 0.0  # If one path has zero resistance, the total is zero.
    return 1 / (1/r1 + 1/r2)

# --- Main Program ---
try:
    print("--- Circuit Resistance Solver (for the given diagram) ---")
    
    # 1. Get resistance values for all 7 resistors from the user
    r1 = float(input("Enter resistance for R1 (in ohms): "))
    r2 = float(input("Enter resistance for R2 (in ohms): "))
    r3 = float(input("Enter resistance for R3 (in ohms): "))
    r4 = float(input("Enter resistance for R4 (in ohms): "))
    r5 = float(input("Enter resistance for R5 (in ohms): "))
    r6 = float(input("Enter resistance for R6 (in ohms): "))
    r7 = float(input("Enter resistance for R7 (in ohms): "))

    print("\n--- Calculation Steps ---")

    # Step 1: Calculate R4 and R5 in parallel
    r4_r5_parallel = calculate_parallel_resistance(r4, r5)
    print(f"Step 1: R4 || R5 = {r4_r5_parallel:.2f} ohms")

    # Step 2: Add R3 in series with the result from Step 1
    r3_r45_series = r3 + r4_r5_parallel
    print(f"Step 2: R3 + (R4 || R5) = {r3_r45_series:.2f} ohms")

    # Step 3: Calculate R2 in parallel with the result from Step 2
    r2_r345_parallel = calculate_parallel_resistance(r2, r3_r45_series)
    print(f"Step 3: R2 || (R3 + (R4 || R5)) = {r2_r345_parallel:.2f} ohms")

    # Step 4: Calculate R6 and R7 in parallel
    r6_r7_parallel = calculate_parallel_resistance(r6, r7)
    print(f"Step 4: R6 || R7 = {r6_r7_parallel:.2f} ohms")

    # Step 5: Add the results of Step 3 and Step 4 in series
    middle_block_series = r2_r345_parallel + r6_r7_parallel
    print(f"Step 5: (Result of Step 3) + (Result of Step 4) = {middle_block_series:.2f} ohms")

    # Step 6: Finally, add R1 in series with the result from Step 5
    total_resistance = r1 + middle_block_series
    print(f"Step 6: R1 + (Result of Step 5) = {total_resistance:.2f} ohms")

    # --- Final Result ---
    print("\n--- Final Result ---")
    print(f"The total equivalent resistance of the circuit is: {total_resistance:.2f} ohms")

except ValueError:
    print("\nError: Please enter valid numbers for all resistances.")
except ZeroDivisionError:
    print("\nError: Resistance cannot be zero in a parallel branch.")
