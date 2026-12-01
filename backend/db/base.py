#creating this file for importing allmodels in one place
#so that when passed through alembic, it would run all at once
from db.base_class import Base
from db.models.user import User
from db.models.blog import Blog
