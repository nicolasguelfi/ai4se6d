"""Opencode first, terminal as the manual variant — the layout of learner action slides (NG, 2026-12-09: « tout
doit être d'abord faisable à l'intérieur d'opencode […] prompt plus commande terminal en variante manuelle […] le
processus doit être séquentiel […] redonner les processus alternatifs en entier »; QCM « Prompts, puis variante
entière »).

A slide says who it is for (`who`) and its step 0 (`before`: the state step 1 assumes, and how to reach it), or
that it is information only (`info`); it says where the learner is (`where`), gives numbered steps with copyable prompts or commands (`step`,
`code`; alternatives as sub-steps N.a, N.b one below the other: `options`, `per_stack`), then the whole manual path in one full-width block (`manual`), from start to end.
"""
from streamtex import Style, st_block, st_code, st_space, st_write, st_zoom
from streamtex.enums import Tags as t
from custom.styles import Styles as s


class TwoWaysStyles:
    """Shared styles of the opencode-first slides."""
    where = Style.create(s.project.titles.body + s.italic + s.project.colors.accent, "twoways_where")
    step = Style.create(s.project.titles.body + s.bold + s.project.colors.primary, "twoways_step")
    label = Style.create(s.project.titles.label + s.center_txt, "twoways_label")
    manual_box = Style.create(s.project.containers.callout, "twoways_manual_box")
    manual_head = Style.create(s.project.titles.label, "twoways_manual_head")
    manual_say = Style.create(s.project.titles.body, "twoways_manual_say")
    foot = Style.create(s.project.titles.caption + s.italic + s.center_txt, "twoways_foot")
    who = Style.create(s.project.titles.body + s.project.colors.accent, "twoways_who")
    who_label = Style.create(s.bold, "twoways_who_label")
    before = Style.create(s.project.titles.body, "twoways_before")
    not_yet = Style.create(s.bold + s.italic + s.project.colors.highlight, "twoways_not_yet")
    option = Style.create(s.project.titles.body + s.bold + s.project.colors.accent, "twoways_option")
ts = TwoWaysStyles


def who(text: str) -> None:
    """Who the slide is for (« For: everyone. ») — first line under the title (NG, board d56b, 2026-12-09)."""
    st_write(ts.who, (ts.who_label, "For: "), text, tag=t.div)


def info(text: str) -> None:
    """A slide of general information, said as such at its top: nothing to type on it (NG, board d56b)."""
    st_write(ts.who, (ts.who_label, "Information: "), text, tag=t.div)


def before(items) -> None:
    """Step 0 — the state step 1 assumes, and how to reach it (NG, board d56b, 2026-12-09: « tu dois toujours insérer
    une ZERO lorsque la première étape suppose un état spécifique […] des préconditions »).
    items: (state, how) pairs; how says what to do when the state is not reached yet (a slide, a practice)."""
    step("0. Before you start, check:")
    for state, how in items:
        st_write(ts.before, "• ", state, (ts.not_yet, "  Not yet? "), how, tag=t.div)


def where(text: str) -> None:
    """Where the learner is before step 1 (« You are in opencode. »)."""
    st_write(ts.where, text, tag=t.div)


def step(text: str) -> None:
    st_write(ts.step, text, tag=t.div)


def code(text: str, zoom: int = 130, language: str = "text") -> None:
    with st_zoom(zoom):
        st_code(s.none, code=text, language=language, line_numbers=False)


def options(number: int, items, zoom: int = 120, language: str = "text") -> None:
    """Alternatives of step `number`, one below the other: « 1.a <label> » then its code, « 1.b <label> » then its
    code (NG, 2026-12-10: no side-by-side columns; context goes in « # » comment lines inside the code).
    items: (label, code) pairs; the learner does the one that fits."""
    for i, (label, text) in enumerate(items):
        st_write(ts.option, f"{number}.{chr(ord('a') + i)} {label}", tag=t.div)
        code(text, zoom=zoom, language=language)


def per_stack(stacks, render, number: int, zoom: int = 120, language: str = "text") -> None:
    """One sub-step per course stack (« 1.a TypeScript stack », « 1.b Python stack »), each with render(stack)."""
    options(number, [(f"{stack[0]} stack", render(stack)) for stack in stacks], zoom=zoom, language=language)


def manual(items, title: str = "Manual variant — in a terminal, the whole path", zoom: int = 100) -> None:
    """The whole manual path, start to end. items: ("say", text) or ("code", text) or ("stacks", (stacks, render))."""
    st_space("v", "1.5vh")
    with st_zoom(zoom), st_block(ts.manual_box):
        st_write(ts.manual_head, title, tag=t.div)
        for kind, value in items:
            if kind == "say":
                st_write(ts.manual_say, value, tag=t.div)
            elif kind == "code":
                code(value, zoom=130, language="bash")
            elif kind == "stacks":
                number, stacks, render = value
                per_stack(stacks, render, number, zoom=120, language="bash")
