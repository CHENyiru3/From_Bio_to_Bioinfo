# Meet the Linux shell

Before you count a gene, find the file that contains it. Your first command asks the computer one question. Which folder am I in?

## Figure 01 · Where am I on this computer?

![Where am I on this computer?](figures/01-preview.png)

**Caption** · Try `pwd`, `ls` and `cd` in this browser simulation. Use `pwd` to check your location after a move.

## Open a terminal

A **terminal** is a window for typing commands. The **shell** reads each command and runs the named program. Linux is an operating system. Its shell is a common way to work on a lab computer or a computing cluster.

On Linux, open Terminal. On macOS, open Terminal from Applications → Utilities. The commands in this unit also work in the macOS shell. On Windows, open Ubuntu through the Windows Subsystem for Linux (WSL). The linked Microsoft guide explains first-time setup. On a managed computer, use the Linux account your group provides.

On a personal Windows machine, the usual first-time command is `wsl --install -d Ubuntu` in an administrator PowerShell. Restart if prompted. Open Ubuntu and create your Linux login.

## Ask where you are

Type `pwd` and press Enter. It prints the path to your current folder. A path such as `/home/lin` belongs to one user. Yours will differ. A displayed `$` is a prompt. Type only the command that follows it.

Work through Linux, Conda, R and Python in order. The later units follow published studies. Predict the answer to each check before opening it.

## Check your understanding

In the shell simulator, run `pwd`, then `ls`. Which result identifies your location?

### Answer

`pwd` gives the path. `ls` lists names inside that folder. Repeat both commands in your own terminal and compare the two paths.

## Course reading

- [Software Carpentry · The Unix Shell](https://swcarpentry.github.io/shell-novice/)
- [Microsoft · Install Linux on Windows with WSL](https://learn.microsoft.com/en-us/windows/wsl/install)
