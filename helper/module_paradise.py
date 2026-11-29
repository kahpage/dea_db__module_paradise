# Notes:
import sys
import json
from pathlib import Path
from typing import Any

# Add project root to sys.path (find the directory containing db_structs.py)
_root = Path(__file__).resolve().parent
while _root.parent != _root:
    if (_root / "db_structs.py").exists():
        if str(_root) not in sys.path:
            sys.path.append(str(_root))
        break
    _root = _root.parent

from db_structs import (
    Medium,
    Circle,
    Event,
    EventGroup,
    Source,
    ReliabilityTypes,
    OriginTypes,
    Location,
)

RT, OT = ReliabilityTypes, OriginTypes

PATH_HELPER = Path(__file__).parent
PATH_EVENT_GROUP = PATH_HELPER.parent
PATH_MEDIA = PATH_EVENT_GROUP / "media"


def retrieve_circles(event_name: str) -> list[Circle]:
    """Retrieve circles of given event. In the circle file has not been created, execute the creation script first."""
    circles_json_path = PATH_HELPER / event_name / "circles.json"
    if not circles_json_path.exists():
        print(
            f"Circle file for {event_name} not found, running the creation script ..."
        )
        creation_script_path = PATH_HELPER / event_name / "main.py"
        if not creation_script_path.exists():
            raise FileNotFoundError(
                f"Creation script for {event_name} not found at {creation_script_path}"
            )
        # Import main() from the creation script and execute
        import importlib.util

        spec = importlib.util.spec_from_file_location(
            f"{event_name}.main", creation_script_path
        )
        if spec and spec.loader:
            module = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(module)
            if hasattr(module, "main"):
                module.main()

        if not circles_json_path.exists():
            raise FileNotFoundError(
                f"Creation script {creation_script_path} failed to create {circles_json_path}"
            )

    with circles_json_path.open("r", encoding="utf-8") as f:
        circles_raw = json.load(f)
    return [Circle.load_from_json(c) for c in circles_raw]


