"""
download_dataset.py

Placeholder script for downloading an annotated floor plan dataset
from RoboFlow using the RoboFlow Python SDK.

Usage:
    Set the ROBOFLOW_API_KEY environment variable (recommended), or
    replace the placeholder values below, then run:

        python download_dataset.py
"""

import os

from roboflow import Roboflow


# ---------------------------------------------------------------------------
# Configuration – set these via environment variables or edit the defaults
# ---------------------------------------------------------------------------
API_KEY = os.environ.get("ROBOFLOW_API_KEY", "")
WORKSPACE = os.environ.get("ROBOFLOW_WORKSPACE", "YOUR_WORKSPACE_SLUG")   # e.g. "my-org"
PROJECT = os.environ.get("ROBOFLOW_PROJECT", "YOUR_PROJECT_SLUG")          # e.g. "floor-plan-detection"
VERSION = int(os.environ.get("ROBOFLOW_VERSION", "1"))                     # dataset version number
EXPORT_FORMAT = os.environ.get("ROBOFLOW_FORMAT", "yolov8")                # e.g. "yolov8", "coco"
DOWNLOAD_LOCATION = os.environ.get("ROBOFLOW_LOCATION", "dataset")         # local save directory
# ---------------------------------------------------------------------------


def download_dataset(
    api_key: str,
    workspace: str,
    project: str,
    version: int,
    export_format: str,
    location: str,
) -> None:
    """Download a RoboFlow dataset version to the local filesystem.

    Args:
        api_key: RoboFlow API key.
        workspace: Slug of the RoboFlow workspace.
        project: Slug of the RoboFlow project.
        version: Dataset version number to download.
        export_format: Export format string accepted by RoboFlow (e.g. "yolov8").
        location: Local directory path where the dataset will be saved.
    """
    if not api_key:
        raise ValueError(
            "RoboFlow API key is not set. "
            "Set the ROBOFLOW_API_KEY environment variable or pass the key directly."
        )
    rf = Roboflow(api_key=api_key)
    proj = rf.workspace(workspace).project(project)
    dataset = proj.version(version).download(export_format, location=location)
    print(f"Dataset downloaded to: {dataset.location}")


if __name__ == "__main__":
    download_dataset(
        api_key=API_KEY,
        workspace=WORKSPACE,
        project=PROJECT,
        version=VERSION,
        export_format=EXPORT_FORMAT,
        location=DOWNLOAD_LOCATION,
    )
