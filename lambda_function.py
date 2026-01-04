import boto3
from botocore.exceptions import ClientError

def lambda_handler(event, context):
    s3 = boto3.client('s3')

    response = s3.list_buckets()
    buckets = response['Buckets']

    public_buckets = []

    for bucket in buckets:
        bucket_name = bucket['Name']

        try:
            pab = s3.get_public_access_block(Bucket=bucket_name)
            config = pab['PublicAccessBlockConfiguration']

            if not all(config.values()):
                public_buckets.append(bucket_name)
                print(f"🚨 Public bucket detected: {bucket_name}")
            else:
                print(f"✅ Safe bucket: {bucket_name}")

        except ClientError as e:
            if e.response['Error']['Code'] == 'NoSuchPublicAccessBlockConfiguration':
                public_buckets.append(bucket_name)
                print(f"🚨 Public bucket (no block): {bucket_name}")
            else:
                print(f"⚠️ Error checking {bucket_name}: {str(e)}")

    print("\n=== SECURITY REPORT ===")
    print(f"Total buckets: {len(buckets)}")
    print(f"Public buckets: {len(public_buckets)}")
    print(f"I made a local change to code !")
    

    return {
        'statusCode': 200,
        'public_buckets': public_buckets
    }
