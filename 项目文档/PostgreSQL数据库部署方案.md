# PostgreSQL 数据库部署方案

## 方案概述

本方案提供一键命令方式，在 PostgreSQL 中创建 MyMaxKB 数据库并自动创建学生表。

## 前置准备

### 1. 安装 PostgreSQL
确保您的系统已经安装了 PostgreSQL 数据库（建议版本 12 或以上）。

### 2. 安装 Python PostgreSQL 驱动
```bash
pip install psycopg2-binary
```

或者（如果需要从源码编译）：
```bash
pip install psycopg2
```

## 实施步骤

### 步骤一：创建数据库初始化脚本

在项目根目录创建一个 Python 脚本，用于自动创建 PostgreSQL 数据库。

**脚本位置：** `scripts/init_postgres_db.py`

**脚本功能：**
1. 连接到 PostgreSQL 默认数据库（postgres）
2. 检查 MyMaxKB 数据库是否存在
3. 如果不存在则创建 MyMaxKB 数据库
4. 配置数据库字符编码为 UTF-8

### 步骤二：配置 Django 使用 PostgreSQL

修改 `MyMaxKB/settings.py` 中的数据库配置：

```python
DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.postgresql",
        "NAME": "MyMaxKB",
        "USER": "postgres",          # 您的 PostgreSQL 用户名
        "PASSWORD": "your_password",  # 您的 PostgreSQL 密码
        "HOST": "localhost",          # 数据库服务器地址
        "PORT": "5432",              # PostgreSQL 默认端口
    }
}
```

### 步骤三：创建一键部署脚本

创建批处理脚本，一键完成所有部署操作。

**脚本位置：** `scripts/deploy_database.bat`（Windows）或 `scripts/deploy_database.sh`（Linux/Mac）

**脚本功能：**
1. 执行数据库创建脚本
2. 运行 Django 迁移命令创建表
3. 显示部署结果

## 使用方法

### Windows 用户

1. **配置数据库连接参数**
   
   编辑 `scripts/init_postgres_db.py`，设置您的 PostgreSQL 连接信息：
   ```python
   DB_CONFIG = {
       'user': 'postgres',
       'password': '您的数据库密码',
       'host': 'localhost',
       'port': '5432'
   }
   ```

2. **执行一键部署命令**
   
   在项目根目录打开命令提示符（CMD），执行：
   ```bash
   scripts\deploy_database.bat
   ```

### Linux/Mac 用户

1. **配置数据库连接参数**
   
   同 Windows 用户步骤 1

2. **赋予脚本执行权限**
   ```bash
   chmod +x scripts/deploy_database.sh
   ```

3. **执行一键部署命令**
   ```bash
   ./scripts/deploy_database.sh
   ```

### 或者手动执行（适用于所有平台）

如果不想使用批处理脚本，可以按顺序手动执行以下命令：

```bash
# 1. 创建数据库
python scripts/init_postgres_db.py

# 2. 执行数据库迁移（创建表）
python manage.py migrate

# 3. （可选）创建超级管理员账户
python manage.py createsuperuser

# 4. （可选）验证数据库连接
python manage.py dbshell
```

## 部署结果验证

### 1. 验证数据库创建成功

连接到 PostgreSQL，执行以下命令：
```sql
\l                    -- 列出所有数据库，应该能看到 MyMaxKB
\c MyMaxKB            -- 连接到 MyMaxKB 数据库
\dt                   -- 列出所有表，应该能看到学生表等
```

### 2. 验证学生表结构

```sql
\d mymaxkb_student    -- 查看学生表的详细结构
```

预期的表结构：
- `id` (UUID): 主键，学生ID
- `name` (VARCHAR(100)): 学生姓名
- `class_name` (VARCHAR(50)): 班级
- `create_time` (TIMESTAMP): 创建时间
- `update_time` (TIMESTAMP): 更新时间
- 索引：`idx_student_name`（姓名索引）
- 索引：`idx_student_class`（班级索引）

### 3. 通过 Django 验证

