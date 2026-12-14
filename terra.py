import subprocess

def terra_run(command):
    process = subprocess.run(command,shell=True,check=True)
    print(process)
directory = "/home/sujal/tf-practice/day02"
# command = f"terraform -chdir={directory} init"
command = f"terraform -chdir={directory} destroy -auto-approve"

terra_run(command)   