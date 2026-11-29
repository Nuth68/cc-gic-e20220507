import posixpath
from collections import Counter
from urllib.parse import unquote_plus

import boto3
from botocore.exceptions import ClientError

s3 = boto3.client("s3")


def lambda_handler(event, context):
    buckets = set()

    for record in event.get("Records", []):
        bucket = record["s3"]["bucket"]["name"]
        source = unquote_plus(record["s3"]["object"]["key"])
        filename = posixpath.basename(source)
        extension = posixpath.splitext(filename)[1].lstrip(".").lower()

        if not extension:
            continue

        destination = f"{extension}/{filename}"
        buckets.add(bucket)

        if source == destination:
            continue

        print(f"Moving {source!r} to {destination!r}")

        try:
            s3.copy_object(
                Bucket=bucket,
                CopySource={"Bucket": bucket, "Key": source},
                Key=destination,
            )
        except ClientError as error:
            if error.response["Error"]["Code"] != "NoSuchKey":
                raise

            # A previous invocation may already have moved this file.
            s3.head_object(Bucket=bucket, Key=destination)
            print(f"File already exists at {destination!r}")
        else:
            s3.delete_object(Bucket=bucket, Key=source)

    results = {}
    paginator = s3.get_paginator("list_objects_v2")

    for bucket in sorted(buckets):
        counts = Counter()
        for page in paginator.paginate(Bucket=bucket):
            for obj in page.get("Contents", []):
                folder, separator, filename = obj["Key"].partition("/")
                if separator and filename and not filename.endswith("/"):
                    counts[folder] += 1

        for folder, count in sorted(counts.items()):
            print(f"We have {count} {folder} file(s).")

        results[bucket] = dict(counts)

    return results