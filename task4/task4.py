import sys

def get_array(file_path):
    try:
        with open(file_path, 'r') as f:
            nums = [int(line.strip()) for line in f if line.strip()]
            return nums
    except (IndexError, FileNotFoundError):
        return

def calculate_moves(nums):
    nums.sort()

    median = nums[len(nums) // 2]

    minimum_moves = sum(abs(element - median) for element in nums)

    if minimum_moves > 20:
        print("20 ходов недостаточно для приведения всех элементов массива к одному числу")
    else:
        print(minimum_moves)

def main():
    if len(sys.argv) < 2:
        print("Usage: python (py) task4.py <path to the file with an array>")
        return
    
    nums = get_array(sys.argv[1])
    if not nums:
        print("please try again, an error occured (file not found or invalid data)")
        return
    
    calculate_moves(nums)


if __name__ == "__main__":
    main()