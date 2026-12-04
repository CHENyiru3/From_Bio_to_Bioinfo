# Read a path and change folders

A path is an address. Each slash separates one folder from the next. The shell remembers one current folder at a time.

## Figure 02 · A path has a direction

1. **home** — /home/lin
2. **project** — bio-course/
3. **inputs** — data/

**Caption** · Reading left to right takes you deeper into the project. From data, one `cd ..` moves up to bio-course.

## Follow a path

A path beginning with `/` starts at the filesystem root. A **relative path** starts in your current folder. The shell expands the unquoted tilde in `cd ~` to your home folder. Two dots mean the parent folder.

```bash
cd ~
pwd
ls
cd ..
pwd
```

The second `pwd` usually prints a shorter path. Use `cd` with no argument to return home. Folder names can contain spaces. To enter a folder named Course Notes, type `cd "Course Notes"`. Letter case can matter on Linux.

## Check your understanding

From `/home/lin/bio-course/data`, what will `cd ..` followed by `pwd` print?

### Answer

`/home/lin/bio-course`. A second `cd ..` would take you to `/home/lin`. Neither command changes the files inside those folders.

## Course reading

- [Software Carpentry · Navigating Files and Directories](https://swcarpentry.github.io/shell-novice/02-filedir.html)
