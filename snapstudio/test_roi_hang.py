"""Mục 4.7 (Pha 2): kiểm thử phương thức roi_hang của LinkedQueue.
Chạy trong thư mục snapstudio: python -m pytest -q test_roi_hang.py
Khi viết thân hàm test, xoá dòng assert False đi kèm.
"""

from hang_doi import LinkedQueue


def test_roi_cap_doi_cuoi_hang():
    q = LinkedQueue()
    q.enqueue("DC-111")
    q.enqueue("DC-222")
    q.enqueue("DC-333")

    kq = q.roi_hang("DC-333")
    assert kq is True

    q.enqueue("DC-444")
    assert q.to_list() == ["DC-111", "DC-222", "DC-444"]


def test_roi_cap_doi_dau_hang():
    q = LinkedQueue()
    q.enqueue("DC-111")
    q.enqueue("DC-222")

    kq = q.roi_hang("DC-111")
    assert kq is True
    assert q.to_list() == ["DC-222"]
    assert q.dequeue() == "DC-222"
    assert q.size() == 0
