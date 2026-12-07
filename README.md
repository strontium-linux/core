# Strontium Linux Core

Get started with Strontium Linux. This repository contains the resources to build your own Strontium Linux ISO. It contains the minimal, LXQt, and home versions of Strontium Linux.

## Distro Versions

There are currently 3 variants of Strontium Linux.

### 1. Strontium Linux Minimal

Strontium Linux Minimal contains the base Fedora 44 environment with nothing additional installed.

The blueprint can be found in `blueprint-minimal.toml`.

### 2. Strontium Linux LXQt

Strontium Linux LXQt contains the base Fedora 44 envrionment, as well as the LXQt packages group. Packages such as Falkon browser are also included as part of this group, provding a function desktop environment.

The blueprint can be found in `blueprint-lxqt.toml`.

### 3. Strontium Linux Home

Strontium Linux Home contains the base Fedora 44 envrionment, as well as packages to run the [Strontianite](https://github.com/strontium-linux/strontianite) shell.

The blueprint can be found in `blueprint-home.toml`.

## Contributing

Strontium Linux welcomes contributions! Before you contribute, do note that **AI generated code is completely banned** to ensure quality and consistency.

Please ensure that your contributions are meaningful and do not add extra dependencies or files if it does not serve a specific purpose.

You should familiarize yourself with [OSBuild](https://osbuild.org) and [Image Builder](https://osbuild.org/docs/developer-guide/projects/image-builder) before you get started.

## Dependencies

You need to install `image-builder` before getting started. It is recommended that you use a Fedora system.

```bash
sudo dnf install image-builder
```

## How To Build

1. Build the ISO installer

```bash
sudo image-builder build --with-manifest --output-dir out --blueprint blueprint-home.toml image-installer
```

2. Build the raw disk image

```bash
sudo image-builder build --with-manifest --output-dir out --blueprint blueprint-home.toml minimal-raw
```

3. Run the ISO/raw disk image

You can use your preferred virtual machine like QEMU to run the live ISO or boot it from a USB stick on bare metal.

## License

Strontium Linux is licensed under the [Apache 2.0 License](/LICENSE).

© 2026 (ing) Studios, Strontium Linux contributors, and Ethan Lee
