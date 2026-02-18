nums = list(map(int, input().split()))
target = int(input())

seen = {}

for i in range(len(nums)):
    need = target - nums[i]

    if need in seen:
        print(seen[need], i)
        break
    seen[nums[i]] = i