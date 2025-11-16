import os
import sys

def rename_images_to_rar():
    """将图片文件重命名为 .rar"""
    
    # 支持的图片格式
    image_extensions = ['.jpg', '.jpeg', '.png', '.gif', '.bmp', '.tiff']
    
    current_dir = os.getcwd()
    print(f"当前目录: {current_dir}")
    
    # 查找所有图片文件
    image_files = []
    for file in os.listdir(current_dir):
        if os.path.isfile(file):
            ext = os.path.splitext(file)[1].lower()
            if ext in image_extensions:
                image_files.append(file)
    
    if not image_files:
        print("未找到任何图片文件")
        return
    
    print(f"找到 {len(image_files)} 个图片文件:")
    for file in image_files:
        print(f"  - {file}")
    
    # 选择操作模式
    print("\n选择重命名模式:")
    print("1. 将所有图片文件重命名为 .rar")
    print("2. 仅将 .jpg 文件重命名为 .rar")
    
    choice = input("请选择 (1 或 2): ").strip()
    
    if choice == "2":
        # 仅处理 .jpg 文件
        files_to_rename = [f for f in image_files if f.lower().endswith(('.jpg', '.jpeg'))]
    else:
        # 处理所有图片文件
        files_to_rename = image_files
    
    if not files_to_rename:
        print("没有符合条件的文件")
        return
    
    print(f"\n将要重命名 {len(files_to_rename)} 个文件:")
    for file in files_to_rename:
        print(f"  - {file}")
    
    confirm = input("\n确定要将这些文件重命名为 .rar 吗？(y/n): ").strip().lower()
    if confirm != 'y':
        print("操作已取消")
        return
    
    # 执行重命名
    success_count = 0
    for file in files_to_rename:
        try:
            base_name = os.path.splitext(file)[0]  # 去掉原扩展名
            new_name = base_name + '.rar'
            os.rename(file, new_name)
            print(f"✓ 重命名: {file} -> {new_name}")
            success_count += 1
        except Exception as e:
            print(f"✗ 重命名 {file} 失败: {e}")
    
    print(f"\n操作完成！成功重命名 {success_count} 个文件")

if __name__ == "__main__":
    rename_images_to_rar()