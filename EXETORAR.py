import os
import sys

def rename_exe_to_rar():
    """将当前目录下的 .exe 文件重命名为 .rar"""
    
    # 获取当前目录
    current_dir = os.getcwd()
    print(f"当前目录: {current_dir}")
    
    # 查找所有 .exe 文件
    exe_files = [f for f in os.listdir(current_dir) 
                if f.endswith('.exe') and os.path.isfile(f)]
    
    if not exe_files:
        print("未找到任何 .exe 文件")
        return
    
    print(f"找到 {len(exe_files)} 个 .exe 文件:")
    for file in exe_files:
        print(f"  - {file}")
    
    # 确认操作
    confirm = input("\n确定要将这些文件重命名为 .rar 吗？(y/n): ").strip().lower()
    if confirm != 'y':
        print("操作已取消")
        return
    
    # 执行重命名
    success_count = 0
    for file in exe_files:
        try:
            new_name = file[:-4] + '.rar'  # 去掉 .exe 后缀，加上 .rar
            os.rename(file, new_name)
            print(f"✓ 重命名: {file} -> {new_name}")
            success_count += 1
        except Exception as e:
            print(f"✗ 重命名 {file} 失败: {e}")
    
    print(f"\n操作完成！成功重命名 {success_count} 个文件")

if __name__ == "__main__":
    rename_exe_to_rar()