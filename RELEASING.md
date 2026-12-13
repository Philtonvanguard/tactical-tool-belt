# Release Checklist

Run this every time, in order.

**Before**

- [ ] Every change is listed in `CHANGELOG.md`
- [ ] `VERSION` and `DATE` at the top of `build.py` are updated
- [ ] New links were opened by a person
- [ ] No client names, private numbers, or internal details in any new text. The scan cannot catch those, so read the changes

**Build**

- [ ] `python build.py` finishes with "checks passed"
- [ ] The PDF cover fills the whole first page. If it stops short, something in the book is too wide and the browser shrank every page
- [ ] The EPUB opens in a reader and the contents page works
- [ ] The web page opens and the contents links work

**Publish**

- [ ] Commit and push
- [ ] Push a tag with the version: `git tag v2.0.0`, then `git push origin v2.0.0`
- [ ] GitHub builds every format and attaches it to a new release. This takes a few minutes. The **Actions** tab shows progress
- [ ] Download the PDF from the release page and open it

**If something private gets out**

1. Change that password or key first.
2. Delete the release files.
3. Then clean the repository. Anything pushed in public counts as seen, even for a minute.
