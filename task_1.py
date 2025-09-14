line = '1h 45m,360s,25m,30m 120s,2h 60s'
list = line.replace(' ' , ',').split(',')

total_minutes = 0

for i in list:
    time = i[-1]
    quantity = int(i[:-1])

    if time == 'h':              
        total_minutes += quantity * 60
    elif time == 'm':            
        total_minutes += quantity
    elif time == 's':            
        total_minutes += quantity // 60

print(total_minutes)