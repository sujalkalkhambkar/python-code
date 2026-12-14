import boto3

s3 = boto3.resource("s3")
  

def upload(s3,file,bucket,key):
    data = open(file,'rb')
    s3.Bucket(bucket).put_object(Key = key,Body = data)
    print("File is uploaded.")
file = "/home/sujal/python/backup/backup_2026-12-11.tar.gz"
bucket = "python"
key = "Backup_file"
upload(s3,file,bucket,key)    