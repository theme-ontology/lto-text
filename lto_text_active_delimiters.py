import re
import sublime
import sublime_plugin


REGION_KEY = "lto_text_active_delimiters"
ACTIVE_SCOPE = "meta.active-delimiter.ltotext"

# Nested delimiters are forbidden, so each pair can be matched independently.
PAIR_PATTERNS = (
    re.compile(r"<[^<>]*>"),
    re.compile(r"\[[^\[\]]*\]"),
    re.compile(r"\{[^{}]*\}"),
)


def _is_lto_view(view):
    if not view or view.is_loading():
        return False

    syntax = view.settings().get("syntax", "")
    return (
        syntax.endswith("/LTO Text.sublime-syntax")
        or view.match_selector(0, "text.ltotext")
    )


def _enclosing_pair_on_line(view, caret):
    line_region = view.line(caret)
    line_text = view.substr(line_region)
    local_caret = caret - line_region.begin()

    candidates = []

    for pattern in PAIR_PATTERNS:
        for match in pattern.finditer(line_text):
            start, end = match.span()

            # Active whenever the caret is on or anywhere inside the pair.
            if start <= local_caret <= end:
                candidates.append((
                    line_region.begin() + start,
                    line_region.begin() + end - 1,
                ))

    if not candidates:
        return None

    # With nesting forbidden this normally yields one pair.
    # If malformed text creates overlap, choose the shortest pair.
    return min(candidates, key=lambda pair: pair[1] - pair[0])


class LtoTextActiveDelimiterListener(sublime_plugin.EventListener):
    def _refresh(self, view):
        if not _is_lto_view(view):
            view.erase_regions(REGION_KEY)
            return

        regions = []
        seen = set()

        for selection in view.sel():
            pair = _enclosing_pair_on_line(view, selection.b)
            if not pair or pair in seen:
                continue

            seen.add(pair)
            regions.extend([
                sublime.Region(pair[0], pair[0] + 1),
                sublime.Region(pair[1], pair[1] + 1),
            ])

        if regions:
            flags = (
                sublime.DRAW_NO_FILL
                | sublime.DRAW_NO_OUTLINE
                | sublime.DRAW_SOLID_UNDERLINE
            )
            view.add_regions(
                REGION_KEY,
                regions,
                ACTIVE_SCOPE,
                flags=flags,
            )
        else:
            view.erase_regions(REGION_KEY)

    def on_selection_modified_async(self, view):
        self._refresh(view)

    def on_activated_async(self, view):
        self._refresh(view)

    def on_load_async(self, view):
        self._refresh(view)

    def on_modified_async(self, view):
        self._refresh(view)

    def on_close(self, view):
        view.erase_regions(REGION_KEY)
