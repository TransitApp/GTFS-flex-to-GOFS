from pathlib import Path

from gtfs_flex_to_gofs.gofs_converter import route_folder_name


def test_plain_route_ids_are_unchanged():
    assert route_folder_name('route_1') == 'route_1'
    assert route_folder_name('Ride Line 7') == 'Ride Line 7'


def test_route_ids_cannot_leave_the_output_dir():
    out = Path('/tmp/gofs')
    for route_id in ['../../etc', '/etc', '..', '.', '', 'a\\..\\b', 'x\0y']:
        folder = out / route_folder_name(route_id)
        assert folder.parent == out, route_id
        assert folder.name not in ('', '.', '..'), route_id
