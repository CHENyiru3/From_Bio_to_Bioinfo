# Install Miniforge and find Conda

R, Python and their add-on packages have versions. Conda is a program that installs compatible versions together. Miniforge supplies Conda with the conda-forge package channel.

## Figure 06 · Choose the installer for the active system

| Terminal reports | Architecture | Installer family |
| --- | --- | --- |
| Linux | x86_64 | Linux x86_64 |
| Linux | aarch64 | Linux aarch64 |
| Darwin | arm64 | macOS arm64 |
| Darwin | x86_64 | macOS x86_64 |

**Caption** · Darwin identifies the macOS kernel. WSL reports Linux inside its Ubuntu terminal. Use an installer supported by your OS version.

## Start from the shell you will use

1. Run `uname -s` and `uname -m`. The first reports the operating system. The second reports the machine architecture.
2. Open the Miniforge installation guide below. Choose the installer matching both results.
3. Follow the guide for that installer. For WSL, install the Linux build inside Ubuntu.
4. Open a new terminal in that operating system. Run `conda --version`.

For example, Linux with `x86_64` uses the Linux x86_64 installer. A Mac that reports `arm64` uses the macOS arm64 installer. If your lab already provides Conda, start with the version check. On a cluster, your lab may expose Conda through a software module.

For the Linux x86_64 example, open the folder containing the download in a terminal. Run `bash Miniforge3-Linux-x86_64.sh`. Follow the installer’s prompts, including shell initialization.

## Check your understanding

The installer finished, but a new shell reports “command not found.” What should you check first?

### Answer

Check that you opened the same operating system where you installed Miniforge. Then follow the guide’s shell initialization step for your shell. Reopen the terminal and repeat the version check.

## Course reading

- [conda-forge · Miniforge installation guide](https://github.com/conda-forge/miniforge)
- [Conda · Managing environments](https://docs.conda.io/projects/conda/en/stable/user-guide/tasks/manage-environments.html)
