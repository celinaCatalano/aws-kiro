#!/usr/bin/env python3
"""Upload a local folder to S3, optionally invalidating a CloudFront distribution."""
import os
import mimetypes
import boto3
import click
from rich.console import Console
from rich.progress import track

console = Console()


@click.command()
@click.option("--src", required=True, help="Local folder to upload")
@click.option("--bucket", required=True, help="S3 bucket name")
@click.option("--prefix", default="", help="S3 key prefix")
@click.option("--distribution-id", default=None, help="CloudFront distribution ID to invalidate")
@click.option("--region", default="us-east-1")
@click.option("--profile", default=None)
def main(src, bucket, prefix, distribution_id, region, profile):
    """Sync a local folder to S3."""
    session = boto3.Session(region_name=region, profile_name=profile)
    s3 = session.client("s3")

    files = []
    for root, _, filenames in os.walk(src):
        for f in filenames:
            files.append(os.path.join(root, f))

    for path in track(files, description="Uploading…"):
        key = prefix + os.path.relpath(path, src).replace("\\", "/")
        content_type, _ = mimetypes.guess_type(path)
        extra = {"ContentType": content_type or "application/octet-stream"}
        s3.upload_file(path, bucket, key, ExtraArgs=extra)

    console.print(f"[green]✓[/green] Uploaded {len(files)} files to s3://{bucket}/{prefix}")

    if distribution_id:
        cf = session.client("cloudfront")
        cf.create_invalidation(
            DistributionId=distribution_id,
            InvalidationBatch={
                "Paths": {"Quantity": 1, "Items": ["/*"]},
                "CallerReference": str(os.urandom(8).hex()),
            },
        )
        console.print(f"[green]✓[/green] CloudFront invalidation created for {distribution_id}")


if __name__ == "__main__":
    main()
