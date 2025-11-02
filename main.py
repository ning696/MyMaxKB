import argparse
import logging
import sys
import django
import os
from django.core import management
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "maxkb.settings")
django.setup()
# 添加更多调试代码
from maxkb.const import CONFIG

def peform_db_migrate():
    """
    初始化数据库表
    """
    logging.info("记录日志信息检查数据库结构变化...")
    logging.info("记录日志信息将模型变更迁移到数据库...")
    try:
        management.call_command('migrate')
    except Exception as e:
        logging.error('Perform migrate failed, exit', exc_info=True)
        sys.exit(11)

def dev():
    services = args.services if isinstance(args.services, list) else args.services
    if services.__contains__('web'):
        management.call_command('runserver', "0.0.0.0:8080")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="""................................."""
    )
    parser.add_argument(
        'action', type=str,
        choices=("start", "dev", "upgrade_db", "collect_static"),
        help="Action to run"
    )
    args, e = parser.parse_known_args()
    parser.add_argument(
        "services", type=str, default='all' if args.action == 'start' else 'web', nargs="*",
        choices=("all", "web", "task") if args.action == 'start' else ("web", "celery", 'local_model'),
        help="The service to start",
    )
    args = parser.parse_args()
    action = args.action
    if action == "dev":
        peform_db_migrate()
        dev()