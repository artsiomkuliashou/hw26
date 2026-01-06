#python script creates a file "script1_result.txt" if it does not exist or clears it before writing

import subprocess

iplist = input("Enter IP adress or IP adresses separated by spaces: ").split()
open('script1_result.txt', 'w').close()
for ip in iplist:
    subprocess.call(f"echo '_____________________________________________' >> ./script1_result.txt", shell=True)
    subprocess.call(f"ping -c 4 {ip} >> ./script1_result.txt", shell=True)
print (f"COMPLETED! result ping test in file script1_result.txt")
