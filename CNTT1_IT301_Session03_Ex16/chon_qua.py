"""Đếm số cách chọn ô quà trong trò chơi "Mở hộp may mắn" của ví MoMo."""


from functools import lru_cache

def choose_count_v1(n, k):
    """Số cách chọn k ô khác nhau trong n ô (không kể thứ tự); k < 0 hoặc k > n thì 0."""
    if k < 0 or k > n:
        return 0
    if k == 0 or k == n:
        return 1
    if k > n - k:
        k = n - k
    res = 1
    for i in range(1, k + 1):
        res = res * (n - i + 1) // i
    return res


def choose_count_v2(n, k):
    """Cùng kết quả với choose_count_v1, cài theo giải pháp thứ hai."""
    if k < 0 or k > n:
        return 0
    if k == 0 or k == n:
        return 1
    if k > n - k:
        k = n - k
    dp = [0] * (k + 1)
    dp[0] = 1
    for i in range(1, n + 1):
        for j in range(min(i, k), 0, -1):
            dp[j] = dp[j] + dp[j - 1]
    return dp[k]


@lru_cache(maxsize=None)

def prize_message(n, k):
    """Thông báo trên màn hình trò chơi, dùng giải pháp đã chọn."""
    result = choose_count_v1(n,k)
    if n <= 0 or k <= 0:
        return("Dữ liệu trò chơi không hợp lệ.")
    elif k > n:
        return(f"Không đủ ô: cần chọn {k} ô nhưng chỉ có {n} ô.")
    else:
        return(f"Có {result} cách chọn {k} ô trong {n} ô.")
if __name__ == "__main__":
    print(prize_message(5, 2))
    print(prize_message(10, 10))
    print(prize_message(4, 6))
    print(prize_message(0, 1))
    print(prize_message(40, 20))
    print(prize_message(60, 30))
