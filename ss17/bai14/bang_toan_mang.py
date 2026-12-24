"""Bảng giờ khởi hành toàn mạng FUTA: gộp lịch của nhiều bến, hai giải pháp."""


def merge(left, right):
    """Có sẵn. Trộn hai list (giờ, mã bến) đã xếp theo giờ; cùng giờ thì phần tử của left trước; trả list mới."""
    result = []
    i = 0
    j = 0
    while i < len(left) and j < len(right):
        if left[i][0] <= right[j][0]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    result.extend(left[i:])
    result.extend(right[j:])
    return result


def merge_schedules_v1(schedules):
    """Gộp mọi lịch bến (mỗi lịch đã xếp theo giờ) thành list mới đã xếp; cùng giờ thì bến đứng trước trong schedules trước."""
    if not schedules:
        return []
    
    result = schedules[0].copy()
    
    for i in range(1 , len(schedules)):
        result = merge(result , schedules[i])
        
    return result

def merge_schedules_v2(schedules):
    """Như merge_schedules_v1 nhưng làm theo cách khác."""
    if not schedules:
        return []
    
    if len(schedules) == 1 :
        return schedules[0].copy()
    
    mid = len(schedules) // 2
    
    left = merge_schedules_v2(schedules[:mid])
    right = merge_schedules_v2(schedules[mid:])
    
    return merge(left , right)


def network_board(schedules):
    """Dòng tóm tắt bảng toàn mạng, dùng giải pháp đã chọn."""
    if not schedules:
        return "Không có bến"
    
    result = merge_schedules_v2(schedules)
    
    if not result :
        return "Không có chuyến"

    n = len(result)
    time_first , code_first = result[0]
    time_last , code_last = result[n-1]
    
    return f'Bảng toàn mạng: {n} chuyến, sớm nhất {time_first} ({code_first}), muộn nhất {time_last} ({code_last})'

if __name__ == "__main__":
    schedules = [[("05:30", "MĐ"), ("09:15", "MĐ"), ("22:00", "MĐ")],
                 [("05:30", "MT"), ("13:00", "MT")],
                 [("07:00", "AS"), ("22:00", "AS"), ("23:30", "AS")]]
    v1, v2 = merge_schedules_v1(schedules), merge_schedules_v2(schedules)
    print(v1 == v2, "|", ", ".join(t + " " + s for t, s in v2))
    print(network_board(schedules))
    print(network_board([]), "|", network_board([[], []]))