from logging.config import fileConfig
from sqlalchemy import engine_from_config
from sqlalchemy import pool

from alembic import context

# ✅ Alembic 會讀取 alembic.ini 的設定
config = context.config

# 設定 logging
if config.config_file_name is not None:
    fileConfig(config.config_file_name)

# ✅ 關鍵：讓 Alembic 知道你的 Base.metadata
from app.db.base import Base  # <-- ★ 你要自己加這行

target_metadata = Base.metadata  # <-- ★ 必須指向 Base.metadata

def run_migrations_offline():
    """Run migrations in 'offline' mode."""
    url = config.get_main_option("sqlalchemy.url")  # 從 alembic.ini 讀取 DB URL
    context.configure(
        url=url,
        target_metadata=target_metadata,
        literal_binds=True,
        compare_type=True,  # 🔥 讓 Alembic 帶出欄位型別差異
    )

    with context.begin_transaction():
        context.run_migrations()

def run_migrations_online():
    """Run migrations in 'online' mode.'"""
    connectable = engine_from_config(
        config.get_section(config.config_ini_section),
        prefix="sqlalchemy.",
        poolclass=pool.NullPool,
    )

    with connectable.connect() as connection:
        context.configure(
            connection=connection,
            target_metadata=target_metadata,
            compare_type=True,  # 🔥 建議開啟，避免修改資料型別 Alembic 忽略
        )

        with context.begin_transaction():
            context.run_migrations()

if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()
