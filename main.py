
user_ip=input("Enter IP addresses separated by commas in the format XXX.XXX.XXX.XXX: ")
user_ip=user_ip.split(",")
ips=[]
wrongIP=[]


def ip_length():
        for part in user_ip:
                ips.append((part.split(".")))
                for part in ips:
                        if len(part) != 4:
                                if part not in wrongIP:
                                        wrongIP.append(part)
                                        break
                        
   
def ipisnr():
        for part in ips:
                for i in part:
                   if not (i.strip()).isnumeric():
                          if part not in wrongIP:
                                        wrongIP.append(part)
                                        break
                   elif 0>int(i) or int(i)>255:
                           if part not in wrongIP:
                                        wrongIP.append(part)
                                        break        
ip_length()            
ipisnr()
 
for wrongip in wrongIP:
        ips.remove(wrongip)
   
for ip_parts in ips:
        if ip_parts[0] == "169" and ip_parts[1] == "254":
                print(".".join(ip_parts).strip()," -> APIPA")
        elif ip_parts[0]== "127":
                print(".".join(ip_parts).strip()," -> Loopback")
        elif ip_parts[0] == "10":
               print(".".join(ip_parts).strip()," -> Private")
        elif ip_parts[0] == "192" and ip_parts[1] == "168":
                print(".".join(ip_parts).strip()," -> Private")
        elif ip_parts[0] =="172" and 15<int(ip_parts[1]) <32:
                print(".".join(ip_parts).strip()," -> Private")
        else:
                print(".".join(ip_parts).strip()," -> Public")
print("Wrong IP addresses: ")
if len(wrongIP)==0:
        print("None")
else:
        for wrongip in wrongIP:
                print("- ", ".".join(wrongip).strip())

    