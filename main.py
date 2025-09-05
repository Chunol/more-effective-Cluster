import os
import shutil

def main():
    print("""Hello from more-effective-cluster!

This script helps you find the most effective cluster size for your files.
It scans all files in the CURRENT directory and its subdirectories,
so make sure to run it in the right place.
          
The default cluster sizes are(in bytes): 
4096,   32768,   131072,  1048576,    
8192,   65536,   262144,  2097152,
16384,  131072,  524288,
You can adjust the cluster sizes in the script if needed.
          
Enjoy optimizing your storage!
""")

if __name__ == "__main__":
    main()
    disk = input("Please input the disk you want to check (e.g., C:/ or D:/): ")

files = []
def traversal_files(path):
    """递归遍历目录，获取所有文件路径"""
    for item in os.scandir(path):
        if item.is_file():
            files.append(item.path)
        else:
            traversal_files(item)
traversal_files(os.curdir)
#for file in files:
    #print(file) >>测试

def calculate_waste(cluster_size, file_size):
    """计算文件在给定簇大小下的空间浪费比例"""
    ratio = file_size % cluster_size
    if ratio == 0:
        if file_size < cluster_size:
            return (cluster_size - file_size) / cluster_size
        else:
            return 0
    return (cluster_size - (ratio)) / cluster_size

def get_file_size(file_path):
    """获取文件大小（字节）"""
    try:
        size = os.path.getsize(file_path)
        return size
    except OSError as e:
        print(f"Error: {e}")
        return None

file_sizes = [] # 文件大小列表（字节）
cluster_sizes = [4096, 8192, 16384, 32768,
                  65536, 131072, 262144,
                  524288, 1048576, 2097152]# 簇大小列表（字节）

for file in files:
    size = get_file_size(file)
    if size is not None:
        file_sizes.append(size)
        #print(f"File: {file}, Size: {size} Bytes") >>测试

print("\nAverage Waste for Different Cluster Sizes:")
print()
for c in cluster_sizes:
    waste = sum(calculate_waste(c, f) for f in file_sizes) / len(file_sizes)
    print(f"Cluster Size: {c} Bytes, Average Waste: {waste:.2%}")


# 查看磁盘使用情况
def check_disk_usage(p): 
    total_b, used_b, free_b = shutil.disk_usage(p) 
    total_b, used_b, free_b = total_b, used_b, free_b
    return total_b, used_b, free_b
 
# 查看路径的磁盘使用率
def check_p(p):
    total_b, used_b, free_b = check_disk_usage(p)
    use_percentage = round(100*used_b/total_b)
    return use_percentage


print("\nSpace utilization rates for Different Cluster Sizes:")
print()
print("Note: This is a theoretical calculation based on file sizes, not actual disk usage.")
print()

# 计算空间利用率
# k_1 = (file_size % c) / c
    # 即文件大小除以簇大小的余数，占簇大小的比例
# k_2 = file_size // c
    # 即文件大小除以簇大小的整数部分，表示文件占用了多少个完整的簇
# Sum_k_3 
    # 记录被使用的全部簇数
for c in cluster_sizes:
    Sum_k_1, Sum_k_2, Sum_k_3, Sum_fz = 0, 0, 0, 0
    for fz in file_sizes:
        k_1 = (fz % c) / c
        k_2 = fz // c
        Sum_k_1 += k_1
        Sum_k_2 += k_2
        Sum_k_3 += k_2
        Sum_fz += fz
        if k_1 != 0:
            Sum_k_3 += 1
    utilization_rate = (c / (Sum_k_3*c)) * (Sum_k_1 + Sum_k_2)
    #another_utilization_rate = Sum_fz / (Sum_k_3*c)
    #print(Sum_k_3*c, used_b) >>测试
    # 输出
    print(f"Cluster Size: {c} Bytes, Space utilization rates is {utilization_rate}")
    #print(f"Cluster Size: {c} Bytes, Another Space utilization rates is {another_utilization_rate}")

# 磁盘使用情况
print("\nDisk Usage Information:")
if __name__=='__main__':
    p = disk
    total_b, used_b, free_b = check_disk_usage(p)
    use_percentage = check_p(p) 
    print('Total: {:6.2f}  '.format(total_b))
    print('Used : {:6.2f}  '.format(used_b))
    print('Un_used : {:6.2f}  '.format(free_b))
    print(f'Path {p}  Usage Percentage......{use_percentage}%')