import psutil   # Library to get system info (CPU, RAM, DISK)
import socket   # used to test internet connection
from datetime import datetime # used to get current date/time

def check_cpu():
    return psutil.cpu_percent(interval=1)  # gets CPU usage percentage over 1 second

def check_memory():
    memory = psutil.virtual_memory() # gets memory (RAM) details
    return memory.percent # returns % of RAM being used

def check_disk():
    disk = psutil.disk_usage('/') # checks disk usage ("/" is main drive)
    return disk.percent # returns the %f disk used

def check_internet():
    try:
        socket.create_connection(('8.8.8.8', 53), timeout=3)
        return True
    except OSError:
        return False

def generate_recommendations(cpu, memory, disk, internet):
    recommendations = [] # store messages

    if cpu > 85:
        recommendations.append('CPU is too high') #warns CPU high

    if memory > 85:
        recommendations.append('Memory is too high.Close apps.') #warns RAM is high

    if disk > 90:
        recommendations.append('Disk is too high. Clean files') #warns storage is high

    if not internet:
        recommendations.append('Internet is disabled.') # warns internet failure

    if not recommendations:
        recommendations.append("No major issues detected.")
        # // default message if everything is fine

    return recommendations
    # // return list of messages

def save_report(cpu, memory, disk, internet, recommendations):
    filename = '../../OneDrive/Desktop/System_health_report.txt'
    # name of output file
    with open(filename, 'a') as file:

        file.write("=== AI-Assisted System Health Checks ===\n")
        file.write(f"Time: {datetime.now()}\n") # write time

        file.write(f"CPU: {cpu}%\n")
        file.write(f"Memory: {memory}%\n")
        file.write(f"Disk: {disk}%\n")
        file.write(f"Internet: {internet}\n\n")

        file.write(f"Recommendations: {recommendations}\n")

        for item in recommendations:
            file.write(f" - {item}\n")
            # write each recommendation

def main():
    cpu = check_cpu() #store CPU result
    memory = check_memory()    #store RAM result
    disk = check_disk()    #store disk result
    internet = check_internet()  #store internet result

    recommendations = generate_recommendations(cpu, memory, disk, internet)
    #save report file
    save_report(cpu, memory, disk, internet, recommendations)

    print("=== System Health Checker ===")
    print(f"Time: {datetime.now()}")
    print(f"CPU Usage: {cpu}%")
    print(f"Memory Usage: {memory}%")
    print(f"Disk Usage: {disk}%")
    print(f"Internet Network Usage: {internet}")

    print("\nRecommendations:")
    for item in recommendations:
        print(item)
    print("\nReport saved as system_health_report.txt")

if __name__ == "__main__":
    main()