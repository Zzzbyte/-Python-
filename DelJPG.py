import os
import sys

def remove_jpg_extensions_recursive():
    """递归删除所有子目录中 .jpg 文件的后缀"""
    
    current_dir = os.getcwd()
    print(f"当前目录: {current_dir}")
    
    # 收集所有 .jpg 文件
    jpg_files = []
    for root, dirs, files in os.walk(current_dir):
        for file in files:
            if file.lower().endswith('.jpg'):
                full_path = os.path.join(root, file)
                jpg_files.append(full_path)
    
    if not jpg_files:
        print("未找到任何 .jpg 文件")
        return
    
    print(f"找到 {len(jpg_files)} 个 .jpg 文件:")
    for file in jpg_files:
        print(f"  - {file}")
    
    confirm = input("\n确定要删除所有这些文件的 .jpg 后缀吗？(y/n): ").strip().lower()
    if confirm != 'y':
        print("操作已取消")
        return
    
    # 执行重命名
    success_count = 0
    for file_path in jpg_files:
        try:
            directory = os.path.dirname(file_path)
            filename = os.path.basename(file_path)
            
            # 删除 .jpg 后缀
            if filename.lower().endswith('.jpg'):
                new_filename = filename[:-4]
            else:
                base_name = os.path.splitext(filename)[0]
                new_filename = base_name
            
            new_path = os.path.join(directory, new_filename)
            
            # 检查新文件名是否已存在
            if os.path.exists(new_path):
                print(f"✗ 文件 {new_path} 已存在，跳过 {file_path}")
                continue
                
            os.rename(file_path, new_path)
            print(f"✓ 重命名: {file_path} -> {new_path}")
            success_count += 1
        except Exception as e:
            print(f"✗ 重命名 {file_path} 失败: {e}")
    
    print(f"\n操作完成！成功重命名 {success_count} 个文件")

if __name__ == "__main__":
    remove_jpg_extensions_recursive()