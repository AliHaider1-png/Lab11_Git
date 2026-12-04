# CS-117 Introduction to ICT - Lab 10
# Digital File Storage & Transfer Estimator
# Name: Ali Haider | CMS ID: 587868
#
# ALGORITHM (Input -> Processing -> Output)
#   START
#   INPUT  student_name, file_count, average_size_mb, upload_speed_mbps
#   COMPUTE total_mb = file_count * average_size_mb
#   COMPUTE total_gb = total_mb / 1024
#   COMPUTE total_megabits = total_mb * 8
#   COMPUTE transfer_seconds = total_megabits / upload_speed_mbps
#   COMPUTE transfer_minutes = transfer_seconds / 60
#   OUTPUT student_name, total_mb, total_gb, transfer_seconds, transfer_minutes
#   END
#
# Note: transfer time is "ideal" - it ignores overhead, congestion and server limits.

# Input section
student_name = input("Enter your name: ")
file_count = int(input("Enter number of files: "))
average_size_mb = float(input("Enter average file size in MB: "))
upload_speed_mbps = float(input("Enter upload speed in Mbps: "))

# Calculation section
total_mb = file_count * average_size_mb      # total storage in MB
total_gb = total_mb / 1024                   # 1 GB = 1024 MB
total_megabits = total_mb * 8                # 1 byte = 8 bits, so MB -> megabits

transfer_seconds = total_megabits / upload_speed_mbps   # megabits / (megabits per second)
transfer_minutes = transfer_seconds / 60                # 60 seconds = 1 minute

# Output section
print("Student:", student_name)
print("Total storage (MB):", total_mb)
print("Approx. total storage (GB):", total_gb)
print("Ideal transfer time (seconds):", transfer_seconds)
print("Ideal transfer time (minutes):", transfer_minutes)
print("Storage in GB rounded:", round(total_gb, 2))
print("Transfer time in minutes rounded:", round(transfer_minutes, 2))
print("Storage conversion: 1024 MB = 1 GB")