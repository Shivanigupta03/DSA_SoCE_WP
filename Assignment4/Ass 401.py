def max_arr_sum(arr):
    if not arr:
        return 0

    max_sum = arr[0]
    cur_sum = arr[0]

    for num in arr[1:]:
        cur_sum = max(num, cur_sum + num)
        max_sum = max(max_sum, cur_sum)

    return max_sum