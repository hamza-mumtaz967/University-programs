r1 = float(input("Enter R1"))
r2 = float(input("Enter R2"))
r3 = float(input("Enter R3"))
r4 = float(input("Enter R4"))
r5 = float(input("Enter R5"))
r6 = float(input("Enter R6"))
r7 = float(input("Enter R7"))
if r4 == 0 and r5 == 0:
    r45_parallel = 0
else:
    r45_parallel = 1 / (1/r4 + 1/r5)
print("the result of r4 and r5 parallel is", r45_parallel, "ohms")
r45_series = r3 + r45_parallel
print("The result of r3 series with R45 parallel is", r45_series)
r45_2_parallel = 1 / (1/r2 + 1/r45_series)
print("The result of r45 parallel with 2 is", r45_2_parallel)
if r6 == 0 and r7 == 0:
    r67_parallel = 0
else:
    r67_parallel = 1 / (1/r6 + 1/r7)
print("The Result of r6 and r7 in parallel is", r67_parallel)
final_result = r67_parallel + r45_2_parallel + r45_parallel + r45_series + 1
print("The total resistance is", final_result)