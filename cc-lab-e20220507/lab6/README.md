# Cloud Lab 6 Submission — S3 Events with AWS Lambda

- **Student name:** Prave Vinuth
- **Student ID:** e20220507
- **Learner Lab user name:** voclabs/user5622990=PRAVE_VINUTH
- **Bucket name:** `my-bucket-948348353330`
- **Date completed:** 29 November 2026

---

## Files sorted by type

The evidence shows `simple.png` being processed and moved to the `png/` prefix, giving it the S3 key `png/simple.png`. The log reports one PNG file.

![Uploaded file moved into its type folder](images/01-s3-organized.png)

## CloudWatch logs

The log stream shows the Lambda invocation, the move from `simple.png` to `png/simple.png`, the PNG count, and the invocation completing.

![CloudWatch log events](images/02-cloudwatch-logs.png)

## Function code

The lab template calls for the function source at [lambda_function.py](lambda_function.py). That source file was not present with the provided lab files.

---

## Questions

1. When I upload the file, Amazon S3 stores the object and sends an object-created event for the upload. The event notification invokes the Lambda function. Lambda runs the function with the event details; the function processes and moves the object to the `png/` prefix. The function writes its messages to CloudWatch Logs, where the invocation and result can be inspected.

2. The trigger was limited to **PUT** so the function responds to files uploaded with a PUT request. **All object create events** also includes other ways of creating objects, such as POST, copy, and multipart upload completion. Since this function writes a new object to the same bucket, broadly matching object creation could cause its output to invoke the function again. Restricting the event type and/or filtering the input prefix avoids unintended repeated processing.

3. `LabRole` needs two kinds of access: permission to read and write the S3 objects involved in the move (including deleting the original after copying, if implemented as copy-and-delete), and permission to write execution logs to CloudWatch Logs.

4. AWS Lambda runs the code on AWS-managed compute when the event invokes it; I did not need to manage a server. Lambda charges are based mainly on the number of requests and the duration and memory used. The S3 and CloudWatch resources can also have their own usage charges.

## Problems and how I solved them (optional)

I confirmed the result in both places: CloudWatch logged the move to `png/simple.png`, and the S3 object details showed the object under the `png/` prefix.

## AI note (optional)

<!-- Add one suggestion from an AI tool and how you checked it, if applicable. -->

## Clean up

- [ ] Lambda function deleted.
- [ ] S3 bucket emptied and deleted.
- [ ] CloudWatch log group deleted, if required by the lab.
