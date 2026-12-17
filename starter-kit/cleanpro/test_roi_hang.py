"""Mục 4.7 (Pha 2): kiểm thử phương thức roi_hang của LinkedQueue.
Chạy trong thư mục cleanpro: python -m pytest -q test_roi_hang.py
Khi viết thân hàm test, xoá dòng assert False đi kèm.
"""
from hang_doi import LinkedQueue


def test_roi_don_giat_cuoi_hang():
    q = LinkedQueue()
    q.enqueue("DG-001")
    q.enqueue("DG-002")
    q.enqueue("DG-003")

    assert q.roi_hang("DG-003") is True
    q.enqueue("DG-004")

    assert q.to_list() == ["DG-001", "DG-002", "DG-004"]
    assert q.size() == 3
    assert q.tail.value == "DG-004"


def test_roi_don_giat_dau_hang():
    q = LinkedQueue()
    q.enqueue("DG-001")
    q.enqueue("DG-002")

    ket_qua = q.roi_hang("DG-001")

    assert ket_qua is True
    assert q.dequeue() == "DG-002"
    assert q.to_list() == []
    assert q.size() == 0
