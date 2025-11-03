# Program to calculate the difference between two military times

# 1. Get input from the user
start_time_str = input("please enter the start time: ")
end_time_str = input("please enter the end time: ")

# 2. Convert the start time string (e.g., "0900") into total minutes from midnight
#    - First two characters are the hour
#    - Last two characters are the minutes
start_hour = int(start_time_str[0:2])
start_minute = int(start_time_str[2:4])
start_total_minutes = start_hour * 60 + start_minute

# 3. Convert the end time string into total minutes from midnight
end_hour = int(end_time_str[0:2])
end_minute = int(end_time_str[2:4])
end_total_minutes = end_hour * 60 + end_minute

# 4. Calculate the difference in minutes
difference_minutes = end_total_minutes - start_total_minutes

# 5. Convert the total difference in minutes back into hours and minutes
#    - Use floor division (//) to get the whole hours
#    - Use modulus (%) to get the remaining minutes
hours_diff = difference_minutes // 60
minutes_diff = difference_minutes % 60

# 6. Print the final result in the required format
print(f"{hours_diff} hours and {minutes_diff} minutes")
