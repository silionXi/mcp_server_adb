# MCP Server ADB 项目

## 项目简介

这是一个基于 MCP (Model Context Protocol) 的 Android ADB 服务器项目，提供 Android 设备管理和自动化测试功能。

## 功能特性

- Android 设备连接和管理
- 屏幕截图和录制
- 设备操作自动化
- 文件传输和管理
- 应用安装和卸载
- 性能监控和分析

## 项目结构

```
mcp_server_adb/
├── .cursor/              # Cursor 编辑器配置
│   └── rules/           # 项目规则配置
├── .cursorignore        # Cursor 忽略文件配置
└── README.md           # 项目说明文档
```

## 更新日志

### [2024-12-19] - 项目初始化
- **新增功能**: 创建项目基础结构
- **新增文件**: 
  - `.cursorignore` - Cursor 编辑器忽略文件配置
  - `.cursor/rules/rules.mdc` - 项目规则配置
  - `README.md` - 项目说明文档
- **技术改进**: 建立项目维护规则，确保每次会话后自动更新文档
- **备注**: 项目初始化完成，准备开始开发

### [2024-12-19] - Cursor 规则生成
- **新增功能**: 生成完整的 Cursor 开发规则体系
- **新增文件**: 
  - `.cursor/rules/project-structure.mdc` - 项目结构指南
  - `.cursor/rules/coding-standards.mdc` - 编码标准规范
  - `.cursor/rules/adb-development.mdc` - ADB 开发特定规范
  - `.cursor/rules/testing-guidelines.mdc` - 测试编写指南
- **技术改进**: 
  - 建立完整的项目结构规范
  - 定义 Python 和 TypeScript 编码标准
  - 提供 ADB 开发最佳实践和代码模板
  - 制定详细的测试编写指南和覆盖率要求
- **问题修复**: 完善项目开发规范，提高代码质量和可维护性
- **备注**: 项目开发规范体系建立完成，为后续开发提供标准化指导

## 开发规范

### 代码规范
- 使用中文注释和文档
- 遵循项目命名规范
- 保持代码简洁清晰

### 文档维护
- 每次会话完成后自动更新 README.md
- 详细记录功能变更和文件修改
- 保持文档与实际代码同步

## 使用说明

待补充...

## 贡献指南

待补充...

## 许可证

待补充...
