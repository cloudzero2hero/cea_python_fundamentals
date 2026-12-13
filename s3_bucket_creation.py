# Python script to create name generator for S3 resource
import boto3
from s3_name_generator import generate_bucket_name
from botocore.exceptions import ClientError

# Uses boto3 to import the function from another python script
def create_bucket(project_name = "python-test"):
    """Create an S3 bucket in eu-west-2 with a generated name.
    Retries up to 10 passes if the name is unavailable.
    Returns the bucket name on success.
    """
    s3 = boto3.client("s3", region_name="eu-west-2")

# Failed names are stored in set so theyre not retried
    tried_names = set()
    max_attempts = 10
    range(max_attempts)

# For loop for 10 passes at creating name      
    for attempt in range (10):
        bucket_name = generate_bucket_name(project_name)

# Skip names that already failed    
        if bucket_name in tried_names:
            print(f"{bucket_name} already tried, skipping")
            continue

# Try/except structure to create bucket and handles unavailable names
        try:
            s3.create_bucket(
                Bucket= bucket_name,
                CreateBucketConfiguration={
                    'LocationConstraint': 'eu-west-2',
                })
            print(f"Created bucket: {bucket_name}")
            return bucket_name
            
# Except structure handles unavailable names & records name in set
        except (s3.exceptions.BucketAlreadyExists, s3.exceptions.BucketAlreadyOwnedByYou):
            print(f"{bucket_name} is unavailable, retrying...")
            tried_names.add(bucket_name)

# Print details then re-raise error for other faults in code to return error message
        except ClientError as e:
            print(e.response["Error"])
            raise

# After 10 attempts the function stops and displays this message
    print(f"{project_name} failed to create after {max_attempts} passes ({len(tried_names)} distinct names tried)")
    
if __name__ == "__main__":

    create_bucket()
