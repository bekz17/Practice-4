# Iterator example
my_list = [1, 2, 3, 4, 5]
my_iter = iter(my_list)

print("Iterator output:")
print(next(my_iter))
print(next(my_iter))
print(next(my_iter))

# Custom iterator
class MyNumbers:
    def __iter__(self):
        self.a = 1
        return self

    def __next__(self):
        x = self.a
        self.a += 1
        if x > 5:
            raise StopIteration
        return x

print("\nCustom iterator:")
my_class = MyNumbers()
for num in my_class:
    print(num)

# Generator function
def my_generator(n):
    for i in range(n):
        yield i

print("\nGenerator function:")
for value in my_generator(5):
    print(value)

# Generator expression
gen_exp = (x * x for x in range(5))

print("\nGenerator expression:")
for val in gen_exp:
    print(val)