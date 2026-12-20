' Copyright (c) 2026 sheep7176
' SPDX-License-Identifier: MIT
' This project is licensed under the MIT License (see LICENSE file for details).

'大部分借助了AI

Option Explicit
Dim fso, sh, targetDir, input1
Dim count, cppCount
Set fso = CreateObject("Scripting.FileSystemObject")
Set sh  = CreateObject("WScript.Shell")
input1 = InputBox("是否删除日志文件？(Y/N)", "mojang-api", "请输入Y(YES)或者N(NO)")
input1 = UCase(Trim(input1))
If input1 = "Y" Then
    targetDir = sh.ExpandEnvironmentStrings("%TEMP%") & "\sheep7176\mojang-api"
    If Not fso.FolderExists(targetDir) Then
        MsgBox "未找到日志文件", 48, "mojang-api"
    Else
        count = DeleteLogs(targetDir)
        cppCount = 0
        If fso.FolderExists(targetDir & "\cpp") Then
            cppCount = DeleteLogs(targetDir & "\cpp")
        End If
        MsgBox "已删除 " & (count + cppCount) & " 个日志文件" & vbCrLf & _
               "其中根目录 " & count & " 个，cpp 目录 " & cppCount & " 个", 64, "mojang-api"
    End If
ElseIf input1 = "N" Then
    MsgBox "已取消", 64, "mojang-api"
Else
    MsgBox "无效输入，已取消", 48, "mojang-api"
End If
Function DeleteLogs(folderPath)
    Dim folder, f, names, p
    Dim n
    n = 0
    Set folder = fso.GetFolder(folderPath)
    Set names = CreateObject("Scripting.Dictionary")
    For Each f In folder.Files
        If LCase(fso.GetExtensionName(f.Name)) = "log" Then
            names.Add f.Path, True
        End If
    Next
    For Each p In names.Keys
        On Error Resume Next
        fso.DeleteFile p, True
        If Err.Number = 0 Then
            n = n + 1
        Else
            Err.Clear
        End If
        On Error GoTo 0
    Next
    DeleteLogs = n
End Function
