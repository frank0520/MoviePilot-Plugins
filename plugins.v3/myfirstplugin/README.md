# MyFirstPlugin

MoviePilot V3 最小可运行插件骨架。

- 类名：`MyFirstPlugin`
- 目录名：`myfirstplugin`（必须为类名小写，否则会被当成两个模块重复注册）
- 版本：`1.0.0`

## 已实现的接口

| 方法 | 作用 |
| --- | --- |
| `init_plugin(config=None)` | 读取配置、建立运行状态，允许重复调用 |
| `get_state()` | 返回是否启用 |
| `get_api()` | 不注册后端 API（返回空列表） |
| `get_form()` | 返回一个 VForm + VSwitch 的最小配置页 |
| `get_page()` | 返回展示启用状态的详情页 |
| `get_service()` | 返回空列表（不注册周期任务，仅演示声明格式） |
| `stop_service()` | 释放后台资源（骨架中仅重置状态） |

## 约束

- 只使用 `app.sdk.*` 公开接口，不导入 `app.core.*` / `app.helper.*` / `app.utils.*`。
- 插件与主程序同进程，禁止自建 `BackgroundScheduler` 或常驻线程。
  - 周期任务：通过 `get_service()` 返回调度声明，由宿主调度器管理。
  - 一次性延迟任务：`app.sdk.scheduler.add_plugin_once_job(...)`。
- 不要在模块导入期或类定义期启动任务、访问网络或连接数据库。

当前骨架**没有任何业务逻辑**，仅用于验证宿主发现、启用、配置页与清理流程。
