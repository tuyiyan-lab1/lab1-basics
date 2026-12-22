"""快速排序演示：对整数列表进行升序排序。"""


def quick_sort(arr):
    """快速排序（升序）。

    参数:
        arr: 待排序的整数列表。

    返回:
        排序后的新列表，原列表不会被修改。
    """
    # 递归终止条件：长度为 0 或 1 的列表本身就是有序的
    if len(arr) <= 1:
        return list(arr)

    # 选取中间元素作为基准值（pivot），避免在已排序数据上退化
    pivot = arr[len(arr) // 2]

    # 分别收集比基准小、等于基准、比基准大的元素
    left = [x for x in arr if x < pivot]
    middle = [x for x in arr if x == pivot]
    right = [x for x in arr if x > pivot]

    # 递归排序左右两部分，再与中间部分拼接
    return quick_sort(left) + middle + quick_sort(right)


if __name__ == "__main__":
    nums = [5, 2, 9, 1, 5, 6]

    # 打印排序前的列表
    print("排序前:", nums)

    # 调用快速排序，得到升序结果
    sorted_nums = quick_sort(nums)

    # 打印排序后的列表
    print("排序后:", sorted_nums)
