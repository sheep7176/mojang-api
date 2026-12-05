<h1>Minecraft UUID & Skin Query Tool v1.3</h1>

[中文版(Chinese)](README-zh_cn.md)

【Requirements】
Please ensure that Python 3.6 or higher is installed on your computer.
If Python is not installed, the program will also try to guide you through the installation when you double-click to run it.

【One-Click Run】
If you don't want to configure the environment manually, just double-click to run the extracted:
 "[run-en_us.exe](run-en_us.exe)"
(It automatically detects and installs missing dependencies. The source code is also in this GitHub repository, named [run-en_us.cpp](https://github.com/sheep7176/mojang-api/blob/main/src/run-en_us.cpp))
If you encounter any issues, you can also download it from GitHub and manually compile it using a C++ compiler:
g++ run.cpp -o run.exe

【Manual Run Tutorial】
If you want to configure the environment yourself, please follow these steps:
1. Install dependencies:
Hold Shift + right-click the mouse in the blank area of the current folder, and select "Open PowerShell/Command Prompt here".
Enter the following command and press Enter (a domestic mirror is used for faster download):
pip install requests -i https://pypi.tuna.tsinghua.edu.cn/simple
2. Run the program:
After the dependencies are installed, enter the following command and press Enter:
python main.py
(If it says python is not found, try entering py main.py)

【Notes】
- Downloaded skin/cape images will be saved in the current folder.
- If you get a "language file not found" error, please make sure the language folder is in the same directory as main.py.
- The program supports both Simplified Chinese and English, which can be freely selected at startup.
- My English is really, really bad, so this README was written by DeepSeek.