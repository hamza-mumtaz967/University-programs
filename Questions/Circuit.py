# parallel and serries circuit resistance calculator
#r6 and r7 in parallel solved first then are series with r1 to r5,r3 the r4 and r2 are parallel and then series with r1

r1 = float(input("Enter the resistance value for r1 (in ohms): "))
r2 = float(input("Enter the resistance value for r2 (in ohms): "))
r3 = float(input("Enter the resistance value for r3 (in ohms): "))
r4 = float(input("Enter the resistance value for r4 (in ohms): "))
r5 = float(input("Enter the resistance value for r5 (in ohms): "))
r6 = float(input("Enter the resistance value for r6 (in ohms): "))
r7 = float(input("Enter the resistance value for r7 (in ohms): "))
# Calculate r6 and r7 in parallel
if r6 == 0 or r7 == 0:
    r67_parallel = 0   
else:
    r67_parallel = 1 / (1/r6 + 1/r7)
# Calculate total resistance in series with r1 to r5 and r3
total_resistance_series = r1 + r2 + r3 + r4 + r5
# Calculate r4 and r2 in parallel
if r4 == 0 or r2 == 0:
    r42_parallel = 0
else:
    r42_parallel = 1 / (1/r4 + 1/r2)
# Final total resistance
final_total_resistance = total_resistance_series + r67_parallel + r42_parallel
# Print the final total resistance
print(f"The final total resistance of the circuit is: {final_total_resistance} ohms")

