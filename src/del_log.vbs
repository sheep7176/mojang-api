' Copyright (c) 2026 sheep7176
' SPDX-License-Identifier: MIT
' This project is licensed under the MIT License (see LICENSE file for details).

'部分借助了AI

Option Explicit
Dim fso, sh, targetDir, input1
Dim folder, f, count
Set fso = CreateObject("Scripting.FileSystemObject")
Set sh  = CreateObject("WScript.Shell")
input1 = InputBox("是否删除日志文件？(Y/N)", "mojang-api", "请输入Y(YES)或者N(NO)")
input1 = UCase(Trim(input1))
If input1 = "Y" Then
    targetDir = sh.ExpandEnvironmentStrings("%TEMP%") & "\sheep7176\mojang-api"
    If Not fso.FolderExists(targetDir) Then
        MsgBox "未找到日志文件", 48, "mojang-api"
    Else
        count = 0
        Set folder = fso.GetFolder(targetDir)
        For Each f In folder.Files
            If LCase(fso.GetExtensionName(f.Name)) = "log" Then
                On Error Resume Next
                f.Delete True
                If Err.Number = 0 Then count = count + 1
                Err.Clear
                On Error GoTo 0
            End If
        Next
        MsgBox "已删除 " & count & " 个日志文件", 64, "mojang-api"
    End If
ElseIf input1 = "N" Then
    MsgBox "已取消", 64, "mojang-api"
Else
    MsgBox "无效输入，已取消", 48, "mojang-api"
End If