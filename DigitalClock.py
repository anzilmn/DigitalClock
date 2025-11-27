import time

while True:
    current_time = time.strftime("%I:%M:%S %p", time.localtime())
    current_date = time.strftime("%B %d, %Y - %A", time.localtime())
    print(f"Date: {current_date}   Time: {current_time}", end='\r')
    time.sleep(1)
