"""Mục 4.3 và 4.4: danh sách lịch chụp trong ngày, có nút Hoàn tác và Làm lại."""


class ArrayStack:
    """Có sẵn. Ngăn xếp cài bằng list (thêm, lấy ở cuối list)."""

    def __init__(self):
        self._items = []

    def push(self, value):
        self._items.append(value)

    def pop(self):
        if not self._items:
            raise IndexError("ngăn xếp rỗng")
        return self._items.pop()

    def peek(self):
        if not self._items:
            raise IndexError("ngăn xếp rỗng")
        return self._items[-1]

    def is_empty(self):
        return len(self._items) == 0

    def size(self):
        return len(self._items)


class LichChup:
    def __init__(self):
        self.ds_chup = []              # mã đơn chụp theo thứ tự đặt trong lịch chụp
        self._lich_su = ArrayStack()   # các thao tác đã làm, thao tác gần nhất ở đỉnh
        self._lam_lai = ArrayStack()   # Mục 4.4: các thao tác vừa hoàn tác, chờ làm lại

    def dat_chup(self, ma_don):
        """Có sẵn phần đặt lịch (làm mẫu cho Mục 4.3): thêm mã đơn chụp vào cuối danh sách, ghi ("dat", ma_don).
        Dòng HOAN_THIEN bên dưới thuộc Mục 4.4: xoá hết các thao tác đang chờ làm lại."""
        self.ds_chup.append(ma_don)
        self._lich_su.push(("dat", ma_don))
        # HOAN_THIEN (Mục 4.4)
        while not self._lam_lai.is_empty():
            self._lam_lai.pop
        

    def huy_chup(self, ma_don):
        """Huỷ lần xuất hiện đầu tiên của ma_don, ghi ("huy", ma_don, vi_tri), trả True.
        Không có thì trả False, không ghi gì.
        Mục 4.4: huỷ thành công thì xoá hết các thao tác đang chờ làm lại."""
        # HOAN_THIEN
        if ma_don not in self.ds_chup:
            return False;
        vi_tri= self.ds_chup.index(ma_don);
        self.ds_chup.pop(vi_tri);
        self._lich_su.push("huy",ma_don, vi_tri);
        while not self._lam_lai.is_empty():
            self._lam_lai.pop
        return True;

    def hoan_tac(self):
        """Bỏ thao tác gần nhất, đưa danh sách về trạng thái trước thao tác đó, trả về mã đơn chụp.
        Không có thao tác nào thì trả None.
        Mục 4.4: đẩy bộ thao tác vừa bỏ vào _lam_lai."""
        # HOAN_THIEN
        if self._lich_su.is_empty:
            return None;
        thao_tac=self._lich_su.pop
        self._lam_lai.push(thao_tac)
        if thao_tac[0] == "dat":
            ma_don = thao_tac[1]
            self._lich_su.pop()
            return ma_don
        else:
            ma_don, vi_tri= thao_tac[1], thao_tac[2];
            self.ds_chup.insert(vi_tri, ma_don);
        return ma_don;
    

    def lam_lai(self):
        """Mục 4.4. Làm lại thao tác ở đỉnh _lam_lai trực tiếp trên ds_chup (không gọi dat_chup, huy_chup),
        đẩy chính bộ đó vào _lich_su một lần, trả về mã đơn chụp. _lam_lai rỗng thì trả None."""
        # HOAN_THIEN
        if self._lam_lai.is_empty():
            return None
        thao_tac = self._lam_lai.pop()
        action = thao_tac[0]
        ma_don = thao_tac[1]
        if action=="dat":
            self.ds_chup.append(ma_don)
        else: 
            vi_tri = thao_tac[2]
            self.ds_chup.pop(vi_tri)
        self._lich_su.push(thao_tac)
        return ma_don
        pass
