"""
Python 值引用和地址引用示例说明

在Python中，所有变量都是对象的引用（reference）。
但根据对象的可变性（mutable/immutable），行为会有所不同。
"""

import copy


def print_id_and_value(var_name, var):
    """打印变量的id（内存地址）和值"""
    print(f"{var_name}: 值={var}, id={id(var)}")


print("=" * 60)
print("一、不可变对象（Immutable Objects）的引用行为")
print("=" * 60)
print("\n1. 整数（int）- 值传递的效果")
print("-" * 60)

# 不可变对象：整数
a = 10
b = a  # b 和 a 指向同一个对象
print_id_and_value("a", a)
print_id_and_value("b", b)
print(f"a is b: {a is b}")  # True，指向同一个对象

# 修改 a 的值
a = 20  # 创建新对象，a 指向新对象
print("\n修改 a = 20 后：")
print_id_and_value("a", a)
print_id_and_value("b", b)
print(f"a is b: {a is b}")  # False，a 指向新对象，b 仍指向旧对象
print("说明：不可变对象修改时会创建新对象，原引用不受影响")


print("\n" + "=" * 60)
print("2. 字符串（str）- 值传递的效果")
print("-" * 60)

str1 = "Hello"
str2 = str1
print_id_and_value("str1", str1)
print_id_and_value("str2", str2)
print(f"str1 is str2: {str1 is str2}")  # True

str1 = "World"  # 创建新字符串对象
print("\n修改 str1 = 'World' 后：")
print_id_and_value("str1", str1)
print_id_and_value("str2", str2)
print(f"str1 is str2: {str1 is str2}")  # False


print("\n" + "=" * 60)
print("二、可变对象（Mutable Objects）的引用行为")
print("=" * 60)
print("\n1. 列表（list）- 地址引用的效果")
print("-" * 60)

# 可变对象：列表
list1 = [1, 2, 3]
list2 = list1  # list2 和 list1 指向同一个对象（地址引用）
print_id_and_value("list1", list1)
print_id_and_value("list2", list2)
print(f"list1 is list2: {list1 is list2}")  # True，指向同一个对象

# 通过 list1 修改列表
list1.append(4)
print("\n通过 list1.append(4) 修改后：")
print_id_and_value("list1", list1)
print_id_and_value("list2", list2)
print(f"list1 is list2: {list1 is list2}")  # True，仍然指向同一个对象
print("说明：可变对象通过任一引用修改，所有引用都受影响（地址引用）")


print("\n" + "=" * 60)
print("2. 字典（dict）- 地址引用的效果")
print("-" * 60)

dict1 = {"name": "张三", "age": 20}
dict2 = dict1  # 地址引用
print_id_and_value("dict1", dict1)
print_id_and_value("dict2", dict2)
print(f"dict1 is dict2: {dict1 is dict2}")  # True

dict1["age"] = 21  # 修改字典
print("\n通过 dict1['age'] = 21 修改后：")
print_id_and_value("dict1", dict1)
print_id_and_value("dict2", dict2)
print(f"dict1 is dict2: {dict1 is dict2}")  # True


print("\n" + "=" * 60)
print("三、如何创建独立的副本（值引用效果）")
print("=" * 60)
print("\n1. 浅拷贝（Shallow Copy）")
print("-" * 60)

original = [1, 2, [3, 4]]
shallow_copy = copy.copy(original)  # 浅拷贝
print_id_and_value("original", original)
print_id_and_value("shallow_copy", shallow_copy)
print(f"original is shallow_copy: {original is shallow_copy}")  # False

# 修改浅拷贝的第一层元素
shallow_copy[0] = 100
print("\n修改 shallow_copy[0] = 100 后：")
print(f"original: {original}")
print(f"shallow_copy: {shallow_copy}")
print("说明：浅拷贝的第一层是独立的")

# 修改浅拷贝的嵌套列表
shallow_copy[2].append(5)
print("\n修改 shallow_copy[2].append(5) 后：")
print(f"original: {original}")
print(f"shallow_copy: {shallow_copy}")
print("说明：浅拷贝的嵌套对象仍然是地址引用！")


print("\n" + "=" * 60)
print("2. 深拷贝（Deep Copy）")
print("-" * 60)

original2 = [1, 2, [3, 4]]
deep_copy = copy.deepcopy(original2)  # 深拷贝
print_id_and_value("original2", original2)
print_id_and_value("deep_copy", deep_copy)
print(f"original2 is deep_copy: {original2 is deep_copy}")  # False

# 修改深拷贝的嵌套列表
deep_copy[2].append(5)
print("\n修改 deep_copy[2].append(5) 后：")
print(f"original2: {original2}")
print(f"deep_copy: {deep_copy}")
print("说明：深拷贝的所有层级都是独立的（完全的值引用效果）")


print("\n" + "=" * 60)
print("四、函数参数传递示例")
print("=" * 60)


def modify_immutable(x):
    """修改不可变对象"""
    print(f"函数内修改前: x={x}, id={id(x)}")
    x = 999  # 创建新对象
    print(f"函数内修改后: x={x}, id={id(x)}")


def modify_mutable(lst):
    """修改可变对象"""
    print(f"函数内修改前: lst={lst}, id={id(lst)}")
    lst.append(999)  # 修改原对象
    print(f"函数内修改后: lst={lst}, id={id(lst)}")


print("\n1. 传递不可变对象（int）")
print("-" * 60)
num = 100
print(f"调用前: num={num}, id={id(num)}")
modify_immutable(num)
print(f"调用后: num={num}, id={id(num)}")
print("说明：函数内修改不影响外部变量（类似值传递）")


print("\n2. 传递可变对象（list）")
print("-" * 60)
my_list = [1, 2, 3]
print(f"调用前: my_list={my_list}, id={id(my_list)}")
modify_mutable(my_list)
print(f"调用后: my_list={my_list}, id={id(my_list)}")
print("说明：函数内修改会影响外部变量（地址引用）")


print("\n" + "=" * 60)
print("五、总结")
print("=" * 60)
print("""
Python中的引用机制：

1. 所有变量都是对象的引用（reference）
2. 不可变对象（int, str, tuple等）：
   - 修改时会创建新对象
   - 行为类似"值传递"的效果
   - 多个变量可以指向同一对象，但修改一个不影响其他

3. 可变对象（list, dict, set等）：
   - 修改时直接修改原对象
   - 行为类似"地址引用"的效果
   - 多个变量指向同一对象时，通过任一变量修改都会影响所有引用

4. 如果需要独立副本：
   - 浅拷贝：copy.copy() - 第一层独立，嵌套对象仍共享
   - 深拷贝：copy.deepcopy() - 完全独立

5. 检查是否为同一对象：
   - 使用 is 运算符或 id() 函数
   - == 比较值，is 比较身份（内存地址）
""")

