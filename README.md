# MoviePilot V3 插件开发仓库（MyFirstPlugin）

本仓库 fork 自 `jxxghp/MoviePilot-Plugins`，仅用于开发 `MyFirstPlugin`。
**仓库只保留插件必要内容**；官方插件、图标、CI、测试、文档等已移出版本控制（本地仍保留，不上传）。

## 仓库内容

```
.
├── plugins.v3/myfirstplugin/   # 唯一插件：最小可运行骨架（无业务逻辑）
│   ├── __init__.py
│   └── README.md
├── icons/Moviepilot_A.png      # 骨架 package 引用的图标（唯一保留的图标）
├── package.v3.json             # V3 插件索引（仅 MyFirstPlugin 条目）
├── .gitignore                  # 忽略本地配置/凭据/参考/官方残留
└── README.md                   # 本文件
```

## 不在仓库内（本地保留，不上传）

- `references/simplemoviecalendar/`：官方样板插件，仅作代码参考。
- `docs/`：官方 V3 插件开发文档（`Plugin_Development.md` 等）。
- `tests/`、`.github/`、`.githooks/`、`scripts/`：官方 CI/测试/校验脚本。
- 其余 `icons/`（461 个官方图标，骨架只用到 `Moviepilot_A.png`）。

开发环境的完整说明见工作区根目录 `agent.md` 与 `readme.md`（不在本仓库内）。

## 安全约定

本地配置与凭据（`.dev-config/app.env`、`API_TOKEN`、管理员密码等）位于 `MoviePilot/.dev-config/`，
从不属于本插件仓库。`.gitignore` 已加入环境变量、密钥、数据库、日志、`config/`、`data/`、`logs/` 等规则，
防止误传。
