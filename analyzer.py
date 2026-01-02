with open("system.log",'r') as file:
    lines = file.readlines()
    log_counts = {}
    for line in lines:
        
        lines_list =  line.strip().split()
        
        if lines_list[0] in log_counts:
            log_counts[lines_list[0]] +=1
        else:
            log_counts[lines_list[0]] =1

    print(log_counts)