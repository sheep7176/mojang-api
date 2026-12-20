# Copyright (c) 2026 sheep7176
# SPDX-License-Identifier: MIT
# This project is licensed under the MIT License (see LICENSE file for details).

import os
import json
import base64
import requests
from datetime import datetime

originalAuthor = "sheep7176"
author = "sheep7176"        #如果有人想改我的这个程序可以把我的名字改了喵

def Get_language(section_name, language):
    try:
        with open(os.path.join(os.path.dirname(__file__), "language" ,f"{language}.json"), "r", encoding="utf-8") as Glanguage_file:
            language_temp = json.load(Glanguage_file)
            Glanguage = language_temp[section_name]
            return Glanguage
    except FileNotFoundError:
        print("找不到语言文件\ncan't find language file")
        log(f"错误: 找不到语言文件: {language}.json")
        print("日志文件在\nlog file in\n %Temp%/sheep7176/mojang-api/")
        return None
    except KeyError:
        if language == "zh_cn":
            print(f"错误:语言文件中缺少'{section_name}'部分,请检查语言文件是否完整。")
            log(f"错误: 语言文件中缺少'{section_name}'部分 请检查语言文件 路径: ./language/{language}.json")
        else:
            print(f"Error: The '{section_name}' section is missing in the language file, please check if the language file is complete.")
            log(f"错误: 语言文件中缺少'{section_name}'部分 请检查语言文件 路径: ./language/{language}.json")
        return None

temp = 0
log_PATH = None
log_PATH_time = None
def log_time():
    global temp
    global log_PATH_time
    if temp == 0:
        log_PATH_time = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
        temp += 1
        return log_PATH_time
    elif temp != 0:
        return log_PATH_time
    
def log(message):
    global log_PATH
    try:
        log_times = log_time()
        time = datetime.now().strftime("%Y-%m-%d %H:%M:%S:%f")[:-3]
        log_dir = os.path.expandvars(r"%Temp%/sheep7176/mojang-api")
        log_PATH = log_dir
        os.makedirs(os.path.expandvars(log_dir), exist_ok=True)
        log_path = os.path.join(log_dir, f"{log_times}.log")
        with open(log_path, "a", encoding="utf-8") as log_file:
            log_file.write(f"[{time}] {message}\n")
            return True
    except OSError as e:
        print(f"日志写入失败: {e}")
        return False

def Get_data(username, usernameurl, outtime, steve, alex, language):
    Glanguage = Get_language("Get_data", language)
    if Glanguage is None:
        return None
    else:
        log(f"成功: 加载语言文件: {language}.json 的 Get_data部分")
    try:
        log("尝试：获取数据 UUID")
        return_data = requests.get(usernameurl , timeout=outtime)
    except requests.RequestException as e:
        print(Glanguage.get("getError").format(e=e))
        log(f"错误: 获取数据 UUID 失败 输出：{e}")
        return None
    if return_data.status_code == 200:
        log("成功: 获取数据 UUID")
        usernamedata = return_data.json()
        uuid = usernamedata.get("id")
        uuidurl = f"https://sessionserver.mojang.com/session/minecraft/profile/{uuid}"
        username = usernamedata.get("name")
        log(f"成功: 重置了username: {username}")
        try:
            log("尝试：获取数据 皮肤与披风")
            return_data = requests.get(uuidurl, timeout=outtime)
        except requests.RequestException as e:
            log(f"错误: 获取数据 皮肤与披风 失败 输出：{e}")
            print(Glanguage.get("getError").format(e=e))
            return None
        if return_data.status_code == 200:
            log("成功: 获取数据 皮肤与披风")
            uuiddata = return_data.json()
            properties = uuiddata.get("properties", [])
            if not properties:
                print(Glanguage.get("outUserNotSKIN").format(username=username, uuid=uuid))
                log(f"错误: 该玩家{username}没有皮肤(UUID: {uuid})")
                return None
            value = properties[0].get("value")
            system_time = datetime.now()
            value_b64 = base64.b64decode(value)
            value_b64_json = value_b64.decode('utf-8')
            value_json = json.loads(value_b64_json)
            value_timestamp = value_json.get("timestamp" , 0)
            value_timestamp_datetime = datetime.fromtimestamp(value_timestamp / 1000)
            value_SKIN_url = value_json.get("textures", {}).get("SKIN", {}).get("url" , "")
            value_SKIN_model = value_json.get("textures", {}).get("SKIN", {}).get("metadata", {}).get("model" , "classic")
            value_CAPE_url = value_json.get("textures", {}).get("CAPE", {}).get("url", None)
            the_other_model = f"[{value_SKIN_model}({Glanguage.get('unknown')})]"
            if value_SKIN_model == "classic":
                value_SKIN_model_name = f"classic{steve}"
            elif value_SKIN_model == "slim":
                value_SKIN_model_name = f"slim{alex}"
            else:
                value_SKIN_model_name = f"unknown{the_other_model}"
            log("成功: 解析了数据")
            imput_username = username
            imput_uuid = uuid
            get_username = value_json.get("profileName")
            get_uuid = value_json.get("profileId")
            if get_uuid == imput_uuid and get_username == imput_username:
                log(f"成功: 获取了数据 username: {username}, uuid: {uuid}, value_SKIN_url: {value_SKIN_url}, value_SKIN_model_name: {value_SKIN_model_name}")
                return username, uuid, value_SKIN_url, value_SKIN_model ,value_SKIN_model_name, value_timestamp_datetime, value_CAPE_url, system_time
            else:
                print(Glanguage.get("systemError"))
                log(f"错误: 获取的数据不匹配 输入的username：{username} 获取的username：{get_username} 输入的uuid：{uuid} 获取的uuid：{get_uuid}")
                return None
        else:
            print(Glanguage.get("errorUUIDNotSKIN"))
            log(f"错误: 未查找到{uuid}的皮肤数据 请检查UUID")
            return None
    elif return_data.status_code == 404:
        er = input(Glanguage.get("error404"))
        log(f"错误: 404 未找到用户 {username} 用户输入 {er}")
        return None
    elif return_data.status_code == 429:
        er = input(Glanguage.get("error429"))
        log(f"错误: 429 {username}查询过于频繁 用户输入 {er}")
        return None
    elif return_data.status_code == 500:
        er = input(Glanguage.get("error500"))
        log(f"错误: 500 服务器内部错误 用户输入 {er}")
        return None
    elif return_data.status_code == 503:
        er = input(Glanguage.get("error503"))
        log(f"错误: 503 服务器维护中 用户输入 {er}")
        return None
    else:
        er = input(Glanguage.get("errorUnknown").format(status_code=return_data.status_code))
        log(f"错误: 未知错误码{return_data.status_code} username {username} 用户输入 {er}")
        return None

