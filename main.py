import os
import glob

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
    #print(file)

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
        #print(f"File: {file}, Size: {size} Bytes")


for c in cluster_sizes:
    waste = sum(calculate_waste(c, f) for f in file_sizes) / len(file_sizes)
    print(f"Cluster Size: {c} Bytes, Average Waste: {waste:.2%}")
