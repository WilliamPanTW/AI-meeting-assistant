from google.cloud import storage

def list_bucket_files(bucket_name):
    """List all files inside the specified GCS bucket."""
    storage_client = storage.Client()
    bucket = storage_client.get_bucket(bucket_name)

    print(f"Files in bucket '{bucket_name}':")
    for blob in bucket.list_blobs():
        print(f"- {blob.name}  ({blob.size} bytes)")

def download_file(bucket_name, blob_name, local_path):
    """Download a single file from GCS to your local machine."""
    storage_client = storage.Client()

    bucket = storage_client.get_bucket(bucket_name)
    blob = bucket.blob(blob_name)

    blob.download_to_filename(local_path)

    print(f"Downloaded '{blob_name}' → '{local_path}'")


# list_bucket_files("foxconn_will_db")

download_file(
    bucket_name="foxconn_will_db",
    blob_name="worktips.pdf",            # GCS path
    local_path="foxconn_doc.pdf"               # local file path
)
