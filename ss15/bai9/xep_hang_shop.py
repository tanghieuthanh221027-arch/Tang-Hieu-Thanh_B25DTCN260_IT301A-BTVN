"""Bảng xếp hạng shop theo điểm đánh giá trên Lazada."""


def normalize(code):
    """Có sẵn. Bỏ khoảng trắng hai đầu, đổi sang chữ hoa."""
    return code.strip().upper()


def is_valid_code(code):
    """Có sẵn. Mã shop hợp lệ: SL và đúng 3 chữ số, ví dụ SL101."""
    return len(code) == 5 and code[:2] == "SL" and code[2:].isdigit()


class SellerRanking:
    def __init__(self):
        # Tự chọn các thuộc tính lưu bảng xếp hạng (không dùng sort(), sorted()).
        self._ranking = []
        self._ratings = {}

    def add(self, code, rating):
        """Thêm shop mới với điểm rating (0 đến 5); trả về thông báo."""
        code = normalize(code)
        if not is_valid_code(code):
            return f"Mã không hợp lệ: {code}"
        
        if not 0 <= rating <= 5 :
            return f"Điểm không hợp lệ: {rating}"
        
        if code in self._ratings:
            return f"Shop đã có: {code}"
        
        new_shop = (code , rating)
        self._ranking.append(new_shop)
        
        j = len(self._ranking) - 2
        
        while j >= 0 :
            old_code , old_rating = self._ranking[j]
            
            if rating > old_rating or (rating == old_rating and code < old_code):
                self._ranking[j + 1] = self._ranking[j]
                j -= 1
            else:
                break
        self._ranking[j + 1] = new_shop
        self._ratings[code] = rating
        
        return f'Đã thêm {code}: {rating} sao'
        

    def update(self, code, rating):
        """Đổi điểm của shop đã có, giữ bảng đúng thứ tự; trả về thông báo."""
        code = normalize(code)
        
        if not 0 <= rating <= 5 :
            return f"Điểm không hợp lệ: {rating}"
        
        if code not in self._ratings:
            return f"Không có shop {code}"
        
        old_rating = self._ratings[code]
        
        for i in range(len(self._ranking)):
            if self._ranking[i][0] == code:
                self._ranking.pop(i)
                break
        
        new_shop = (code , rating)
        self._ranking.append(new_shop)
        
        j = len(self._ranking) - 2
        
        while j >= 0:
            prev_code, prev_rating = self._ranking[j]

            if rating > prev_rating or (rating == prev_rating and code < prev_code):
                self._ranking[j + 1] = self._ranking[j]
                j -= 1
            else:
                break

        self._ranking[j + 1] = new_shop
        self._ratings[code] = rating
        
        return f'Đã cập nhật {code}: {old_rating} -> {rating} sao'

    def top(self, k):
        """List k dòng đầu bảng dạng "1. SL103 4.9 sao"; k <= 0 trả về []."""
        if k <= 0 :
            return []
        
        result = []
        count = min(k, len(self._ranking))
        for i in range(count):
            code, rating = self._ranking[i]
            
            result.append(f'{i+1}. {code} {rating} sao')
        return result

    def rank_of(self, code):
        """Thông báo hạng của shop dạng "SL103 đứng thứ 2/4"."""
        code = normalize(code)
        
        if code not in self._ratings:
            return f"Không có shop {code}"
        
        total = len(self._ranking)
        
        for i in range(len(self._ranking)):
            if self._ranking[i][0] == code:
                return f'{code} đứng thứ {i+1}/{total}'


if __name__ == "__main__":
    ranking = SellerRanking()
    for code, rating in (("SL101", 4.6), ("SL102", 4.9), (" sl103 ", 4.6), ("SL1A4", 4.0),
                         ("SL104", 5.3), ("SL101", 3.0), ("SL105", 3.8)):
        print(ranking.add(code, rating))
    print("\n".join(ranking.top(3)))
    print(ranking.update("SL105", 4.95))
    print(ranking.update("SL999", 4.0))
    print(ranking.rank_of("sl103"), "|", ranking.rank_of("SL105"))
    print(ranking.top(0), len(ranking.top(10)))