def Download_SKIN(value_SKIN_url, value_SKIN_model, username , outtime, language):
    Glanguage = Get_language("Download_SKIN", language)
    if Glanguage is None:
        return False
    else:
        log(f"成功: 加载语言文件: {language}.json 的 Download_SKIN部分")
    try:
        log("尝试：下载皮肤")
        return_data = requests.get(value_SKIN_url, timeout=outtime)
        return_data.raise_for_status()
        SKIN_data = return_data.content
        if SKIN_data[:4] == b"\x89PNG":
            ext = "png"
            log("成功: 确定皮肤为 .PNG")
        elif SKIN_data[:4] == b"GIF8":
            ext = "gif"
            log("成功: 确定皮肤为 .GIF")
        elif SKIN_data[:3] == b"\xff\xd8\xff":
            ext = "jpg"
            log("成功: 确定皮肤为 .JPG")
        else:
            ext = "png"
            log("错误: 未知皮肤 默认将其保存为 .PNG")
        SKIN_name = f"{username}_{value_SKIN_model}.{ext}"
        SKIN_folder = os.path.join(os.path.dirname(os.path.abspath(__file__)), username)
        os.makedirs(SKIN_folder, exist_ok=True)
        SKIN_path = os.path.join(SKIN_folder, SKIN_name)
        with open(SKIN_path, "wb") as f:
            f.write(SKIN_data)
        log(f"成功: 下载了皮肤 {SKIN_name} 到 {SKIN_path}")
        print(Glanguage.get("success").format(SKIN_path=SKIN_path))
        return True
    except requests.RequestException as e:
        log(f"错误: 下载皮肤失败 输出：{e}")
        print(Glanguage.get("getError").format(e=e))
        return False

def Download_CAPE(value_CAPE_url, username , outtime, language):
    Glanguage = Get_language("Download_CAPE", language)
    if Glanguage is None:
        return False
    else:
        log(f"成功: 加载语言文件: {language}.json 的 Download_CAPE部分")
    try:
        log("尝试：下载披风")
        return_data = requests.get(value_CAPE_url, timeout=outtime)
        return_data.raise_for_status()
        CAPE_data = return_data.content
        if CAPE_data[:4] == b"\x89PNG":
            ext = "png"
            log("成功: 确定披风为 .PNG")
        elif CAPE_data[:4] == b"GIF8":
            ext = "gif"
            log("成功: 确定披风为 .GIF")
        elif CAPE_data[:3] == b"\xff\xd8\xff":
            ext = "jpg"
            log("成功: 确定披风为 .JPG")
        else:
            ext = "png"
            log("错误: 未知披风 默认将其保存为 .PNG")
        CAPE_name = f"{username}_cape.{ext}"
        CAPE_folder = os.path.join(os.path.dirname(os.path.abspath(__file__)), username)
        os.makedirs(CAPE_folder, exist_ok=True)
        CAPE_path = os.path.join(CAPE_folder, CAPE_name)
        with open(CAPE_path, "wb") as f:
            f.write(CAPE_data)
        log(f"成功: 下载了披风 {CAPE_name} 到 {CAPE_path}")
        print(Glanguage.get("success").format(CAPE_path=CAPE_path))
        return True
    except requests.RequestException as e:
        log(f"错误: 下载披风失败 输出：{e}")
        print(Glanguage.get("getError").format(e=e))
        return False

