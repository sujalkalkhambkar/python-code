import boto3

s3 = boto3.resource('s3')

def create_bucket(s3):
    s3.create_bucket(Bucket = "sujjaaa",
                     CreateBucketConfiguration = {
                         'LocationConstraint':'us-east-2',
                     },)
    print("Bucket is created.")
create_bucket(s3) 

def upload(s3,file_name,bucket_name,key_name):
    data = open(file_name,'rb')
    s3.Bucket(bucket_name).put_object(Key = key_name,Body = data)
    print("Backup is uploaded!")
bucket_name = "sujjaaa"
file_name = "/home/sujal/python/backup/backup2026-12-22.tar.gz"
key_name = "Backup_1"
upload(s3,file_name,bucket_name,key_name)

def list_buckets(s3):
    for bucket in s3.buckets.all():
        print(bucket.name)
        
list_buckets(s3)    