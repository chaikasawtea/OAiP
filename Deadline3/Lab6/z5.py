class SmartList(list):
    def __getitem__(self, index):
        # Если индекс отрицательный, "ломаем" логику:
        # -1 становится 0-м элементом, -2 становится 1-м и т.д.
        if index < 0:
            new_index = abs(index) - 1
            return super().__getitem__(new_index)
        return super().__getitem__(index)

sl = SmartList([10, 20, 30])
print(sl[0])
print(sl[-1])  
print(sl[-2])