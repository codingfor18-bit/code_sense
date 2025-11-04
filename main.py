import kagglehub

# Download latest version
path = kagglehub.dataset_download("gvidalguiresse/playstation-sales-and-metadata-ps3ps4ps5")

print("Path to dataset files:", path)
