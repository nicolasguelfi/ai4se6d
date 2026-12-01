"""Slide — A release: tag, version number, change log (semantic versioning) (CCSET14, edition 2)."""
# @guideline: minimalist-visual + maximize-viewport
from streamtex import *
from streamtex.bib import cite
from streamtex.enums import Tags as t, ListTypes as lt
from custom.styles import Styles as s
from shared_widgets import st_hover_tooltip


class BlockStyles:
    """Release styles."""
    heading = s.project.titles.heading
    version = Style.create(s.project.titles.stat_hero_primary, "release_version")
    body = s.project.titles.body
    source = s.project.citation + s.large + s.center_txt
bs = BlockStyles

_TITLE = "What a Release Is"
_NOTES = [
    ("Trainer action",
     "Read and comment — nothing to type. The message: a release is a version that others can name, find again and "
     "understand — a number that means something, a tag on the exact commit, and notes for its users."),
    ("Release",
     "A version of the software made available to its users (people, or other programs). Each release has its own "
     "number, e.g. CalcApp v0.2 after the first sprint."),
    ("Semantic versioning",
     "The convention MAJOR.MINOR.PATCH, written by Tom Preston-Werner (semver.org). The number tells users what "
     "kind of change to expect, before they read anything."),
    ("MAJOR · MINOR · PATCH",
     "From 1.4.2: a change that breaks what users rely on (a removed option, a changed file format) gives 2.0.0; a "
     "new feature that breaks nothing gives 1.5.0; a bug fix only gives 1.4.3. A higher number resets the lower ones "
     "to 0."),
    ("0.x versions",
     "Semantic versioning reserves major version 0 for initial development: anything may still change. CalcApp "
     "stays in 0.x during the course (v0.1, then v0.2)."),
    ("Tag",
     "A git tag is a fixed name on one commit (e.g. v0.2); unlike a branch, it never moves. Anyone can go back to "
     "exactly what was delivered: git checkout v0.2."),
    ("Change log",
     "A file (often CHANGELOG.md) that lists, version by version, what was added, changed and fixed — written for "
     "the users, not as a copy of the commit messages. GSE-One writes the same information as release notes for "
     "each sprint (docs/sprints/sprint-NN/release.md)."),
    ("Source",
     "Preston-Werner, Semantic Versioning 2.0.0 (2013), semver.org; gse-one/src/activities/deliver.md, Step 4 "
     "(tag) and Step 6 (release notes)."),
]


def build():
    with st_block(s.project.containers.page_fill_top):
        with st_zoom(66):
            with st_grid(cols="95% 5%", cell_styles=s.project.containers.grid_cell_centered) as h:
                with h.cell():
                    st_write(bs.heading, _TITLE, tag=t.div, toc_lvl="+1", label="Release, version, change log")
                with h.cell():
                    st_hover_tooltip(title="Trainer notes — " + _TITLE, entries=_NOTES, position="left", width="60vw")
            st_write(bs.version, "MAJOR . MINOR . PATCH", tag=t.div)
            with st_list(l_style=bs.body, li_style=bs.body, list_type=lt.unordered) as l:
                with l.item(): st_write(bs.body, "MAJOR: breaks what users rely on · MINOR: adds · PATCH: fixes")
                with l.item(): st_write(bs.body, "A tag marks the exact commit that was delivered")
                with l.item(): st_write(bs.body, "A change log says what changed, for the people who use it")
            st_write(bs.source, cite("semver2013"), tag=t.div)
