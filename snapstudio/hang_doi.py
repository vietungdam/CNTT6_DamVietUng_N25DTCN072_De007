"""Mục 4.2 (Pha 1) và Mục 4.6 (Pha 2): hàng cặp đôi chờ chụp của studio SnapStudio.

Cặp đôi đến trước được chụp trước. Mỗi phần tử trong hàng là mã đơn chụp (chuỗi).
LinkedQueue lưu dữ liệu bằng các Node nối nhau (head, tail); không dùng list hay collections.deque bên trong.
"""


class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


class LinkedQueue:
    def __init__(self):
        self.head = None    # node đầu hàng (cặp đôi sắp được chụp)
        self.tail = None    # node cuối hàng (cặp đôi vừa đến)
        self._size = 0

    def is_empty(self):
        """Có sẵn."""
        return self.head is None

    def peek(self):
        """Có sẵn. Trả về giá trị ở đầu hàng, không lấy ra."""
        if self.head is None:
            raise IndexError("hàng đợi rỗng")
        return self.head.value

    def to_list(self):
        """Có sẵn. Trả về list các giá trị từ đầu đến cuối hàng (dùng khi chạy thử)."""
        ket_qua = []
        current = self.head
        while current is not None:
            ket_qua.append(current.value)
            current = current.next
        return ket_qua

    def enqueue(self, value):
        """Thêm value vào cuối hàng trong O(1)."""
        
        new_node = Node(value);
        if self.is_empty():
            self.head =new_node
            self.tail=new_node
        else:
            self.tail.next = new_node
            self.tail = new_node
        self._size +=1;

    def dequeue(self):
        """Lấy và trả về giá trị ở đầu hàng trong O(1). Hàng rỗng báo IndexError("hàng đợi rỗng")
        (gọi self.peek() hoặc chép dòng raise trong peek() đều được)."""
        
        if self.is_empty :
            raise IndexError("")
        value =self.head.value
        self.head = self.head.next
        self._size -=1
        if self._size ==0:
            self.tail = None
        return value

    def size(self):
        """Trả về số phần tử trong hàng, O(1)."""
        # HOAN_THIEN
        return self._size

    def roi_hang(self, value):
        """PHA 2 (Mục 4.6). Cặp đôi có mã đơn chụp value rời hàng: bỏ node đầu tiên có giá trị value.
        Có thì trả True, không có thì trả False và hàng giữ nguyên."""
        if self.head is None:
            return False

        # Trường hợp 1: Node cần xóa nằm ngay đầu hàng (head)
        if self.head.value == value:
            self.head = self.head.next
            self._size -= 1
            if self.head is None:  # Hàng chỉ có 1 phần tử, sau khi xóa trở thành rỗng
                self.tail = None
            return True

        # Trường hợp 2: Duyệt tìm node ở giữa hoặc cuối hàng (tail)
        prev = self.head
        curr = self.head.next
        while curr is not None:
            if curr.value == value:
                prev.next = curr.next
                if curr is self.tail:  # Xóa đúng node cuối hàng thì cập nhật lại tail
                    self.tail = prev
                self._size -= 1
                return True
            prev = curr
            curr = curr.next

        return False
