#An integer list height of length $n$ (e.g., [1, 8, 6, 2, 5, 4, 8, 3, 7]
def max_area(height: list[int]) ->int:
    left =0
    right = len(height) -1

    while left<right:
        width = right-left
        height = min(height[left],height[right])

        area = width * height  

        max_area =max(max_area,area)

        if height[left]<height[right]:
            left += 1
        else:
            right -=1

    return max_area
height_len = [1, 8, 6, 2, 5, 4, 8, 3, 7]

print("the wall which will store max water", max_area())