def parse_hour(text):
    start = 0
    end = len(text)
    while start < end and text[start].isspace():
        start += 1
    while start < end and text[end - 1].isspace():
        end -= 1

    if end - start != 5 or text[start + 2] != ":":
        return None

    hour_text = text[start:start + 2]
    minute_text = text[start + 3:end]
    if not all("0" <= digit <= "9" for digit in hour_text + minute_text):
        return None

    hour = int(hour_text)
    minute = int(minute_text)
    if hour >= 24 or minute >= 60:
        return None
    return hour


def count_by_hour(times):
    counts = [0] * 24
    invalid_count = 0
    for text in times:
        hour = parse_hour(text)
        if hour is None:
            invalid_count += 1
        else:
            counts[hour] += 1
    return counts, invalid_count


def peak_hour_message(times):
    counts, invalid_count = count_by_hour(times)
    peak_hour = 0
    for hour in range(1, len(counts)):
        if counts[hour] > counts[peak_hour]:
            peak_hour = hour

    invalid_message = f"Bỏ qua {invalid_count} dòng lỗi."
    peak_count = counts[peak_hour]
    if peak_count == 0:
        return f"Chưa có đơn hàng hợp lệ. {invalid_message}"
    return (
        f"Giờ cao điểm: {peak_hour:02d}:00 - {peak_hour:02d}:59 "
        f"({peak_count} đơn). {invalid_message}"
    )
if __name__ == "__main__":
    times = ["20:15", " 09:05 ", "20:47", "13:30", "24:10", "21:02", "07:60", "20:59", "9:05", "13:01", "21:40"]
    print("parse_hour(\" 09:05 \"):", parse_hour(" 09:05 "), "| parse_hour(\"24:10\"):", parse_hour("24:10"))
    counts, invalid = count_by_hour(times)
    print("Số đơn lúc 20 giờ:", counts[20], "| số dòng lỗi:", invalid)
    print(peak_hour_message(times))
    print(peak_hour_message(["13:10", "08:00", "13:55", "08:30"]))
    print(peak_hour_message(["00:05", "23:59", "00:40"]))
    print(peak_hour_message(["25:00", "ab:cd"]))
    print(peak_hour_message([]))
