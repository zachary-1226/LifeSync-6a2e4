#!/usr/bin/env python
import os
import sys

def main():
    """生命同步系统启动器"""
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'LifeSync.settings')
    
    # 注入个性化启动提示
    if len(sys.argv) > 1 and sys.argv[1] == 'runserver':
        print("\n==================================================")
        print("Zachary 的本地服务已启动，一切正常...")
        print("系统环境已就绪，正在接入生命同步网络...")
        print("==================================================\n")

    try:
        from django.core.management import execute_from_command_line
    except ImportError as exc:
        raise ImportError(
            "无法导入 Django。请确保它已安装并在 PYTHONPATH 中可用。"
        ) from exc
    execute_from_command_line(sys.argv)

if __name__ == '__main__':
    main()

