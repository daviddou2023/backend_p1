import os
import time

from celery import Celery

# 这里是用当前模块名（worker）作为应用名创建实例
celery = Celery(__name__)
# 在这里再传参，优先读环境变量（配置文件里写），读不到就用默认值
celery.conf.broker_url = os.environ.get("CELERY_BROKER_URL", "redis://localhost:6379")
celery.conf.result_backend = os.environ.get("CELERY_RESULT_BACKEND", "redis://localhost:6379")

# 显示指定任务注册名，便于跨进程（Web 与 Worker 是不同进程）按名匹配任务。
@celery.task(name="create_task")
def create_task(task_type):
    # 同步阻塞，worker进程在睡眠期间被这个任务独占
    time.sleep(int(task_type) * 10)
    return True
