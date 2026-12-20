"""Điểm đánh giá trung bình của tài xế Xanh SM và cảnh báo tài xế cần nhắc nhở."""


def normalize(code):
    """Có sẵn. Mã tài xế chuẩn: bỏ khoảng trắng hai đầu, chữ in hoa."""
    return code.strip().upper()


def is_valid_stars(stars):
    """Có sẵn. Số sao hợp lệ: số nguyên từ 1 đến 5."""
    return isinstance(stars, int) and 1 <= stars <= 5


def averages_v1(ratings, drivers):
    """Giải pháp 1: dict tài xế -> (trung bình làm tròn 2 chữ số, số đánh giá hợp lệ); chưa có đánh giá thì (None, 0)."""
    result = {}
    
    for driver in drivers :
        driver = normalize(driver)
        
        total= 0
        count = 0
        
        for code , stars in ratings:
            code = normalize(code)
            
            if code == driver and is_valid_stars(stars):
                total += stars
                count +=1 
                
        if count == 0 :
            result[driver] = (None , 0)
            
        else :
            average = round(total / count , 2)
            
            result[driver] = (average , count)
        
    return result
            
            


def averages_v2(ratings, drivers):
    """Giải pháp 2: cùng kết quả với giải pháp 1."""
    result = {}
    totals = {}
    counts = {}
    
    for driver in drivers:
        driver = normalize(driver)
        
        totals[driver] = 0
        counts[driver] = 0
        
    for code , stars in ratings :
        code = normalize(code)
        
        if code in totals and is_valid_stars(stars):
            totals[code] += stars
            counts[code]+=1 
            
    for driver in totals :
        if counts[driver] == 0:
            result[driver] = (None , 0)
            
        else :
            average = round(totals[driver] / counts[driver] , 2)
            result[driver] = (average , counts[driver])
            
    return result


def warning_lines(ratings, drivers, threshold):
    """Dòng cảnh báo cho tài xế có ít nhất 3 đánh giá hợp lệ và trung bình dưới threshold."""
    data = averages_v2(ratings , drivers)
    
    result = []
    
    for driver, (average, count) in data.items():
        if count >= 3 and average < threshold:
            result.append(f'{driver}: {average} sao ({count} đánh giá) - cần nhắc nhở')
            
    if not result:
        return ["Không có tài xế cần nhắc nhở"]
    return result


if __name__ == "__main__":
    ratings = [("TX1001", 5), ("TX1002", 3), ("tx1001 ", 4), ("TX1003", 4), ("TX1002", 4), ("TX1002", 3),
               ("TX1003", 6), ("TX1003", 3), ("TX1002", 0), ("TX1009", 5), ("TX1003", 4), ("TX1001", 5)]
    drivers = ["TX1001", "TX1002", "TX1003", "TX1004"]
    print(averages_v2(ratings, drivers))
    for line in warning_lines(ratings, drivers, 3.8):
        print(line)
    print(averages_v1(ratings, drivers) == averages_v2(ratings, drivers))