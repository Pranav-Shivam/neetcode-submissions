class MinStack:

    def __init__(self):

        self.stack = []
        self.min_stack =[]

    def _next_min(self, val: int) -> int:
        if self.min_stack:                    # is there already a minimum recorded?
            current_min = self.min_stack[-1]  # the latest minimum
            if val < current_min:
                return val                    # new value is smaller, so it becomes the minimum
            else:
                return current_min            # old minimum is still smaller, so keep it
        else:
            return val                        # first element, so it is the minimum by default
        

    def push(self, val: int) -> None:
        self.stack.append(val)
        self.min_stack.append(self._next_min(val))
        

    def pop(self) -> None:
        self.stack.pop()
        self.min_stack.pop()
        

    def top(self) -> int:
        return self.stack[-1]

        

    def getMin(self) -> int:
        return self.min_stack[-1]
        
