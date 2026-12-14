import boto3

s3 = boto3.resource('s3')

def create_bucket(s3):
    s3.create_bucket(Bucket = "python",
                     CreateBucketConfiguration = {
                         'LocationConstraint':'us-east-2',
                     },)
    print("Bucket is created.")
create_bucket(s3)  