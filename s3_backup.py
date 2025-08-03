"""
This is a script to backup from local to AWS s3
boto3 is that library used to do AWS task using Python
"""

import boto3 

s3 = boto3.resource("s3")
def show_buckets(s3):
    for bucket in s3.buckets.all():
        print(bucket.name)


def create_bucket(s3,bucket_name,region):
    s3.create_bucket(Bucket=bucket_name,
                     CreateBucketConfiguration={
                    'LocationConstraint': region ,
                },)

def upload_backup(s3,file_name,bucket_name,key_name):

    data = open(file_name, 'rb')
    s3.Bucket(bucket_name).put_object(key=key_name, Body=data)
    print("backup uploaded successfully")

bucket_name = "python-for-swarnendu"
region = "ap-south-1"

#create_bucket(s3)
#show_buckets(s3)
file_name = "/home/swarnendu-kar/Documents/swarnendu/Python-for-devops/backups/backup_2025-08-02.tar.gz"
upload_backup(s3,file_name,bucket_name,"my-backup.tar.gz")