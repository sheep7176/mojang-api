// Copyright (c) 2026 sheep7176
// SPDX-License-Identifier: MIT
// This project is licensed under the MIT License (see LICENSE file for details).

#include <ctime>
#include <string>
#include <fstream>
#include <cstdlib>
#include <iostream>
#include <windows.h>
#include <filesystem>

static std::ofstream  g_log;
static std::filesystem::path g_log_path;
void log(const std::string& message = "日志写入失败", bool first = false, std::string othermsg = "")
{
    if (first)
    {
        wchar_t tmp[MAX_PATH]{};
        DWORD n = GetTempPathW(MAX_PATH, tmp);
        std::filesystem::path base = (n > 0) ? std::filesystem::path(tmp) : std::filesystem::path(L".");
        std::filesystem::path dir = base / L"sheep7176" / L"mojang-api" / L"cpp";
        std::error_code ec;
        std::filesystem::create_directories(dir, ec);
        std::time_t now = std::time(nullptr);
        std::tm tm{};
        localtime_s(&tm, &now);
        char buf[32];
        std::strftime(buf, sizeof(buf), "%Y%m%d_%H%M%S.log", &tm);
        g_log_path = dir / buf;
        if (g_log.is_open()) g_log.close();
        g_log.open(g_log_path, std::ios::app);
    }
    if (g_log.is_open()) g_log << message << othermsg << "\n" << std::flush;
}

int end(std::string where)
{
    std::cout << "本次运行的日志文件存放在" << g_log_path << std::flush;
    std::cout <<"\n由于技术问题日志文件不会自己删除请自己删或者提个issue\n如果你是技术大佬可以帮我实现下喵\n" << std::flush;
    std::cout << "\n------------------------------" << std::endl;
    std::cout << "程序运行结束。按任意键关闭窗口..." << std::endl;
    log("程序结束在 ",false,where);
    return 0;
}

int main()
{
    // 本代码部分使用了AI生成
    log("\n\n作者: sheep7176", true);
    SetConsoleOutputCP(65001);
    log("程序启动");
    std::cout << "正在检测运行环境，请稍候..." << std::endl;
    std::cout << "------------------------------" << std::endl;
    int check_python = system("py --version >nul 2>&1");
    log("检测: py 命令 返回值： ",false,std::to_string(check_python));
    if (check_python != 0)
    {
        check_python = system("python --version >nul 2>&1");
        log("检测: py 命令失败，尝试检测 python 命令");
    }
    if (check_python != 0)
    {
        log("错误：检测到系统未安装 Python 3.6 或以上版本！");
        std::cout << "错误：检测到系统未安装 Python 3.6 或以上版本！" << std::endl;
        std::cout << "是否尝试自动为您安装 Python？(输入 Y/N):";
        log("询问: 是否尝试自动安装 Python");
        char c1;
        std::cin >> c1;
        std::cin.ignore();
        log("输入: ",false,std::string(1,c1));
        if (c1 == 'Y' || c1 == 'y')
        {
            std::cout << "正在尝试自动安装 Python，请稍候..." << std::endl;
            int install_result = system("winget install Python.Python.3.12 --accept-package-agreements --accept-source-agreements");
            log("尝试自动安装 Python，返回值: ",false,std::to_string(install_result));
            if (install_result != 0)
            {
                std::cout << "自动安装失败，正在为您打开 Python 官网下载页面..." << std::endl;
                log("错误：自动安装失败，尝试打开 Python 官网下载页面");
                system("start https://www.python.org/downloads/");
            }
            else
            {
                log("成功：自动安装 Python 成功");
                std::cout << "安装成功！由于环境变量刷新延迟，将在输入任意内容后关闭此窗口请重新运行本程序。" << std::endl;
                int temp;
                std::cin >> temp;
                log("输入: ",false,std::to_string(temp));
                end("自动安装 Python 成功");
                return 0;
            }
            std::cout << "\n按任意键退出..." << std::endl;
            system("pause >nul");
            end("自动安装 Python 失败");
            return 0;
        }
        else
        {
            std::cout << "已取消。程序退出。" << std::endl;
            log("已取消。程序退出。");
            std::cout << "\n按任意键退出..." << std::endl;
            system("pause >nul");
            end("用户取消");
            return 0;
        }
    }
    std::string py_cmd = (system("py --version >nul 2>&1") == 0) ? "py" : "python";
    log("检测: 使用命令",false,py_cmd);
    std::cout << "正在检测 requests 库，请稍候..." << std::endl;
    log("检测: requests 库");
    std::string check_cmd = py_cmd + " -c \"import requests\" >nul 2>&1";
    log("检测命令: ",false,check_cmd);
    int check_requests = system(check_cmd.c_str());
    log("检测: requests 库 返回值： ",false,std::to_string(check_requests));
    if (check_requests != 0)
    {
        log("错误：检测到缺少 requests 库");
        std::cout << "错误：检测到缺少 requests 库" << std::endl;
        log("询问: 是否安装 requests 库");
        std::cout << "是否安装 requests 库？(输入 Y/N):";
        char c2;
        std::cin >> c2;
        std::cin.ignore();
        log("输入: ",false,std::string(1,c2));
        if (c2 == 'Y' || c2 == 'y')
        {
            log("尝试安装 requests 库");
            std::string install_cmd = py_cmd + " -m pip install requests -i https://pypi.tuna.tsinghua.edu.cn/simple";
            system(install_cmd.c_str());
            log("成功：安装 requests 库");
            std::cout << "成功：安装结束！" << std::endl;
            std::cout << "------------------------------" << std::endl;
        }
        else
        {
            log("已取消。程序退出。");
            std::cout << "已取消。程序退出。" << std::endl;
            std::cout << "\n按任意键退出..." << std::endl;
            system("pause >nul");
            end("用户取消安装 requests 库");
            return 0;
        }
    }
    else
    {
        log("成功：检测到 requests 库");
        std::cout << "[提示] 依赖检测通过，准备启动程序..." << std::endl;
        log("成功：依赖检测通过，准备启动程序");
        std::cout << "------------------------------" << std::endl;
    }
    std::ifstream f("main.py");
    if (!f.good())
    {
        log("错误：未找到 main.py");
        std::cout << "错误：未找到 main.py，请确保该程序与 main.py 放在同一目录下！" << std::endl;
        std::cout << "\n按任意键退出..." << std::endl;
        system("pause >nul");
        end("未找到 main.py");
        return 0;
    }
    f.close();
    std::string run_cmd = py_cmd + " main.py";
    system(run_cmd.c_str());
    system("pause >nul");
    end("main.py 执行完毕");
    return 0;
}