[markdown.md](https://github.com/user-attachments/files/23566347/markdown.md)
# File Extension Tools

一组用于批量修改文件后缀的Python脚本工具集。

## 脚本列表

### 🗂️ DelEXE.py
删除可执行文件的后缀名
- 支持格式：`.exe`, `.com`, `.bat`, `.cmd`, `.msi`
- 可选择删除所有可执行文件后缀或仅删除 `.exe` 后缀
- 智能处理文件名冲突

### 🖼️ DelJPG.py
递归删除所有子目录中的 `.jpg` 文件后缀
- 自动遍历所有子文件夹
- 批量处理 `.jpg` 图片文件
- 保持目录结构不变

### 🔄 EXETORAR.py
将 `.exe` 文件重命名为 `.rar` 格式
- 快速转换文件后缀
- 适用于压缩包伪装成可执行文件的情况

### 🖼️➡️📦 JPGTORAR.py
将图片文件重命名为 `.rar` 格式
- 支持多种图片格式：`.jpg`, `.jpeg`, `.png`, `.gif`, `.bmp`, `.tiff`
- 可选择所有图片文件或仅 `.jpg` 文件

## 使用方法

1. 将所需脚本下载到目标文件夹
2. 运行对应的Python脚本：
   ```bash
   python 脚本名称.py