```bash
python manage.py dbshell
```

在数据库 shell 中执行：
```sql
SELECT * FROM mymaxkb_student;
```

## 注意事项

### 安全提示
1. **不要将数据库密码硬编码在代码中**，建议使用环境变量：
   ```python
   import os
   
   DATABASES = {
       "default": {
           "ENGINE": "django.db.backends.postgresql",
           "NAME": os.getenv("DB_NAME", "MyMaxKB"),
           "USER": os.getenv("DB_USER", "postgres"),
           "PASSWORD": os.getenv("DB_PASSWORD"),
           "HOST": os.getenv("DB_HOST", "localhost"),
           "PORT": os.getenv("DB_PORT", "5432"),
       }
   }
   ```

2. **创建 `.env` 文件**（不要提交到版本控制）：
   ```
   DB_NAME=MyMaxKB
   DB_USER=postgres
   DB_PASSWORD=your_password
   DB_HOST=localhost
   DB_PORT=5432
   ```

3. **安装 python-decouple 或 python-dotenv**：
   ```bash
   pip install python-decouple
   ```

### 权限要求
- PostgreSQL 用户需要有创建数据库的权限
- 如果使用非 postgres 超级用户，确保该用户有足够的权限

### 字符编码
- 数据库编码：UTF-8
- 客户端编码：UTF-8
- 确保 Django 设置中 `USE_TZ = True`

## 故障排查

### 问题1：psycopg2 安装失败
**解决方案：**
```bash
# 使用二进制版本
pip install psycopg2-binary

# 或在 Windows 上安装 Visual C++ 构建工具后再安装
pip install psycopg2
```

### 问题2：数据库连接失败
**检查清单：**
1. PostgreSQL 服务是否启动
2. 连接参数（用户名、密码、主机、端口）是否正确
3. `pg_hba.conf` 是否允许本地连接
4. 防火墙是否阻止了 5432 端口

### 问题3：数据库已存在
如果 MyMaxKB 数据库已存在，脚本会跳过创建步骤。如需重新创建：
```sql
DROP DATABASE IF EXISTS MyMaxKB;
```

然后重新运行部署脚本。

### 问题4：迁移文件冲突
如果之前使用 SQLite，切换到 PostgreSQL 可能需要重置迁移：
```bash
# 删除所有迁移记录（谨慎操作！）
python manage.py migrate --fake students zero

# 重新执行迁移
python manage.py migrate
```

## 生产环境建议

### 1. 数据库优化
- 启用连接池：使用 `django-db-pool` 或 `pgbouncer`
- 调整 PostgreSQL 配置参数（shared_buffers, work_mem 等）
- 定期备份数据库

### 2. 性能监控
- 启用 PostgreSQL 慢查询日志
- 使用 `pg_stat_statements` 扩展监控查询性能
- 考虑使用 Django Debug Toolbar 进行开发调试

### 3. 安全加固
- 使用强密码
- 限制数据库访问 IP
- 启用 SSL 连接
- 定期更新 PostgreSQL 版本

## 附录

### 相关命令速查

```bash
# Django 数据库相关命令
python manage.py makemigrations        # 创建迁移文件
python manage.py migrate               # 应用迁移
python manage.py showmigrations        # 查看迁移状态
python manage.py dbshell               # 进入数据库 shell
python manage.py sqlmigrate students 0001  # 查看迁移的 SQL

# PostgreSQL 常用命令
psql -U postgres                       # 连接到 PostgreSQL
\l                                     # 列出所有数据库
\c database_name                       # 连接到指定数据库
\dt                                    # 列出当前数据库的所有表
\d table_name                          # 查看表结构
\q                                     # 退出 psql
```

### 依赖包清单

创建 `requirements.txt`：
```
Django==5.2.7
psycopg2-binary==2.9.9
python-decouple==3.8
```

安装所有依赖：
```bash
pip install -r requirements.txt
```

---

**创建时间：** 2025-10-21  
**版本：** v1.0  
**维护者：** MyMaxKB 项目组

