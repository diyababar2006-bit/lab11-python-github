# Lab 10: Digital File Storage & Transfer Estimator

# --- INPUT: ask the user for values and convert text to numbers ---
student_name = input("Enter your name: ")
file_count = int(input("Enter number of files: "))
average_size_mb = float(input("Enter average file size in MB: "))
upload_speed_mbps = float(input("Enter upload speed in Mbps: "))

# --- PROCESSING: storage calculations ---
total_mb = file_count * average_size_mb
total_gb = total_mb / 1024

# Convert MB to megabits because internet speed is measured in Mbps (1 byte = 8 bits)
total_megabits = total_mb * 8

# Ideal transfer time (ignores real-world delays)
transfer_seconds = total_megabits / upload_speed_mbps
transfer_minutes = transfer_seconds / 60

# --- OUTPUT: show the results ---
print("Student:", student_name)
print("Total storage (MB):", total_mb)
print("Approx. total storage (GB):", total_gb)
print("Ideal transfer time (seconds):", transfer_seconds)
print("Ideal transfer time (minutes):", transfer_minutes)
# Add with the other inputs
number_of_backup_copies = int(input("Enter number of backup copies: "))

# Add in the calculations
total_storage_with_backups_mb = total_mb * number_of_backup_copies

# Add at the end with the other prints
print("Total storage needed for all copies:", total_storage_with_backups_mb, "MB")