if __name__ == "__main__":
    events: list[Event] = []
    disabled_events: list[int | str] = []

    i = 1  # ==== module_paradise1 ====
    if i not in disabled_events:
        event_name = f"module_paradise{i}"
        print(f"Processing {event_name} ...")

        media_ = [
            Medium(
                "01_vpk4_catalog.jpg",
                [
                    Source(
                        "https://web.archive.org/web/20150330164633/http://vo-para.birdzberth.com/image/vpk4_catalog.jpg",
                        (RT.Reliable, OT.Official),
                    )
                ],
            ),
            Medium(
                "https://web.archive.org/web/20150508091001/http://ttc.ninja-web.net/vo-para/150308_circlelist.pdf",
                [
                    Source(
                        "https://web.archive.org/web/20150508091001/http://ttc.ninja-web.net/vo-para/150308_circlelist.pdf",
                        (RT.Reliable, OT.Official),
                    )
                ],
            ),
            Medium(
                "https://web.archive.org/web/20150226074749/http://ttc.ninja-web.net/vo-para/150308_layout.pdf",
                [
                    Source(
                        "https://web.archive.org/web/20150226074749/http://ttc.ninja-web.net/vo-para/150308_layout.pdf",
                        (RT.Reliable, OT.Official),
                    )
                ],
            ),
            # Medium("", [Source("", (RT.Reliable, OT.Official))]),
            # Medium("", [Source("", (RT.Reliable, OT.Official))]),
        ]
        locations = [
            Location(
                coordinates=(35.01365, 135.7809429),
                address="9-1 Okazaki Seishojicho, Sakyo Ward, Kyoto, 606-8343, Japan",
                description="みやこめっせ（京都市勧業館） ３階第３展示場 全面",
                sources=[
                    Source(
                        "https://web.archive.org/web/20150323052057/http://vo-para.birdzberth.com/forcircle.html",
                        (ReliabilityTypes.Reliable, OriginTypes.Official),
                    )
                ],
                # comments=None,
                imageUrl="https://lh3.googleusercontent.com/gps-cs-s/AHRPTWlur6oWztq77DaOuTZLw5MRyj3iDVD1CD-wl9_7wkEXC7e9JYhls5YX8XY6_936CE_RWP6CozLolZI73Mh7gleO-PgU9DJro4VpNaq7nQSPaHd9rChZ-VVge7urD47mbsVOMZ6B-A=s870-k-no",
                url="https://maps.app.goo.gl/8MjxYFEFKBxjhyTT8",
            ),
        ]
        event = Event(
            aliases=[
                "モジュールPARADISE",
                "Module PARADISE",
                "モジュパラ",
                "modu-para",
            ],
            dates="2015.03.08",
            circles=[],
            media=media_,
            sources=[
                Source(
                    "Simultaneous with VOCALOID PARADISE 関西 4: https://web.archive.org/web/20150508091001/http://ttc.ninja-web.net/vo-para/vpk4-mp_list.htm",
                    (RT.Reliable, OT.Official),
                ),
                Source(
                    "Date: https://web.archive.org/web/20150204123125/http://vo-para.birdzberth.com/",
                    (RT.Reliable, OT.Official),
                ),
                Source(
                    "Participating circles: https://web.archive.org/web/20150508091001/http://ttc.ninja-web.net/vo-para/vpk4-mp_list.htm",
                    (RT.Reliable, OT.Official),
                ),
            ],
            locations=locations,
            description=None,
            comments="Simultaneous with MUSIC COMMUNICATION 11, VOCALOID PARADISE 関西 4, IA holic and 結月家の食卓　～おかわり～",
            last_edited="2026.11.29",
        )

        # Retrieve circles
        event.circles = retrieve_circles(event_name)
        events.append(event)

    i = 2  # ==== module_paradise2 ====
    if i not in disabled_events:
        event_name = f"module_paradise{i}"
        print(f"Processing {event_name} ...")

        media_ = [
            Medium(
                "02_modu-para02_s.png",
                [
                    Source(
                        "https://web.archive.org/web/20161030214306/http://ttc.ninja-web.net/vo-para/",
                        (RT.Reliable, OT.Official),
                    )
                ],
                comments="モジュパラ２　チラシ絵：もちぱい 様（にゃんこさんかわいい村）",
            ),
            Medium(
                "https://web.archive.org/web/20161104125219/http://ttc.ninja-web.net/vo-para/161002_layout.pdf",
                [
                    Source(
                        "https://web.archive.org/web/20161104125219/http://ttc.ninja-web.net/vo-para/161002_layout.pdf",
                        (RT.Reliable, OT.Official),
                    )
                ],
            ),
            # Medium("", [Source("", (RT.Reliable, OT.Official))]),
            # Medium("", [Source("", (RT.Reliable, OT.Official))]),
        ]
        locations = [
            Location(
                coordinates=(35.1316493, 136.895784),
                address="1-1 Atsuta Nishimachi, Atsuta Ward, Nagoya, Aichi 456-0036, Japan",
                description="名古屋国際会議場 イベントホール",
                sources=[
                    Source(
                        "https://web.archive.org/web/20161030214306/http://ttc.ninja-web.net/vo-para/",
                        (ReliabilityTypes.Reliable, OriginTypes.Official),
                    )
                ],
                # comments=None,
                imageUrl="https://lh3.googleusercontent.com/gps-cs-s/AHRPTWktkJOUF1Dj75m5uf1NOu4f4ZSJqePSniPmQ-lFQLZKHHxYlMXIXqwIYRDL1Pz6uwvqNAVoxKFi8CsA2ShNX_STmUZUEoRQOhzKg37OkNQAgQS_TmjI_P2eocrZPK8YLDcj5hIMRA=s0?imgmax=0",
                url="https://maps.app.goo.gl/ZKEKnswpsBoZELkp6",
            ),
        ]
        event = Event(
            aliases=[
                "モジュールPARADISE2",
                "Module PARADISE 2",
                "モジュパラ2",
                "modu-para2",
            ],
            dates="2016.10.02",
            circles=[],
            media=media_,
            sources=[
                Source(
                    "Date: https://web.archive.org/web/20161030214306/http://ttc.ninja-web.net/vo-para/",
                    (RT.Reliable, OT.Official),
                ),
                Source("Participating circles: https://web.archive.org/web/20161104125219/http://ttc.ninja-web.net/vo-para/vo-para11_list.htm", (RT.Reliable, OT.Official)),
            ],
            locations=locations,
            description="Simultaneous with VOCALOID PARADISE 11 and ゆかりPARADISE",
            # comments=None,
            last_edited="2026.11.29",
        )

        # Retrieve circles
        event.circles = retrieve_circles(event_name)
        events.append(event)

    # i =   # ==== module_paradise ====
    # if i not in disabled_events:
    #     event_name = f"module_paradise{i}"
    #     print(f"Processing {event_name} ...")

    #     media_ = [
    #         # Medium("", [Source("", (RT.Reliable, OT.Official))]),
    #         # Medium("", [Source("", (RT.Reliable, OT.Official))]),
    #         # Medium("", [Source("", (RT.Reliable, OT.Official))]),
    #     ]
    #     locations = [
    #         # Location(
    #         #     coordinates=(,),
    #         #     address="",
    #         #     description="",
    #         #     sources=[Source("", (ReliabilityTypes.Reliable, OriginTypes.Official))],
    #         #     # comments=None,
    #         #     imageUrl="",
    #         #     url="",
    #         # ),
    #     ]
    #     event = Event(
    #         aliases=["モジュールPARADISE", "Module PARADISE", "モジュパラ", "modu-para"],
    #         dates="",
    #         circles=[],
    #         media=media_,
    #         sources=[
    #             # Source("Date: ", (RT.Reliable, OT.Official)),
    #             # Source("Participating circles: ", (RT.Reliable, OT.Official)),
    #         ],
    #         locations=locations,
    #         description=None,
    #         # comments=None,
    #         # last_edited="",
    #     )

    #     # Retrieve circles
    #     # event.circles = retrieve_circles(event_name)
    #     events.append(event)

    # ==== event group ====
    media = [
        # Medium("",
        #        [Source("", (RT.Reliable, OT.Official))]),
        # Medium("",
        #        [Source("", (RT.Reliable, OT.Official))]),
    ]
    links = [
        "http://vo-para.birdzberth.com/",
        "http://ttc.ninja-web.net/vo-para/",
    ]

    event_group = EventGroup(
        aliases=["モジュールPARADISE", "Module PARADISE", "モジュパラ", "modu-para"],
        events=events,
        media=media,
        links=links,
        sources=[
            Source(
                'Alias "Module PARADISE": transliteration of "モジュールPARADISE"',
                (RT.Guess, OT.Unsourced),
            ),
            Source(
                'Alias "モジュパラ": https://web.archive.org/web/20150508091001/http://ttc.ninja-web.net/vo-para/vpk4-mp_list.htm',
                (RT.Reliable, OT.Official),
            ),
            Source(
                'Alias "modu-para": transliteration of "モジュパラ" with syntax matching "vo-para"',
                (RT.Guess, OT.Unsourced),
            ),
        ],
        comments=None,
        description=None,
        last_edited="2026.11.29",
    )

    # Check for missing media files and unreferenced media files
    media = [m for e in event_group.events for m in e.media or []] + (
        event_group.media or []
    )
    for m in media:
        if m.path.startswith(("http://", "https://")):
            continue
        p = PATH_MEDIA / m.path
        if not p.exists():
            print(f"Warning: Medium file not found: {p}")

    referenced = {m.path for m in media}
    for p in PATH_MEDIA.rglob("*"):
        if p.is_file() and p.relative_to(PATH_MEDIA).as_posix() not in referenced:
            print(f"Warning: Media file not referenced in event group: {p}")

    print(f"Saving {Path(__file__).stem} database...")
    event_group.save(PATH_EVENT_GROUP, indent=None)
    print("Done")
