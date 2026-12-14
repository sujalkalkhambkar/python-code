import os
import datetime
import shutil

def backup(source,destination):
    today = datetime.date.today()
    backup_name = os.path.join(destination,f"backup_{today}.tar.gz")
    shutil.make_archive(backup_name.replace('.tar.gz',''),'gztar',source)
source = "/home/sujal/python"
destination = "/home/sujal/python/backup"   
backup(source,destination)