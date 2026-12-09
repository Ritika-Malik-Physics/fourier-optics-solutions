# Fourier Optics and Computational Imaging
## An Open Solutions Companion

This independent companion follows the exercise numbering in the second edition
by Kedar Khare, Mansi Butola, and Sunaina Rajora ([book](https://doi.org/10.1007/978-3-031-18353-9)).

The first release includes all five Chapter 2 solutions and an index of 96
exercises. The site contains original derivations and demonstrations. Readers
can use the book for the exercise statements.

## Preview

Open `docs/index.html` in a browser. The site works offline and needs no build
step. Run `python3 docs/check_sinc.py` to check the two numerical integrals.

## Publish with GitHub Pages

1. Create a new public repository called `fourier-optics-solutions`.
2. Commit and push the contents of this directory to the repository's `main`
   branch. Include the `docs` directory.
3. Open **Settings → Pages**. Choose **Deploy from a branch**, then **main**
   and **/docs**, and save.
4. Open the published address displayed on the Pages settings screen.

## Add a solution

Add an article using the existing Chapter 2 structure. Give it an anchor of
the form `problem-CHAPTER-NUMBER`, link the matching index entry, and update
the corresponding chapter and overall counts. Include a hint, worked solution,
and any runnable code or visual needed to explain the result. State modeling
assumptions for open-ended exercises and check results against a limiting case
or an independent calculation where practical.
