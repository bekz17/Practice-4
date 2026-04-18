from datetime import datetime, timedelta

# Current date and time
now = datetime.now()
print("Current date and time:", now)

# Create specific date
date1 = datetime(2024, 1, 1)
print("Specific date:", date1)

# Formatting date
formatted = now.strftime("%Y-%m-%d %H:%M:%S")
print("Formatted date:", formatted)

# Time difference
future = now + timedelta(days=5)
diff = future - now
print("Difference:", diff)

# Another example
past = datetime(2023, 1, 1)
difference = now - past
print("Days since 2023:", difference.days)