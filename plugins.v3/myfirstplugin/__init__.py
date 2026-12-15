"""最小可运行的 MoviePilot V3 插件骨架。

只包含生命周期与配置页接口，不含任何业务逻辑。
目录名 myfirstplugin 必须与类名 MyFirstPlugin 的小写一致。
"""

from typing import Any

from app.sdk.plugin import _PluginBase


class MyFirstPlugin(_PluginBase):
    """演示 V3 插件的最小生命周期和页面接口。"""

    plugin_name = "我的插件"
    plugin_desc = "一个最小可运行的 MoviePilot V3 插件。"
    plugin_icon = "Moviepilot_A.png"
    plugin_version = "1.0.0"
    plugin_author = "your-name"
    author_url = "https://github.com/your-name"
    plugin_config_prefix = "myfirstplugin_"
    plugin_order = 50
    auth_level = 1

    _enabled = False
    _message = "Hello MoviePilot"

    def init_plugin(self, config: dict | None = None) -> None:
        """读取配置并建立本次运行所需状态。"""
        config = config or {}
        self._enabled = bool(config.get("enabled"))
        self._message = str(config.get("message") or "Hello MoviePilot")

    def get_state(self) -> bool:
        """返回插件当前是否启用。"""
        return self._enabled

    @staticmethod
    def get_command() -> list[dict[str, Any]]:
        """当前插件不注册远程命令。"""
        return []

    def get_api(self) -> list[dict[str, Any]]:
        """当前插件不注册后端 API。"""
        return []

    def get_form(self) -> tuple[list[dict], dict[str, Any]]:
        """返回配置页面和默认配置。"""
        return [
            {
                "component": "VForm",
                "content": [
                    {
                        "component": "VSwitch",
                        "props": {
                            "model": "enabled",
                            "label": "启用插件",
                        },
                    },
                    {
                        "component": "VTextField",
                        "props": {
                            "model": "message",
                            "label": "展示文本",
                        },
                    },
                ],
            }
        ], {
            "enabled": False,
            "message": "Hello MoviePilot",
        }

    def get_page(self) -> list[dict]:
        """返回插件详情页。"""
        return [
            {
                "component": "VAlert",
                "props": {
                    "type": "info",
                    "variant": "tonal",
                    "text": self._message,
                },
            }
        ]

    def get_service(self) -> list[dict]:
        """当前骨架不注册周期服务，返回空列表。

        注册周期任务的写法参考文档 §9.3：
            from apscheduler.triggers.cron import CronTrigger
            if not self.get_state():
                return []
            return [{
                "id": "MyFirstPlugin.Refresh",
                "name": "定时刷新",
                "trigger": CronTrigger.from_crontab("0 */6 * * *"),
                "func": self.refresh,
                "kwargs": {},
            }]
        一次性延迟任务用 app.sdk.scheduler.add_plugin_once_job(...)，plugin_id
        使用 self.__class__.__name__ 以支持分身，禁止自建 BackgroundScheduler。
        """
        if not self.get_state():
            return []
        return []

    def stop_service(self) -> None:
        """释放插件创建的后台资源。"""
        self._enabled = False
