#!/bin/bash

echo "Building Strontium Home"

echo "Building image installer"
sudo image-builder build --with-manifest --output-dir out --blueprint blueprint-home.toml image-installer

echo "Building minimal raw"
sudo image-builder build --with-manifest --output-dir out --blueprint blueprint-home.toml minimal-raw
