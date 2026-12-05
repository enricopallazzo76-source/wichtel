"""Sunday 13 June 2027 programme of the ADAC Nürburgring Classic.

Source: https://nuerburgringclassic.de/festival/programm/ (preliminary, as of 15.11.2026).
Rows are (time, title, session, duration).
"""

from html import escape

STAND = "15.11.2026"
SOURCE_URL = "https://nuerburgringclassic.de/festival/programm/"

GRAND_PRIX = [
    ("08:30", "Historic Monoposto Racing", "Rennen 2", "20 Min."),
    ("09:00", "HGPCA / Front Engine", "Rennen 2", "25 Min."),
    ("09:35", "Super Sixties Racing", "Rennen 2", "40 Min."),
    ("10:25", "HGPCA / Rear Engine", "Rennen 2", "25 Min."),
    ("11:00", "Kampf der Zwerge", "Rennen 2", "25 Min."),
    ("11:35", "Lurani Trophy / Formula Junior", "Rennen 2", "25 Min."),
    ("12:10", "Historic Championship 65", "Rennen 2", "30 Min."),
    ("12:50", "BOSS GP", "Pre-Grid", "20 Min."),
    ("13:10", "BOSS GP", "Rennen 2", "22 Min."),
    ("13:45", "Youngtimer Trophy 2", "Rennen 2", "30 Min."),
    ("14:25", "ADAC Eifelrennen 1927 (Racing Origins)", "Pre-Grid / Gridwalk", "30 Min."),
    ("14:55", "ADAC Eifelrennen 1927 (Racing Origins)", "Testfahrt auf der Strecke", "20 Min."),
    ("15:25", "Youngtimer Trophy 1", "Rennen 2", "30 Min."),
    ("16:05", "Tourenwagen Golden Ära", "Pre-Grid / Gridwalk", "25 Min."),
    ("16:30", "Tourenwagen Golden Ära", "Rennen 2", "25 Min."),
    ("17:00", "Wird noch bekannt gegeben", "Sonderlauf", "60 Min."),
]

NORDSCHLEIFE = [
    ("08:00", "Experience Nordschleife XXL", "Sonderlauf", "60 Min."),
    ("09:30", "Racing Origins", "Sonderlauf", "60 Min."),
    ("10:30", "ACI Audi Club International", "Sonderlauf", "60 Min."),
    ("11:30", "Porsche 356 Club", "Testfahrt auf der Strecke", "1 Runde"),
    ("11:50", "SLS AMG", "Sonderlauf", "60 Min."),
]


def _rows(rows) -> str:
    out = []
    for time, title, session, duration in rows:
        cls = "row hl" if "Eifelrennen" in title else "row"
        out.append(
            f'<li class="{cls}">'
            f'<span class="t">{escape(time)}</span>'
            f'<span class="what"><span class="n">{escape(title)}</span>'
            f'<span class="s">{escape(session)}</span></span>'
            f'<span class="d">{escape(duration)}</span>'
            "</li>"
        )
    return "\n".join(out)


def render() -> str:
    return (
        '<div class="prog-block rv-s">'
        '<h3>Grand Prix Strecke <small>Rennen</small></h3>'
        f'<ol class="rows">{_rows(GRAND_PRIX)}</ol>'
        "</div>"
        '<div class="prog-block rv-s">'
        '<h3>Nordschleife <small>Sonderläufe</small></h3>'
        f'<ol class="rows">{_rows(NORDSCHLEIFE)}</ol>'
        "</div>"
    )
