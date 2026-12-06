class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
       # keep adding a tuple of (temp, index) to stack
       # everytime i see a day whose temp is colder than current, i pop it
       # do math to calculate index distance, populate output
        output = [0] * len(temperatures)
        stack = []

        for index in range(len(temperatures)):
            if len(stack) == 0:
                stack.append((temperatures[index], index))
                continue

            while stack and temperatures[index] > stack[-1][0]: # compare current temp to stack's last element's temp
                # calculate index diff (days since)
                output[stack[-1][1]] = index - stack[-1][1] 
                stack.pop() # remove top element

            stack.append((temperatures[index], index))
        
        return output

