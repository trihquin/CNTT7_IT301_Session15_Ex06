def cheapest_k(prices, k):
    # Trả về k giá thấp nhất, tăng dần, cho dải "Giá tốt".
    # Chỉ chạy tối đa k lượt Selection sort trên bản sao để không sửa list gốc.
    if k <= 0 or not prices:
        return []

    copied_prices = list(prices)
    n = len(copied_prices)
    limit = k if k < n else n

    # Sau lượt thứ i, copied_prices[i] giữ giá nhỏ thứ i + 1; chỉ cần chạy tối đa limit lượt
    for i in range(limit):
        min_index = i
        for j in range(i + 1, n):
            if copied_prices[j] < copied_prices[min_index]:
                min_index = j
        if min_index != i:
            copied_prices[i], copied_prices[min_index] = (
                copied_prices[min_index],
                copied_prices[i],
            )

    return copied_prices[:limit]


if __name__ == "__main__":
    prices = [259, 99, 149, 389, 129, 99, 459, 75, 199]
    print("Dải Giá tốt (3 món):", cheapest_k(prices, 3))
    print("Trang gốc vẫn theo thứ tự đăng bán:", prices)
    print("Tắt dải Giá tốt (k = 0):", cheapest_k(prices, 0))
    print("k = -2 do lỗi cấu hình:", cheapest_k(prices, -2))
    print("Shop chỉ có 4 món, xin 10:", cheapest_k([120, 80, 95, 60], 10))
