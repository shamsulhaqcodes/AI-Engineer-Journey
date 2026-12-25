import requests
from tqdm import tqdm

url = "https://vscode.download.prss.microsoft.com/dbazure/download/stable/5333c1dd678257d8b3d71cbd683e0923ad2d3d0d/VSCodeUserSetup-x64-1.151.1.exe"
r = requests.get(url, stream=True)
totalExpectedBytes = int(r.headers["Content-Length"])
bytesRecieved = 0

with tqdm(total=totalExpectedBytes, unit="B", unit_scale=True) as progress_bar:
    with open("vscode.exe", 'wb') as f:
        for chunk in r.iter_content(chunk_size=128):
            # print(f"{bytesRecieved} out of total {totalExpectedBytes}")
            progress_bar.update(128)
            f.write(chunk)
            bytesRecieved += 128