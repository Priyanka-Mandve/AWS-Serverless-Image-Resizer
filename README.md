# AWS Serverless Image Resizer

## Project Overview

This project automatically resizes images uploaded to an Amazon S3 bucket using AWS Lambda.

## AWS Services Used

- AWS Lambda
- Amazon S3
- IAM
- CloudWatch
- Lambda Layers (Pillow)

## Architecture

User Uploads Image
        |
        v
Source S3 Bucket
        |
        v
S3 Event Trigger
        |
        v
AWS Lambda
        |
        v
Resize Image using Pillow
        |
        v
Destination S3 Bucket

## Features

- Automatic image resizing
- Serverless architecture
- Event-driven processing
- CloudWatch monitoring

## Result

When an image is uploaded to the source bucket, Lambda automatically resizes it and stores the resized version in the destination bucket.