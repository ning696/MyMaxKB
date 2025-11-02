from enum import Enum

class RoleGroup(Enum):
    # 系统用户
    SYSTEM_USER = "SYSTEM_USER"
    # 对话用户
    CHAT_USER = "CHAT_USER"

class Role:
    def __init__(self, name: str, decs: str, group: RoleGroup, resource_path=None):
        
        self.name = name  # 角色名称，如 "ADMIN"
        self.decs = decs   # 角色描述，如 "超级管理员"
        self.group = group  # 所属角色组
        # todo
        # self.resource_path = resource_path

    # def __str__(self):
    #     return self.name + (
    #         (":" + self.resource_path) if self.resource_path is not None else '')
    #
    # def __eq__(self, other):
    #     return str(self) == str(other)
    #
    # def get_workspace_role(self):
    #     return lambda r, kwargs: Role(self.name, self.decs, self.group,
    #                                   resource_path=f"/WORKSPACE/{kwargs.get('workspace_id')}")



class RoleConstants(Enum):
    ADMIN = Role("ADMIN", '超级管理员', RoleGroup.SYSTEM_USER)
    WORKSPACE_MANAGE = Role("WORKSPACE_MANAGE", '工作空间管理员', RoleGroup.SYSTEM_USER)
    USER = Role("USER", '普通用户', RoleGroup.SYSTEM_USER)
    CHAT_ANONYMOUS_USER = Role("CHAT_ANONYMOUS_USER", "对话匿名用户", RoleGroup.CHAT_USER)
    CHAT_USER = Role("CHAT_USER", "对话用户", RoleGroup.CHAT_USER)

    EXTENDS_ADMIN = Role("EXTENDS_ADMIN", '继承超级管理员', RoleGroup.SYSTEM_USER)
    EXTENDS_WORKSPACE_MANAGE = Role("EXTENDS_WORKSPACE_MANAGE", "继承工作空间管理员", RoleGroup.CHAT_USER)
    EXTENDS_USER = Role("EXTENDS_USER", "继承普通用户", RoleGroup.CHAT_USER)

    def get_workspace_role(self):
        return lambda r, kwargs: Role(name=self.value.name,
                                      decs=self.value.decs,
                                      group=self.value.group,
                                      resource_path=
                                      f"/WORKSPACE/{kwargs.get('workspace_id')}")