def main():
    while True:
        choice_language_num = input("选择语言\nSelect language\n\n1.中文(简体)\n2.English\n")
        if choice_language_num == "1":
            choice_language = "zh_cn"
            log("成功: 选择了语言 中文(简体)")
            break
        elif choice_language_num == "2":
            choice_language = "en_us"
            log("成功: 选择了语言 English")
            break
        else:
            print("错误：输入错误\nError: Invalid input")
            log(f"错误: 选择语言 {choice_language_num}")
    Glanguage = Get_language("main", choice_language)
    if Glanguage is None:
        log(f"错误: 加载语言文件: {choice_language}.json 的 main部分")
        return
    else:
        log(f"成功: 加载语言文件: {choice_language}.json 的 main部分")
    outtime = 10
    alex = Glanguage.get("alex")
    steve = Glanguage.get("steve")
    username = input(Glanguage.get("qUsername")).strip()
    log(f"输入: {username}")
    usernameurl = f"https://api.mojang.com/users/profiles/minecraft/{username}"
    return_data = Get_data(username , usernameurl , outtime , steve , alex, choice_language)
    if return_data is None:
        return 
    username, uuid, value_SKIN_url, value_SKIN_model, value_SKIN_model_name, value_timestamp_datetime, value_CAPE_url, system_time = return_data
    print(Glanguage.get("outData").format(username=username, uuid=uuid, value_SKIN_url=value_SKIN_url, value_SKIN_model_name=value_SKIN_model_name))
    log(f"成功: 获取了数据并输出了 username: {username}, uuid: {uuid}, value_SKIN_url: {value_SKIN_url}, value_SKIN_model_name: {value_SKIN_model_name}")
    if value_CAPE_url:
        print(Glanguage.get("outDataCAPE").format(value_CAPE_url=value_CAPE_url))
        log(f"成功: 获取了数据并输出了 value_CAPE_url: {value_CAPE_url}")
    print(Glanguage.get("outTime").format(value_timestamp_datetime=value_timestamp_datetime, system_time=system_time))
    log(f"成功: 获取了数据并输出了 value_timestamp_datetime: {value_timestamp_datetime}, system_time: {system_time}")
    DownloadSKIN = input(Glanguage.get("qDownloadSKIN")).strip().lower()
    log("选择: 询问了是否下载皮肤")
    log(f"输入: {DownloadSKIN}")
    while DownloadSKIN not in ["y", "n"]:
        print(Glanguage.get("inputError"))
        log("错误: 输入错误")
        DownloadSKIN = input(Glanguage.get("qDownloadSKIN")).strip().lower()
        log(f"输入: {DownloadSKIN}")
    if DownloadSKIN == "y":
        log("选择: 选择了下载皮肤")
        FDownloadSKIN = Download_SKIN(value_SKIN_url, value_SKIN_model, username, outtime, choice_language)
        if FDownloadSKIN is False:
            print(Glanguage.get("errorDownloadSKIN"))
            FDownloadSKIN = Download_SKIN(value_SKIN_url, value_SKIN_model, username, outtime, choice_language)
            if FDownloadSKIN is False:
                print(Glanguage.get("getError"))
    elif DownloadSKIN == "n":
        log("选择: 选择了不下载皮肤")
    if value_CAPE_url:
        DownloadCAPE = input(Glanguage.get("qDownloadCAPE")).strip().lower()
        log("选择: 询问了是否下载披风")
        log(f"输入: {DownloadCAPE}")
        while DownloadCAPE not in ["y", "n"]:
            print(Glanguage.get("inputError"))
            log("错误: 输入错误")
            DownloadCAPE = input(Glanguage.get("qDownloadCAPE")).strip().lower()
            log(f"输入: {DownloadCAPE}")
        if DownloadCAPE == "y":
            log("选择: 选择了下载披风")
            FDownloadCAPE = Download_CAPE(value_CAPE_url, username , outtime, choice_language)
            if FDownloadCAPE is False:
                print(Glanguage.get("errorDownloadCAPE"))
                FDownloadCAPE = Download_CAPE(value_CAPE_url, username , outtime, choice_language)
                if FDownloadCAPE is False:
                    print(Glanguage.get("getError")) 
        elif DownloadCAPE == "n":
            log("选择: 选择了不下载披风")
    global log_PATH
    global log_PATH_time
    if log_PATH == None:
        t = input(Glanguage.get("end").format(log_path=f"%Temp%/sheep7176/mojang-api/{log_PATH_time}.log"))
    else:
        t = input(Glanguage.get("end").format(log_path=f"{log_PATH}/{log_PATH_time}.log"))
    log(f"结束: 程序结束 输入了 {t}")

if __name__ == "__main__":
    log("成功: 程序启动")
    if author == "sheep7176":
        log("作者(sheep7176): 感谢使用喵")
    else:
        log(f"您使用的程序作者是{author}")      #如果有人想改我的这个程序这里自己改喵
    main()