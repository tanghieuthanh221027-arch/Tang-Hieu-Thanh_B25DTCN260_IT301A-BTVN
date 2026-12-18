from ctdl import LinkedQueue, LinkedStack
from lich_sac import LichSac

def test_queue_rong():
    queue = LinkedQueue()
    assert queue.is_empty() is True

    assert queue.size() == 0

    assert queue.head is None

    assert queue.tail is None

    assert queue.to_list() == []

    try:
        queue.dequeue()
    except IndexError as e :
        assert str(e) == "hàng đợi rỗng"
    else :
        assert False , "dequeue phải phát sinh IndexError"

    try:
        queue.peek()
    except IndexError as e :
        assert str(e) == "hàng đợi rỗng"
    else:
        assert False , "peek phải phát sinh IndexError"

def test_queue_lay_het_them_lai():
    queue = LinkedQueue()

    queue.enqueue("A")
    queue.enqueue("B")

    assert queue.size() == 2
    assert queue.to_list() == ["A" , "B"]

    assert queue.dequeue() == "A"
    assert queue.size() == 1

    assert queue.dequeue() == "B"
    assert queue.size() == 0

    assert queue.head is None
    assert queue.tail is None
    assert queue.is_empty() is True
    assert queue.to_list() == []

    queue.enqueue("C")
    assert queue.size() == 1
    assert queue.to_list() == ["C"]
    assert queue.peek() == "C"
    assert queue.head is queue.tail
    assert queue.is_empty() is False

    assert queue.dequeue() == "C"
    assert queue.size() == 0
    assert queue.head is None
    assert queue.tail is None
    assert queue.is_empty() is True
    assert queue.to_list() == []

def test_queue_xoa_dau():
    queue = LinkedQueue()

    queue.enqueue("A")
    queue.enqueue("B")
    queue.enqueue("C")

    assert queue.roi_hang("A") is True
    assert queue.size() == 2
    assert queue.to_list() == ["B" , "C"]
    assert queue.head.value == "B"
    assert queue.tail.value == "C"
    assert queue.peek() == "B"
    assert queue.is_empty() is False

def test_queue_xoa_cuoi_them_lai():
    queue = LinkedQueue()

    queue.enqueue("A")
    queue.enqueue("B")
    queue.enqueue("C")

    assert queue.roi_hang("C") is True

    assert queue.size() == 2
    assert queue.to_list() == ["A" , "B"]
    assert queue.head.value == "A"
    assert queue.tail.value == "B"

    assert queue.tail.next is None

    queue.enqueue("D")
    assert queue.size() == 3
    assert queue.to_list() == ["A" , "B" , "D"]
    assert queue.head.value == "A"
    assert queue.tail.value == "D"
    assert queue.tail.next is None

def test_queue_xoa_node_duy_nhat():
    queue = LinkedQueue()

    queue.enqueue("A")

    assert queue.size() == 1
    assert queue.head is queue.tail

    assert queue.roi_hang("A") is True
    assert queue.size() == 0
    assert queue.head is queue.tail
    assert queue.is_empty() is True
    assert queue.head is None and queue.tail is None
    queue.enqueue("B")
    assert queue.dequeue() == "B"


def test_queue_xoa_giua_va_trung():
    q = LinkedQueue()
    assert q.roi_hang("X") is False
    for xe in ["A", "B", "C", "B"]:
        q.enqueue(xe)
    assert q.roi_hang("B") is True
    assert q.roi_hang("X") is False
    assert q.to_list() == ["A", "C", "B"]
    assert q.size() == 3
    assert q.head.value == "A" and q.tail.value == "B"
    assert q.dequeue() == "A"
    assert q.dequeue() == "C"
    assert q.dequeue() == "B"


def test_stack_rong():
    stack = LinkedStack()
    assert stack.is_empty() and stack.size() == 0
    for ham in (stack.pop, stack.peek):
        try:
            ham()
        except IndexError as loi:
            assert str(loi) == "ngăn xếp rỗng"
        else:
            assert False, "Phải báo IndexError khi ngăn xếp rỗng"


def test_stack_thu_tu_va_clear():
    stack = LinkedStack()
    stack.push("A")
    stack.push("B")
    assert not stack.is_empty()
    assert stack.peek() == "B"
    assert stack.size() == 2
    assert stack.pop() == "B"
    assert stack.size() == 1 and stack.peek() == "A"
    assert stack.pop() == "A"
    assert stack.head is None and stack.size() == 0
    stack.push("C")
    stack.push("D")
    stack.clear()
    assert stack.head is None and stack.is_empty() and stack.size() == 0
    stack.clear()
    stack.push("E")
    assert stack.pop() == "E" and stack.is_empty()


def test_lich_huy_giua_hoan_tac_nhieu_buoc():
    lich = LichSac()
    assert lich.hoan_tac() is None
    assert lich.lam_lai() is None
    for xe in ["A", "B", "C"]:
        lich.dat_lich(xe)
    assert lich.huy_lich("B") is True
    assert lich.ds_lich == ["A", "C"]
    assert lich._lich_su.peek() == ("huy", "B", 1)
    assert lich.hoan_tac() == "B"
    assert lich.ds_lich == ["A", "B", "C"]
    assert lich.hoan_tac() == "C"
    assert lich.ds_lich == ["A", "B"]
    assert lich.lam_lai() == "C"
    assert lich.ds_lich == ["A", "B", "C"]
    assert lich.lam_lai() == "B"
    assert lich.ds_lich == ["A", "C"]
    assert lich.lam_lai() is None
    assert lich.hoan_tac() == "B"
    assert lich.ds_lich == ["A", "B", "C"]


def test_lich_that_bai_giu_lam_lai():
    lich = LichSac()
    lich.dat_lich("A")
    lich.dat_lich("B")
    assert lich.hoan_tac() == "B"
    assert lich.huy_lich("X") is False
    try:
        lich.dat_lich("A")
    except ValueError as loi:
        assert str(loi) == "Xe đã có lịch sạc"
    else:
        assert False, "Không được đặt trùng"
    assert lich.ds_lich == ["A"]
    assert lich._lich_su.size() == 1
    assert lich.lam_lai() == "B"
    assert lich.ds_lich == ["A", "B"]


def test_lich_dat_moi_xoa_lam_lai():
    lich = LichSac()
    lich.dat_lich("A")
    lich.dat_lich("B")
    assert lich.hoan_tac() == "B"
    assert lich.hoan_tac() == "A"
    lich.dat_lich("C")
    assert lich.lam_lai() is None
    assert lich.ds_lich == ["C"]
    assert lich.hoan_tac() == "C"
    assert lich.hoan_tac() is None


def test_lich_huy_moi_xoa_lam_lai():
    lich = LichSac()
    lich.dat_lich("A")
    lich.dat_lich("B")
    assert lich.hoan_tac() == "B"
    assert lich.huy_lich("A") is True
    assert lich.lam_lai() is None
    assert lich.ds_lich == []
    assert lich.hoan_tac() == "A"
    assert lich.ds_lich == ["A"]
