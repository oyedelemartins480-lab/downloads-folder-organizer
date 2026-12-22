from organize import organize


def test_no_overwrite(tmp_path):
    (tmp_path / "Images").mkdir()
    (tmp_path / "Images" / "a.png").write_text("old")
    (tmp_path / "a.png").write_text("new")
    organize(tmp_path, apply=True)
    assert (tmp_path / "Images" / "a.png").read_text() == "old"
    assert (tmp_path / "Images" / "a (1).png").read_text() == "new"
