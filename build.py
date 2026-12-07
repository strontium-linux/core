# Strontium Linux build script
#
# Contributions are welcomed for this script! Improvements and bug fixes will be considered given that is has a
# meaningful purpose and is not AI generated as stated in our contribution policy.
#
# Refer to OSBuild image-builder documentation at https://osbuild.org/docs/developer-guide/projects/image-builder
# Manifest documentation can be found at https://osbuild.org/docs/developer-guide/projects/osbuild/manifest

import os, subprocess, json, urllib.request, hashlib, tarfile, shutil
from pathlib import Path

STRONTIANITE_URL = "https://github.com/strontium-linux/strontianite/releases/download/v1.1.0/strontianite-linux-x64.tar.gz"


def extract_strontianite():
    print("Extracting Strontianite")
    
    urllib.request.urlretrieve(STRONTIANITE_URL, "out/work/strontianite.tar.gz")

    with tarfile.open("out/work/strontianite.tar.gz", "r:gz") as tar:
        tar.extractall(path="out/work/strontianite")


def get_checksum(filepath: Path) -> str:
    with open(filepath, "rb") as f:
        return f"sha256:{hashlib.file_digest(f, 'sha256').hexdigest()}"


def build_home():
    print(f"Building Strontium Home")

    print("Generating manifest")

    os.makedirs(f"out/manifests", exist_ok=True)

    result = subprocess.run(
        [
            "image-builder",
            "manifest",
            "--blueprint",
            "blueprint-home.toml",
            "image-installer",
        ],
        capture_output=True,
        text=True,
    )
    if result.returncode != 0:
        print(f"Failed to generate manifest: {result.stderr}")
        return

    data = json.loads(result.stdout)

    extract_strontianite()

    file_sources = {"items": {}}

    new_stages = [
        {
            "type": "org.osbuild.mkdir",
            "options": {"paths": []},
        },
        {
            "type": "org.osbuild.copy",
            "options": {"paths": []},
        },
        {
            "type": "org.osbuild.chmod",
            "options": {
                "items": {"/opt/strontianite/bundle/strontianite": {"mode": "0755"}}
            },
        },
    ]

    mkdir_paths: list[dict[str, str | bool]] = [
        {"path": "/opt/strontianite", "parents": True}
    ]

    copy_paths: list[dict[str, str]] = []
    references: list[str] = []

    for filepath in Path("out/work/strontianite").rglob("*"):
        relative_path = filepath.relative_to("out/work/strontianite")
        if filepath.is_file():
            checksum = get_checksum(filepath)
            file_sources["items"][checksum] = {"url": filepath.absolute().as_uri()}
            copy_paths.append(
                {
                    "from": f"input://file/{checksum}",
                    "to": f"tree:///opt/strontianite/{str(relative_path)}",
                }
            )
            references.append(checksum)
        elif filepath.is_dir():
            mkdir_paths.append(
                {"path": f"/opt/strontianite/{str(relative_path)}", "parents": True}
            )

    # org.osbuild.mkdir stage
    new_stages[0]["options"]["paths"] = mkdir_paths

    # org.osbuild.copy stage
    new_stages[1]["options"]["paths"] = copy_paths
    new_stages[1]["inputs"] = {
        "file": {
            "type": "org.osbuild.files",
            "origin": "org.osbuild.source",
            "references": references,
        }
    }

    os_pipeline_stages: list = next(p for p in data["pipelines"] if p["name"] == "os")[
        "stages"
    ]
    os_pipeline_stages.extend(new_stages)

    data["sources"]["org.osbuild.files"] = file_sources

    updated_manifest = json.dumps(data)

    with open("out/work/manifest.json", "w") as f:
        f.write(updated_manifest)

    print("Successfully updated manifest")

    # TODO(ingStudiosOfficial): Build based on manifest


print("Building Strontium Linux builds")

if Path("out/work").is_dir():
    shutil.rmtree("out/work")

build_home()
