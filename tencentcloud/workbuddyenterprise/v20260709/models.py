# -*- coding: utf8 -*-
# Copyright (c) 2017-2025 Tencent. All Rights Reserved.
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#    http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

import warnings

from tencentcloud.common.abstract_model import AbstractModel


class A2AConfig(AbstractModel):
    r"""Agent 的 A2A 对外互通配置与注册态

    """

    def __init__(self):
        r"""
        :param _A2AEnabled: Agent 级唯一 A2A 开关
注意：此字段可能返回 null，表示取不到有效值。
        :type A2AEnabled: bool
        :param _A2APublicRef: 对外 A2A handle（已注册时；仅 DescribeAgent / ModifyAgentA2AConfig 填充）
注意：此字段可能返回 null，表示取不到有效值。
        :type A2APublicRef: str
        :param _A2AEndpoint: 对外 A2A card 发现地址（已注册时）
注意：此字段可能返回 null，表示取不到有效值。
        :type A2AEndpoint: str
        :param _A2AStatus: 注册状态：DRAFT / REGISTERED / DISABLED / NONE / UNKNOWN
注意：此字段可能返回 null，表示取不到有效值。
        :type A2AStatus: str
        """
        self._A2AEnabled = None
        self._A2APublicRef = None
        self._A2AEndpoint = None
        self._A2AStatus = None

    @property
    def A2AEnabled(self):
        r"""Agent 级唯一 A2A 开关
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: bool
        """
        return self._A2AEnabled

    @A2AEnabled.setter
    def A2AEnabled(self, A2AEnabled):
        self._A2AEnabled = A2AEnabled

    @property
    def A2APublicRef(self):
        r"""对外 A2A handle（已注册时；仅 DescribeAgent / ModifyAgentA2AConfig 填充）
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._A2APublicRef

    @A2APublicRef.setter
    def A2APublicRef(self, A2APublicRef):
        self._A2APublicRef = A2APublicRef

    @property
    def A2AEndpoint(self):
        r"""对外 A2A card 发现地址（已注册时）
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._A2AEndpoint

    @A2AEndpoint.setter
    def A2AEndpoint(self, A2AEndpoint):
        self._A2AEndpoint = A2AEndpoint

    @property
    def A2AStatus(self):
        r"""注册状态：DRAFT / REGISTERED / DISABLED / NONE / UNKNOWN
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._A2AStatus

    @A2AStatus.setter
    def A2AStatus(self, A2AStatus):
        self._A2AStatus = A2AStatus


    def _deserialize(self, params):
        self._A2AEnabled = params.get("A2AEnabled")
        self._A2APublicRef = params.get("A2APublicRef")
        self._A2AEndpoint = params.get("A2AEndpoint")
        self._A2AStatus = params.get("A2AStatus")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class A2ASkillInput(AbstractModel):
    r"""A2A skill 录入项（注册外部 Agent 时传入）

    """

    def __init__(self):
        r"""
        :param _A2ASkillId: <p>A2A skill ID</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type A2ASkillId: str
        :param _Name: <p>skill 名称</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Name: str
        :param _Description: <p>skill 描述</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Description: str
        :param _Tags: <p>标签</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Tags: list of str
        :param _Examples: <p>示例</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Examples: list of str
        """
        self._A2ASkillId = None
        self._Name = None
        self._Description = None
        self._Tags = None
        self._Examples = None

    @property
    def A2ASkillId(self):
        r"""<p>A2A skill ID</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._A2ASkillId

    @A2ASkillId.setter
    def A2ASkillId(self, A2ASkillId):
        self._A2ASkillId = A2ASkillId

    @property
    def Name(self):
        r"""<p>skill 名称</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Name

    @Name.setter
    def Name(self, Name):
        self._Name = Name

    @property
    def Description(self):
        r"""<p>skill 描述</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Description

    @Description.setter
    def Description(self, Description):
        self._Description = Description

    @property
    def Tags(self):
        r"""<p>标签</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of str
        """
        return self._Tags

    @Tags.setter
    def Tags(self, Tags):
        self._Tags = Tags

    @property
    def Examples(self):
        r"""<p>示例</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of str
        """
        return self._Examples

    @Examples.setter
    def Examples(self, Examples):
        self._Examples = Examples


    def _deserialize(self, params):
        self._A2ASkillId = params.get("A2ASkillId")
        self._Name = params.get("Name")
        self._Description = params.get("Description")
        self._Tags = params.get("Tags")
        self._Examples = params.get("Examples")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class A2ASkillItem(AbstractModel):
    r"""A2A skill 列表项（出参用，来自 A2A card 解析结果）

    """

    def __init__(self):
        r"""
        :param _A2ASkillId: A2A skill ID（加 A2A 前缀与内部 SkillId 概念区分）
注意：此字段可能返回 null，表示取不到有效值。
        :type A2ASkillId: str
        :param _Name: skill 名称
注意：此字段可能返回 null，表示取不到有效值。
        :type Name: str
        :param _Description: skill 描述
注意：此字段可能返回 null，表示取不到有效值。
        :type Description: str
        """
        self._A2ASkillId = None
        self._Name = None
        self._Description = None

    @property
    def A2ASkillId(self):
        r"""A2A skill ID（加 A2A 前缀与内部 SkillId 概念区分）
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._A2ASkillId

    @A2ASkillId.setter
    def A2ASkillId(self, A2ASkillId):
        self._A2ASkillId = A2ASkillId

    @property
    def Name(self):
        r"""skill 名称
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Name

    @Name.setter
    def Name(self, Name):
        self._Name = Name

    @property
    def Description(self):
        r"""skill 描述
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Description

    @Description.setter
    def Description(self, Description):
        self._Description = Description


    def _deserialize(self, params):
        self._A2ASkillId = params.get("A2ASkillId")
        self._Name = params.get("Name")
        self._Description = params.get("Description")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class AgentConfig(AbstractModel):
    r"""任务关联的 Agent 配置

    """

    def __init__(self):
        r"""
        :param _Prompt: <p>执行 Prompt（必填）</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Prompt: str
        :param _AgentId: <p>Agent 唯一标识（引用 CreateAgent 创建的 Managed Agent，必填）</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type AgentId: str
        """
        self._Prompt = None
        self._AgentId = None

    @property
    def Prompt(self):
        r"""<p>执行 Prompt（必填）</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Prompt

    @Prompt.setter
    def Prompt(self, Prompt):
        self._Prompt = Prompt

    @property
    def AgentId(self):
        r"""<p>Agent 唯一标识（引用 CreateAgent 创建的 Managed Agent，必填）</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._AgentId

    @AgentId.setter
    def AgentId(self, AgentId):
        self._AgentId = AgentId


    def _deserialize(self, params):
        self._Prompt = params.get("Prompt")
        self._AgentId = params.get("AgentId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class AgentItem(AbstractModel):
    r"""Agent 列表项（原 AgentSummary；Agent 级纯字段，不再内嵌版本信息）

    """

    def __init__(self):
        r"""
        :param _AgentId: Agent 业务 ID（全局唯一，数字字符串形态）
注意：此字段可能返回 null，表示取不到有效值。
        :type AgentId: str
        :param _AgentName: Agent 名称
注意：此字段可能返回 null，表示取不到有效值。
        :type AgentName: str
        :param _Description: Agent 描述；未填写时缺省
注意：此字段可能返回 null，表示取不到有效值。
        :type Description: str
        :param _AvatarUrl: 头像 URL；未设置时缺省
注意：此字段可能返回 null，表示取不到有效值。
        :type AvatarUrl: str
        :param _CreatedTime: 创建时间，RFC3339 UTC 格式（如 2026-06-01T09:00:00Z）
注意：此字段可能返回 null，表示取不到有效值。
        :type CreatedTime: str
        :param _ModifiedTime: 更新时间，RFC3339 UTC 格式（如 2026-09-10T15:20:00Z）
注意：此字段可能返回 null，表示取不到有效值。
        :type ModifiedTime: str
        :param _A2AEnabled: Agent 级 A2A 开关。false 恒输出（未开启不等于字段缺失）；A2AEndpoint / A2AStatus 由本接口在 A2A 开启时直接下发
注意：此字段可能返回 null，表示取不到有效值。
        :type A2AEnabled: bool
        :param _SessionCount: 历史会话总数（t_managed_agent_sessions 未软删计数，含全部状态）。注意与 DescribeAgent.ActiveSessionCount（活跃会话数）口径不同
注意：此字段可能返回 null，表示取不到有效值。
        :type SessionCount: int
        :param _Model: 最新版本的模型标识，取 latest_version_id 指向版本的 model；Agent 尚无版本时缺省
注意：此字段可能返回 null，表示取不到有效值。
        :type Model: str
        :param _LatestVersionId: 最新版本 ID（latest_version_id 转字符串，19 位雪花数字形态）；Agent 尚无版本时缺省
注意：此字段可能返回 null，表示取不到有效值。
        :type LatestVersionId: str
        :param _LatestVersionName: 最新版本名（可能为 default / test-N / prod-N 任意类型）；Agent 尚无版本时缺省
注意：此字段可能返回 null，表示取不到有效值。
        :type LatestVersionName: str
        :param _A2AEndpoint: 对外 A2A card 发现地址（Agent Card JSON 地址），仅 A2AEnabled=true 的行下发；未注册 / registry 读失败时缺省
注意：此字段可能返回 null，表示取不到有效值。
        :type A2AEndpoint: str
        :param _A2AStatus: A2A 注册态：DRAFT / REGISTERED / DISABLED / NONE / UNKNOWN，仅 A2AEnabled=true 的行下发，与 DescribeAgent.A2AConfig.A2AStatus 同枚举；用于「开关已开但地址尚未生成」的空态文案
注意：此字段可能返回 null，表示取不到有效值。
        :type A2AStatus: str
        :param _PublicApiEnabled: 公网链接访问开关。false 恒输出（未开启不等于字段缺失）
注意：此字段可能返回 null，表示取不到有效值。
        :type PublicApiEnabled: bool
        :param _PublicApiUrl: 公网访问地址，仅 PublicApiEnabled=true 的行下发。固定拼法 https://{AgentId}-{region}.{endpoint_suffix}，与 DescribeAgentPublicAccess.Url 同规则；endpoint_suffix 未配置时为空
注意：此字段可能返回 null，表示取不到有效值。
        :type PublicApiUrl: str
        :param _CreatorUin: 创建人 UIN（建号时落库的 sub_account_uin；主账号自建时为主账号 uin）。注意语义为「实际操作建号的账号」
注意：此字段可能返回 null，表示取不到有效值。
        :type CreatorUin: str
        :param _AccountId: 绑定的 OneID 企业账号 ID（数字字符串形态，如 1438693592234206274）；空=未绑定（缺省）。与 DescribeAgent.AgentInfo.AccountId 同源同语义；创建时可选传入，之后不可变
注意：此字段可能返回 null，表示取不到有效值。
        :type AccountId: str
        :param _MemoryEnabled: 记忆开关。仅本企业自建的 Agent 下发，推送给本企业的 Agent 不下发；字段缺失 = 状态未知，不得当作关闭
注意：此字段可能返回 null，表示取不到有效值。
        :type MemoryEnabled: bool
        """
        self._AgentId = None
        self._AgentName = None
        self._Description = None
        self._AvatarUrl = None
        self._CreatedTime = None
        self._ModifiedTime = None
        self._A2AEnabled = None
        self._SessionCount = None
        self._Model = None
        self._LatestVersionId = None
        self._LatestVersionName = None
        self._A2AEndpoint = None
        self._A2AStatus = None
        self._PublicApiEnabled = None
        self._PublicApiUrl = None
        self._CreatorUin = None
        self._AccountId = None
        self._MemoryEnabled = None

    @property
    def AgentId(self):
        r"""Agent 业务 ID（全局唯一，数字字符串形态）
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._AgentId

    @AgentId.setter
    def AgentId(self, AgentId):
        self._AgentId = AgentId

    @property
    def AgentName(self):
        r"""Agent 名称
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._AgentName

    @AgentName.setter
    def AgentName(self, AgentName):
        self._AgentName = AgentName

    @property
    def Description(self):
        r"""Agent 描述；未填写时缺省
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Description

    @Description.setter
    def Description(self, Description):
        self._Description = Description

    @property
    def AvatarUrl(self):
        r"""头像 URL；未设置时缺省
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._AvatarUrl

    @AvatarUrl.setter
    def AvatarUrl(self, AvatarUrl):
        self._AvatarUrl = AvatarUrl

    @property
    def CreatedTime(self):
        r"""创建时间，RFC3339 UTC 格式（如 2026-06-01T09:00:00Z）
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._CreatedTime

    @CreatedTime.setter
    def CreatedTime(self, CreatedTime):
        self._CreatedTime = CreatedTime

    @property
    def ModifiedTime(self):
        r"""更新时间，RFC3339 UTC 格式（如 2026-09-10T15:20:00Z）
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._ModifiedTime

    @ModifiedTime.setter
    def ModifiedTime(self, ModifiedTime):
        self._ModifiedTime = ModifiedTime

    @property
    def A2AEnabled(self):
        r"""Agent 级 A2A 开关。false 恒输出（未开启不等于字段缺失）；A2AEndpoint / A2AStatus 由本接口在 A2A 开启时直接下发
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: bool
        """
        return self._A2AEnabled

    @A2AEnabled.setter
    def A2AEnabled(self, A2AEnabled):
        self._A2AEnabled = A2AEnabled

    @property
    def SessionCount(self):
        r"""历史会话总数（t_managed_agent_sessions 未软删计数，含全部状态）。注意与 DescribeAgent.ActiveSessionCount（活跃会话数）口径不同
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._SessionCount

    @SessionCount.setter
    def SessionCount(self, SessionCount):
        self._SessionCount = SessionCount

    @property
    def Model(self):
        r"""最新版本的模型标识，取 latest_version_id 指向版本的 model；Agent 尚无版本时缺省
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Model

    @Model.setter
    def Model(self, Model):
        self._Model = Model

    @property
    def LatestVersionId(self):
        r"""最新版本 ID（latest_version_id 转字符串，19 位雪花数字形态）；Agent 尚无版本时缺省
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._LatestVersionId

    @LatestVersionId.setter
    def LatestVersionId(self, LatestVersionId):
        self._LatestVersionId = LatestVersionId

    @property
    def LatestVersionName(self):
        r"""最新版本名（可能为 default / test-N / prod-N 任意类型）；Agent 尚无版本时缺省
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._LatestVersionName

    @LatestVersionName.setter
    def LatestVersionName(self, LatestVersionName):
        self._LatestVersionName = LatestVersionName

    @property
    def A2AEndpoint(self):
        r"""对外 A2A card 发现地址（Agent Card JSON 地址），仅 A2AEnabled=true 的行下发；未注册 / registry 读失败时缺省
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._A2AEndpoint

    @A2AEndpoint.setter
    def A2AEndpoint(self, A2AEndpoint):
        self._A2AEndpoint = A2AEndpoint

    @property
    def A2AStatus(self):
        r"""A2A 注册态：DRAFT / REGISTERED / DISABLED / NONE / UNKNOWN，仅 A2AEnabled=true 的行下发，与 DescribeAgent.A2AConfig.A2AStatus 同枚举；用于「开关已开但地址尚未生成」的空态文案
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._A2AStatus

    @A2AStatus.setter
    def A2AStatus(self, A2AStatus):
        self._A2AStatus = A2AStatus

    @property
    def PublicApiEnabled(self):
        r"""公网链接访问开关。false 恒输出（未开启不等于字段缺失）
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: bool
        """
        return self._PublicApiEnabled

    @PublicApiEnabled.setter
    def PublicApiEnabled(self, PublicApiEnabled):
        self._PublicApiEnabled = PublicApiEnabled

    @property
    def PublicApiUrl(self):
        r"""公网访问地址，仅 PublicApiEnabled=true 的行下发。固定拼法 https://{AgentId}-{region}.{endpoint_suffix}，与 DescribeAgentPublicAccess.Url 同规则；endpoint_suffix 未配置时为空
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._PublicApiUrl

    @PublicApiUrl.setter
    def PublicApiUrl(self, PublicApiUrl):
        self._PublicApiUrl = PublicApiUrl

    @property
    def CreatorUin(self):
        r"""创建人 UIN（建号时落库的 sub_account_uin；主账号自建时为主账号 uin）。注意语义为「实际操作建号的账号」
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._CreatorUin

    @CreatorUin.setter
    def CreatorUin(self, CreatorUin):
        self._CreatorUin = CreatorUin

    @property
    def AccountId(self):
        r"""绑定的 OneID 企业账号 ID（数字字符串形态，如 1438693592234206274）；空=未绑定（缺省）。与 DescribeAgent.AgentInfo.AccountId 同源同语义；创建时可选传入，之后不可变
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._AccountId

    @AccountId.setter
    def AccountId(self, AccountId):
        self._AccountId = AccountId

    @property
    def MemoryEnabled(self):
        r"""记忆开关。仅本企业自建的 Agent 下发，推送给本企业的 Agent 不下发；字段缺失 = 状态未知，不得当作关闭
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: bool
        """
        return self._MemoryEnabled

    @MemoryEnabled.setter
    def MemoryEnabled(self, MemoryEnabled):
        self._MemoryEnabled = MemoryEnabled


    def _deserialize(self, params):
        self._AgentId = params.get("AgentId")
        self._AgentName = params.get("AgentName")
        self._Description = params.get("Description")
        self._AvatarUrl = params.get("AvatarUrl")
        self._CreatedTime = params.get("CreatedTime")
        self._ModifiedTime = params.get("ModifiedTime")
        self._A2AEnabled = params.get("A2AEnabled")
        self._SessionCount = params.get("SessionCount")
        self._Model = params.get("Model")
        self._LatestVersionId = params.get("LatestVersionId")
        self._LatestVersionName = params.get("LatestVersionName")
        self._A2AEndpoint = params.get("A2AEndpoint")
        self._A2AStatus = params.get("A2AStatus")
        self._PublicApiEnabled = params.get("PublicApiEnabled")
        self._PublicApiUrl = params.get("PublicApiUrl")
        self._CreatorUin = params.get("CreatorUin")
        self._AccountId = params.get("AccountId")
        self._MemoryEnabled = params.get("MemoryEnabled")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class AgentVersionItem(AbstractModel):
    r"""Agent 版本列表项（原 AgentVersionSummary / AgentVersionBrief 合并，字段取并集）

    """

    def __init__(self):
        r"""
        :param _VersionId: 版本 ID（雪花算法生成的数字字符串，唯一标识）
注意：此字段可能返回 null，表示取不到有效值。
        :type VersionId: str
        :param _VersionName: 版本名称，形如 default / test-N / prod-N（N 为同类型版本的自增序号）
注意：此字段可能返回 null，表示取不到有效值。
        :type VersionName: str
        :param _VersionType: 版本类型（服务端按 VersionName 派生）：DEFAULT（默认版本，可编辑）/ TEST（测试版本，可编辑）/ PROD（生产版本，内容冻结）
注意：此字段可能返回 null，表示取不到有效值。
        :type VersionType: str
        :param _Model: 版本绑定的模型标识；未设置时缺省
注意：此字段可能返回 null，表示取不到有效值。
        :type Model: str
        :param _SandboxTemplateId: 版本运行时使用的沙箱模板业务 ID；空字符串表示使用默认沙箱
注意：此字段可能返回 null，表示取不到有效值。
        :type SandboxTemplateId: str
        :param _Status: 版本状态：DRAFT（草稿）/ ENABLED（已启用）/ DISABLED（已停用）
注意：此字段可能返回 null，表示取不到有效值。
        :type Status: str
        :param _SessionCount: <p>该版本累计承接的会话总数（历史累计值，只增不减）</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type SessionCount: int
        :param _CreatedTime: 创建时间，RFC3339 UTC 格式（如 2026-08-01T10:00:00Z）
注意：此字段可能返回 null，表示取不到有效值。
        :type CreatedTime: str
        :param _ModifiedTime: 更新时间，RFC3339 UTC 格式（如 2026-08-10T15:30:00Z）
注意：此字段可能返回 null，表示取不到有效值。
        :type ModifiedTime: str
        :param _Description: <p>版本发布说明；未填写时不下发该字段</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Description: str
        :param _Operator: <p>版本发布人标识</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Operator: str
        """
        self._VersionId = None
        self._VersionName = None
        self._VersionType = None
        self._Model = None
        self._SandboxTemplateId = None
        self._Status = None
        self._SessionCount = None
        self._CreatedTime = None
        self._ModifiedTime = None
        self._Description = None
        self._Operator = None

    @property
    def VersionId(self):
        r"""版本 ID（雪花算法生成的数字字符串，唯一标识）
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._VersionId

    @VersionId.setter
    def VersionId(self, VersionId):
        self._VersionId = VersionId

    @property
    def VersionName(self):
        r"""版本名称，形如 default / test-N / prod-N（N 为同类型版本的自增序号）
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._VersionName

    @VersionName.setter
    def VersionName(self, VersionName):
        self._VersionName = VersionName

    @property
    def VersionType(self):
        r"""版本类型（服务端按 VersionName 派生）：DEFAULT（默认版本，可编辑）/ TEST（测试版本，可编辑）/ PROD（生产版本，内容冻结）
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._VersionType

    @VersionType.setter
    def VersionType(self, VersionType):
        self._VersionType = VersionType

    @property
    def Model(self):
        r"""版本绑定的模型标识；未设置时缺省
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Model

    @Model.setter
    def Model(self, Model):
        self._Model = Model

    @property
    def SandboxTemplateId(self):
        r"""版本运行时使用的沙箱模板业务 ID；空字符串表示使用默认沙箱
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._SandboxTemplateId

    @SandboxTemplateId.setter
    def SandboxTemplateId(self, SandboxTemplateId):
        self._SandboxTemplateId = SandboxTemplateId

    @property
    def Status(self):
        r"""版本状态：DRAFT（草稿）/ ENABLED（已启用）/ DISABLED（已停用）
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Status

    @Status.setter
    def Status(self, Status):
        self._Status = Status

    @property
    def SessionCount(self):
        r"""<p>该版本累计承接的会话总数（历史累计值，只增不减）</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._SessionCount

    @SessionCount.setter
    def SessionCount(self, SessionCount):
        self._SessionCount = SessionCount

    @property
    def CreatedTime(self):
        r"""创建时间，RFC3339 UTC 格式（如 2026-08-01T10:00:00Z）
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._CreatedTime

    @CreatedTime.setter
    def CreatedTime(self, CreatedTime):
        self._CreatedTime = CreatedTime

    @property
    def ModifiedTime(self):
        r"""更新时间，RFC3339 UTC 格式（如 2026-08-10T15:30:00Z）
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._ModifiedTime

    @ModifiedTime.setter
    def ModifiedTime(self, ModifiedTime):
        self._ModifiedTime = ModifiedTime

    @property
    def Description(self):
        r"""<p>版本发布说明；未填写时不下发该字段</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Description

    @Description.setter
    def Description(self, Description):
        self._Description = Description

    @property
    def Operator(self):
        r"""<p>版本发布人标识</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Operator

    @Operator.setter
    def Operator(self, Operator):
        self._Operator = Operator


    def _deserialize(self, params):
        self._VersionId = params.get("VersionId")
        self._VersionName = params.get("VersionName")
        self._VersionType = params.get("VersionType")
        self._Model = params.get("Model")
        self._SandboxTemplateId = params.get("SandboxTemplateId")
        self._Status = params.get("Status")
        self._SessionCount = params.get("SessionCount")
        self._CreatedTime = params.get("CreatedTime")
        self._ModifiedTime = params.get("ModifiedTime")
        self._Description = params.get("Description")
        self._Operator = params.get("Operator")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class BindExternalAgentRequest(AbstractModel):
    r"""BindExternalAgent请求参数结构体

    """

    def __init__(self):
        r"""
        :param _AgentId: TMA managed agent 业务 ID（CloudAgentID）
        :type AgentId: str
        :param _A2AAgentId: 已注册的外部 A2A agent ID
        :type A2AAgentId: str
        :param _VersionId: 版本 ID
        :type VersionId: str
        """
        self._AgentId = None
        self._A2AAgentId = None
        self._VersionId = None

    @property
    def AgentId(self):
        r"""TMA managed agent 业务 ID（CloudAgentID）
        :rtype: str
        """
        return self._AgentId

    @AgentId.setter
    def AgentId(self, AgentId):
        self._AgentId = AgentId

    @property
    def A2AAgentId(self):
        r"""已注册的外部 A2A agent ID
        :rtype: str
        """
        return self._A2AAgentId

    @A2AAgentId.setter
    def A2AAgentId(self, A2AAgentId):
        self._A2AAgentId = A2AAgentId

    @property
    def VersionId(self):
        r"""版本 ID
        :rtype: str
        """
        return self._VersionId

    @VersionId.setter
    def VersionId(self, VersionId):
        self._VersionId = VersionId


    def _deserialize(self, params):
        self._AgentId = params.get("AgentId")
        self._A2AAgentId = params.get("A2AAgentId")
        self._VersionId = params.get("VersionId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class BindExternalAgentResponse(AbstractModel):
    r"""BindExternalAgent返回参数结构体

    """

    def __init__(self):
        r"""
        :param _Status: 操作结果状态（大写枚举）：BOUND=已绑定 / UNBOUND=已解绑
注意：此字段可能返回 null，表示取不到有效值。
        :type Status: str
        :param _BindingId: 绑定记录 ID（自增 ID 字符串）
注意：此字段可能返回 null，表示取不到有效值。
        :type BindingId: str
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._Status = None
        self._BindingId = None
        self._RequestId = None

    @property
    def Status(self):
        r"""操作结果状态（大写枚举）：BOUND=已绑定 / UNBOUND=已解绑
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Status

    @Status.setter
    def Status(self, Status):
        self._Status = Status

    @property
    def BindingId(self):
        r"""绑定记录 ID（自增 ID 字符串）
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._BindingId

    @BindingId.setter
    def BindingId(self, BindingId):
        self._BindingId = BindingId

    @property
    def RequestId(self):
        r"""唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        self._Status = params.get("Status")
        self._BindingId = params.get("BindingId")
        self._RequestId = params.get("RequestId")


class BuiltinModel(AbstractModel):
    r"""内置模型信息

    """

    def __init__(self):
        r"""
        :param _ModelId: 模型唯一标识
        :type ModelId: str
        :param _Name: 模型名称
注意：此字段可能返回 null，表示取不到有效值。
        :type Name: str
        :param _Vendor: 供应商，如 TENCENT、OPENAI、ANTHROPIC、DEEPSEEK 等
注意：此字段可能返回 null，表示取不到有效值。
        :type Vendor: str
        :param _MaxOutputTokens: 最大输出 Token 数
注意：此字段可能返回 null，表示取不到有效值。
        :type MaxOutputTokens: int
        :param _MaxInputTokens: 最大输入 Token 数
注意：此字段可能返回 null，表示取不到有效值。
        :type MaxInputTokens: int
        :param _SupportsToolCall: 是否支持函数调用（Tool Call）
注意：此字段可能返回 null，表示取不到有效值。
        :type SupportsToolCall: bool
        :param _SupportsImages: 是否支持视觉（图片输入）
注意：此字段可能返回 null，表示取不到有效值。
        :type SupportsImages: bool
        :param _SupportsThinking: 模型是否支持思考。仅用于展示；能否配置思考强度以 ThinkingLevels 和 CanDisableThinking 为准
注意：此字段可能返回 null，表示取不到有效值。
        :type SupportsThinking: bool
        :param _ThinkingLevels: 可选的思考强度，取值：MINIMAL、LOW、MEDIUM、HIGH、XHIGH、MAX，数组顺序即展示顺序。不包含「关闭」，空数组表示不支持调整强度。在 Agent 版本 Manifest 中配置 thinking.level 时使用对应的小写值
注意：此字段可能返回 null，表示取不到有效值。
        :type ThinkingLevels: list of str
        :param _DefaultThinkingLevel: 模型默认的思考强度，取值同 ThinkingLevels；空字符串表示未声明。Agent 版本 Manifest 未配置 thinking 时按模型默认档位运行
注意：此字段可能返回 null，表示取不到有效值。
        :type DefaultThinkingLevel: str
        :param _CanDisableThinking: 是否支持关闭思考。为 true 时，可在 Agent 版本 Manifest 中配置 thinking.level 为 disabled
注意：此字段可能返回 null，表示取不到有效值。
        :type CanDisableThinking: bool
        :param _DescriptionZh: 模型中文描述
注意：此字段可能返回 null，表示取不到有效值。
        :type DescriptionZh: str
        :param _DescriptionEn: 模型英文描述
注意：此字段可能返回 null，表示取不到有效值。
        :type DescriptionEn: str
        :param _Tags: 模型标签列表
注意：此字段可能返回 null，表示取不到有效值。
        :type Tags: list of str
        :param _Clients: 支持的客户端列表
注意：此字段可能返回 null，表示取不到有效值。
        :type Clients: list of str
        :param _ServiceEndpoint: 服务接入地址
注意：此字段可能返回 null，表示取不到有效值。
        :type ServiceEndpoint: str
        :param _Status: 状态：ENABLED（已启用）/ DISABLED（已停用）
注意：此字段可能返回 null，表示取不到有效值。
        :type Status: str
        :param _AgentCount: 本企业内绑定该模型的 Agent 数（过滤软删除 Agent/版本与调试 Agent）
注意：此字段可能返回 null，表示取不到有效值。
        :type AgentCount: int
        """
        self._ModelId = None
        self._Name = None
        self._Vendor = None
        self._MaxOutputTokens = None
        self._MaxInputTokens = None
        self._SupportsToolCall = None
        self._SupportsImages = None
        self._SupportsThinking = None
        self._ThinkingLevels = None
        self._DefaultThinkingLevel = None
        self._CanDisableThinking = None
        self._DescriptionZh = None
        self._DescriptionEn = None
        self._Tags = None
        self._Clients = None
        self._ServiceEndpoint = None
        self._Status = None
        self._AgentCount = None

    @property
    def ModelId(self):
        r"""模型唯一标识
        :rtype: str
        """
        return self._ModelId

    @ModelId.setter
    def ModelId(self, ModelId):
        self._ModelId = ModelId

    @property
    def Name(self):
        r"""模型名称
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Name

    @Name.setter
    def Name(self, Name):
        self._Name = Name

    @property
    def Vendor(self):
        r"""供应商，如 TENCENT、OPENAI、ANTHROPIC、DEEPSEEK 等
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Vendor

    @Vendor.setter
    def Vendor(self, Vendor):
        self._Vendor = Vendor

    @property
    def MaxOutputTokens(self):
        r"""最大输出 Token 数
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._MaxOutputTokens

    @MaxOutputTokens.setter
    def MaxOutputTokens(self, MaxOutputTokens):
        self._MaxOutputTokens = MaxOutputTokens

    @property
    def MaxInputTokens(self):
        r"""最大输入 Token 数
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._MaxInputTokens

    @MaxInputTokens.setter
    def MaxInputTokens(self, MaxInputTokens):
        self._MaxInputTokens = MaxInputTokens

    @property
    def SupportsToolCall(self):
        r"""是否支持函数调用（Tool Call）
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: bool
        """
        return self._SupportsToolCall

    @SupportsToolCall.setter
    def SupportsToolCall(self, SupportsToolCall):
        self._SupportsToolCall = SupportsToolCall

    @property
    def SupportsImages(self):
        r"""是否支持视觉（图片输入）
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: bool
        """
        return self._SupportsImages

    @SupportsImages.setter
    def SupportsImages(self, SupportsImages):
        self._SupportsImages = SupportsImages

    @property
    def SupportsThinking(self):
        r"""模型是否支持思考。仅用于展示；能否配置思考强度以 ThinkingLevels 和 CanDisableThinking 为准
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: bool
        """
        return self._SupportsThinking

    @SupportsThinking.setter
    def SupportsThinking(self, SupportsThinking):
        self._SupportsThinking = SupportsThinking

    @property
    def ThinkingLevels(self):
        r"""可选的思考强度，取值：MINIMAL、LOW、MEDIUM、HIGH、XHIGH、MAX，数组顺序即展示顺序。不包含「关闭」，空数组表示不支持调整强度。在 Agent 版本 Manifest 中配置 thinking.level 时使用对应的小写值
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of str
        """
        return self._ThinkingLevels

    @ThinkingLevels.setter
    def ThinkingLevels(self, ThinkingLevels):
        self._ThinkingLevels = ThinkingLevels

    @property
    def DefaultThinkingLevel(self):
        r"""模型默认的思考强度，取值同 ThinkingLevels；空字符串表示未声明。Agent 版本 Manifest 未配置 thinking 时按模型默认档位运行
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._DefaultThinkingLevel

    @DefaultThinkingLevel.setter
    def DefaultThinkingLevel(self, DefaultThinkingLevel):
        self._DefaultThinkingLevel = DefaultThinkingLevel

    @property
    def CanDisableThinking(self):
        r"""是否支持关闭思考。为 true 时，可在 Agent 版本 Manifest 中配置 thinking.level 为 disabled
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: bool
        """
        return self._CanDisableThinking

    @CanDisableThinking.setter
    def CanDisableThinking(self, CanDisableThinking):
        self._CanDisableThinking = CanDisableThinking

    @property
    def DescriptionZh(self):
        r"""模型中文描述
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._DescriptionZh

    @DescriptionZh.setter
    def DescriptionZh(self, DescriptionZh):
        self._DescriptionZh = DescriptionZh

    @property
    def DescriptionEn(self):
        r"""模型英文描述
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._DescriptionEn

    @DescriptionEn.setter
    def DescriptionEn(self, DescriptionEn):
        self._DescriptionEn = DescriptionEn

    @property
    def Tags(self):
        r"""模型标签列表
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of str
        """
        return self._Tags

    @Tags.setter
    def Tags(self, Tags):
        self._Tags = Tags

    @property
    def Clients(self):
        r"""支持的客户端列表
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of str
        """
        return self._Clients

    @Clients.setter
    def Clients(self, Clients):
        self._Clients = Clients

    @property
    def ServiceEndpoint(self):
        r"""服务接入地址
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._ServiceEndpoint

    @ServiceEndpoint.setter
    def ServiceEndpoint(self, ServiceEndpoint):
        self._ServiceEndpoint = ServiceEndpoint

    @property
    def Status(self):
        r"""状态：ENABLED（已启用）/ DISABLED（已停用）
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Status

    @Status.setter
    def Status(self, Status):
        self._Status = Status

    @property
    def AgentCount(self):
        r"""本企业内绑定该模型的 Agent 数（过滤软删除 Agent/版本与调试 Agent）
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._AgentCount

    @AgentCount.setter
    def AgentCount(self, AgentCount):
        self._AgentCount = AgentCount


    def _deserialize(self, params):
        self._ModelId = params.get("ModelId")
        self._Name = params.get("Name")
        self._Vendor = params.get("Vendor")
        self._MaxOutputTokens = params.get("MaxOutputTokens")
        self._MaxInputTokens = params.get("MaxInputTokens")
        self._SupportsToolCall = params.get("SupportsToolCall")
        self._SupportsImages = params.get("SupportsImages")
        self._SupportsThinking = params.get("SupportsThinking")
        self._ThinkingLevels = params.get("ThinkingLevels")
        self._DefaultThinkingLevel = params.get("DefaultThinkingLevel")
        self._CanDisableThinking = params.get("CanDisableThinking")
        self._DescriptionZh = params.get("DescriptionZh")
        self._DescriptionEn = params.get("DescriptionEn")
        self._Tags = params.get("Tags")
        self._Clients = params.get("Clients")
        self._ServiceEndpoint = params.get("ServiceEndpoint")
        self._Status = params.get("Status")
        self._AgentCount = params.get("AgentCount")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class CapabilityBlock(AbstractModel):
    r"""能力介绍的内容块，按 Type 取用对应字段：text 用 Text；image 用 URL/Alt；video 用 URL/Poster/Alt/DurationSeconds

    """

    def __init__(self):
        r"""
        :param _Type: <p>块类型：text / image / video，其他取值拒绝</p>
        :type Type: str
        :param _Text: <p>文字块正文；Type=text 时必填，最多 2000 字符，不得携带 URL/Poster</p>
        :type Text: str
        :param _Url: <p>Url</p>
        :type Url: str
        :param _Alt: <p>图片替代文本 / 视频标题，最多 120 字符</p>
        :type Alt: str
        :param _Poster: <p>视频封面；Type=video 时 URL 与 Poster 至少一个，只有 Poster 表示仅封面预览</p>
        :type Poster: str
        :param _DurationSeconds: <p>视频时长（秒），仅展示用，0 表示未知，不能为负</p>
        :type DurationSeconds: int
        """
        self._Type = None
        self._Text = None
        self._Url = None
        self._Alt = None
        self._Poster = None
        self._DurationSeconds = None

    @property
    def Type(self):
        r"""<p>块类型：text / image / video，其他取值拒绝</p>
        :rtype: str
        """
        return self._Type

    @Type.setter
    def Type(self, Type):
        self._Type = Type

    @property
    def Text(self):
        r"""<p>文字块正文；Type=text 时必填，最多 2000 字符，不得携带 URL/Poster</p>
        :rtype: str
        """
        return self._Text

    @Text.setter
    def Text(self, Text):
        self._Text = Text

    @property
    def Url(self):
        r"""<p>Url</p>
        :rtype: str
        """
        return self._Url

    @Url.setter
    def Url(self, Url):
        self._Url = Url

    @property
    def Alt(self):
        r"""<p>图片替代文本 / 视频标题，最多 120 字符</p>
        :rtype: str
        """
        return self._Alt

    @Alt.setter
    def Alt(self, Alt):
        self._Alt = Alt

    @property
    def Poster(self):
        r"""<p>视频封面；Type=video 时 URL 与 Poster 至少一个，只有 Poster 表示仅封面预览</p>
        :rtype: str
        """
        return self._Poster

    @Poster.setter
    def Poster(self, Poster):
        self._Poster = Poster

    @property
    def DurationSeconds(self):
        r"""<p>视频时长（秒），仅展示用，0 表示未知，不能为负</p>
        :rtype: int
        """
        return self._DurationSeconds

    @DurationSeconds.setter
    def DurationSeconds(self, DurationSeconds):
        self._DurationSeconds = DurationSeconds


    def _deserialize(self, params):
        self._Type = params.get("Type")
        self._Text = params.get("Text")
        self._Url = params.get("Url")
        self._Alt = params.get("Alt")
        self._Poster = params.get("Poster")
        self._DurationSeconds = params.get("DurationSeconds")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class CapabilityIntro(AbstractModel):
    r"""Agent 的能力介绍，有序块数组；未配置时不返回该字段，客户端回退 Agent 的 Description

    """

    def __init__(self):
        r"""
        :param _Blocks: <p>有序内容块，顺序即展示顺序；最多 8 块，图片块 ≤6，视频块 ≤1，序列化后不超过 32 KB</p>
        :type Blocks: list of CapabilityBlock
        """
        self._Blocks = None

    @property
    def Blocks(self):
        r"""<p>有序内容块，顺序即展示顺序；最多 8 块，图片块 ≤6，视频块 ≤1，序列化后不超过 32 KB</p>
        :rtype: list of CapabilityBlock
        """
        return self._Blocks

    @Blocks.setter
    def Blocks(self, Blocks):
        self._Blocks = Blocks


    def _deserialize(self, params):
        if params.get("Blocks") is not None:
            self._Blocks = []
            for item in params.get("Blocks"):
                obj = CapabilityBlock()
                obj._deserialize(item)
                self._Blocks.append(obj)
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ChatEndpoint(AbstractModel):
    r"""聊天接入点。EndpointType 现在就引入枚举：当前仅返回一个 PUBLIC 元素，将来新增私网端点与 VPC 属性为纯增量。

    """

    def __init__(self):
        r"""
        :param _EndpointType: 接入点类型：PUBLIC（公网）/ PRIVATE（私网，预留）
注意：此字段可能返回 null，表示取不到有效值。
        :type EndpointType: str
        :param _Url: 接入点地址
注意：此字段可能返回 null，表示取不到有效值。
        :type Url: str
        """
        self._EndpointType = None
        self._Url = None

    @property
    def EndpointType(self):
        r"""接入点类型：PUBLIC（公网）/ PRIVATE（私网，预留）
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._EndpointType

    @EndpointType.setter
    def EndpointType(self, EndpointType):
        self._EndpointType = EndpointType

    @property
    def Url(self):
        r"""接入点地址
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Url

    @Url.setter
    def Url(self, Url):
        self._Url = Url


    def _deserialize(self, params):
        self._EndpointType = params.get("EndpointType")
        self._Url = params.get("Url")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ConnectorInfo(AbstractModel):
    r"""连接器详情（主表 + 最新版本展开）。

    """

    def __init__(self):
        r"""
        :param _ConnectorId: <p>连接器 ID</p>
        :type ConnectorId: str
        :param _ConnectorSlug: <p>连接器短标识（终身不变，跨版本稳定）</p>
        :type ConnectorSlug: str
        :param _ConnectorKey: <p>版本级连接器密钥</p>
        :type ConnectorKey: str
        :param _Name: <p>连接器名称</p>
        :type Name: str
        :param _Description: <p>连接器描述</p>
        :type Description: str
        :param _AvatarUrl: <p>头像 URL</p>
        :type AvatarUrl: str
        :param _Source: <p>连接器来源：ENTERPRISE_AGENT / ASSISTANT</p>
        :type Source: str
        :param _EnterpriseId: <p>归属企业 ID</p>
        :type EnterpriseId: str
        :param _Type: <p>连接器类型：MCP_SERVER / A2A / API_SERVICE / CUSTOM</p>
        :type Type: str
        :param _ServiceUrl: <p>上游服务地址</p>
        :type ServiceUrl: str
        :param _AuthModes: <p>授权方式列表：NONE / ONEID / OAUTH2_IDP / API_KEY / DYNAMIC_API_KEY。DYNAMIC_API_KEY 表示按每轮请求提供的动态字段，通过 HeaderMappings 注入出站 HTTP Header。</p>
        :type AuthModes: list of str
        :param _LatestVersionNo: <p>最新版本号</p>
        :type LatestVersionNo: int
        :param _Status: <p>连接器状态：ACTIVE / DISABLED</p>
        :type Status: str
        :param _CreatorId: <p>创建人 ID</p>
        :type CreatorId: str
        :param _CreatedTime: <p>创建时间（ISO8601，UTC）</p>
        :type CreatedTime: str
        :param _ModifiedTime: <p>最后修改时间（ISO8601，UTC）</p>
        :type ModifiedTime: str
        :param _VpcConfigId: <p>VPC 网络配置 ID。为空表示该连接器通过公网访问 ServiceUrl。仅绑定 VPC 网络配置时本字段有值。</p>
        :type VpcConfigId: str
        :param _DisplayName: <p>展示名：console 老连接器目录（DescribeConsoleConnectorList）下发，取 registry data.display_name，老数据缺失时回落 Name；云上目录无独立展示名，省略不返回。Name 是存储名/选型回写键（含 scope 前缀），不承担展示职责。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type DisplayName: str
        """
        self._ConnectorId = None
        self._ConnectorSlug = None
        self._ConnectorKey = None
        self._Name = None
        self._Description = None
        self._AvatarUrl = None
        self._Source = None
        self._EnterpriseId = None
        self._Type = None
        self._ServiceUrl = None
        self._AuthModes = None
        self._LatestVersionNo = None
        self._Status = None
        self._CreatorId = None
        self._CreatedTime = None
        self._ModifiedTime = None
        self._VpcConfigId = None
        self._DisplayName = None

    @property
    def ConnectorId(self):
        r"""<p>连接器 ID</p>
        :rtype: str
        """
        return self._ConnectorId

    @ConnectorId.setter
    def ConnectorId(self, ConnectorId):
        self._ConnectorId = ConnectorId

    @property
    def ConnectorSlug(self):
        r"""<p>连接器短标识（终身不变，跨版本稳定）</p>
        :rtype: str
        """
        return self._ConnectorSlug

    @ConnectorSlug.setter
    def ConnectorSlug(self, ConnectorSlug):
        self._ConnectorSlug = ConnectorSlug

    @property
    def ConnectorKey(self):
        r"""<p>版本级连接器密钥</p>
        :rtype: str
        """
        return self._ConnectorKey

    @ConnectorKey.setter
    def ConnectorKey(self, ConnectorKey):
        self._ConnectorKey = ConnectorKey

    @property
    def Name(self):
        r"""<p>连接器名称</p>
        :rtype: str
        """
        return self._Name

    @Name.setter
    def Name(self, Name):
        self._Name = Name

    @property
    def Description(self):
        r"""<p>连接器描述</p>
        :rtype: str
        """
        return self._Description

    @Description.setter
    def Description(self, Description):
        self._Description = Description

    @property
    def AvatarUrl(self):
        r"""<p>头像 URL</p>
        :rtype: str
        """
        return self._AvatarUrl

    @AvatarUrl.setter
    def AvatarUrl(self, AvatarUrl):
        self._AvatarUrl = AvatarUrl

    @property
    def Source(self):
        r"""<p>连接器来源：ENTERPRISE_AGENT / ASSISTANT</p>
        :rtype: str
        """
        return self._Source

    @Source.setter
    def Source(self, Source):
        self._Source = Source

    @property
    def EnterpriseId(self):
        r"""<p>归属企业 ID</p>
        :rtype: str
        """
        return self._EnterpriseId

    @EnterpriseId.setter
    def EnterpriseId(self, EnterpriseId):
        self._EnterpriseId = EnterpriseId

    @property
    def Type(self):
        r"""<p>连接器类型：MCP_SERVER / A2A / API_SERVICE / CUSTOM</p>
        :rtype: str
        """
        return self._Type

    @Type.setter
    def Type(self, Type):
        self._Type = Type

    @property
    def ServiceUrl(self):
        r"""<p>上游服务地址</p>
        :rtype: str
        """
        return self._ServiceUrl

    @ServiceUrl.setter
    def ServiceUrl(self, ServiceUrl):
        self._ServiceUrl = ServiceUrl

    @property
    def AuthModes(self):
        r"""<p>授权方式列表：NONE / ONEID / OAUTH2_IDP / API_KEY / DYNAMIC_API_KEY。DYNAMIC_API_KEY 表示按每轮请求提供的动态字段，通过 HeaderMappings 注入出站 HTTP Header。</p>
        :rtype: list of str
        """
        return self._AuthModes

    @AuthModes.setter
    def AuthModes(self, AuthModes):
        self._AuthModes = AuthModes

    @property
    def LatestVersionNo(self):
        r"""<p>最新版本号</p>
        :rtype: int
        """
        return self._LatestVersionNo

    @LatestVersionNo.setter
    def LatestVersionNo(self, LatestVersionNo):
        self._LatestVersionNo = LatestVersionNo

    @property
    def Status(self):
        r"""<p>连接器状态：ACTIVE / DISABLED</p>
        :rtype: str
        """
        return self._Status

    @Status.setter
    def Status(self, Status):
        self._Status = Status

    @property
    def CreatorId(self):
        r"""<p>创建人 ID</p>
        :rtype: str
        """
        return self._CreatorId

    @CreatorId.setter
    def CreatorId(self, CreatorId):
        self._CreatorId = CreatorId

    @property
    def CreatedTime(self):
        r"""<p>创建时间（ISO8601，UTC）</p>
        :rtype: str
        """
        return self._CreatedTime

    @CreatedTime.setter
    def CreatedTime(self, CreatedTime):
        self._CreatedTime = CreatedTime

    @property
    def ModifiedTime(self):
        r"""<p>最后修改时间（ISO8601，UTC）</p>
        :rtype: str
        """
        return self._ModifiedTime

    @ModifiedTime.setter
    def ModifiedTime(self, ModifiedTime):
        self._ModifiedTime = ModifiedTime

    @property
    def VpcConfigId(self):
        r"""<p>VPC 网络配置 ID。为空表示该连接器通过公网访问 ServiceUrl。仅绑定 VPC 网络配置时本字段有值。</p>
        :rtype: str
        """
        return self._VpcConfigId

    @VpcConfigId.setter
    def VpcConfigId(self, VpcConfigId):
        self._VpcConfigId = VpcConfigId

    @property
    def DisplayName(self):
        r"""<p>展示名：console 老连接器目录（DescribeConsoleConnectorList）下发，取 registry data.display_name，老数据缺失时回落 Name；云上目录无独立展示名，省略不返回。Name 是存储名/选型回写键（含 scope 前缀），不承担展示职责。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._DisplayName

    @DisplayName.setter
    def DisplayName(self, DisplayName):
        self._DisplayName = DisplayName


    def _deserialize(self, params):
        self._ConnectorId = params.get("ConnectorId")
        self._ConnectorSlug = params.get("ConnectorSlug")
        self._ConnectorKey = params.get("ConnectorKey")
        self._Name = params.get("Name")
        self._Description = params.get("Description")
        self._AvatarUrl = params.get("AvatarUrl")
        self._Source = params.get("Source")
        self._EnterpriseId = params.get("EnterpriseId")
        self._Type = params.get("Type")
        self._ServiceUrl = params.get("ServiceUrl")
        self._AuthModes = params.get("AuthModes")
        self._LatestVersionNo = params.get("LatestVersionNo")
        self._Status = params.get("Status")
        self._CreatorId = params.get("CreatorId")
        self._CreatedTime = params.get("CreatedTime")
        self._ModifiedTime = params.get("ModifiedTime")
        self._VpcConfigId = params.get("VpcConfigId")
        self._DisplayName = params.get("DisplayName")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ConnectorRefInput(AbstractModel):
    r"""连接器引用入参

    """

    def __init__(self):
        r"""
        :param _ConnectorId: connector 主表 ID（雪花 ID 数字串）
        :type ConnectorId: str
        """
        self._ConnectorId = None

    @property
    def ConnectorId(self):
        r"""connector 主表 ID（雪花 ID 数字串）
        :rtype: str
        """
        return self._ConnectorId

    @ConnectorId.setter
    def ConnectorId(self, ConnectorId):
        self._ConnectorId = ConnectorId


    def _deserialize(self, params):
        self._ConnectorId = params.get("ConnectorId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class CreateAgentMemoryEditRequest(AbstractModel):
    r"""CreateAgentMemoryEdit请求参数结构体

    """

    def __init__(self):
        r"""
        :param _AgentId: <p>Agent 业务 ID</p>
        :type AgentId: str
        :param _VersionId: <p>Agent 版本 ID（十进制字符串，与 DescribeAgentVersionList 返回的一致）。必须属于该 Agent；记忆按版本隔离</p>
        :type VersionId: str
        :param _Scope: <p>记忆作用域：AGENT（该版本的共享记忆，仅创建人与管理员）/ USER（调用者本人的个人记忆）</p>
        :type Scope: str
        :param _Instruction: <p>自然语言指令。去除首尾空白后不能为空，且不超过 2000 个 Unicode 字符（按码点计）</p>
        :type Instruction: str
        :param _ClientToken: <p>防重复点击令牌，最长 64 个字符。同一 Space 同一令牌只生成一条修改，之后返回首次的结果。可空</p>
        :type ClientToken: str
        """
        self._AgentId = None
        self._VersionId = None
        self._Scope = None
        self._Instruction = None
        self._ClientToken = None

    @property
    def AgentId(self):
        r"""<p>Agent 业务 ID</p>
        :rtype: str
        """
        return self._AgentId

    @AgentId.setter
    def AgentId(self, AgentId):
        self._AgentId = AgentId

    @property
    def VersionId(self):
        r"""<p>Agent 版本 ID（十进制字符串，与 DescribeAgentVersionList 返回的一致）。必须属于该 Agent；记忆按版本隔离</p>
        :rtype: str
        """
        return self._VersionId

    @VersionId.setter
    def VersionId(self, VersionId):
        self._VersionId = VersionId

    @property
    def Scope(self):
        r"""<p>记忆作用域：AGENT（该版本的共享记忆，仅创建人与管理员）/ USER（调用者本人的个人记忆）</p>
        :rtype: str
        """
        return self._Scope

    @Scope.setter
    def Scope(self, Scope):
        self._Scope = Scope

    @property
    def Instruction(self):
        r"""<p>自然语言指令。去除首尾空白后不能为空，且不超过 2000 个 Unicode 字符（按码点计）</p>
        :rtype: str
        """
        return self._Instruction

    @Instruction.setter
    def Instruction(self, Instruction):
        self._Instruction = Instruction

    @property
    def ClientToken(self):
        r"""<p>防重复点击令牌，最长 64 个字符。同一 Space 同一令牌只生成一条修改，之后返回首次的结果。可空</p>
        :rtype: str
        """
        return self._ClientToken

    @ClientToken.setter
    def ClientToken(self, ClientToken):
        self._ClientToken = ClientToken


    def _deserialize(self, params):
        self._AgentId = params.get("AgentId")
        self._VersionId = params.get("VersionId")
        self._Scope = params.get("Scope")
        self._Instruction = params.get("Instruction")
        self._ClientToken = params.get("ClientToken")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class CreateAgentMemoryEditResponse(AbstractModel):
    r"""CreateAgentMemoryEdit返回参数结构体

    """

    def __init__(self):
        r"""
        :param _Scope: <p>回显</p>
        :type Scope: str
        :param _Status: <p>受理状态：通常 QUEUED；Scope=USER 且本人尚无记忆时为 NO_CHANGE；提交平台失败为 FAILED</p>
        :type Status: str
        :param _FailureReason: <p>Status=FAILED 时的失败原因</p>
        :type FailureReason: str
        :param _CreatedTime: <p>创建时间（RFC3339，UTC）</p>
        :type CreatedTime: str
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._Scope = None
        self._Status = None
        self._FailureReason = None
        self._CreatedTime = None
        self._RequestId = None

    @property
    def Scope(self):
        r"""<p>回显</p>
        :rtype: str
        """
        return self._Scope

    @Scope.setter
    def Scope(self, Scope):
        self._Scope = Scope

    @property
    def Status(self):
        r"""<p>受理状态：通常 QUEUED；Scope=USER 且本人尚无记忆时为 NO_CHANGE；提交平台失败为 FAILED</p>
        :rtype: str
        """
        return self._Status

    @Status.setter
    def Status(self, Status):
        self._Status = Status

    @property
    def FailureReason(self):
        r"""<p>Status=FAILED 时的失败原因</p>
        :rtype: str
        """
        return self._FailureReason

    @FailureReason.setter
    def FailureReason(self, FailureReason):
        self._FailureReason = FailureReason

    @property
    def CreatedTime(self):
        r"""<p>创建时间（RFC3339，UTC）</p>
        :rtype: str
        """
        return self._CreatedTime

    @CreatedTime.setter
    def CreatedTime(self, CreatedTime):
        self._CreatedTime = CreatedTime

    @property
    def RequestId(self):
        r"""唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        self._Scope = params.get("Scope")
        self._Status = params.get("Status")
        self._FailureReason = params.get("FailureReason")
        self._CreatedTime = params.get("CreatedTime")
        self._RequestId = params.get("RequestId")


class CreateAgentMemoryEvolutionReviewRequest(AbstractModel):
    r"""CreateAgentMemoryEvolutionReview请求参数结构体

    """

    def __init__(self):
        r"""
        :param _AgentId: Agent 业务 ID
        :type AgentId: str
        :param _VersionId: Agent 版本 ID（十进制字符串，与 DescribeAgentVersionList 返回的一致）。必须属于该 Agent；记忆按版本隔离
        :type VersionId: str
        :param _EvolutionId: 进化记录 ID（DescribeAgentMemoryEvolutionList / DescribeMemoryEvolutionReviewList 返回）
        :type EvolutionId: str
        :param _Decision: 审批决定：APPROVE（发布所有未驳回的变更）/ REJECT（整轮驳回）
        :type Decision: str
        :param _Reason: 审批理由，最长 512 个字符，可空
        :type Reason: str
        :param _ClientToken: 防重复点击令牌，最长 64 个字符。同一轮同一令牌只产生一次审批，之后返回首次的结果（可能已是终态）。可空
        :type ClientToken: str
        """
        self._AgentId = None
        self._VersionId = None
        self._EvolutionId = None
        self._Decision = None
        self._Reason = None
        self._ClientToken = None

    @property
    def AgentId(self):
        r"""Agent 业务 ID
        :rtype: str
        """
        return self._AgentId

    @AgentId.setter
    def AgentId(self, AgentId):
        self._AgentId = AgentId

    @property
    def VersionId(self):
        r"""Agent 版本 ID（十进制字符串，与 DescribeAgentVersionList 返回的一致）。必须属于该 Agent；记忆按版本隔离
        :rtype: str
        """
        return self._VersionId

    @VersionId.setter
    def VersionId(self, VersionId):
        self._VersionId = VersionId

    @property
    def EvolutionId(self):
        r"""进化记录 ID（DescribeAgentMemoryEvolutionList / DescribeMemoryEvolutionReviewList 返回）
        :rtype: str
        """
        return self._EvolutionId

    @EvolutionId.setter
    def EvolutionId(self, EvolutionId):
        self._EvolutionId = EvolutionId

    @property
    def Decision(self):
        r"""审批决定：APPROVE（发布所有未驳回的变更）/ REJECT（整轮驳回）
        :rtype: str
        """
        return self._Decision

    @Decision.setter
    def Decision(self, Decision):
        self._Decision = Decision

    @property
    def Reason(self):
        r"""审批理由，最长 512 个字符，可空
        :rtype: str
        """
        return self._Reason

    @Reason.setter
    def Reason(self, Reason):
        self._Reason = Reason

    @property
    def ClientToken(self):
        r"""防重复点击令牌，最长 64 个字符。同一轮同一令牌只产生一次审批，之后返回首次的结果（可能已是终态）。可空
        :rtype: str
        """
        return self._ClientToken

    @ClientToken.setter
    def ClientToken(self, ClientToken):
        self._ClientToken = ClientToken


    def _deserialize(self, params):
        self._AgentId = params.get("AgentId")
        self._VersionId = params.get("VersionId")
        self._EvolutionId = params.get("EvolutionId")
        self._Decision = params.get("Decision")
        self._Reason = params.get("Reason")
        self._ClientToken = params.get("ClientToken")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class CreateAgentMemoryEvolutionReviewResponse(AbstractModel):
    r"""CreateAgentMemoryEvolutionReview返回参数结构体

    """

    def __init__(self):
        r"""
        :param _EvolutionId: 进化记录 ID
        :type EvolutionId: str
        :param _ReviewId: 审批 ID
        :type ReviewId: str
        :param _Status: 审批状态：受理时恒为 SUBMITTING（整轮驳回也一样，后台首次跟踪后变为 REJECTED）；命中 ClientToken 时是首次审批当前的状态，可能已是终态
        :type Status: str
        :param _AcceptedChangeCount: 发布的变更数，取自 kinfra 审批响应；响应没拿到时用最近一次拉全后的计数
        :type AcceptedChangeCount: int
        :param _RejectedChangeCount: 未发布（被单条驳回）的变更数
        :type RejectedChangeCount: int
        :param _Reviewer: 审批人
        :type Reviewer: :class:`tencentcloud.workbuddyenterprise.v20260709.models.MemberRef`
        :param _CreatedTime: 审批时间（RFC3339，UTC）
        :type CreatedTime: str
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._EvolutionId = None
        self._ReviewId = None
        self._Status = None
        self._AcceptedChangeCount = None
        self._RejectedChangeCount = None
        self._Reviewer = None
        self._CreatedTime = None
        self._RequestId = None

    @property
    def EvolutionId(self):
        r"""进化记录 ID
        :rtype: str
        """
        return self._EvolutionId

    @EvolutionId.setter
    def EvolutionId(self, EvolutionId):
        self._EvolutionId = EvolutionId

    @property
    def ReviewId(self):
        r"""审批 ID
        :rtype: str
        """
        return self._ReviewId

    @ReviewId.setter
    def ReviewId(self, ReviewId):
        self._ReviewId = ReviewId

    @property
    def Status(self):
        r"""审批状态：受理时恒为 SUBMITTING（整轮驳回也一样，后台首次跟踪后变为 REJECTED）；命中 ClientToken 时是首次审批当前的状态，可能已是终态
        :rtype: str
        """
        return self._Status

    @Status.setter
    def Status(self, Status):
        self._Status = Status

    @property
    def AcceptedChangeCount(self):
        r"""发布的变更数，取自 kinfra 审批响应；响应没拿到时用最近一次拉全后的计数
        :rtype: int
        """
        return self._AcceptedChangeCount

    @AcceptedChangeCount.setter
    def AcceptedChangeCount(self, AcceptedChangeCount):
        self._AcceptedChangeCount = AcceptedChangeCount

    @property
    def RejectedChangeCount(self):
        r"""未发布（被单条驳回）的变更数
        :rtype: int
        """
        return self._RejectedChangeCount

    @RejectedChangeCount.setter
    def RejectedChangeCount(self, RejectedChangeCount):
        self._RejectedChangeCount = RejectedChangeCount

    @property
    def Reviewer(self):
        r"""审批人
        :rtype: :class:`tencentcloud.workbuddyenterprise.v20260709.models.MemberRef`
        """
        return self._Reviewer

    @Reviewer.setter
    def Reviewer(self, Reviewer):
        self._Reviewer = Reviewer

    @property
    def CreatedTime(self):
        r"""审批时间（RFC3339，UTC）
        :rtype: str
        """
        return self._CreatedTime

    @CreatedTime.setter
    def CreatedTime(self, CreatedTime):
        self._CreatedTime = CreatedTime

    @property
    def RequestId(self):
        r"""唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        self._EvolutionId = params.get("EvolutionId")
        self._ReviewId = params.get("ReviewId")
        self._Status = params.get("Status")
        self._AcceptedChangeCount = params.get("AcceptedChangeCount")
        self._RejectedChangeCount = params.get("RejectedChangeCount")
        if params.get("Reviewer") is not None:
            self._Reviewer = MemberRef()
            self._Reviewer._deserialize(params.get("Reviewer"))
        self._CreatedTime = params.get("CreatedTime")
        self._RequestId = params.get("RequestId")


class CreateAgentMemoryImportRequest(AbstractModel):
    r"""CreateAgentMemoryImport请求参数结构体

    """

    def __init__(self):
        r"""
        :param _AgentId: <p>Agent 业务 ID</p>
        :type AgentId: str
        :param _VersionId: <p>Agent 版本 ID（十进制字符串，与 DescribeAgentVersionList 返回的一致）。必须属于该 Agent；记忆按版本隔离</p>
        :type VersionId: str
        :param _Scope: <p>记忆作用域：AGENT / USER</p>
        :type Scope: str
        :param _Content: <p>纯文本或 Markdown，最多 100000 个 Unicode 字符（按码点计），切分后最多 50 段。文件导入由前端读取 txt / md 内容后放入此字段</p>
        :type Content: str
        :param _ClientToken: <p>防重复点击令牌，最长 64 个字符。相同令牌返回首次导入的结果。可空</p>
        :type ClientToken: str
        """
        self._AgentId = None
        self._VersionId = None
        self._Scope = None
        self._Content = None
        self._ClientToken = None

    @property
    def AgentId(self):
        r"""<p>Agent 业务 ID</p>
        :rtype: str
        """
        return self._AgentId

    @AgentId.setter
    def AgentId(self, AgentId):
        self._AgentId = AgentId

    @property
    def VersionId(self):
        r"""<p>Agent 版本 ID（十进制字符串，与 DescribeAgentVersionList 返回的一致）。必须属于该 Agent；记忆按版本隔离</p>
        :rtype: str
        """
        return self._VersionId

    @VersionId.setter
    def VersionId(self, VersionId):
        self._VersionId = VersionId

    @property
    def Scope(self):
        r"""<p>记忆作用域：AGENT / USER</p>
        :rtype: str
        """
        return self._Scope

    @Scope.setter
    def Scope(self, Scope):
        self._Scope = Scope

    @property
    def Content(self):
        r"""<p>纯文本或 Markdown，最多 100000 个 Unicode 字符（按码点计），切分后最多 50 段。文件导入由前端读取 txt / md 内容后放入此字段</p>
        :rtype: str
        """
        return self._Content

    @Content.setter
    def Content(self, Content):
        self._Content = Content

    @property
    def ClientToken(self):
        r"""<p>防重复点击令牌，最长 64 个字符。相同令牌返回首次导入的结果。可空</p>
        :rtype: str
        """
        return self._ClientToken

    @ClientToken.setter
    def ClientToken(self, ClientToken):
        self._ClientToken = ClientToken


    def _deserialize(self, params):
        self._AgentId = params.get("AgentId")
        self._VersionId = params.get("VersionId")
        self._Scope = params.get("Scope")
        self._Content = params.get("Content")
        self._ClientToken = params.get("ClientToken")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class CreateAgentMemoryImportResponse(AbstractModel):
    r"""CreateAgentMemoryImport返回参数结构体

    """

    def __init__(self):
        r"""
        :param _ImportId: <p>导入 ID</p>
        :type ImportId: str
        :param _Scope: <p>回显</p>
        :type Scope: str
        :param _Status: <p>受理状态：全部段已提交为 RUNNING；只提交了一部分为 PARTIAL_FAILED；一段都没提交上为 FAILED</p>
        :type Status: str
        :param _SegmentCount: <p>切分后的总段数</p>
        :type SegmentCount: int
        :param _SubmittedCount: <p>已提交给平台的段数</p>
        :type SubmittedCount: int
        :param _CreatedTime: <p>创建时间（RFC3339，UTC）</p>
        :type CreatedTime: str
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._ImportId = None
        self._Scope = None
        self._Status = None
        self._SegmentCount = None
        self._SubmittedCount = None
        self._CreatedTime = None
        self._RequestId = None

    @property
    def ImportId(self):
        r"""<p>导入 ID</p>
        :rtype: str
        """
        return self._ImportId

    @ImportId.setter
    def ImportId(self, ImportId):
        self._ImportId = ImportId

    @property
    def Scope(self):
        r"""<p>回显</p>
        :rtype: str
        """
        return self._Scope

    @Scope.setter
    def Scope(self, Scope):
        self._Scope = Scope

    @property
    def Status(self):
        r"""<p>受理状态：全部段已提交为 RUNNING；只提交了一部分为 PARTIAL_FAILED；一段都没提交上为 FAILED</p>
        :rtype: str
        """
        return self._Status

    @Status.setter
    def Status(self, Status):
        self._Status = Status

    @property
    def SegmentCount(self):
        r"""<p>切分后的总段数</p>
        :rtype: int
        """
        return self._SegmentCount

    @SegmentCount.setter
    def SegmentCount(self, SegmentCount):
        self._SegmentCount = SegmentCount

    @property
    def SubmittedCount(self):
        r"""<p>已提交给平台的段数</p>
        :rtype: int
        """
        return self._SubmittedCount

    @SubmittedCount.setter
    def SubmittedCount(self, SubmittedCount):
        self._SubmittedCount = SubmittedCount

    @property
    def CreatedTime(self):
        r"""<p>创建时间（RFC3339，UTC）</p>
        :rtype: str
        """
        return self._CreatedTime

    @CreatedTime.setter
    def CreatedTime(self, CreatedTime):
        self._CreatedTime = CreatedTime

    @property
    def RequestId(self):
        r"""唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        self._ImportId = params.get("ImportId")
        self._Scope = params.get("Scope")
        self._Status = params.get("Status")
        self._SegmentCount = params.get("SegmentCount")
        self._SubmittedCount = params.get("SubmittedCount")
        self._CreatedTime = params.get("CreatedTime")
        self._RequestId = params.get("RequestId")


class CreateAgentRequest(AbstractModel):
    r"""CreateAgent请求参数结构体

    """

    def __init__(self):
        r"""
        :param _AgentName: <p>Agent 名称</p>
        :type AgentName: str
        :param _Description: <p>Agent 描述</p>
        :type Description: str
        :param _AvatarUrl: <p>头像 URL</p>
        :type AvatarUrl: str
        :param _Model: <p>模型标识</p>
        :type Model: str
        :param _Manifest: <p>Manifest v2.0 原文（JSON 字符串），作为 default 版本初始内容。ConnectorSet 非空时 Manifest 不可为空，否则返回 InvalidParameter</p>
        :type Manifest: str
        :param _ConnectorSet: <p>该 Agent 最终绑定的连接器集合（全量覆盖语义）：缺省 = 不绑定连接器；非空 = 物化为 manifest v2 mcp_servers 网关条目。ConnectorSet 非空时 Manifest 不可为空，否则返回 InvalidParameter</p>
        :type ConnectorSet: list of ConnectorRefInput
        :param _AccountId: <p>绑定的 OneID 企业账号 ID。非空时必须是当前主账号已在企业授权表（t_managed_agent_enterprise_authorization）中授权的租户，否则返回 UnauthorizedOperation.AccountNotAuthorized。绑定后不可修改。TrimSpace 后长度 1~64 字符</p>
        :type AccountId: str
        :param _MemoryEnabled: <p>记忆开关</p>
        :type MemoryEnabled: bool
        :param _CapabilityIntro: <p>能力介绍（Agent 级属性，不跟版本）。结构为有序块数组 {Blocks:[...]}；缺省 / null / Blocks 为空数组 = 未配置，读侧回退 Description。最多 8 块、图片块 ≤6、视频块 ≤1、序列化后 ≤32 KB；图片/视频地址必须是 DescribeUploadCredential（Kind=PUBLIC）返回的 PublicUrl 前缀下的 http(s) 地址，否则返回 InvalidParameter.CapabilityIntro</p>
        :type CapabilityIntro: :class:`tencentcloud.workbuddyenterprise.v20260709.models.CapabilityIntro`
        """
        self._AgentName = None
        self._Description = None
        self._AvatarUrl = None
        self._Model = None
        self._Manifest = None
        self._ConnectorSet = None
        self._AccountId = None
        self._MemoryEnabled = None
        self._CapabilityIntro = None

    @property
    def AgentName(self):
        r"""<p>Agent 名称</p>
        :rtype: str
        """
        return self._AgentName

    @AgentName.setter
    def AgentName(self, AgentName):
        self._AgentName = AgentName

    @property
    def Description(self):
        r"""<p>Agent 描述</p>
        :rtype: str
        """
        return self._Description

    @Description.setter
    def Description(self, Description):
        self._Description = Description

    @property
    def AvatarUrl(self):
        r"""<p>头像 URL</p>
        :rtype: str
        """
        return self._AvatarUrl

    @AvatarUrl.setter
    def AvatarUrl(self, AvatarUrl):
        self._AvatarUrl = AvatarUrl

    @property
    def Model(self):
        r"""<p>模型标识</p>
        :rtype: str
        """
        return self._Model

    @Model.setter
    def Model(self, Model):
        self._Model = Model

    @property
    def Manifest(self):
        r"""<p>Manifest v2.0 原文（JSON 字符串），作为 default 版本初始内容。ConnectorSet 非空时 Manifest 不可为空，否则返回 InvalidParameter</p>
        :rtype: str
        """
        return self._Manifest

    @Manifest.setter
    def Manifest(self, Manifest):
        self._Manifest = Manifest

    @property
    def ConnectorSet(self):
        r"""<p>该 Agent 最终绑定的连接器集合（全量覆盖语义）：缺省 = 不绑定连接器；非空 = 物化为 manifest v2 mcp_servers 网关条目。ConnectorSet 非空时 Manifest 不可为空，否则返回 InvalidParameter</p>
        :rtype: list of ConnectorRefInput
        """
        return self._ConnectorSet

    @ConnectorSet.setter
    def ConnectorSet(self, ConnectorSet):
        self._ConnectorSet = ConnectorSet

    @property
    def AccountId(self):
        r"""<p>绑定的 OneID 企业账号 ID。非空时必须是当前主账号已在企业授权表（t_managed_agent_enterprise_authorization）中授权的租户，否则返回 UnauthorizedOperation.AccountNotAuthorized。绑定后不可修改。TrimSpace 后长度 1~64 字符</p>
        :rtype: str
        """
        return self._AccountId

    @AccountId.setter
    def AccountId(self, AccountId):
        self._AccountId = AccountId

    @property
    def MemoryEnabled(self):
        r"""<p>记忆开关</p>
        :rtype: bool
        """
        return self._MemoryEnabled

    @MemoryEnabled.setter
    def MemoryEnabled(self, MemoryEnabled):
        self._MemoryEnabled = MemoryEnabled

    @property
    def CapabilityIntro(self):
        r"""<p>能力介绍（Agent 级属性，不跟版本）。结构为有序块数组 {Blocks:[...]}；缺省 / null / Blocks 为空数组 = 未配置，读侧回退 Description。最多 8 块、图片块 ≤6、视频块 ≤1、序列化后 ≤32 KB；图片/视频地址必须是 DescribeUploadCredential（Kind=PUBLIC）返回的 PublicUrl 前缀下的 http(s) 地址，否则返回 InvalidParameter.CapabilityIntro</p>
        :rtype: :class:`tencentcloud.workbuddyenterprise.v20260709.models.CapabilityIntro`
        """
        return self._CapabilityIntro

    @CapabilityIntro.setter
    def CapabilityIntro(self, CapabilityIntro):
        self._CapabilityIntro = CapabilityIntro


    def _deserialize(self, params):
        self._AgentName = params.get("AgentName")
        self._Description = params.get("Description")
        self._AvatarUrl = params.get("AvatarUrl")
        self._Model = params.get("Model")
        self._Manifest = params.get("Manifest")
        if params.get("ConnectorSet") is not None:
            self._ConnectorSet = []
            for item in params.get("ConnectorSet"):
                obj = ConnectorRefInput()
                obj._deserialize(item)
                self._ConnectorSet.append(obj)
        self._AccountId = params.get("AccountId")
        self._MemoryEnabled = params.get("MemoryEnabled")
        if params.get("CapabilityIntro") is not None:
            self._CapabilityIntro = CapabilityIntro()
            self._CapabilityIntro._deserialize(params.get("CapabilityIntro"))
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class CreateAgentResponse(AbstractModel):
    r"""CreateAgent返回参数结构体

    """

    def __init__(self):
        r"""
        :param _AgentId: <p>Agent 业务 ID</p>
        :type AgentId: str
        :param _AgentName: <p>Agent 名称</p>
        :type AgentName: str
        :param _Description: <p>Agent 描述</p>
        :type Description: str
        :param _AvatarUrl: <p>头像 URL</p>
        :type AvatarUrl: str
        :param _IsDebug: <p>是否调试 Agent</p>
        :type IsDebug: bool
        :param _CreatedTime: <p>创建时间（RFC3339）</p>
        :type CreatedTime: str
        :param _ModifiedTime: <p>更新时间（RFC3339）</p>
        :type ModifiedTime: str
        :param _RoutingSet: <p>流量路由配置（VersionId 恒为字符串，防 JS 精度丢失）</p>
        :type RoutingSet: list of RoutingItem
        :param _A2AConfig: <p>A2A 对外互通配置与注册态（只读回显；原四个平铺字段收进结构）</p>
        :type A2AConfig: :class:`tencentcloud.workbuddyenterprise.v20260709.models.A2AConfig`
        :param _AccountId: <p>绑定的 OneID 企业账号 ID。允许为空：未绑定的存量与新建 Agent 该字段缺省，绑定后回显绑定值</p>
        :type AccountId: str
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._AgentId = None
        self._AgentName = None
        self._Description = None
        self._AvatarUrl = None
        self._IsDebug = None
        self._CreatedTime = None
        self._ModifiedTime = None
        self._RoutingSet = None
        self._A2AConfig = None
        self._AccountId = None
        self._RequestId = None

    @property
    def AgentId(self):
        r"""<p>Agent 业务 ID</p>
        :rtype: str
        """
        return self._AgentId

    @AgentId.setter
    def AgentId(self, AgentId):
        self._AgentId = AgentId

    @property
    def AgentName(self):
        r"""<p>Agent 名称</p>
        :rtype: str
        """
        return self._AgentName

    @AgentName.setter
    def AgentName(self, AgentName):
        self._AgentName = AgentName

    @property
    def Description(self):
        r"""<p>Agent 描述</p>
        :rtype: str
        """
        return self._Description

    @Description.setter
    def Description(self, Description):
        self._Description = Description

    @property
    def AvatarUrl(self):
        r"""<p>头像 URL</p>
        :rtype: str
        """
        return self._AvatarUrl

    @AvatarUrl.setter
    def AvatarUrl(self, AvatarUrl):
        self._AvatarUrl = AvatarUrl

    @property
    def IsDebug(self):
        r"""<p>是否调试 Agent</p>
        :rtype: bool
        """
        return self._IsDebug

    @IsDebug.setter
    def IsDebug(self, IsDebug):
        self._IsDebug = IsDebug

    @property
    def CreatedTime(self):
        r"""<p>创建时间（RFC3339）</p>
        :rtype: str
        """
        return self._CreatedTime

    @CreatedTime.setter
    def CreatedTime(self, CreatedTime):
        self._CreatedTime = CreatedTime

    @property
    def ModifiedTime(self):
        r"""<p>更新时间（RFC3339）</p>
        :rtype: str
        """
        return self._ModifiedTime

    @ModifiedTime.setter
    def ModifiedTime(self, ModifiedTime):
        self._ModifiedTime = ModifiedTime

    @property
    def RoutingSet(self):
        r"""<p>流量路由配置（VersionId 恒为字符串，防 JS 精度丢失）</p>
        :rtype: list of RoutingItem
        """
        return self._RoutingSet

    @RoutingSet.setter
    def RoutingSet(self, RoutingSet):
        self._RoutingSet = RoutingSet

    @property
    def A2AConfig(self):
        r"""<p>A2A 对外互通配置与注册态（只读回显；原四个平铺字段收进结构）</p>
        :rtype: :class:`tencentcloud.workbuddyenterprise.v20260709.models.A2AConfig`
        """
        return self._A2AConfig

    @A2AConfig.setter
    def A2AConfig(self, A2AConfig):
        self._A2AConfig = A2AConfig

    @property
    def AccountId(self):
        r"""<p>绑定的 OneID 企业账号 ID。允许为空：未绑定的存量与新建 Agent 该字段缺省，绑定后回显绑定值</p>
        :rtype: str
        """
        return self._AccountId

    @AccountId.setter
    def AccountId(self, AccountId):
        self._AccountId = AccountId

    @property
    def RequestId(self):
        r"""唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        self._AgentId = params.get("AgentId")
        self._AgentName = params.get("AgentName")
        self._Description = params.get("Description")
        self._AvatarUrl = params.get("AvatarUrl")
        self._IsDebug = params.get("IsDebug")
        self._CreatedTime = params.get("CreatedTime")
        self._ModifiedTime = params.get("ModifiedTime")
        if params.get("RoutingSet") is not None:
            self._RoutingSet = []
            for item in params.get("RoutingSet"):
                obj = RoutingItem()
                obj._deserialize(item)
                self._RoutingSet.append(obj)
        if params.get("A2AConfig") is not None:
            self._A2AConfig = A2AConfig()
            self._A2AConfig._deserialize(params.get("A2AConfig"))
        self._AccountId = params.get("AccountId")
        self._RequestId = params.get("RequestId")


class CreateAgentSessionRequest(AbstractModel):
    r"""CreateAgentSession请求参数结构体

    """

    def __init__(self):
        r"""
        :param _AgentId: <p>Agent 业务 ID</p>
        :type AgentId: str
        :param _VersionId: <p>指定版本 ID（可选）。非空且合法时固定使用该版本，跳过 routing_config 权重挑选；指定版本需归属同一 Agent 且未被废弃</p>
        :type VersionId: str
        :param _MetricEntry: <p>会话创建来源，仅用于监控统计，不参与鉴权。</p><p>page 表示页面端，adk 表示 ADK/API；不传或无法识别时统计为 unknown。</p>
        :type MetricEntry: str
        :param _SessionConfig: 会话级临时配置（可选），六类：Skills / Experts / Mcp / SystemPrompt / Model / Envs；只叠加到当前会话，不改 Agent 发布版本、不影响其他会话。
        :type SessionConfig: :class:`tencentcloud.workbuddyenterprise.v20260709.models.SessionConfig`
        """
        self._AgentId = None
        self._VersionId = None
        self._MetricEntry = None
        self._SessionConfig = None

    @property
    def AgentId(self):
        r"""<p>Agent 业务 ID</p>
        :rtype: str
        """
        return self._AgentId

    @AgentId.setter
    def AgentId(self, AgentId):
        self._AgentId = AgentId

    @property
    def VersionId(self):
        r"""<p>指定版本 ID（可选）。非空且合法时固定使用该版本，跳过 routing_config 权重挑选；指定版本需归属同一 Agent 且未被废弃</p>
        :rtype: str
        """
        return self._VersionId

    @VersionId.setter
    def VersionId(self, VersionId):
        self._VersionId = VersionId

    @property
    def MetricEntry(self):
        r"""<p>会话创建来源，仅用于监控统计，不参与鉴权。</p><p>page 表示页面端，adk 表示 ADK/API；不传或无法识别时统计为 unknown。</p>
        :rtype: str
        """
        return self._MetricEntry

    @MetricEntry.setter
    def MetricEntry(self, MetricEntry):
        self._MetricEntry = MetricEntry

    @property
    def SessionConfig(self):
        r"""会话级临时配置（可选），六类：Skills / Experts / Mcp / SystemPrompt / Model / Envs；只叠加到当前会话，不改 Agent 发布版本、不影响其他会话。
        :rtype: :class:`tencentcloud.workbuddyenterprise.v20260709.models.SessionConfig`
        """
        return self._SessionConfig

    @SessionConfig.setter
    def SessionConfig(self, SessionConfig):
        self._SessionConfig = SessionConfig


    def _deserialize(self, params):
        self._AgentId = params.get("AgentId")
        self._VersionId = params.get("VersionId")
        self._MetricEntry = params.get("MetricEntry")
        if params.get("SessionConfig") is not None:
            self._SessionConfig = SessionConfig()
            self._SessionConfig._deserialize(params.get("SessionConfig"))
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class CreateAgentSessionResponse(AbstractModel):
    r"""CreateAgentSession返回参数结构体

    """

    def __init__(self):
        r"""
        :param _SessionId: <p>会话 ID</p>
        :type SessionId: str
        :param _EndpointSet: <p>可用的聊天接入点列表（当前仅含一个 PUBLIC 公网接入点；空数组 = 无可用接入点）</p>
        :type EndpointSet: list of ChatEndpoint
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._SessionId = None
        self._EndpointSet = None
        self._RequestId = None

    @property
    def SessionId(self):
        r"""<p>会话 ID</p>
        :rtype: str
        """
        return self._SessionId

    @SessionId.setter
    def SessionId(self, SessionId):
        self._SessionId = SessionId

    @property
    def EndpointSet(self):
        r"""<p>可用的聊天接入点列表（当前仅含一个 PUBLIC 公网接入点；空数组 = 无可用接入点）</p>
        :rtype: list of ChatEndpoint
        """
        return self._EndpointSet

    @EndpointSet.setter
    def EndpointSet(self, EndpointSet):
        self._EndpointSet = EndpointSet

    @property
    def RequestId(self):
        r"""唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        self._SessionId = params.get("SessionId")
        if params.get("EndpointSet") is not None:
            self._EndpointSet = []
            for item in params.get("EndpointSet"):
                obj = ChatEndpoint()
                obj._deserialize(item)
                self._EndpointSet.append(obj)
        self._RequestId = params.get("RequestId")


class CreateAgentVersionFromSourceRequest(AbstractModel):
    r"""CreateAgentVersionFromSource请求参数结构体

    """

    def __init__(self):
        r"""
        :param _AgentId: <p>Agent 业务 ID</p>
        :type AgentId: str
        :param _SourceVersionId: <p>源版本 ID，同 Agent 下未 DISABLED 的任意版本</p>
        :type SourceVersionId: str
        :param _Model: <p>可选，覆盖源版本的 Model</p>
        :type Model: str
        :param _Description: <p>可选，覆盖源版本的 Description</p>
        :type Description: str
        :param _Manifest: <p>可选，完整 v2.0 manifest JSON 字符串；传入则整体覆盖源版本 manifest</p>
        :type Manifest: str
        :param _SandboxTemplateId: <p>沙箱模板 ID。可选，patch 语义：null 沿用源版本绑定的模板；空串解绑（恢复系统默认模板）；非空时模板须属于当前企业且可用（未删除、状态正常）。</p>
        :type SandboxTemplateId: str
        """
        self._AgentId = None
        self._SourceVersionId = None
        self._Model = None
        self._Description = None
        self._Manifest = None
        self._SandboxTemplateId = None

    @property
    def AgentId(self):
        r"""<p>Agent 业务 ID</p>
        :rtype: str
        """
        return self._AgentId

    @AgentId.setter
    def AgentId(self, AgentId):
        self._AgentId = AgentId

    @property
    def SourceVersionId(self):
        r"""<p>源版本 ID，同 Agent 下未 DISABLED 的任意版本</p>
        :rtype: str
        """
        return self._SourceVersionId

    @SourceVersionId.setter
    def SourceVersionId(self, SourceVersionId):
        self._SourceVersionId = SourceVersionId

    @property
    def Model(self):
        r"""<p>可选，覆盖源版本的 Model</p>
        :rtype: str
        """
        return self._Model

    @Model.setter
    def Model(self, Model):
        self._Model = Model

    @property
    def Description(self):
        r"""<p>可选，覆盖源版本的 Description</p>
        :rtype: str
        """
        return self._Description

    @Description.setter
    def Description(self, Description):
        self._Description = Description

    @property
    def Manifest(self):
        r"""<p>可选，完整 v2.0 manifest JSON 字符串；传入则整体覆盖源版本 manifest</p>
        :rtype: str
        """
        return self._Manifest

    @Manifest.setter
    def Manifest(self, Manifest):
        self._Manifest = Manifest

    @property
    def SandboxTemplateId(self):
        r"""<p>沙箱模板 ID。可选，patch 语义：null 沿用源版本绑定的模板；空串解绑（恢复系统默认模板）；非空时模板须属于当前企业且可用（未删除、状态正常）。</p>
        :rtype: str
        """
        return self._SandboxTemplateId

    @SandboxTemplateId.setter
    def SandboxTemplateId(self, SandboxTemplateId):
        self._SandboxTemplateId = SandboxTemplateId


    def _deserialize(self, params):
        self._AgentId = params.get("AgentId")
        self._SourceVersionId = params.get("SourceVersionId")
        self._Model = params.get("Model")
        self._Description = params.get("Description")
        self._Manifest = params.get("Manifest")
        self._SandboxTemplateId = params.get("SandboxTemplateId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class CreateAgentVersionFromSourceResponse(AbstractModel):
    r"""CreateAgentVersionFromSource返回参数结构体

    """

    def __init__(self):
        r"""
        :param _VersionId: <p>版本 ID</p>
        :type VersionId: str
        :param _AgentId: <p>Agent 业务 ID</p>
        :type AgentId: str
        :param _VersionName: <p>版本名称</p>
        :type VersionName: str
        :param _VersionType: <p>版本类型：DEFAULT / TEST / PROD</p>
        :type VersionType: str
        :param _Description: <p>版本变更说明</p>
        :type Description: str
        :param _Model: <p>模型标识</p>
        :type Model: str
        :param _Manifest: <p>Manifest v2.0 精简 manifest 原文（JSON 字符串）</p>
        :type Manifest: str
        :param _Status: <p>版本状态：DRAFT / ENABLED / DISABLED</p>
        :type Status: str
        :param _CreatedTime: <p>创建时间</p>
        :type CreatedTime: str
        :param _ModifiedTime: <p>更新时间</p>
        :type ModifiedTime: str
        :param _SandboxTemplateId: <p>绑定的沙箱模板 ID；未绑定时为空，创建会话沙箱使用系统默认模板。</p>
        :type SandboxTemplateId: str
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._VersionId = None
        self._AgentId = None
        self._VersionName = None
        self._VersionType = None
        self._Description = None
        self._Model = None
        self._Manifest = None
        self._Status = None
        self._CreatedTime = None
        self._ModifiedTime = None
        self._SandboxTemplateId = None
        self._RequestId = None

    @property
    def VersionId(self):
        r"""<p>版本 ID</p>
        :rtype: str
        """
        return self._VersionId

    @VersionId.setter
    def VersionId(self, VersionId):
        self._VersionId = VersionId

    @property
    def AgentId(self):
        r"""<p>Agent 业务 ID</p>
        :rtype: str
        """
        return self._AgentId

    @AgentId.setter
    def AgentId(self, AgentId):
        self._AgentId = AgentId

    @property
    def VersionName(self):
        r"""<p>版本名称</p>
        :rtype: str
        """
        return self._VersionName

    @VersionName.setter
    def VersionName(self, VersionName):
        self._VersionName = VersionName

    @property
    def VersionType(self):
        r"""<p>版本类型：DEFAULT / TEST / PROD</p>
        :rtype: str
        """
        return self._VersionType

    @VersionType.setter
    def VersionType(self, VersionType):
        self._VersionType = VersionType

    @property
    def Description(self):
        r"""<p>版本变更说明</p>
        :rtype: str
        """
        return self._Description

    @Description.setter
    def Description(self, Description):
        self._Description = Description

    @property
    def Model(self):
        r"""<p>模型标识</p>
        :rtype: str
        """
        return self._Model

    @Model.setter
    def Model(self, Model):
        self._Model = Model

    @property
    def Manifest(self):
        r"""<p>Manifest v2.0 精简 manifest 原文（JSON 字符串）</p>
        :rtype: str
        """
        return self._Manifest

    @Manifest.setter
    def Manifest(self, Manifest):
        self._Manifest = Manifest

    @property
    def Status(self):
        r"""<p>版本状态：DRAFT / ENABLED / DISABLED</p>
        :rtype: str
        """
        return self._Status

    @Status.setter
    def Status(self, Status):
        self._Status = Status

    @property
    def CreatedTime(self):
        r"""<p>创建时间</p>
        :rtype: str
        """
        return self._CreatedTime

    @CreatedTime.setter
    def CreatedTime(self, CreatedTime):
        self._CreatedTime = CreatedTime

    @property
    def ModifiedTime(self):
        r"""<p>更新时间</p>
        :rtype: str
        """
        return self._ModifiedTime

    @ModifiedTime.setter
    def ModifiedTime(self, ModifiedTime):
        self._ModifiedTime = ModifiedTime

    @property
    def SandboxTemplateId(self):
        r"""<p>绑定的沙箱模板 ID；未绑定时为空，创建会话沙箱使用系统默认模板。</p>
        :rtype: str
        """
        return self._SandboxTemplateId

    @SandboxTemplateId.setter
    def SandboxTemplateId(self, SandboxTemplateId):
        self._SandboxTemplateId = SandboxTemplateId

    @property
    def RequestId(self):
        r"""唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        self._VersionId = params.get("VersionId")
        self._AgentId = params.get("AgentId")
        self._VersionName = params.get("VersionName")
        self._VersionType = params.get("VersionType")
        self._Description = params.get("Description")
        self._Model = params.get("Model")
        self._Manifest = params.get("Manifest")
        self._Status = params.get("Status")
        self._CreatedTime = params.get("CreatedTime")
        self._ModifiedTime = params.get("ModifiedTime")
        self._SandboxTemplateId = params.get("SandboxTemplateId")
        self._RequestId = params.get("RequestId")


class CreateAgentVersionRequest(AbstractModel):
    r"""CreateAgentVersion请求参数结构体

    """

    def __init__(self):
        r"""
        :param _AgentId: <p>Agent 业务 ID</p>
        :type AgentId: str
        :param _Manifest: <p>Manifest v2.0 精简 manifest 原文（JSON 对象序列化后的字符串）</p>
        :type Manifest: str
        :param _Model: <p>模型标识</p>
        :type Model: str
        :param _Description: <p>版本变更说明</p>
        :type Description: str
        :param _SandboxTemplateId: <p>沙箱模板 ID。可选；传入时模板须属于当前企业且可用（未删除、状态正常），绑定到新建的 test/prod 版本。</p>
        :type SandboxTemplateId: str
        """
        self._AgentId = None
        self._Manifest = None
        self._Model = None
        self._Description = None
        self._SandboxTemplateId = None

    @property
    def AgentId(self):
        r"""<p>Agent 业务 ID</p>
        :rtype: str
        """
        return self._AgentId

    @AgentId.setter
    def AgentId(self, AgentId):
        self._AgentId = AgentId

    @property
    def Manifest(self):
        r"""<p>Manifest v2.0 精简 manifest 原文（JSON 对象序列化后的字符串）</p>
        :rtype: str
        """
        return self._Manifest

    @Manifest.setter
    def Manifest(self, Manifest):
        self._Manifest = Manifest

    @property
    def Model(self):
        r"""<p>模型标识</p>
        :rtype: str
        """
        return self._Model

    @Model.setter
    def Model(self, Model):
        self._Model = Model

    @property
    def Description(self):
        r"""<p>版本变更说明</p>
        :rtype: str
        """
        return self._Description

    @Description.setter
    def Description(self, Description):
        self._Description = Description

    @property
    def SandboxTemplateId(self):
        r"""<p>沙箱模板 ID。可选；传入时模板须属于当前企业且可用（未删除、状态正常），绑定到新建的 test/prod 版本。</p>
        :rtype: str
        """
        return self._SandboxTemplateId

    @SandboxTemplateId.setter
    def SandboxTemplateId(self, SandboxTemplateId):
        self._SandboxTemplateId = SandboxTemplateId


    def _deserialize(self, params):
        self._AgentId = params.get("AgentId")
        self._Manifest = params.get("Manifest")
        self._Model = params.get("Model")
        self._Description = params.get("Description")
        self._SandboxTemplateId = params.get("SandboxTemplateId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class CreateAgentVersionResponse(AbstractModel):
    r"""CreateAgentVersion返回参数结构体

    """

    def __init__(self):
        r"""
        :param _VersionId: <p>版本 ID</p>
        :type VersionId: str
        :param _AgentId: <p>Agent 业务 ID</p>
        :type AgentId: str
        :param _VersionName: <p>版本名称</p>
        :type VersionName: str
        :param _VersionType: <p>版本类型：DEFAULT / TEST / PROD</p>
        :type VersionType: str
        :param _Description: <p>版本变更说明</p>
        :type Description: str
        :param _Model: <p>模型标识</p>
        :type Model: str
        :param _Manifest: <p>Manifest v2.0 精简 manifest 原文（JSON 字符串）</p>
        :type Manifest: str
        :param _Status: <p>版本状态：DRAFT / ENABLED / DISABLED</p>
        :type Status: str
        :param _CreatedTime: <p>创建时间</p>
        :type CreatedTime: str
        :param _ModifiedTime: <p>更新时间</p>
        :type ModifiedTime: str
        :param _SandboxTemplateId: <p>绑定的沙箱模板 ID；未绑定时为空，创建会话沙箱使用系统默认模板。</p>
        :type SandboxTemplateId: str
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._VersionId = None
        self._AgentId = None
        self._VersionName = None
        self._VersionType = None
        self._Description = None
        self._Model = None
        self._Manifest = None
        self._Status = None
        self._CreatedTime = None
        self._ModifiedTime = None
        self._SandboxTemplateId = None
        self._RequestId = None

    @property
    def VersionId(self):
        r"""<p>版本 ID</p>
        :rtype: str
        """
        return self._VersionId

    @VersionId.setter
    def VersionId(self, VersionId):
        self._VersionId = VersionId

    @property
    def AgentId(self):
        r"""<p>Agent 业务 ID</p>
        :rtype: str
        """
        return self._AgentId

    @AgentId.setter
    def AgentId(self, AgentId):
        self._AgentId = AgentId

    @property
    def VersionName(self):
        r"""<p>版本名称</p>
        :rtype: str
        """
        return self._VersionName

    @VersionName.setter
    def VersionName(self, VersionName):
        self._VersionName = VersionName

    @property
    def VersionType(self):
        r"""<p>版本类型：DEFAULT / TEST / PROD</p>
        :rtype: str
        """
        return self._VersionType

    @VersionType.setter
    def VersionType(self, VersionType):
        self._VersionType = VersionType

    @property
    def Description(self):
        r"""<p>版本变更说明</p>
        :rtype: str
        """
        return self._Description

    @Description.setter
    def Description(self, Description):
        self._Description = Description

    @property
    def Model(self):
        r"""<p>模型标识</p>
        :rtype: str
        """
        return self._Model

    @Model.setter
    def Model(self, Model):
        self._Model = Model

    @property
    def Manifest(self):
        r"""<p>Manifest v2.0 精简 manifest 原文（JSON 字符串）</p>
        :rtype: str
        """
        return self._Manifest

    @Manifest.setter
    def Manifest(self, Manifest):
        self._Manifest = Manifest

    @property
    def Status(self):
        r"""<p>版本状态：DRAFT / ENABLED / DISABLED</p>
        :rtype: str
        """
        return self._Status

    @Status.setter
    def Status(self, Status):
        self._Status = Status

    @property
    def CreatedTime(self):
        r"""<p>创建时间</p>
        :rtype: str
        """
        return self._CreatedTime

    @CreatedTime.setter
    def CreatedTime(self, CreatedTime):
        self._CreatedTime = CreatedTime

    @property
    def ModifiedTime(self):
        r"""<p>更新时间</p>
        :rtype: str
        """
        return self._ModifiedTime

    @ModifiedTime.setter
    def ModifiedTime(self, ModifiedTime):
        self._ModifiedTime = ModifiedTime

    @property
    def SandboxTemplateId(self):
        r"""<p>绑定的沙箱模板 ID；未绑定时为空，创建会话沙箱使用系统默认模板。</p>
        :rtype: str
        """
        return self._SandboxTemplateId

    @SandboxTemplateId.setter
    def SandboxTemplateId(self, SandboxTemplateId):
        self._SandboxTemplateId = SandboxTemplateId

    @property
    def RequestId(self):
        r"""唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        self._VersionId = params.get("VersionId")
        self._AgentId = params.get("AgentId")
        self._VersionName = params.get("VersionName")
        self._VersionType = params.get("VersionType")
        self._Description = params.get("Description")
        self._Model = params.get("Model")
        self._Manifest = params.get("Manifest")
        self._Status = params.get("Status")
        self._CreatedTime = params.get("CreatedTime")
        self._ModifiedTime = params.get("ModifiedTime")
        self._SandboxTemplateId = params.get("SandboxTemplateId")
        self._RequestId = params.get("RequestId")


class CreateScheduledTaskRequest(AbstractModel):
    r"""CreateScheduledTask请求参数结构体

    """

    def __init__(self):
        r"""
        :param _TaskName: <p>任务名称</p>
        :type TaskName: str
        :param _AgentConfig: <p>任务关联的 Agent 配置</p>
        :type AgentConfig: :class:`tencentcloud.workbuddyenterprise.v20260709.models.AgentConfig`
        :param _CronExpr: <p>Cron 表达式</p>
        :type CronExpr: str
        :param _Description: <p>任务描述</p>
        :type Description: str
        :param _FrequencyType: <p>调度类型：CRON（按 Cron 周期执行，默认）或 ONCE（单次执行）</p>
        :type FrequencyType: str
        :param _EffectiveStart: <p>生效日期开始时间（YYYY-MM-DD 格式），可选，不传时不限制开始时间</p>
        :type EffectiveStart: str
        :param _EffectiveEnd: <p>生效日期结束时间（YYYY-MM-DD 格式），可选，不传时不限制结束时间</p>
        :type EffectiveEnd: str
        :param _DeliveryTargetSet: <p>投递目标集合（BOT_CHANNEL / WEBHOOK 可并存）</p>
        :type DeliveryTargetSet: list of DeliveryTarget
        """
        self._TaskName = None
        self._AgentConfig = None
        self._CronExpr = None
        self._Description = None
        self._FrequencyType = None
        self._EffectiveStart = None
        self._EffectiveEnd = None
        self._DeliveryTargetSet = None

    @property
    def TaskName(self):
        r"""<p>任务名称</p>
        :rtype: str
        """
        return self._TaskName

    @TaskName.setter
    def TaskName(self, TaskName):
        self._TaskName = TaskName

    @property
    def AgentConfig(self):
        r"""<p>任务关联的 Agent 配置</p>
        :rtype: :class:`tencentcloud.workbuddyenterprise.v20260709.models.AgentConfig`
        """
        return self._AgentConfig

    @AgentConfig.setter
    def AgentConfig(self, AgentConfig):
        self._AgentConfig = AgentConfig

    @property
    def CronExpr(self):
        r"""<p>Cron 表达式</p>
        :rtype: str
        """
        return self._CronExpr

    @CronExpr.setter
    def CronExpr(self, CronExpr):
        self._CronExpr = CronExpr

    @property
    def Description(self):
        r"""<p>任务描述</p>
        :rtype: str
        """
        return self._Description

    @Description.setter
    def Description(self, Description):
        self._Description = Description

    @property
    def FrequencyType(self):
        r"""<p>调度类型：CRON（按 Cron 周期执行，默认）或 ONCE（单次执行）</p>
        :rtype: str
        """
        return self._FrequencyType

    @FrequencyType.setter
    def FrequencyType(self, FrequencyType):
        self._FrequencyType = FrequencyType

    @property
    def EffectiveStart(self):
        r"""<p>生效日期开始时间（YYYY-MM-DD 格式），可选，不传时不限制开始时间</p>
        :rtype: str
        """
        return self._EffectiveStart

    @EffectiveStart.setter
    def EffectiveStart(self, EffectiveStart):
        self._EffectiveStart = EffectiveStart

    @property
    def EffectiveEnd(self):
        r"""<p>生效日期结束时间（YYYY-MM-DD 格式），可选，不传时不限制结束时间</p>
        :rtype: str
        """
        return self._EffectiveEnd

    @EffectiveEnd.setter
    def EffectiveEnd(self, EffectiveEnd):
        self._EffectiveEnd = EffectiveEnd

    @property
    def DeliveryTargetSet(self):
        r"""<p>投递目标集合（BOT_CHANNEL / WEBHOOK 可并存）</p>
        :rtype: list of DeliveryTarget
        """
        return self._DeliveryTargetSet

    @DeliveryTargetSet.setter
    def DeliveryTargetSet(self, DeliveryTargetSet):
        self._DeliveryTargetSet = DeliveryTargetSet


    def _deserialize(self, params):
        self._TaskName = params.get("TaskName")
        if params.get("AgentConfig") is not None:
            self._AgentConfig = AgentConfig()
            self._AgentConfig._deserialize(params.get("AgentConfig"))
        self._CronExpr = params.get("CronExpr")
        self._Description = params.get("Description")
        self._FrequencyType = params.get("FrequencyType")
        self._EffectiveStart = params.get("EffectiveStart")
        self._EffectiveEnd = params.get("EffectiveEnd")
        if params.get("DeliveryTargetSet") is not None:
            self._DeliveryTargetSet = []
            for item in params.get("DeliveryTargetSet"):
                obj = DeliveryTarget()
                obj._deserialize(item)
                self._DeliveryTargetSet.append(obj)
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class CreateScheduledTaskResponse(AbstractModel):
    r"""CreateScheduledTask返回参数结构体

    """

    def __init__(self):
        r"""
        :param _TaskId: <p>任务 ID</p>
        :type TaskId: str
        :param _TaskKey: <p>任务唯一标识</p>
        :type TaskKey: str
        :param _Status: <p>任务状态：ACTIVE（启用）/ PAUSED（暂停）/ DISABLED（停用）</p>
        :type Status: str
        :param _NextRunTime: <p>下次执行时间</p>
        :type NextRunTime: str
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._TaskId = None
        self._TaskKey = None
        self._Status = None
        self._NextRunTime = None
        self._RequestId = None

    @property
    def TaskId(self):
        r"""<p>任务 ID</p>
        :rtype: str
        """
        return self._TaskId

    @TaskId.setter
    def TaskId(self, TaskId):
        self._TaskId = TaskId

    @property
    def TaskKey(self):
        r"""<p>任务唯一标识</p>
        :rtype: str
        """
        return self._TaskKey

    @TaskKey.setter
    def TaskKey(self, TaskKey):
        self._TaskKey = TaskKey

    @property
    def Status(self):
        r"""<p>任务状态：ACTIVE（启用）/ PAUSED（暂停）/ DISABLED（停用）</p>
        :rtype: str
        """
        return self._Status

    @Status.setter
    def Status(self, Status):
        self._Status = Status

    @property
    def NextRunTime(self):
        r"""<p>下次执行时间</p>
        :rtype: str
        """
        return self._NextRunTime

    @NextRunTime.setter
    def NextRunTime(self, NextRunTime):
        self._NextRunTime = NextRunTime

    @property
    def RequestId(self):
        r"""唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        self._TaskId = params.get("TaskId")
        self._TaskKey = params.get("TaskKey")
        self._Status = params.get("Status")
        self._NextRunTime = params.get("NextRunTime")
        self._RequestId = params.get("RequestId")


class DeleteAgentRequest(AbstractModel):
    r"""DeleteAgent请求参数结构体

    """

    def __init__(self):
        r"""
        :param _AgentId: <p>Agent 业务 ID</p>
        :type AgentId: str
        """
        self._AgentId = None

    @property
    def AgentId(self):
        r"""<p>Agent 业务 ID</p>
        :rtype: str
        """
        return self._AgentId

    @AgentId.setter
    def AgentId(self, AgentId):
        self._AgentId = AgentId


    def _deserialize(self, params):
        self._AgentId = params.get("AgentId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DeleteAgentResponse(AbstractModel):
    r"""DeleteAgent返回参数结构体

    """

    def __init__(self):
        r"""
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._RequestId = None

    @property
    def RequestId(self):
        r"""唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        self._RequestId = params.get("RequestId")


class DeleteScheduledTaskRequest(AbstractModel):
    r"""DeleteScheduledTask请求参数结构体

    """

    def __init__(self):
        r"""
        :param _TaskId: <p>任务 ID</p>
        :type TaskId: str
        """
        self._TaskId = None

    @property
    def TaskId(self):
        r"""<p>任务 ID</p>
        :rtype: str
        """
        return self._TaskId

    @TaskId.setter
    def TaskId(self, TaskId):
        self._TaskId = TaskId


    def _deserialize(self, params):
        self._TaskId = params.get("TaskId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DeleteScheduledTaskResponse(AbstractModel):
    r"""DeleteScheduledTask返回参数结构体

    """

    def __init__(self):
        r"""
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._RequestId = None

    @property
    def RequestId(self):
        r"""唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        self._RequestId = params.get("RequestId")


class DeleteSessionArtifactListRequest(AbstractModel):
    r"""DeleteSessionArtifactList请求参数结构体

    """

    def __init__(self):
        r"""
        :param _SessionId: <p>会话ID</p>
        :type SessionId: str
        :param _ArtifactIds: <p>需要删除的物料ID集合</p>
        :type ArtifactIds: list of str
        """
        self._SessionId = None
        self._ArtifactIds = None

    @property
    def SessionId(self):
        r"""<p>会话ID</p>
        :rtype: str
        """
        return self._SessionId

    @SessionId.setter
    def SessionId(self, SessionId):
        self._SessionId = SessionId

    @property
    def ArtifactIds(self):
        r"""<p>需要删除的物料ID集合</p>
        :rtype: list of str
        """
        return self._ArtifactIds

    @ArtifactIds.setter
    def ArtifactIds(self, ArtifactIds):
        self._ArtifactIds = ArtifactIds


    def _deserialize(self, params):
        self._SessionId = params.get("SessionId")
        self._ArtifactIds = params.get("ArtifactIds")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DeleteSessionArtifactListResponse(AbstractModel):
    r"""DeleteSessionArtifactList返回参数结构体

    """

    def __init__(self):
        r"""
        :param _DeletedCount: <p>删除的物料数量</p>
        :type DeletedCount: int
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._DeletedCount = None
        self._RequestId = None

    @property
    def DeletedCount(self):
        r"""<p>删除的物料数量</p>
        :rtype: int
        """
        return self._DeletedCount

    @DeletedCount.setter
    def DeletedCount(self, DeletedCount):
        self._DeletedCount = DeletedCount

    @property
    def RequestId(self):
        r"""唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        self._DeletedCount = params.get("DeletedCount")
        self._RequestId = params.get("RequestId")


class DeliveryTarget(AbstractModel):
    r"""投递目标

    """

    def __init__(self):
        r"""
        :param _Type: <p>投递类型：BOT_CHANNEL（IM 渠道投递）或 WEBHOOK（自定义回调）</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Type: str
        :param _Enabled: <p>是否启用此投递目标</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Enabled: bool
        :param _Options: <p>投递配置，按 Type 不同</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Options: :class:`tencentcloud.workbuddyenterprise.v20260709.models.TargetOptions`
        """
        self._Type = None
        self._Enabled = None
        self._Options = None

    @property
    def Type(self):
        r"""<p>投递类型：BOT_CHANNEL（IM 渠道投递）或 WEBHOOK（自定义回调）</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Type

    @Type.setter
    def Type(self, Type):
        self._Type = Type

    @property
    def Enabled(self):
        r"""<p>是否启用此投递目标</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: bool
        """
        return self._Enabled

    @Enabled.setter
    def Enabled(self, Enabled):
        self._Enabled = Enabled

    @property
    def Options(self):
        r"""<p>投递配置，按 Type 不同</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: :class:`tencentcloud.workbuddyenterprise.v20260709.models.TargetOptions`
        """
        return self._Options

    @Options.setter
    def Options(self, Options):
        self._Options = Options


    def _deserialize(self, params):
        self._Type = params.get("Type")
        self._Enabled = params.get("Enabled")
        if params.get("Options") is not None:
            self._Options = TargetOptions()
            self._Options._deserialize(params.get("Options"))
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeAgentListRequest(AbstractModel):
    r"""DescribeAgentList请求参数结构体

    """

    def __init__(self):
        r"""
        :param _Offset: 偏移量，从 0 开始
        :type Offset: int
        :param _Limit: 返回数量，缺省为 20，最大 100
        :type Limit: int
        :param _Filters: 过滤条件数组，多个 Filter 之间为 AND 关系，同一 Filter 内多个 Values 为 OR 关系。新增可取的 Name=MemoryEnabled：取值 true / false（不区分大小写，也接受 1 / 0），缺省不过滤；无法识别的值返回 InvalidParameterValue.InvalidMemoryEnabled，不会静默当作不过滤；false 包含功能上线前创建的存量 Agent
        :type Filters: list of Filter
        :param _SortBy: 排序字段
        :type SortBy: str
        :param _SortDirection: 排序方向：ASC / DESC
        :type SortDirection: str
        """
        self._Offset = None
        self._Limit = None
        self._Filters = None
        self._SortBy = None
        self._SortDirection = None

    @property
    def Offset(self):
        r"""偏移量，从 0 开始
        :rtype: int
        """
        return self._Offset

    @Offset.setter
    def Offset(self, Offset):
        self._Offset = Offset

    @property
    def Limit(self):
        r"""返回数量，缺省为 20，最大 100
        :rtype: int
        """
        return self._Limit

    @Limit.setter
    def Limit(self, Limit):
        self._Limit = Limit

    @property
    def Filters(self):
        r"""过滤条件数组，多个 Filter 之间为 AND 关系，同一 Filter 内多个 Values 为 OR 关系。新增可取的 Name=MemoryEnabled：取值 true / false（不区分大小写，也接受 1 / 0），缺省不过滤；无法识别的值返回 InvalidParameterValue.InvalidMemoryEnabled，不会静默当作不过滤；false 包含功能上线前创建的存量 Agent
        :rtype: list of Filter
        """
        return self._Filters

    @Filters.setter
    def Filters(self, Filters):
        self._Filters = Filters

    @property
    def SortBy(self):
        r"""排序字段
        :rtype: str
        """
        return self._SortBy

    @SortBy.setter
    def SortBy(self, SortBy):
        self._SortBy = SortBy

    @property
    def SortDirection(self):
        r"""排序方向：ASC / DESC
        :rtype: str
        """
        return self._SortDirection

    @SortDirection.setter
    def SortDirection(self, SortDirection):
        self._SortDirection = SortDirection


    def _deserialize(self, params):
        self._Offset = params.get("Offset")
        self._Limit = params.get("Limit")
        if params.get("Filters") is not None:
            self._Filters = []
            for item in params.get("Filters"):
                obj = Filter()
                obj._deserialize(item)
                self._Filters.append(obj)
        self._SortBy = params.get("SortBy")
        self._SortDirection = params.get("SortDirection")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeAgentListResponse(AbstractModel):
    r"""DescribeAgentList返回参数结构体

    """

    def __init__(self):
        r"""
        :param _TotalCount: 符合条件的 Agent 总数
        :type TotalCount: int
        :param _AgentSet: Agent 列表（分页后）；元素含 A2A / 公网 API 访问开关与地址、创建人 UIN、绑定的企业账号 ID
        :type AgentSet: list of AgentItem
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._TotalCount = None
        self._AgentSet = None
        self._RequestId = None

    @property
    def TotalCount(self):
        r"""符合条件的 Agent 总数
        :rtype: int
        """
        return self._TotalCount

    @TotalCount.setter
    def TotalCount(self, TotalCount):
        self._TotalCount = TotalCount

    @property
    def AgentSet(self):
        r"""Agent 列表（分页后）；元素含 A2A / 公网 API 访问开关与地址、创建人 UIN、绑定的企业账号 ID
        :rtype: list of AgentItem
        """
        return self._AgentSet

    @AgentSet.setter
    def AgentSet(self, AgentSet):
        self._AgentSet = AgentSet

    @property
    def RequestId(self):
        r"""唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        self._TotalCount = params.get("TotalCount")
        if params.get("AgentSet") is not None:
            self._AgentSet = []
            for item in params.get("AgentSet"):
                obj = AgentItem()
                obj._deserialize(item)
                self._AgentSet.append(obj)
        self._RequestId = params.get("RequestId")


class DescribeAgentMemoryEvolutionListRequest(AbstractModel):
    r"""DescribeAgentMemoryEvolutionList请求参数结构体

    """

    def __init__(self):
        r"""
        :param _AgentId: Agent 业务 ID
        :type AgentId: str
        :param _VersionId: Agent 版本 ID（十进制字符串，与 DescribeAgentVersionList 返回的一致）。必须属于该 Agent；记忆按版本隔离
        :type VersionId: str
        :param _Status: 按整体状态过滤：GENERATING / PENDING_REVIEW / SUBMITTING / SUCCEEDED / REJECTED / FAILED / EXPIRED；不传不过滤
        :type Status: str
        :param _Offset: 偏移量，从 0 开始，缺省 0
        :type Offset: int
        :param _Limit: 返回数量，缺省 20，最大 100
        :type Limit: int
        """
        self._AgentId = None
        self._VersionId = None
        self._Status = None
        self._Offset = None
        self._Limit = None

    @property
    def AgentId(self):
        r"""Agent 业务 ID
        :rtype: str
        """
        return self._AgentId

    @AgentId.setter
    def AgentId(self, AgentId):
        self._AgentId = AgentId

    @property
    def VersionId(self):
        r"""Agent 版本 ID（十进制字符串，与 DescribeAgentVersionList 返回的一致）。必须属于该 Agent；记忆按版本隔离
        :rtype: str
        """
        return self._VersionId

    @VersionId.setter
    def VersionId(self, VersionId):
        self._VersionId = VersionId

    @property
    def Status(self):
        r"""按整体状态过滤：GENERATING / PENDING_REVIEW / SUBMITTING / SUCCEEDED / REJECTED / FAILED / EXPIRED；不传不过滤
        :rtype: str
        """
        return self._Status

    @Status.setter
    def Status(self, Status):
        self._Status = Status

    @property
    def Offset(self):
        r"""偏移量，从 0 开始，缺省 0
        :rtype: int
        """
        return self._Offset

    @Offset.setter
    def Offset(self, Offset):
        self._Offset = Offset

    @property
    def Limit(self):
        r"""返回数量，缺省 20，最大 100
        :rtype: int
        """
        return self._Limit

    @Limit.setter
    def Limit(self, Limit):
        self._Limit = Limit


    def _deserialize(self, params):
        self._AgentId = params.get("AgentId")
        self._VersionId = params.get("VersionId")
        self._Status = params.get("Status")
        self._Offset = params.get("Offset")
        self._Limit = params.get("Limit")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeAgentMemoryEvolutionListResponse(AbstractModel):
    r"""DescribeAgentMemoryEvolutionList返回参数结构体

    """

    def __init__(self):
        r"""
        :param _TotalCount: 满足过滤条件的进化记录总数
        :type TotalCount: int
        :param _EvolutionSet: 进化记录列表（分页后），最近创建的在前；空为 []
        :type EvolutionSet: list of MemoryEvolution
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._TotalCount = None
        self._EvolutionSet = None
        self._RequestId = None

    @property
    def TotalCount(self):
        r"""满足过滤条件的进化记录总数
        :rtype: int
        """
        return self._TotalCount

    @TotalCount.setter
    def TotalCount(self, TotalCount):
        self._TotalCount = TotalCount

    @property
    def EvolutionSet(self):
        r"""进化记录列表（分页后），最近创建的在前；空为 []
        :rtype: list of MemoryEvolution
        """
        return self._EvolutionSet

    @EvolutionSet.setter
    def EvolutionSet(self, EvolutionSet):
        self._EvolutionSet = EvolutionSet

    @property
    def RequestId(self):
        r"""唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        self._TotalCount = params.get("TotalCount")
        if params.get("EvolutionSet") is not None:
            self._EvolutionSet = []
            for item in params.get("EvolutionSet"):
                obj = MemoryEvolution()
                obj._deserialize(item)
                self._EvolutionSet.append(obj)
        self._RequestId = params.get("RequestId")


class DescribeAgentMemoryEvolutionRequest(AbstractModel):
    r"""DescribeAgentMemoryEvolution请求参数结构体

    """

    def __init__(self):
        r"""
        :param _AgentId: <p>Agent 业务 ID</p>
        :type AgentId: str
        :param _VersionId: <p>Agent 版本 ID（十进制字符串，与 DescribeAgentVersionList 返回的一致）。必须属于该 Agent；记忆按版本隔离</p>
        :type VersionId: str
        :param _EvolutionId: <p>进化记录 ID（DescribeAgentMemoryEvolutionList / DescribeMemoryEvolutionReviewList 返回）</p>
        :type EvolutionId: str
        :param _Offset: <p>偏移量，从 0 开始，缺省 0</p>
        :type Offset: int
        :param _Limit: <p>返回数量，缺省 20，最大 100</p>
        :type Limit: int
        """
        self._AgentId = None
        self._VersionId = None
        self._EvolutionId = None
        self._Offset = None
        self._Limit = None

    @property
    def AgentId(self):
        r"""<p>Agent 业务 ID</p>
        :rtype: str
        """
        return self._AgentId

    @AgentId.setter
    def AgentId(self, AgentId):
        self._AgentId = AgentId

    @property
    def VersionId(self):
        r"""<p>Agent 版本 ID（十进制字符串，与 DescribeAgentVersionList 返回的一致）。必须属于该 Agent；记忆按版本隔离</p>
        :rtype: str
        """
        return self._VersionId

    @VersionId.setter
    def VersionId(self, VersionId):
        self._VersionId = VersionId

    @property
    def EvolutionId(self):
        r"""<p>进化记录 ID（DescribeAgentMemoryEvolutionList / DescribeMemoryEvolutionReviewList 返回）</p>
        :rtype: str
        """
        return self._EvolutionId

    @EvolutionId.setter
    def EvolutionId(self, EvolutionId):
        self._EvolutionId = EvolutionId

    @property
    def Offset(self):
        r"""<p>偏移量，从 0 开始，缺省 0</p>
        :rtype: int
        """
        return self._Offset

    @Offset.setter
    def Offset(self, Offset):
        self._Offset = Offset

    @property
    def Limit(self):
        r"""<p>返回数量，缺省 20，最大 100</p>
        :rtype: int
        """
        return self._Limit

    @Limit.setter
    def Limit(self, Limit):
        self._Limit = Limit


    def _deserialize(self, params):
        self._AgentId = params.get("AgentId")
        self._VersionId = params.get("VersionId")
        self._EvolutionId = params.get("EvolutionId")
        self._Offset = params.get("Offset")
        self._Limit = params.get("Limit")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeAgentMemoryEvolutionResponse(AbstractModel):
    r"""DescribeAgentMemoryEvolution返回参数结构体

    """

    def __init__(self):
        r"""
        :param _EvolutionId: <p>进化记录 ID</p>
        :type EvolutionId: str
        :param _VersionName: <p>版本名称</p>
        :type VersionName: str
        :param _Status: <p>整体状态，取值同 MemoryEvolution.Status</p>
        :type Status: str
        :param _ReviewStatus: <p>审核状态，取值同 MemoryEvolution.ReviewStatus；不适用时不返回</p>
        :type ReviewStatus: str
        :param _EffectStatus: <p>生效状态，取值同 MemoryEvolution.EffectStatus；不适用时不返回</p>
        :type EffectStatus: str
        :param _CreatedTime: <p>创建时间（RFC3339，UTC）</p>
        :type CreatedTime: str
        :param _ExpiredTime: <p>到期时间（RFC3339，UTC），估算值：创建时间 + 72 小时</p>
        :type ExpiredTime: str
        :param _UnconfirmedConflictGroupCount: <p>还没选边的冲突组数（被单条驳回的变更不计）</p>
        :type UnconfirmedConflictGroupCount: int
        :param _RejectedChangeCount: <p>被单条驳回的变更数</p>
        :type RejectedChangeCount: int
        :param _TotalCount: <p>变更总数</p>
        :type TotalCount: int
        :param _ChangeSet: <p>变更列表（分页后）；有冲突组的变更排在最前</p>
        :type ChangeSet: list of MemoryEvolutionChange
        :param _ChangesUnavailable: <p>为 true 表示变更暂时读取失败（只会出现在已结束的记录上），不能当作“这一轮没有变更”</p>
        :type ChangesUnavailable: bool
        :param _ReviewHistorySet: <p>审批历史，最近的在前；空为 []</p>
        :type ReviewHistorySet: list of MemoryEvolutionReview
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._EvolutionId = None
        self._VersionName = None
        self._Status = None
        self._ReviewStatus = None
        self._EffectStatus = None
        self._CreatedTime = None
        self._ExpiredTime = None
        self._UnconfirmedConflictGroupCount = None
        self._RejectedChangeCount = None
        self._TotalCount = None
        self._ChangeSet = None
        self._ChangesUnavailable = None
        self._ReviewHistorySet = None
        self._RequestId = None

    @property
    def EvolutionId(self):
        r"""<p>进化记录 ID</p>
        :rtype: str
        """
        return self._EvolutionId

    @EvolutionId.setter
    def EvolutionId(self, EvolutionId):
        self._EvolutionId = EvolutionId

    @property
    def VersionName(self):
        r"""<p>版本名称</p>
        :rtype: str
        """
        return self._VersionName

    @VersionName.setter
    def VersionName(self, VersionName):
        self._VersionName = VersionName

    @property
    def Status(self):
        r"""<p>整体状态，取值同 MemoryEvolution.Status</p>
        :rtype: str
        """
        return self._Status

    @Status.setter
    def Status(self, Status):
        self._Status = Status

    @property
    def ReviewStatus(self):
        r"""<p>审核状态，取值同 MemoryEvolution.ReviewStatus；不适用时不返回</p>
        :rtype: str
        """
        return self._ReviewStatus

    @ReviewStatus.setter
    def ReviewStatus(self, ReviewStatus):
        self._ReviewStatus = ReviewStatus

    @property
    def EffectStatus(self):
        r"""<p>生效状态，取值同 MemoryEvolution.EffectStatus；不适用时不返回</p>
        :rtype: str
        """
        return self._EffectStatus

    @EffectStatus.setter
    def EffectStatus(self, EffectStatus):
        self._EffectStatus = EffectStatus

    @property
    def CreatedTime(self):
        r"""<p>创建时间（RFC3339，UTC）</p>
        :rtype: str
        """
        return self._CreatedTime

    @CreatedTime.setter
    def CreatedTime(self, CreatedTime):
        self._CreatedTime = CreatedTime

    @property
    def ExpiredTime(self):
        r"""<p>到期时间（RFC3339，UTC），估算值：创建时间 + 72 小时</p>
        :rtype: str
        """
        return self._ExpiredTime

    @ExpiredTime.setter
    def ExpiredTime(self, ExpiredTime):
        self._ExpiredTime = ExpiredTime

    @property
    def UnconfirmedConflictGroupCount(self):
        r"""<p>还没选边的冲突组数（被单条驳回的变更不计）</p>
        :rtype: int
        """
        return self._UnconfirmedConflictGroupCount

    @UnconfirmedConflictGroupCount.setter
    def UnconfirmedConflictGroupCount(self, UnconfirmedConflictGroupCount):
        self._UnconfirmedConflictGroupCount = UnconfirmedConflictGroupCount

    @property
    def RejectedChangeCount(self):
        r"""<p>被单条驳回的变更数</p>
        :rtype: int
        """
        return self._RejectedChangeCount

    @RejectedChangeCount.setter
    def RejectedChangeCount(self, RejectedChangeCount):
        self._RejectedChangeCount = RejectedChangeCount

    @property
    def TotalCount(self):
        r"""<p>变更总数</p>
        :rtype: int
        """
        return self._TotalCount

    @TotalCount.setter
    def TotalCount(self, TotalCount):
        self._TotalCount = TotalCount

    @property
    def ChangeSet(self):
        r"""<p>变更列表（分页后）；有冲突组的变更排在最前</p>
        :rtype: list of MemoryEvolutionChange
        """
        return self._ChangeSet

    @ChangeSet.setter
    def ChangeSet(self, ChangeSet):
        self._ChangeSet = ChangeSet

    @property
    def ChangesUnavailable(self):
        r"""<p>为 true 表示变更暂时读取失败（只会出现在已结束的记录上），不能当作“这一轮没有变更”</p>
        :rtype: bool
        """
        return self._ChangesUnavailable

    @ChangesUnavailable.setter
    def ChangesUnavailable(self, ChangesUnavailable):
        self._ChangesUnavailable = ChangesUnavailable

    @property
    def ReviewHistorySet(self):
        r"""<p>审批历史，最近的在前；空为 []</p>
        :rtype: list of MemoryEvolutionReview
        """
        return self._ReviewHistorySet

    @ReviewHistorySet.setter
    def ReviewHistorySet(self, ReviewHistorySet):
        self._ReviewHistorySet = ReviewHistorySet

    @property
    def RequestId(self):
        r"""唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        self._EvolutionId = params.get("EvolutionId")
        self._VersionName = params.get("VersionName")
        self._Status = params.get("Status")
        self._ReviewStatus = params.get("ReviewStatus")
        self._EffectStatus = params.get("EffectStatus")
        self._CreatedTime = params.get("CreatedTime")
        self._ExpiredTime = params.get("ExpiredTime")
        self._UnconfirmedConflictGroupCount = params.get("UnconfirmedConflictGroupCount")
        self._RejectedChangeCount = params.get("RejectedChangeCount")
        self._TotalCount = params.get("TotalCount")
        if params.get("ChangeSet") is not None:
            self._ChangeSet = []
            for item in params.get("ChangeSet"):
                obj = MemoryEvolutionChange()
                obj._deserialize(item)
                self._ChangeSet.append(obj)
        self._ChangesUnavailable = params.get("ChangesUnavailable")
        if params.get("ReviewHistorySet") is not None:
            self._ReviewHistorySet = []
            for item in params.get("ReviewHistorySet"):
                obj = MemoryEvolutionReview()
                obj._deserialize(item)
                self._ReviewHistorySet.append(obj)
        self._RequestId = params.get("RequestId")


class DescribeAgentMemorySummaryRequest(AbstractModel):
    r"""DescribeAgentMemorySummary请求参数结构体

    """

    def __init__(self):
        r"""
        :param _AgentId: Agent 业务 ID
        :type AgentId: str
        :param _VersionId: Agent 版本 ID（十进制字符串，与 DescribeAgentVersionList 返回的一致）。必须属于该 Agent；记忆按版本隔离
        :type VersionId: str
        """
        self._AgentId = None
        self._VersionId = None

    @property
    def AgentId(self):
        r"""Agent 业务 ID
        :rtype: str
        """
        return self._AgentId

    @AgentId.setter
    def AgentId(self, AgentId):
        self._AgentId = AgentId

    @property
    def VersionId(self):
        r"""Agent 版本 ID（十进制字符串，与 DescribeAgentVersionList 返回的一致）。必须属于该 Agent；记忆按版本隔离
        :rtype: str
        """
        return self._VersionId

    @VersionId.setter
    def VersionId(self, VersionId):
        self._VersionId = VersionId


    def _deserialize(self, params):
        self._AgentId = params.get("AgentId")
        self._VersionId = params.get("VersionId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeAgentMemorySummaryResponse(AbstractModel):
    r"""DescribeAgentMemorySummary返回参数结构体

    """

    def __init__(self):
        r"""
        :param _AgentId: 回显
        :type AgentId: str
        :param _VersionId: 回显
        :type VersionId: str
        :param _MemoryEnabled: Agent 当前的记忆开关。关闭时已有概览照常返回
        :type MemoryEnabled: bool
        :param _AgentMemory: 该版本的共享记忆（Agent 级）。仅创建人与管理员可见
        :type AgentMemory: :class:`tencentcloud.workbuddyenterprise.v20260709.models.MemoryScopeSummary`
        :param _UserMemory: 调用者本人的个人记忆，Visible 恒为 true
        :type UserMemory: :class:`tencentcloud.workbuddyenterprise.v20260709.models.MemoryScopeSummary`
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._AgentId = None
        self._VersionId = None
        self._MemoryEnabled = None
        self._AgentMemory = None
        self._UserMemory = None
        self._RequestId = None

    @property
    def AgentId(self):
        r"""回显
        :rtype: str
        """
        return self._AgentId

    @AgentId.setter
    def AgentId(self, AgentId):
        self._AgentId = AgentId

    @property
    def VersionId(self):
        r"""回显
        :rtype: str
        """
        return self._VersionId

    @VersionId.setter
    def VersionId(self, VersionId):
        self._VersionId = VersionId

    @property
    def MemoryEnabled(self):
        r"""Agent 当前的记忆开关。关闭时已有概览照常返回
        :rtype: bool
        """
        return self._MemoryEnabled

    @MemoryEnabled.setter
    def MemoryEnabled(self, MemoryEnabled):
        self._MemoryEnabled = MemoryEnabled

    @property
    def AgentMemory(self):
        r"""该版本的共享记忆（Agent 级）。仅创建人与管理员可见
        :rtype: :class:`tencentcloud.workbuddyenterprise.v20260709.models.MemoryScopeSummary`
        """
        return self._AgentMemory

    @AgentMemory.setter
    def AgentMemory(self, AgentMemory):
        self._AgentMemory = AgentMemory

    @property
    def UserMemory(self):
        r"""调用者本人的个人记忆，Visible 恒为 true
        :rtype: :class:`tencentcloud.workbuddyenterprise.v20260709.models.MemoryScopeSummary`
        """
        return self._UserMemory

    @UserMemory.setter
    def UserMemory(self, UserMemory):
        self._UserMemory = UserMemory

    @property
    def RequestId(self):
        r"""唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        self._AgentId = params.get("AgentId")
        self._VersionId = params.get("VersionId")
        self._MemoryEnabled = params.get("MemoryEnabled")
        if params.get("AgentMemory") is not None:
            self._AgentMemory = MemoryScopeSummary()
            self._AgentMemory._deserialize(params.get("AgentMemory"))
        if params.get("UserMemory") is not None:
            self._UserMemory = MemoryScopeSummary()
            self._UserMemory._deserialize(params.get("UserMemory"))
        self._RequestId = params.get("RequestId")


class DescribeAgentRequest(AbstractModel):
    r"""DescribeAgent请求参数结构体

    """

    def __init__(self):
        r"""
        :param _AgentId: <p>Agent 业务 ID</p>
        :type AgentId: str
        """
        self._AgentId = None

    @property
    def AgentId(self):
        r"""<p>Agent 业务 ID</p>
        :rtype: str
        """
        return self._AgentId

    @AgentId.setter
    def AgentId(self, AgentId):
        self._AgentId = AgentId


    def _deserialize(self, params):
        self._AgentId = params.get("AgentId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeAgentResponse(AbstractModel):
    r"""DescribeAgent返回参数结构体

    """

    def __init__(self):
        r"""
        :param _AgentId: Agent 业务 ID
        :type AgentId: str
        :param _AgentName: Agent 名称
        :type AgentName: str
        :param _Description: Agent 描述
        :type Description: str
        :param _AvatarUrl: 头像 URL
        :type AvatarUrl: str
        :param _IsDebug: 是否调试 Agent
        :type IsDebug: bool
        :param _CreatedTime: 创建时间（RFC3339）
        :type CreatedTime: str
        :param _ModifiedTime: 更新时间（RFC3339）
        :type ModifiedTime: str
        :param _ActiveSessionCount: 当前活跃 session 数（ACTIVE/CREATING/MIGRATING，未软删）；仅 DescribeAgent 读路径填充，写路径回显不下发
        :type ActiveSessionCount: int
        :param _RoutingSet: 流量路由配置（VersionId 恒为字符串，防 JS 精度丢失）
        :type RoutingSet: list of RoutingItem
        :param _A2AConfig: A2A 对外互通配置与注册态（只读回显；原四个平铺字段收进结构）
        :type A2AConfig: :class:`tencentcloud.workbuddyenterprise.v20260709.models.A2AConfig`
        :param _AccountId: 绑定的 OneID 企业账号 ID。允许为空：未绑定的存量与新建 Agent 该字段缺省，绑定后回显绑定值
        :type AccountId: str
        :param _CreatorUin: 创建人 UIN（建号时落库的 SubAccountUin；主账号自建时为主账号 Uin）。未记录时缺省
        :type CreatorUin: str
        :param _MemoryEnabled: 记忆开关。读路径恒下发（含 false）；字段缺失 = 状态未知，不得当作关闭。仅 DescribeAgent 读路径填充，CreateAgent / ModifyAgent 回显不下发
        :type MemoryEnabled: bool
        :param _MemoryEvolutionEnabled: Agent 进化开关，口径同 MemoryEnabled。当前只存标志，不产生外部副作用
        :type MemoryEvolutionEnabled: bool
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._AgentId = None
        self._AgentName = None
        self._Description = None
        self._AvatarUrl = None
        self._IsDebug = None
        self._CreatedTime = None
        self._ModifiedTime = None
        self._ActiveSessionCount = None
        self._RoutingSet = None
        self._A2AConfig = None
        self._AccountId = None
        self._CreatorUin = None
        self._MemoryEnabled = None
        self._MemoryEvolutionEnabled = None
        self._RequestId = None

    @property
    def AgentId(self):
        r"""Agent 业务 ID
        :rtype: str
        """
        return self._AgentId

    @AgentId.setter
    def AgentId(self, AgentId):
        self._AgentId = AgentId

    @property
    def AgentName(self):
        r"""Agent 名称
        :rtype: str
        """
        return self._AgentName

    @AgentName.setter
    def AgentName(self, AgentName):
        self._AgentName = AgentName

    @property
    def Description(self):
        r"""Agent 描述
        :rtype: str
        """
        return self._Description

    @Description.setter
    def Description(self, Description):
        self._Description = Description

    @property
    def AvatarUrl(self):
        r"""头像 URL
        :rtype: str
        """
        return self._AvatarUrl

    @AvatarUrl.setter
    def AvatarUrl(self, AvatarUrl):
        self._AvatarUrl = AvatarUrl

    @property
    def IsDebug(self):
        r"""是否调试 Agent
        :rtype: bool
        """
        return self._IsDebug

    @IsDebug.setter
    def IsDebug(self, IsDebug):
        self._IsDebug = IsDebug

    @property
    def CreatedTime(self):
        r"""创建时间（RFC3339）
        :rtype: str
        """
        return self._CreatedTime

    @CreatedTime.setter
    def CreatedTime(self, CreatedTime):
        self._CreatedTime = CreatedTime

    @property
    def ModifiedTime(self):
        r"""更新时间（RFC3339）
        :rtype: str
        """
        return self._ModifiedTime

    @ModifiedTime.setter
    def ModifiedTime(self, ModifiedTime):
        self._ModifiedTime = ModifiedTime

    @property
    def ActiveSessionCount(self):
        r"""当前活跃 session 数（ACTIVE/CREATING/MIGRATING，未软删）；仅 DescribeAgent 读路径填充，写路径回显不下发
        :rtype: int
        """
        return self._ActiveSessionCount

    @ActiveSessionCount.setter
    def ActiveSessionCount(self, ActiveSessionCount):
        self._ActiveSessionCount = ActiveSessionCount

    @property
    def RoutingSet(self):
        r"""流量路由配置（VersionId 恒为字符串，防 JS 精度丢失）
        :rtype: list of RoutingItem
        """
        return self._RoutingSet

    @RoutingSet.setter
    def RoutingSet(self, RoutingSet):
        self._RoutingSet = RoutingSet

    @property
    def A2AConfig(self):
        r"""A2A 对外互通配置与注册态（只读回显；原四个平铺字段收进结构）
        :rtype: :class:`tencentcloud.workbuddyenterprise.v20260709.models.A2AConfig`
        """
        return self._A2AConfig

    @A2AConfig.setter
    def A2AConfig(self, A2AConfig):
        self._A2AConfig = A2AConfig

    @property
    def AccountId(self):
        r"""绑定的 OneID 企业账号 ID。允许为空：未绑定的存量与新建 Agent 该字段缺省，绑定后回显绑定值
        :rtype: str
        """
        return self._AccountId

    @AccountId.setter
    def AccountId(self, AccountId):
        self._AccountId = AccountId

    @property
    def CreatorUin(self):
        r"""创建人 UIN（建号时落库的 SubAccountUin；主账号自建时为主账号 Uin）。未记录时缺省
        :rtype: str
        """
        return self._CreatorUin

    @CreatorUin.setter
    def CreatorUin(self, CreatorUin):
        self._CreatorUin = CreatorUin

    @property
    def MemoryEnabled(self):
        r"""记忆开关。读路径恒下发（含 false）；字段缺失 = 状态未知，不得当作关闭。仅 DescribeAgent 读路径填充，CreateAgent / ModifyAgent 回显不下发
        :rtype: bool
        """
        return self._MemoryEnabled

    @MemoryEnabled.setter
    def MemoryEnabled(self, MemoryEnabled):
        self._MemoryEnabled = MemoryEnabled

    @property
    def MemoryEvolutionEnabled(self):
        r"""Agent 进化开关，口径同 MemoryEnabled。当前只存标志，不产生外部副作用
        :rtype: bool
        """
        return self._MemoryEvolutionEnabled

    @MemoryEvolutionEnabled.setter
    def MemoryEvolutionEnabled(self, MemoryEvolutionEnabled):
        self._MemoryEvolutionEnabled = MemoryEvolutionEnabled

    @property
    def RequestId(self):
        r"""唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        self._AgentId = params.get("AgentId")
        self._AgentName = params.get("AgentName")
        self._Description = params.get("Description")
        self._AvatarUrl = params.get("AvatarUrl")
        self._IsDebug = params.get("IsDebug")
        self._CreatedTime = params.get("CreatedTime")
        self._ModifiedTime = params.get("ModifiedTime")
        self._ActiveSessionCount = params.get("ActiveSessionCount")
        if params.get("RoutingSet") is not None:
            self._RoutingSet = []
            for item in params.get("RoutingSet"):
                obj = RoutingItem()
                obj._deserialize(item)
                self._RoutingSet.append(obj)
        if params.get("A2AConfig") is not None:
            self._A2AConfig = A2AConfig()
            self._A2AConfig._deserialize(params.get("A2AConfig"))
        self._AccountId = params.get("AccountId")
        self._CreatorUin = params.get("CreatorUin")
        self._MemoryEnabled = params.get("MemoryEnabled")
        self._MemoryEvolutionEnabled = params.get("MemoryEvolutionEnabled")
        self._RequestId = params.get("RequestId")


class DescribeAgentSessionListRequest(AbstractModel):
    r"""DescribeAgentSessionList请求参数结构体

    """

    def __init__(self):
        r"""
        :param _Offset: 偏移量，从 0 开始
        :type Offset: int
        :param _Limit: 返回数量，缺省为 20，最大 100
        :type Limit: int
        :param _SortBy: 排序字段
        :type SortBy: str
        :param _SortDirection: 排序方向：ASC / DESC
        :type SortDirection: str
        :param _Filters: 过滤条件数组，多个 Filter 之间为 AND 关系，同一 Filter 内多个 Values 为 OR 关系
        :type Filters: list of Filter
        """
        self._Offset = None
        self._Limit = None
        self._SortBy = None
        self._SortDirection = None
        self._Filters = None

    @property
    def Offset(self):
        r"""偏移量，从 0 开始
        :rtype: int
        """
        return self._Offset

    @Offset.setter
    def Offset(self, Offset):
        self._Offset = Offset

    @property
    def Limit(self):
        r"""返回数量，缺省为 20，最大 100
        :rtype: int
        """
        return self._Limit

    @Limit.setter
    def Limit(self, Limit):
        self._Limit = Limit

    @property
    def SortBy(self):
        r"""排序字段
        :rtype: str
        """
        return self._SortBy

    @SortBy.setter
    def SortBy(self, SortBy):
        self._SortBy = SortBy

    @property
    def SortDirection(self):
        r"""排序方向：ASC / DESC
        :rtype: str
        """
        return self._SortDirection

    @SortDirection.setter
    def SortDirection(self, SortDirection):
        self._SortDirection = SortDirection

    @property
    def Filters(self):
        r"""过滤条件数组，多个 Filter 之间为 AND 关系，同一 Filter 内多个 Values 为 OR 关系
        :rtype: list of Filter
        """
        return self._Filters

    @Filters.setter
    def Filters(self, Filters):
        self._Filters = Filters


    def _deserialize(self, params):
        self._Offset = params.get("Offset")
        self._Limit = params.get("Limit")
        self._SortBy = params.get("SortBy")
        self._SortDirection = params.get("SortDirection")
        if params.get("Filters") is not None:
            self._Filters = []
            for item in params.get("Filters"):
                obj = Filter()
                obj._deserialize(item)
                self._Filters.append(obj)
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeAgentSessionListResponse(AbstractModel):
    r"""DescribeAgentSessionList返回参数结构体

    """

    def __init__(self):
        r"""
        :param _TotalCount: 总数
        :type TotalCount: int
        :param _SessionSet: 会话列表
        :type SessionSet: list of SessionItem
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._TotalCount = None
        self._SessionSet = None
        self._RequestId = None

    @property
    def TotalCount(self):
        r"""总数
        :rtype: int
        """
        return self._TotalCount

    @TotalCount.setter
    def TotalCount(self, TotalCount):
        self._TotalCount = TotalCount

    @property
    def SessionSet(self):
        r"""会话列表
        :rtype: list of SessionItem
        """
        return self._SessionSet

    @SessionSet.setter
    def SessionSet(self, SessionSet):
        self._SessionSet = SessionSet

    @property
    def RequestId(self):
        r"""唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        self._TotalCount = params.get("TotalCount")
        if params.get("SessionSet") is not None:
            self._SessionSet = []
            for item in params.get("SessionSet"):
                obj = SessionItem()
                obj._deserialize(item)
                self._SessionSet.append(obj)
        self._RequestId = params.get("RequestId")


class DescribeAgentSessionRequest(AbstractModel):
    r"""DescribeAgentSession请求参数结构体

    """

    def __init__(self):
        r"""
        :param _SessionId: 会话 ID
        :type SessionId: str
        """
        self._SessionId = None

    @property
    def SessionId(self):
        r"""会话 ID
        :rtype: str
        """
        return self._SessionId

    @SessionId.setter
    def SessionId(self, SessionId):
        self._SessionId = SessionId


    def _deserialize(self, params):
        self._SessionId = params.get("SessionId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeAgentSessionResponse(AbstractModel):
    r"""DescribeAgentSession返回参数结构体

    """

    def __init__(self):
        r"""
        :param _SessionId: 会话 ID
        :type SessionId: str
        :param _SessionName: 会话名称（AgentOS 侧生成的 AI 标题 / 用户改名）；缺失时为空，调用方可兜底展示 SessionId 后缀
        :type SessionName: str
        :param _AgentId: Agent 业务 ID
        :type AgentId: str
        :param _AgentName: Agent 名称
        :type AgentName: str
        :param _VersionId: 版本 ID
        :type VersionId: str
        :param _VersionName: 会话使用的版本名称（与 VersionId 区分：此为版本名，非 ID）
        :type VersionName: str
        :param _Status: 版本状态：DRAFT / ENABLED / DISABLED
        :type Status: str
        :param _Creator: 创建者 Uin
        :type Creator: str
        :param _Source: 连接器来源：ENTERPRISE_AGENT / ASSISTANT
        :type Source: str
        :param _EndpointSet: 可用的聊天接入点列表（详情独有）
        :type EndpointSet: list of ChatEndpoint
        :param _CreatedTime: 创建时间
        :type CreatedTime: str
        :param _ModifiedTime: 更新时间（RFC3339）
        :type ModifiedTime: str
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._SessionId = None
        self._SessionName = None
        self._AgentId = None
        self._AgentName = None
        self._VersionId = None
        self._VersionName = None
        self._Status = None
        self._Creator = None
        self._Source = None
        self._EndpointSet = None
        self._CreatedTime = None
        self._ModifiedTime = None
        self._RequestId = None

    @property
    def SessionId(self):
        r"""会话 ID
        :rtype: str
        """
        return self._SessionId

    @SessionId.setter
    def SessionId(self, SessionId):
        self._SessionId = SessionId

    @property
    def SessionName(self):
        r"""会话名称（AgentOS 侧生成的 AI 标题 / 用户改名）；缺失时为空，调用方可兜底展示 SessionId 后缀
        :rtype: str
        """
        return self._SessionName

    @SessionName.setter
    def SessionName(self, SessionName):
        self._SessionName = SessionName

    @property
    def AgentId(self):
        r"""Agent 业务 ID
        :rtype: str
        """
        return self._AgentId

    @AgentId.setter
    def AgentId(self, AgentId):
        self._AgentId = AgentId

    @property
    def AgentName(self):
        r"""Agent 名称
        :rtype: str
        """
        return self._AgentName

    @AgentName.setter
    def AgentName(self, AgentName):
        self._AgentName = AgentName

    @property
    def VersionId(self):
        r"""版本 ID
        :rtype: str
        """
        return self._VersionId

    @VersionId.setter
    def VersionId(self, VersionId):
        self._VersionId = VersionId

    @property
    def VersionName(self):
        r"""会话使用的版本名称（与 VersionId 区分：此为版本名，非 ID）
        :rtype: str
        """
        return self._VersionName

    @VersionName.setter
    def VersionName(self, VersionName):
        self._VersionName = VersionName

    @property
    def Status(self):
        r"""版本状态：DRAFT / ENABLED / DISABLED
        :rtype: str
        """
        return self._Status

    @Status.setter
    def Status(self, Status):
        self._Status = Status

    @property
    def Creator(self):
        r"""创建者 Uin
        :rtype: str
        """
        return self._Creator

    @Creator.setter
    def Creator(self, Creator):
        self._Creator = Creator

    @property
    def Source(self):
        r"""连接器来源：ENTERPRISE_AGENT / ASSISTANT
        :rtype: str
        """
        return self._Source

    @Source.setter
    def Source(self, Source):
        self._Source = Source

    @property
    def EndpointSet(self):
        r"""可用的聊天接入点列表（详情独有）
        :rtype: list of ChatEndpoint
        """
        return self._EndpointSet

    @EndpointSet.setter
    def EndpointSet(self, EndpointSet):
        self._EndpointSet = EndpointSet

    @property
    def CreatedTime(self):
        r"""创建时间
        :rtype: str
        """
        return self._CreatedTime

    @CreatedTime.setter
    def CreatedTime(self, CreatedTime):
        self._CreatedTime = CreatedTime

    @property
    def ModifiedTime(self):
        r"""更新时间（RFC3339）
        :rtype: str
        """
        return self._ModifiedTime

    @ModifiedTime.setter
    def ModifiedTime(self, ModifiedTime):
        self._ModifiedTime = ModifiedTime

    @property
    def RequestId(self):
        r"""唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        self._SessionId = params.get("SessionId")
        self._SessionName = params.get("SessionName")
        self._AgentId = params.get("AgentId")
        self._AgentName = params.get("AgentName")
        self._VersionId = params.get("VersionId")
        self._VersionName = params.get("VersionName")
        self._Status = params.get("Status")
        self._Creator = params.get("Creator")
        self._Source = params.get("Source")
        if params.get("EndpointSet") is not None:
            self._EndpointSet = []
            for item in params.get("EndpointSet"):
                obj = ChatEndpoint()
                obj._deserialize(item)
                self._EndpointSet.append(obj)
        self._CreatedTime = params.get("CreatedTime")
        self._ModifiedTime = params.get("ModifiedTime")
        self._RequestId = params.get("RequestId")


class DescribeAgentVersionListRequest(AbstractModel):
    r"""DescribeAgentVersionList请求参数结构体

    """

    def __init__(self):
        r"""
        :param _AgentId: <p>Agent 业务 ID</p>
        :type AgentId: str
        :param _Offset: <p>偏移量，从 0 开始</p>
        :type Offset: int
        :param _Limit: <p>返回数量，缺省为 20，最大 100</p>
        :type Limit: int
        :param _Filters: <p>过滤条件数组，多个 Filter 之间为 AND 关系，同一 Filter 内多个 Values 为 OR 关系</p>
        :type Filters: list of Filter
        """
        self._AgentId = None
        self._Offset = None
        self._Limit = None
        self._Filters = None

    @property
    def AgentId(self):
        r"""<p>Agent 业务 ID</p>
        :rtype: str
        """
        return self._AgentId

    @AgentId.setter
    def AgentId(self, AgentId):
        self._AgentId = AgentId

    @property
    def Offset(self):
        r"""<p>偏移量，从 0 开始</p>
        :rtype: int
        """
        return self._Offset

    @Offset.setter
    def Offset(self, Offset):
        self._Offset = Offset

    @property
    def Limit(self):
        r"""<p>返回数量，缺省为 20，最大 100</p>
        :rtype: int
        """
        return self._Limit

    @Limit.setter
    def Limit(self, Limit):
        self._Limit = Limit

    @property
    def Filters(self):
        r"""<p>过滤条件数组，多个 Filter 之间为 AND 关系，同一 Filter 内多个 Values 为 OR 关系</p>
        :rtype: list of Filter
        """
        return self._Filters

    @Filters.setter
    def Filters(self, Filters):
        self._Filters = Filters


    def _deserialize(self, params):
        self._AgentId = params.get("AgentId")
        self._Offset = params.get("Offset")
        self._Limit = params.get("Limit")
        if params.get("Filters") is not None:
            self._Filters = []
            for item in params.get("Filters"):
                obj = Filter()
                obj._deserialize(item)
                self._Filters.append(obj)
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeAgentVersionListResponse(AbstractModel):
    r"""DescribeAgentVersionList返回参数结构体

    """

    def __init__(self):
        r"""
        :param _TotalCount: <p>总数</p>
        :type TotalCount: int
        :param _AgentVersionSet: <p>版本列表（原 VersionSet；集合名带实体前缀以区分 Skill 版本接口的同名字段）</p>
        :type AgentVersionSet: list of AgentVersionItem
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._TotalCount = None
        self._AgentVersionSet = None
        self._RequestId = None

    @property
    def TotalCount(self):
        r"""<p>总数</p>
        :rtype: int
        """
        return self._TotalCount

    @TotalCount.setter
    def TotalCount(self, TotalCount):
        self._TotalCount = TotalCount

    @property
    def AgentVersionSet(self):
        r"""<p>版本列表（原 VersionSet；集合名带实体前缀以区分 Skill 版本接口的同名字段）</p>
        :rtype: list of AgentVersionItem
        """
        return self._AgentVersionSet

    @AgentVersionSet.setter
    def AgentVersionSet(self, AgentVersionSet):
        self._AgentVersionSet = AgentVersionSet

    @property
    def RequestId(self):
        r"""唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        self._TotalCount = params.get("TotalCount")
        if params.get("AgentVersionSet") is not None:
            self._AgentVersionSet = []
            for item in params.get("AgentVersionSet"):
                obj = AgentVersionItem()
                obj._deserialize(item)
                self._AgentVersionSet.append(obj)
        self._RequestId = params.get("RequestId")


class DescribeAgentVersionRequest(AbstractModel):
    r"""DescribeAgentVersion请求参数结构体

    """

    def __init__(self):
        r"""
        :param _AgentId: <p>Agent 业务 ID</p>
        :type AgentId: str
        :param _VersionId: <p>版本 ID</p>
        :type VersionId: str
        """
        self._AgentId = None
        self._VersionId = None

    @property
    def AgentId(self):
        r"""<p>Agent 业务 ID</p>
        :rtype: str
        """
        return self._AgentId

    @AgentId.setter
    def AgentId(self, AgentId):
        self._AgentId = AgentId

    @property
    def VersionId(self):
        r"""<p>版本 ID</p>
        :rtype: str
        """
        return self._VersionId

    @VersionId.setter
    def VersionId(self, VersionId):
        self._VersionId = VersionId


    def _deserialize(self, params):
        self._AgentId = params.get("AgentId")
        self._VersionId = params.get("VersionId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeAgentVersionResponse(AbstractModel):
    r"""DescribeAgentVersion返回参数结构体

    """

    def __init__(self):
        r"""
        :param _VersionId: <p>版本 ID</p>
        :type VersionId: str
        :param _AgentId: <p>Agent 业务 ID</p>
        :type AgentId: str
        :param _VersionName: <p>版本名称</p>
        :type VersionName: str
        :param _VersionType: <p>版本类型：DEFAULT / TEST / PROD</p>
        :type VersionType: str
        :param _Description: <p>版本变更说明</p>
        :type Description: str
        :param _Model: <p>模型标识</p>
        :type Model: str
        :param _Manifest: <p>Manifest v2.0 精简 manifest 原文（JSON 字符串）</p>
        :type Manifest: str
        :param _Status: <p>版本状态：DRAFT / ENABLED / DISABLED</p>
        :type Status: str
        :param _CreatedTime: <p>创建时间</p>
        :type CreatedTime: str
        :param _ModifiedTime: <p>更新时间</p>
        :type ModifiedTime: str
        :param _SandboxTemplateId: <p>绑定的沙箱模板 ID；未绑定时为空，创建会话沙箱使用系统默认模板。</p>
        :type SandboxTemplateId: str
        :param _SessionCount: <p>该版本累计承接的会话总数（历史累计值，只增不减）</p>
        :type SessionCount: int
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._VersionId = None
        self._AgentId = None
        self._VersionName = None
        self._VersionType = None
        self._Description = None
        self._Model = None
        self._Manifest = None
        self._Status = None
        self._CreatedTime = None
        self._ModifiedTime = None
        self._SandboxTemplateId = None
        self._SessionCount = None
        self._RequestId = None

    @property
    def VersionId(self):
        r"""<p>版本 ID</p>
        :rtype: str
        """
        return self._VersionId

    @VersionId.setter
    def VersionId(self, VersionId):
        self._VersionId = VersionId

    @property
    def AgentId(self):
        r"""<p>Agent 业务 ID</p>
        :rtype: str
        """
        return self._AgentId

    @AgentId.setter
    def AgentId(self, AgentId):
        self._AgentId = AgentId

    @property
    def VersionName(self):
        r"""<p>版本名称</p>
        :rtype: str
        """
        return self._VersionName

    @VersionName.setter
    def VersionName(self, VersionName):
        self._VersionName = VersionName

    @property
    def VersionType(self):
        r"""<p>版本类型：DEFAULT / TEST / PROD</p>
        :rtype: str
        """
        return self._VersionType

    @VersionType.setter
    def VersionType(self, VersionType):
        self._VersionType = VersionType

    @property
    def Description(self):
        r"""<p>版本变更说明</p>
        :rtype: str
        """
        return self._Description

    @Description.setter
    def Description(self, Description):
        self._Description = Description

    @property
    def Model(self):
        r"""<p>模型标识</p>
        :rtype: str
        """
        return self._Model

    @Model.setter
    def Model(self, Model):
        self._Model = Model

    @property
    def Manifest(self):
        r"""<p>Manifest v2.0 精简 manifest 原文（JSON 字符串）</p>
        :rtype: str
        """
        return self._Manifest

    @Manifest.setter
    def Manifest(self, Manifest):
        self._Manifest = Manifest

    @property
    def Status(self):
        r"""<p>版本状态：DRAFT / ENABLED / DISABLED</p>
        :rtype: str
        """
        return self._Status

    @Status.setter
    def Status(self, Status):
        self._Status = Status

    @property
    def CreatedTime(self):
        r"""<p>创建时间</p>
        :rtype: str
        """
        return self._CreatedTime

    @CreatedTime.setter
    def CreatedTime(self, CreatedTime):
        self._CreatedTime = CreatedTime

    @property
    def ModifiedTime(self):
        r"""<p>更新时间</p>
        :rtype: str
        """
        return self._ModifiedTime

    @ModifiedTime.setter
    def ModifiedTime(self, ModifiedTime):
        self._ModifiedTime = ModifiedTime

    @property
    def SandboxTemplateId(self):
        r"""<p>绑定的沙箱模板 ID；未绑定时为空，创建会话沙箱使用系统默认模板。</p>
        :rtype: str
        """
        return self._SandboxTemplateId

    @SandboxTemplateId.setter
    def SandboxTemplateId(self, SandboxTemplateId):
        self._SandboxTemplateId = SandboxTemplateId

    @property
    def SessionCount(self):
        r"""<p>该版本累计承接的会话总数（历史累计值，只增不减）</p>
        :rtype: int
        """
        return self._SessionCount

    @SessionCount.setter
    def SessionCount(self, SessionCount):
        self._SessionCount = SessionCount

    @property
    def RequestId(self):
        r"""唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        self._VersionId = params.get("VersionId")
        self._AgentId = params.get("AgentId")
        self._VersionName = params.get("VersionName")
        self._VersionType = params.get("VersionType")
        self._Description = params.get("Description")
        self._Model = params.get("Model")
        self._Manifest = params.get("Manifest")
        self._Status = params.get("Status")
        self._CreatedTime = params.get("CreatedTime")
        self._ModifiedTime = params.get("ModifiedTime")
        self._SandboxTemplateId = params.get("SandboxTemplateId")
        self._SessionCount = params.get("SessionCount")
        self._RequestId = params.get("RequestId")


class DescribeBuiltinModelListRequest(AbstractModel):
    r"""DescribeBuiltinModelList请求参数结构体

    """

    def __init__(self):
        r"""
        :param _Offset: 偏移量，从 0 开始
        :type Offset: int
        :param _Limit: 返回数量，缺省为 20，最大 100
        :type Limit: int
        :param _Filters: 过滤条件数组，多个 Filter 之间为 AND 关系，同一 Filter 内多个 Values 为 OR 关系
        :type Filters: list of Filter
        :param _AccountId: OneID 企业账号 ID，可选。传入时拉取该账号对应企业的模型（要求当前主账号 UIN 已授权该账号），不传时使用服务配置的企业 ID
        :type AccountId: str
        """
        self._Offset = None
        self._Limit = None
        self._Filters = None
        self._AccountId = None

    @property
    def Offset(self):
        r"""偏移量，从 0 开始
        :rtype: int
        """
        return self._Offset

    @Offset.setter
    def Offset(self, Offset):
        self._Offset = Offset

    @property
    def Limit(self):
        r"""返回数量，缺省为 20，最大 100
        :rtype: int
        """
        return self._Limit

    @Limit.setter
    def Limit(self, Limit):
        self._Limit = Limit

    @property
    def Filters(self):
        r"""过滤条件数组，多个 Filter 之间为 AND 关系，同一 Filter 内多个 Values 为 OR 关系
        :rtype: list of Filter
        """
        return self._Filters

    @Filters.setter
    def Filters(self, Filters):
        self._Filters = Filters

    @property
    def AccountId(self):
        r"""OneID 企业账号 ID，可选。传入时拉取该账号对应企业的模型（要求当前主账号 UIN 已授权该账号），不传时使用服务配置的企业 ID
        :rtype: str
        """
        return self._AccountId

    @AccountId.setter
    def AccountId(self, AccountId):
        self._AccountId = AccountId


    def _deserialize(self, params):
        self._Offset = params.get("Offset")
        self._Limit = params.get("Limit")
        if params.get("Filters") is not None:
            self._Filters = []
            for item in params.get("Filters"):
                obj = Filter()
                obj._deserialize(item)
                self._Filters.append(obj)
        self._AccountId = params.get("AccountId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeBuiltinModelListResponse(AbstractModel):
    r"""DescribeBuiltinModelList返回参数结构体

    """

    def __init__(self):
        r"""
        :param _TotalCount: 总数
        :type TotalCount: int
        :param _BuiltinModelSet: 内置模型列表（分页后）
        :type BuiltinModelSet: list of BuiltinModel
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._TotalCount = None
        self._BuiltinModelSet = None
        self._RequestId = None

    @property
    def TotalCount(self):
        r"""总数
        :rtype: int
        """
        return self._TotalCount

    @TotalCount.setter
    def TotalCount(self, TotalCount):
        self._TotalCount = TotalCount

    @property
    def BuiltinModelSet(self):
        r"""内置模型列表（分页后）
        :rtype: list of BuiltinModel
        """
        return self._BuiltinModelSet

    @BuiltinModelSet.setter
    def BuiltinModelSet(self, BuiltinModelSet):
        self._BuiltinModelSet = BuiltinModelSet

    @property
    def RequestId(self):
        r"""唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        self._TotalCount = params.get("TotalCount")
        if params.get("BuiltinModelSet") is not None:
            self._BuiltinModelSet = []
            for item in params.get("BuiltinModelSet"):
                obj = BuiltinModel()
                obj._deserialize(item)
                self._BuiltinModelSet.append(obj)
        self._RequestId = params.get("RequestId")


class DescribeConnectorListRequest(AbstractModel):
    r"""DescribeConnectorList请求参数结构体

    """

    def __init__(self):
        r"""
        :param _Filters: 过滤条件数组，多个 Filter 之间为 AND 关系。支持 Name：Name（名称模糊匹配）/ Status（ACTIVE / DISABLED）/ Source（ENTERPRISE_AGENT / ASSISTANT）
        :type Filters: list of Filter
        :param _PageNumber: 已废弃：服务端不再读取，请使用 Offset/Limit。字段保留仅为过渡兼容，后续下线
        :type PageNumber: int
        :param _PageSize: 已废弃：服务端不再读取，请使用 Offset/Limit。字段保留仅为过渡兼容，后续下线
        :type PageSize: int
        :param _Offset: 偏移量，0 基准，缺省 0（标准 CAPI 分页参数）
        :type Offset: int
        :param _Limit: 每页数量，取值 1-100，缺省 20（标准 CAPI 分页参数）
        :type Limit: int
        """
        self._Filters = None
        self._PageNumber = None
        self._PageSize = None
        self._Offset = None
        self._Limit = None

    @property
    def Filters(self):
        r"""过滤条件数组，多个 Filter 之间为 AND 关系。支持 Name：Name（名称模糊匹配）/ Status（ACTIVE / DISABLED）/ Source（ENTERPRISE_AGENT / ASSISTANT）
        :rtype: list of Filter
        """
        return self._Filters

    @Filters.setter
    def Filters(self, Filters):
        self._Filters = Filters

    @property
    def PageNumber(self):
        r"""已废弃：服务端不再读取，请使用 Offset/Limit。字段保留仅为过渡兼容，后续下线
        :rtype: int
        """
        return self._PageNumber

    @PageNumber.setter
    def PageNumber(self, PageNumber):
        self._PageNumber = PageNumber

    @property
    def PageSize(self):
        r"""已废弃：服务端不再读取，请使用 Offset/Limit。字段保留仅为过渡兼容，后续下线
        :rtype: int
        """
        return self._PageSize

    @PageSize.setter
    def PageSize(self, PageSize):
        self._PageSize = PageSize

    @property
    def Offset(self):
        r"""偏移量，0 基准，缺省 0（标准 CAPI 分页参数）
        :rtype: int
        """
        return self._Offset

    @Offset.setter
    def Offset(self, Offset):
        self._Offset = Offset

    @property
    def Limit(self):
        r"""每页数量，取值 1-100，缺省 20（标准 CAPI 分页参数）
        :rtype: int
        """
        return self._Limit

    @Limit.setter
    def Limit(self, Limit):
        self._Limit = Limit


    def _deserialize(self, params):
        if params.get("Filters") is not None:
            self._Filters = []
            for item in params.get("Filters"):
                obj = Filter()
                obj._deserialize(item)
                self._Filters.append(obj)
        self._PageNumber = params.get("PageNumber")
        self._PageSize = params.get("PageSize")
        self._Offset = params.get("Offset")
        self._Limit = params.get("Limit")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeConnectorListResponse(AbstractModel):
    r"""DescribeConnectorList返回参数结构体

    """

    def __init__(self):
        r"""
        :param _TotalCount: 符合条件的连接器总数
        :type TotalCount: int
        :param _ConnectorSet: 连接器列表（分页后）；连接器挂调用方主账号 UIN 下，不挂 OneID 企业
        :type ConnectorSet: list of ConnectorInfo
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._TotalCount = None
        self._ConnectorSet = None
        self._RequestId = None

    @property
    def TotalCount(self):
        r"""符合条件的连接器总数
        :rtype: int
        """
        return self._TotalCount

    @TotalCount.setter
    def TotalCount(self, TotalCount):
        self._TotalCount = TotalCount

    @property
    def ConnectorSet(self):
        r"""连接器列表（分页后）；连接器挂调用方主账号 UIN 下，不挂 OneID 企业
        :rtype: list of ConnectorInfo
        """
        return self._ConnectorSet

    @ConnectorSet.setter
    def ConnectorSet(self, ConnectorSet):
        self._ConnectorSet = ConnectorSet

    @property
    def RequestId(self):
        r"""唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        self._TotalCount = params.get("TotalCount")
        if params.get("ConnectorSet") is not None:
            self._ConnectorSet = []
            for item in params.get("ConnectorSet"):
                obj = ConnectorInfo()
                obj._deserialize(item)
                self._ConnectorSet.append(obj)
        self._RequestId = params.get("RequestId")


class DescribeExpertListRequest(AbstractModel):
    r"""DescribeExpertList请求参数结构体

    """

    def __init__(self):
        r"""
        :param _Source: <p>专家来源，必填：BUILTIN（内置）/ CUSTOM（自建）</p>
        :type Source: str
        :param _Filters: <p>标准过滤条件：ExpertId（精确，多值 OR，携带即按 ID 批量查询，忽略分页）/ Keyword（模糊）/ PublishStatus（DRAFT、PUBLISHED、ALL，仅 CUSTOM）/ ExpertType（AGENT 普通专家、TEAM 专家团）。ExpertType 只允许一个过滤条件且 Values 必须仅含一个值，不传则不增加形态过滤；可与 ExpertId 组合取交集，分页总数 TotalCount 为过滤后的匹配数。专家选择列表建议传 {&quot;Name&quot;:&quot;ExpertType&quot;,&quot;Values&quot;:[&quot;AGENT&quot;]}。CAPI 的 CUSTOM 目录仅有普通专家，按 TEAM 过滤返回空集。</p>
        :type Filters: list of Filter
        :param _Offset: <p>偏移量，从 0 开始，默认 0（按 ID 批量查询时忽略）</p>
        :type Offset: int
        :param _Limit: <p>每页数量，默认 20，最大 200（按 ID 批量查询时忽略）</p>
        :type Limit: int
        """
        self._Source = None
        self._Filters = None
        self._Offset = None
        self._Limit = None

    @property
    def Source(self):
        r"""<p>专家来源，必填：BUILTIN（内置）/ CUSTOM（自建）</p>
        :rtype: str
        """
        return self._Source

    @Source.setter
    def Source(self, Source):
        self._Source = Source

    @property
    def Filters(self):
        r"""<p>标准过滤条件：ExpertId（精确，多值 OR，携带即按 ID 批量查询，忽略分页）/ Keyword（模糊）/ PublishStatus（DRAFT、PUBLISHED、ALL，仅 CUSTOM）/ ExpertType（AGENT 普通专家、TEAM 专家团）。ExpertType 只允许一个过滤条件且 Values 必须仅含一个值，不传则不增加形态过滤；可与 ExpertId 组合取交集，分页总数 TotalCount 为过滤后的匹配数。专家选择列表建议传 {&quot;Name&quot;:&quot;ExpertType&quot;,&quot;Values&quot;:[&quot;AGENT&quot;]}。CAPI 的 CUSTOM 目录仅有普通专家，按 TEAM 过滤返回空集。</p>
        :rtype: list of Filter
        """
        return self._Filters

    @Filters.setter
    def Filters(self, Filters):
        self._Filters = Filters

    @property
    def Offset(self):
        r"""<p>偏移量，从 0 开始，默认 0（按 ID 批量查询时忽略）</p>
        :rtype: int
        """
        return self._Offset

    @Offset.setter
    def Offset(self, Offset):
        self._Offset = Offset

    @property
    def Limit(self):
        r"""<p>每页数量，默认 20，最大 200（按 ID 批量查询时忽略）</p>
        :rtype: int
        """
        return self._Limit

    @Limit.setter
    def Limit(self, Limit):
        self._Limit = Limit


    def _deserialize(self, params):
        self._Source = params.get("Source")
        if params.get("Filters") is not None:
            self._Filters = []
            for item in params.get("Filters"):
                obj = Filter()
                obj._deserialize(item)
                self._Filters.append(obj)
        self._Offset = params.get("Offset")
        self._Limit = params.get("Limit")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeExpertListResponse(AbstractModel):
    r"""DescribeExpertList返回参数结构体

    """

    def __init__(self):
        r"""
        :param _TotalCount: <p>符合条件的专家总数（按 ID 批量时为实际命中数）</p>
        :type TotalCount: int
        :param _ExpertSet: <p>专家列表</p>
        :type ExpertSet: list of ExpertItem
        :param _Counts: <p>全局计数</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Counts: :class:`tencentcloud.workbuddyenterprise.v20260709.models.ExpertCounts`
        :param _MaxBindings: <p>Agent 可绑定的专家数量上限，当前默认值为 5。</p>
        :type MaxBindings: int
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._TotalCount = None
        self._ExpertSet = None
        self._Counts = None
        self._MaxBindings = None
        self._RequestId = None

    @property
    def TotalCount(self):
        r"""<p>符合条件的专家总数（按 ID 批量时为实际命中数）</p>
        :rtype: int
        """
        return self._TotalCount

    @TotalCount.setter
    def TotalCount(self, TotalCount):
        self._TotalCount = TotalCount

    @property
    def ExpertSet(self):
        r"""<p>专家列表</p>
        :rtype: list of ExpertItem
        """
        return self._ExpertSet

    @ExpertSet.setter
    def ExpertSet(self, ExpertSet):
        self._ExpertSet = ExpertSet

    @property
    def Counts(self):
        r"""<p>全局计数</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: :class:`tencentcloud.workbuddyenterprise.v20260709.models.ExpertCounts`
        """
        return self._Counts

    @Counts.setter
    def Counts(self, Counts):
        self._Counts = Counts

    @property
    def MaxBindings(self):
        r"""<p>Agent 可绑定的专家数量上限，当前默认值为 5。</p>
        :rtype: int
        """
        return self._MaxBindings

    @MaxBindings.setter
    def MaxBindings(self, MaxBindings):
        self._MaxBindings = MaxBindings

    @property
    def RequestId(self):
        r"""唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        self._TotalCount = params.get("TotalCount")
        if params.get("ExpertSet") is not None:
            self._ExpertSet = []
            for item in params.get("ExpertSet"):
                obj = ExpertItem()
                obj._deserialize(item)
                self._ExpertSet.append(obj)
        if params.get("Counts") is not None:
            self._Counts = ExpertCounts()
            self._Counts._deserialize(params.get("Counts"))
        self._MaxBindings = params.get("MaxBindings")
        self._RequestId = params.get("RequestId")


class DescribeExternalAgentListRequest(AbstractModel):
    r"""DescribeExternalAgentList请求参数结构体

    """

    def __init__(self):
        r"""
        :param _AgentId: Agent 业务 ID（必填：绑定状态的归属主体）
        :type AgentId: str
        :param _Filters: 标准过滤条件，支持的 Name：Bound（BOUND=仅已绑定 / UNBOUND=仅未绑定 / ALL=全部，缺省 ALL）
        :type Filters: list of Filter
        :param _Offset: 偏移量，从 0 开始，默认 0
        :type Offset: int
        :param _Limit: 每页数量，默认 20，最大 200
        :type Limit: int
        :param _DescribeExternalAgentList: 外部 Agent 列表查询关键字
        :type DescribeExternalAgentList: str
        :param _VersionId: 版本 ID
        :type VersionId: str
        """
        self._AgentId = None
        self._Filters = None
        self._Offset = None
        self._Limit = None
        self._DescribeExternalAgentList = None
        self._VersionId = None

    @property
    def AgentId(self):
        r"""Agent 业务 ID（必填：绑定状态的归属主体）
        :rtype: str
        """
        return self._AgentId

    @AgentId.setter
    def AgentId(self, AgentId):
        self._AgentId = AgentId

    @property
    def Filters(self):
        r"""标准过滤条件，支持的 Name：Bound（BOUND=仅已绑定 / UNBOUND=仅未绑定 / ALL=全部，缺省 ALL）
        :rtype: list of Filter
        """
        return self._Filters

    @Filters.setter
    def Filters(self, Filters):
        self._Filters = Filters

    @property
    def Offset(self):
        r"""偏移量，从 0 开始，默认 0
        :rtype: int
        """
        return self._Offset

    @Offset.setter
    def Offset(self, Offset):
        self._Offset = Offset

    @property
    def Limit(self):
        r"""每页数量，默认 20，最大 200
        :rtype: int
        """
        return self._Limit

    @Limit.setter
    def Limit(self, Limit):
        self._Limit = Limit

    @property
    def DescribeExternalAgentList(self):
        r"""外部 Agent 列表查询关键字
        :rtype: str
        """
        return self._DescribeExternalAgentList

    @DescribeExternalAgentList.setter
    def DescribeExternalAgentList(self, DescribeExternalAgentList):
        self._DescribeExternalAgentList = DescribeExternalAgentList

    @property
    def VersionId(self):
        r"""版本 ID
        :rtype: str
        """
        return self._VersionId

    @VersionId.setter
    def VersionId(self, VersionId):
        self._VersionId = VersionId


    def _deserialize(self, params):
        self._AgentId = params.get("AgentId")
        if params.get("Filters") is not None:
            self._Filters = []
            for item in params.get("Filters"):
                obj = Filter()
                obj._deserialize(item)
                self._Filters.append(obj)
        self._Offset = params.get("Offset")
        self._Limit = params.get("Limit")
        self._DescribeExternalAgentList = params.get("DescribeExternalAgentList")
        self._VersionId = params.get("VersionId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeExternalAgentListResponse(AbstractModel):
    r"""DescribeExternalAgentList返回参数结构体

    """

    def __init__(self):
        r"""
        :param _TotalCount: 符合条件的外部 Agent 总数
        :type TotalCount: int
        :param _ExternalAgentSet: 外部 Agent 集合（可见卡片全集 ∪ URL 直连型存量 binding 的合并视图）
        :type ExternalAgentSet: list of ExternalAgentInfo
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._TotalCount = None
        self._ExternalAgentSet = None
        self._RequestId = None

    @property
    def TotalCount(self):
        r"""符合条件的外部 Agent 总数
        :rtype: int
        """
        return self._TotalCount

    @TotalCount.setter
    def TotalCount(self, TotalCount):
        self._TotalCount = TotalCount

    @property
    def ExternalAgentSet(self):
        r"""外部 Agent 集合（可见卡片全集 ∪ URL 直连型存量 binding 的合并视图）
        :rtype: list of ExternalAgentInfo
        """
        return self._ExternalAgentSet

    @ExternalAgentSet.setter
    def ExternalAgentSet(self, ExternalAgentSet):
        self._ExternalAgentSet = ExternalAgentSet

    @property
    def RequestId(self):
        r"""唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        self._TotalCount = params.get("TotalCount")
        if params.get("ExternalAgentSet") is not None:
            self._ExternalAgentSet = []
            for item in params.get("ExternalAgentSet"):
                obj = ExternalAgentInfo()
                obj._deserialize(item)
                self._ExternalAgentSet.append(obj)
        self._RequestId = params.get("RequestId")


class DescribeExternalAgentRequest(AbstractModel):
    r"""DescribeExternalAgent请求参数结构体

    """

    def __init__(self):
        r"""
        :param _AgentId: <p>TMA managed agent 业务 ID（CloudAgentID）</p>
        :type AgentId: str
        :param _A2AAgentId: <p>已绑定的外部 A2A agent ID</p>
        :type A2AAgentId: str
        """
        self._AgentId = None
        self._A2AAgentId = None

    @property
    def AgentId(self):
        r"""<p>TMA managed agent 业务 ID（CloudAgentID）</p>
        :rtype: str
        """
        return self._AgentId

    @AgentId.setter
    def AgentId(self, AgentId):
        self._AgentId = AgentId

    @property
    def A2AAgentId(self):
        r"""<p>已绑定的外部 A2A agent ID</p>
        :rtype: str
        """
        return self._A2AAgentId

    @A2AAgentId.setter
    def A2AAgentId(self, A2AAgentId):
        self._A2AAgentId = A2AAgentId


    def _deserialize(self, params):
        self._AgentId = params.get("AgentId")
        self._A2AAgentId = params.get("A2AAgentId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeExternalAgentResponse(AbstractModel):
    r"""DescribeExternalAgent返回参数结构体

    """

    def __init__(self):
        r"""
        :param _A2AAgentId: <p>外部 A2A agent ID</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type A2AAgentId: str
        :param _Name: <p>外部 Agent 名称</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Name: str
        :param _Description: <p>描述</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Description: str
        :param _Endpoint: <p>外部 A2A Server URL</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Endpoint: str
        :param _BindingId: <p>绑定记录 ID（已绑定时返回）</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type BindingId: str
        :param _Bound: <p>是否已绑定到当前 Agent</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Bound: bool
        :param _IconUrl: <p>头像地址（取自 provider card 的 iconUrl；为空时前端回落首字母头像）</p>
        :type IconUrl: str
        :param _A2AVersion: <p>外部 agent card 声明的版本号</p>
        :type A2AVersion: str
        :param _A2ASkillSet: <p>A2A card skills 集合</p>
        :type A2ASkillSet: list of A2ASkillItem
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._A2AAgentId = None
        self._Name = None
        self._Description = None
        self._Endpoint = None
        self._BindingId = None
        self._Bound = None
        self._IconUrl = None
        self._A2AVersion = None
        self._A2ASkillSet = None
        self._RequestId = None

    @property
    def A2AAgentId(self):
        r"""<p>外部 A2A agent ID</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._A2AAgentId

    @A2AAgentId.setter
    def A2AAgentId(self, A2AAgentId):
        self._A2AAgentId = A2AAgentId

    @property
    def Name(self):
        r"""<p>外部 Agent 名称</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Name

    @Name.setter
    def Name(self, Name):
        self._Name = Name

    @property
    def Description(self):
        r"""<p>描述</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Description

    @Description.setter
    def Description(self, Description):
        self._Description = Description

    @property
    def Endpoint(self):
        r"""<p>外部 A2A Server URL</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Endpoint

    @Endpoint.setter
    def Endpoint(self, Endpoint):
        self._Endpoint = Endpoint

    @property
    def BindingId(self):
        r"""<p>绑定记录 ID（已绑定时返回）</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._BindingId

    @BindingId.setter
    def BindingId(self, BindingId):
        self._BindingId = BindingId

    @property
    def Bound(self):
        r"""<p>是否已绑定到当前 Agent</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: bool
        """
        return self._Bound

    @Bound.setter
    def Bound(self, Bound):
        self._Bound = Bound

    @property
    def IconUrl(self):
        r"""<p>头像地址（取自 provider card 的 iconUrl；为空时前端回落首字母头像）</p>
        :rtype: str
        """
        return self._IconUrl

    @IconUrl.setter
    def IconUrl(self, IconUrl):
        self._IconUrl = IconUrl

    @property
    def A2AVersion(self):
        r"""<p>外部 agent card 声明的版本号</p>
        :rtype: str
        """
        return self._A2AVersion

    @A2AVersion.setter
    def A2AVersion(self, A2AVersion):
        self._A2AVersion = A2AVersion

    @property
    def A2ASkillSet(self):
        r"""<p>A2A card skills 集合</p>
        :rtype: list of A2ASkillItem
        """
        return self._A2ASkillSet

    @A2ASkillSet.setter
    def A2ASkillSet(self, A2ASkillSet):
        self._A2ASkillSet = A2ASkillSet

    @property
    def RequestId(self):
        r"""唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        self._A2AAgentId = params.get("A2AAgentId")
        self._Name = params.get("Name")
        self._Description = params.get("Description")
        self._Endpoint = params.get("Endpoint")
        self._BindingId = params.get("BindingId")
        self._Bound = params.get("Bound")
        self._IconUrl = params.get("IconUrl")
        self._A2AVersion = params.get("A2AVersion")
        if params.get("A2ASkillSet") is not None:
            self._A2ASkillSet = []
            for item in params.get("A2ASkillSet"):
                obj = A2ASkillItem()
                obj._deserialize(item)
                self._A2ASkillSet.append(obj)
        self._RequestId = params.get("RequestId")


class DescribeMemoryEvolutionReviewListRequest(AbstractModel):
    r"""DescribeMemoryEvolutionReviewList请求参数结构体

    """

    def __init__(self):
        r"""
        :param _Filters: 过滤条件数组，多个 Filter 之间为 AND，同一 Filter 内多个 Values 为 OR。支持的 Name：Status（可多值，取值同整体状态，不传返回所有状态）、AgentId、EvolutionId
        :type Filters: list of Filter
        :param _Offset: 偏移量，从 0 开始，缺省 0
        :type Offset: int
        :param _Limit: 返回数量，缺省 20，最大 100
        :type Limit: int
        """
        self._Filters = None
        self._Offset = None
        self._Limit = None

    @property
    def Filters(self):
        r"""过滤条件数组，多个 Filter 之间为 AND，同一 Filter 内多个 Values 为 OR。支持的 Name：Status（可多值，取值同整体状态，不传返回所有状态）、AgentId、EvolutionId
        :rtype: list of Filter
        """
        return self._Filters

    @Filters.setter
    def Filters(self, Filters):
        self._Filters = Filters

    @property
    def Offset(self):
        r"""偏移量，从 0 开始，缺省 0
        :rtype: int
        """
        return self._Offset

    @Offset.setter
    def Offset(self, Offset):
        self._Offset = Offset

    @property
    def Limit(self):
        r"""返回数量，缺省 20，最大 100
        :rtype: int
        """
        return self._Limit

    @Limit.setter
    def Limit(self, Limit):
        self._Limit = Limit


    def _deserialize(self, params):
        if params.get("Filters") is not None:
            self._Filters = []
            for item in params.get("Filters"):
                obj = Filter()
                obj._deserialize(item)
                self._Filters.append(obj)
        self._Offset = params.get("Offset")
        self._Limit = params.get("Limit")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeMemoryEvolutionReviewListResponse(AbstractModel):
    r"""DescribeMemoryEvolutionReviewList返回参数结构体

    """

    def __init__(self):
        r"""
        :param _TotalCount: 满足过滤条件的总数
        :type TotalCount: int
        :param _ExpiringSoonCount: 待审中 48 小时内到期的数量
        :type ExpiringSoonCount: int
        :param _ReviewSet: 待办列表（分页后），最近创建的在前；空为 []
        :type ReviewSet: list of MemoryEvolutionTodo
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._TotalCount = None
        self._ExpiringSoonCount = None
        self._ReviewSet = None
        self._RequestId = None

    @property
    def TotalCount(self):
        r"""满足过滤条件的总数
        :rtype: int
        """
        return self._TotalCount

    @TotalCount.setter
    def TotalCount(self, TotalCount):
        self._TotalCount = TotalCount

    @property
    def ExpiringSoonCount(self):
        r"""待审中 48 小时内到期的数量
        :rtype: int
        """
        return self._ExpiringSoonCount

    @ExpiringSoonCount.setter
    def ExpiringSoonCount(self, ExpiringSoonCount):
        self._ExpiringSoonCount = ExpiringSoonCount

    @property
    def ReviewSet(self):
        r"""待办列表（分页后），最近创建的在前；空为 []
        :rtype: list of MemoryEvolutionTodo
        """
        return self._ReviewSet

    @ReviewSet.setter
    def ReviewSet(self, ReviewSet):
        self._ReviewSet = ReviewSet

    @property
    def RequestId(self):
        r"""唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        self._TotalCount = params.get("TotalCount")
        self._ExpiringSoonCount = params.get("ExpiringSoonCount")
        if params.get("ReviewSet") is not None:
            self._ReviewSet = []
            for item in params.get("ReviewSet"):
                obj = MemoryEvolutionTodo()
                obj._deserialize(item)
                self._ReviewSet.append(obj)
        self._RequestId = params.get("RequestId")


class DescribeMessageEventListRequest(AbstractModel):
    r"""DescribeMessageEventList请求参数结构体

    """

    def __init__(self):
        r"""
        :param _SessionId: <p>Session ID</p>
        :type SessionId: str
        :param _AgentId: <p>Agent ID</p>
        :type AgentId: str
        :param _Offset: <p>偏移量</p>
        :type Offset: int
        :param _Limit: <p>返回数量，默认 100，最大 100</p>
        :type Limit: int
        :param _Filters: <p>过滤条件数组，多个 Filter 之间为 AND 关系，同一 Filter 内多个 Values 为 OR 关系</p>
        :type Filters: list of Filter
        :param _SubAgentId: 
        :type SubAgentId: str
        """
        self._SessionId = None
        self._AgentId = None
        self._Offset = None
        self._Limit = None
        self._Filters = None
        self._SubAgentId = None

    @property
    def SessionId(self):
        r"""<p>Session ID</p>
        :rtype: str
        """
        return self._SessionId

    @SessionId.setter
    def SessionId(self, SessionId):
        self._SessionId = SessionId

    @property
    def AgentId(self):
        r"""<p>Agent ID</p>
        :rtype: str
        """
        return self._AgentId

    @AgentId.setter
    def AgentId(self, AgentId):
        self._AgentId = AgentId

    @property
    def Offset(self):
        r"""<p>偏移量</p>
        :rtype: int
        """
        return self._Offset

    @Offset.setter
    def Offset(self, Offset):
        self._Offset = Offset

    @property
    def Limit(self):
        r"""<p>返回数量，默认 100，最大 100</p>
        :rtype: int
        """
        return self._Limit

    @Limit.setter
    def Limit(self, Limit):
        self._Limit = Limit

    @property
    def Filters(self):
        r"""<p>过滤条件数组，多个 Filter 之间为 AND 关系，同一 Filter 内多个 Values 为 OR 关系</p>
        :rtype: list of Filter
        """
        return self._Filters

    @Filters.setter
    def Filters(self, Filters):
        self._Filters = Filters

    @property
    def SubAgentId(self):
        r"""
        :rtype: str
        """
        return self._SubAgentId

    @SubAgentId.setter
    def SubAgentId(self, SubAgentId):
        self._SubAgentId = SubAgentId


    def _deserialize(self, params):
        self._SessionId = params.get("SessionId")
        self._AgentId = params.get("AgentId")
        self._Offset = params.get("Offset")
        self._Limit = params.get("Limit")
        if params.get("Filters") is not None:
            self._Filters = []
            for item in params.get("Filters"):
                obj = Filter()
                obj._deserialize(item)
                self._Filters.append(obj)
        self._SubAgentId = params.get("SubAgentId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeMessageEventListResponse(AbstractModel):
    r"""DescribeMessageEventList返回参数结构体

    """

    def __init__(self):
        r"""
        :param _MessageEventSet: <p>消息事件列表</p>
        :type MessageEventSet: list of MessageEvent
        :param _TotalCount: <p>符合过滤条件的事件总数</p>
        :type TotalCount: int
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._MessageEventSet = None
        self._TotalCount = None
        self._RequestId = None

    @property
    def MessageEventSet(self):
        r"""<p>消息事件列表</p>
        :rtype: list of MessageEvent
        """
        return self._MessageEventSet

    @MessageEventSet.setter
    def MessageEventSet(self, MessageEventSet):
        self._MessageEventSet = MessageEventSet

    @property
    def TotalCount(self):
        r"""<p>符合过滤条件的事件总数</p>
        :rtype: int
        """
        return self._TotalCount

    @TotalCount.setter
    def TotalCount(self, TotalCount):
        self._TotalCount = TotalCount

    @property
    def RequestId(self):
        r"""唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        if params.get("MessageEventSet") is not None:
            self._MessageEventSet = []
            for item in params.get("MessageEventSet"):
                obj = MessageEvent()
                obj._deserialize(item)
                self._MessageEventSet.append(obj)
        self._TotalCount = params.get("TotalCount")
        self._RequestId = params.get("RequestId")


class DescribeScheduledTaskListRequest(AbstractModel):
    r"""DescribeScheduledTaskList请求参数结构体

    """

    def __init__(self):
        r"""
        :param _Offset: <p>偏移量，从 0 开始</p>
        :type Offset: int
        :param _Limit: <p>返回数量，缺省为 20，最大 100</p>
        :type Limit: int
        :param _Filters: <p>过滤条件数组，多个 Filter 之间为 AND 关系，同一 Filter 内多个 Values 为 OR 关系。支持的 Filter.Name：TaskName（模糊）、Status（精确 0/1）、AgentId（精确）</p>
        :type Filters: list of Filter
        """
        self._Offset = None
        self._Limit = None
        self._Filters = None

    @property
    def Offset(self):
        r"""<p>偏移量，从 0 开始</p>
        :rtype: int
        """
        return self._Offset

    @Offset.setter
    def Offset(self, Offset):
        self._Offset = Offset

    @property
    def Limit(self):
        r"""<p>返回数量，缺省为 20，最大 100</p>
        :rtype: int
        """
        return self._Limit

    @Limit.setter
    def Limit(self, Limit):
        self._Limit = Limit

    @property
    def Filters(self):
        r"""<p>过滤条件数组，多个 Filter 之间为 AND 关系，同一 Filter 内多个 Values 为 OR 关系。支持的 Filter.Name：TaskName（模糊）、Status（精确 0/1）、AgentId（精确）</p>
        :rtype: list of Filter
        """
        return self._Filters

    @Filters.setter
    def Filters(self, Filters):
        self._Filters = Filters


    def _deserialize(self, params):
        self._Offset = params.get("Offset")
        self._Limit = params.get("Limit")
        if params.get("Filters") is not None:
            self._Filters = []
            for item in params.get("Filters"):
                obj = Filter()
                obj._deserialize(item)
                self._Filters.append(obj)
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeScheduledTaskListResponse(AbstractModel):
    r"""DescribeScheduledTaskList返回参数结构体

    """

    def __init__(self):
        r"""
        :param _TotalCount: <p>总数</p>
        :type TotalCount: int
        :param _ScheduledTaskSet: <p>任务列表（分页后）</p>
        :type ScheduledTaskSet: list of ScheduledTaskSummary
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._TotalCount = None
        self._ScheduledTaskSet = None
        self._RequestId = None

    @property
    def TotalCount(self):
        r"""<p>总数</p>
        :rtype: int
        """
        return self._TotalCount

    @TotalCount.setter
    def TotalCount(self, TotalCount):
        self._TotalCount = TotalCount

    @property
    def ScheduledTaskSet(self):
        r"""<p>任务列表（分页后）</p>
        :rtype: list of ScheduledTaskSummary
        """
        return self._ScheduledTaskSet

    @ScheduledTaskSet.setter
    def ScheduledTaskSet(self, ScheduledTaskSet):
        self._ScheduledTaskSet = ScheduledTaskSet

    @property
    def RequestId(self):
        r"""唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        self._TotalCount = params.get("TotalCount")
        if params.get("ScheduledTaskSet") is not None:
            self._ScheduledTaskSet = []
            for item in params.get("ScheduledTaskSet"):
                obj = ScheduledTaskSummary()
                obj._deserialize(item)
                self._ScheduledTaskSet.append(obj)
        self._RequestId = params.get("RequestId")


class DescribeScheduledTaskLogListRequest(AbstractModel):
    r"""DescribeScheduledTaskLogList请求参数结构体

    """

    def __init__(self):
        r"""
        :param _TaskId: <p>任务 ID</p>
        :type TaskId: str
        :param _Offset: <p>偏移量，从 0 开始</p>
        :type Offset: int
        :param _Limit: <p>返回数量，缺省为 20，最大 100</p>
        :type Limit: int
        :param _WithStats: <p>是否返回聚合统计（Stats）</p>
        :type WithStats: bool
        :param _Filters: <p>过滤条件数组，多个 Filter 之间为 AND 关系，同一 Filter 内多个 Values 为 OR 关系</p>
        :type Filters: list of Filter
        """
        self._TaskId = None
        self._Offset = None
        self._Limit = None
        self._WithStats = None
        self._Filters = None

    @property
    def TaskId(self):
        r"""<p>任务 ID</p>
        :rtype: str
        """
        return self._TaskId

    @TaskId.setter
    def TaskId(self, TaskId):
        self._TaskId = TaskId

    @property
    def Offset(self):
        r"""<p>偏移量，从 0 开始</p>
        :rtype: int
        """
        return self._Offset

    @Offset.setter
    def Offset(self, Offset):
        self._Offset = Offset

    @property
    def Limit(self):
        r"""<p>返回数量，缺省为 20，最大 100</p>
        :rtype: int
        """
        return self._Limit

    @Limit.setter
    def Limit(self, Limit):
        self._Limit = Limit

    @property
    def WithStats(self):
        r"""<p>是否返回聚合统计（Stats）</p>
        :rtype: bool
        """
        return self._WithStats

    @WithStats.setter
    def WithStats(self, WithStats):
        self._WithStats = WithStats

    @property
    def Filters(self):
        r"""<p>过滤条件数组，多个 Filter 之间为 AND 关系，同一 Filter 内多个 Values 为 OR 关系</p>
        :rtype: list of Filter
        """
        return self._Filters

    @Filters.setter
    def Filters(self, Filters):
        self._Filters = Filters


    def _deserialize(self, params):
        self._TaskId = params.get("TaskId")
        self._Offset = params.get("Offset")
        self._Limit = params.get("Limit")
        self._WithStats = params.get("WithStats")
        if params.get("Filters") is not None:
            self._Filters = []
            for item in params.get("Filters"):
                obj = Filter()
                obj._deserialize(item)
                self._Filters.append(obj)
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeScheduledTaskLogListResponse(AbstractModel):
    r"""DescribeScheduledTaskLogList返回参数结构体

    """

    def __init__(self):
        r"""
        :param _TotalCount: <p>总数</p>
        :type TotalCount: int
        :param _ScheduledTaskLogSet: <p>执行日志列表（分页后）</p>
        :type ScheduledTaskLogSet: list of ScheduledTaskLogSummary
        :param _Stats: <p>聚合统计（WithStats=true 时返回）</p>
        :type Stats: :class:`tencentcloud.workbuddyenterprise.v20260709.models.ScheduledTaskLogStats`
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._TotalCount = None
        self._ScheduledTaskLogSet = None
        self._Stats = None
        self._RequestId = None

    @property
    def TotalCount(self):
        r"""<p>总数</p>
        :rtype: int
        """
        return self._TotalCount

    @TotalCount.setter
    def TotalCount(self, TotalCount):
        self._TotalCount = TotalCount

    @property
    def ScheduledTaskLogSet(self):
        r"""<p>执行日志列表（分页后）</p>
        :rtype: list of ScheduledTaskLogSummary
        """
        return self._ScheduledTaskLogSet

    @ScheduledTaskLogSet.setter
    def ScheduledTaskLogSet(self, ScheduledTaskLogSet):
        self._ScheduledTaskLogSet = ScheduledTaskLogSet

    @property
    def Stats(self):
        r"""<p>聚合统计（WithStats=true 时返回）</p>
        :rtype: :class:`tencentcloud.workbuddyenterprise.v20260709.models.ScheduledTaskLogStats`
        """
        return self._Stats

    @Stats.setter
    def Stats(self, Stats):
        self._Stats = Stats

    @property
    def RequestId(self):
        r"""唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        self._TotalCount = params.get("TotalCount")
        if params.get("ScheduledTaskLogSet") is not None:
            self._ScheduledTaskLogSet = []
            for item in params.get("ScheduledTaskLogSet"):
                obj = ScheduledTaskLogSummary()
                obj._deserialize(item)
                self._ScheduledTaskLogSet.append(obj)
        if params.get("Stats") is not None:
            self._Stats = ScheduledTaskLogStats()
            self._Stats._deserialize(params.get("Stats"))
        self._RequestId = params.get("RequestId")


class DescribeScheduledTaskLogRequest(AbstractModel):
    r"""DescribeScheduledTaskLog请求参数结构体

    """

    def __init__(self):
        r"""
        :param _TaskId: <p>任务 ID</p>
        :type TaskId: str
        :param _LogId: <p>执行日志 ID</p>
        :type LogId: str
        """
        self._TaskId = None
        self._LogId = None

    @property
    def TaskId(self):
        r"""<p>任务 ID</p>
        :rtype: str
        """
        return self._TaskId

    @TaskId.setter
    def TaskId(self, TaskId):
        self._TaskId = TaskId

    @property
    def LogId(self):
        r"""<p>执行日志 ID</p>
        :rtype: str
        """
        return self._LogId

    @LogId.setter
    def LogId(self, LogId):
        self._LogId = LogId


    def _deserialize(self, params):
        self._TaskId = params.get("TaskId")
        self._LogId = params.get("LogId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeScheduledTaskLogResponse(AbstractModel):
    r"""DescribeScheduledTaskLog返回参数结构体

    """

    def __init__(self):
        r"""
        :param _LogId: <p>执行日志 ID</p>
        :type LogId: str
        :param _TaskId: <p>任务 ID</p>
        :type TaskId: str
        :param _TaskKey: <p>任务唯一标识</p>
        :type TaskKey: str
        :param _SessionId: <p>关联会话 ID</p>
        :type SessionId: str
        :param _TriggerType: <p>触发类型：MANUAL（手动）/ CRON（定时）</p>
        :type TriggerType: str
        :param _Status: <p>执行状态</p>
        :type Status: str
        :param _Prompt: <p>本次执行 Prompt</p>
        :type Prompt: str
        :param _Result: <p>执行输出内容（完整结果；列表接口 DescribeScheduledTaskLogList 仅返回前 50 字符预览）</p>
        :type Result: str
        :param _StartTime: <p>开始时间</p>
        :type StartTime: str
        :param _EndTime: <p>结束时间</p>
        :type EndTime: str
        :param _DurationMs: <p>执行时长（毫秒）</p>
        :type DurationMs: int
        :param _DeliveryStatus: <p>投递状态</p>
        :type DeliveryStatus: str
        :param _DeliveryError: <p>投递错误信息</p>
        :type DeliveryError: str
        :param _CreatedTime: <p>创建时间</p>
        :type CreatedTime: str
        :param _ErrorMessage: <p>失败原因</p>
        :type ErrorMessage: str
        :param _SessionName: <p>会话名称（AgentOS 侧生成的 AI 标题 / 用户改名）；缺失时为空，调用方可兜底展示 SessionId 后缀</p>
        :type SessionName: str
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._LogId = None
        self._TaskId = None
        self._TaskKey = None
        self._SessionId = None
        self._TriggerType = None
        self._Status = None
        self._Prompt = None
        self._Result = None
        self._StartTime = None
        self._EndTime = None
        self._DurationMs = None
        self._DeliveryStatus = None
        self._DeliveryError = None
        self._CreatedTime = None
        self._ErrorMessage = None
        self._SessionName = None
        self._RequestId = None

    @property
    def LogId(self):
        r"""<p>执行日志 ID</p>
        :rtype: str
        """
        return self._LogId

    @LogId.setter
    def LogId(self, LogId):
        self._LogId = LogId

    @property
    def TaskId(self):
        r"""<p>任务 ID</p>
        :rtype: str
        """
        return self._TaskId

    @TaskId.setter
    def TaskId(self, TaskId):
        self._TaskId = TaskId

    @property
    def TaskKey(self):
        r"""<p>任务唯一标识</p>
        :rtype: str
        """
        return self._TaskKey

    @TaskKey.setter
    def TaskKey(self, TaskKey):
        self._TaskKey = TaskKey

    @property
    def SessionId(self):
        r"""<p>关联会话 ID</p>
        :rtype: str
        """
        return self._SessionId

    @SessionId.setter
    def SessionId(self, SessionId):
        self._SessionId = SessionId

    @property
    def TriggerType(self):
        r"""<p>触发类型：MANUAL（手动）/ CRON（定时）</p>
        :rtype: str
        """
        return self._TriggerType

    @TriggerType.setter
    def TriggerType(self, TriggerType):
        self._TriggerType = TriggerType

    @property
    def Status(self):
        r"""<p>执行状态</p>
        :rtype: str
        """
        return self._Status

    @Status.setter
    def Status(self, Status):
        self._Status = Status

    @property
    def Prompt(self):
        r"""<p>本次执行 Prompt</p>
        :rtype: str
        """
        return self._Prompt

    @Prompt.setter
    def Prompt(self, Prompt):
        self._Prompt = Prompt

    @property
    def Result(self):
        r"""<p>执行输出内容（完整结果；列表接口 DescribeScheduledTaskLogList 仅返回前 50 字符预览）</p>
        :rtype: str
        """
        return self._Result

    @Result.setter
    def Result(self, Result):
        self._Result = Result

    @property
    def StartTime(self):
        r"""<p>开始时间</p>
        :rtype: str
        """
        return self._StartTime

    @StartTime.setter
    def StartTime(self, StartTime):
        self._StartTime = StartTime

    @property
    def EndTime(self):
        r"""<p>结束时间</p>
        :rtype: str
        """
        return self._EndTime

    @EndTime.setter
    def EndTime(self, EndTime):
        self._EndTime = EndTime

    @property
    def DurationMs(self):
        r"""<p>执行时长（毫秒）</p>
        :rtype: int
        """
        return self._DurationMs

    @DurationMs.setter
    def DurationMs(self, DurationMs):
        self._DurationMs = DurationMs

    @property
    def DeliveryStatus(self):
        r"""<p>投递状态</p>
        :rtype: str
        """
        return self._DeliveryStatus

    @DeliveryStatus.setter
    def DeliveryStatus(self, DeliveryStatus):
        self._DeliveryStatus = DeliveryStatus

    @property
    def DeliveryError(self):
        r"""<p>投递错误信息</p>
        :rtype: str
        """
        return self._DeliveryError

    @DeliveryError.setter
    def DeliveryError(self, DeliveryError):
        self._DeliveryError = DeliveryError

    @property
    def CreatedTime(self):
        r"""<p>创建时间</p>
        :rtype: str
        """
        return self._CreatedTime

    @CreatedTime.setter
    def CreatedTime(self, CreatedTime):
        self._CreatedTime = CreatedTime

    @property
    def ErrorMessage(self):
        r"""<p>失败原因</p>
        :rtype: str
        """
        return self._ErrorMessage

    @ErrorMessage.setter
    def ErrorMessage(self, ErrorMessage):
        self._ErrorMessage = ErrorMessage

    @property
    def SessionName(self):
        r"""<p>会话名称（AgentOS 侧生成的 AI 标题 / 用户改名）；缺失时为空，调用方可兜底展示 SessionId 后缀</p>
        :rtype: str
        """
        return self._SessionName

    @SessionName.setter
    def SessionName(self, SessionName):
        self._SessionName = SessionName

    @property
    def RequestId(self):
        r"""唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        self._LogId = params.get("LogId")
        self._TaskId = params.get("TaskId")
        self._TaskKey = params.get("TaskKey")
        self._SessionId = params.get("SessionId")
        self._TriggerType = params.get("TriggerType")
        self._Status = params.get("Status")
        self._Prompt = params.get("Prompt")
        self._Result = params.get("Result")
        self._StartTime = params.get("StartTime")
        self._EndTime = params.get("EndTime")
        self._DurationMs = params.get("DurationMs")
        self._DeliveryStatus = params.get("DeliveryStatus")
        self._DeliveryError = params.get("DeliveryError")
        self._CreatedTime = params.get("CreatedTime")
        self._ErrorMessage = params.get("ErrorMessage")
        self._SessionName = params.get("SessionName")
        self._RequestId = params.get("RequestId")


class DescribeScheduledTaskRequest(AbstractModel):
    r"""DescribeScheduledTask请求参数结构体

    """

    def __init__(self):
        r"""
        :param _TaskId: <p>任务 ID</p>
        :type TaskId: str
        """
        self._TaskId = None

    @property
    def TaskId(self):
        r"""<p>任务 ID</p>
        :rtype: str
        """
        return self._TaskId

    @TaskId.setter
    def TaskId(self, TaskId):
        self._TaskId = TaskId


    def _deserialize(self, params):
        self._TaskId = params.get("TaskId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeScheduledTaskResponse(AbstractModel):
    r"""DescribeScheduledTask返回参数结构体

    """

    def __init__(self):
        r"""
        :param _TaskId: <p>任务 ID</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type TaskId: str
        :param _TaskKey: <p>任务唯一标识</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type TaskKey: str
        :param _TaskName: <p>任务名称</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type TaskName: str
        :param _Description: <p>任务描述</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Description: str
        :param _AgentId: <p>关联 Agent ID</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type AgentId: str
        :param _CronExpr: <p>Cron 表达式</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type CronExpr: str
        :param _Status: <p>任务状态：ACTIVE（启用）/ PAUSED（暂停）/ DISABLED（停用）</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Status: str
        :param _LastRunTime: <p>最近执行时间</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type LastRunTime: str
        :param _NextRunTime: <p>下次执行时间</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type NextRunTime: str
        :param _CreatedTime: <p>创建时间</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type CreatedTime: str
        :param _ModifiedTime: <p>更新时间</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type ModifiedTime: str
        :param _AgentConfig: <p>任务 Agent 配置（Prompt/Model/AgentId）</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type AgentConfig: :class:`tencentcloud.workbuddyenterprise.v20260709.models.AgentConfig`
        :param _EffectiveStart: <p>生效日期开始时间（YYYY-MM-DD 格式），不传时不限制开始时间</p>
        :type EffectiveStart: str
        :param _EffectiveEnd: <p>生效日期结束时间（YYYY-MM-DD 格式），不传时不限制结束时间</p>
        :type EffectiveEnd: str
        :param _DeliveryTargetSet: <p>投递目标集合（BOT_CHANNEL / WEBHOOK 可并存）</p>
        :type DeliveryTargetSet: list of DeliveryTarget
        :param _FrequencyType: <p>调度类型：CRON（周期）/ ONCE（单次）</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type FrequencyType: str
        :param _ScheduleDesc: <p>人类可读的调度描述，按请求语言本地化（如 每天 09:00 / Daily at 09:00）</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type ScheduleDesc: str
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._TaskId = None
        self._TaskKey = None
        self._TaskName = None
        self._Description = None
        self._AgentId = None
        self._CronExpr = None
        self._Status = None
        self._LastRunTime = None
        self._NextRunTime = None
        self._CreatedTime = None
        self._ModifiedTime = None
        self._AgentConfig = None
        self._EffectiveStart = None
        self._EffectiveEnd = None
        self._DeliveryTargetSet = None
        self._FrequencyType = None
        self._ScheduleDesc = None
        self._RequestId = None

    @property
    def TaskId(self):
        r"""<p>任务 ID</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._TaskId

    @TaskId.setter
    def TaskId(self, TaskId):
        self._TaskId = TaskId

    @property
    def TaskKey(self):
        r"""<p>任务唯一标识</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._TaskKey

    @TaskKey.setter
    def TaskKey(self, TaskKey):
        self._TaskKey = TaskKey

    @property
    def TaskName(self):
        r"""<p>任务名称</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._TaskName

    @TaskName.setter
    def TaskName(self, TaskName):
        self._TaskName = TaskName

    @property
    def Description(self):
        r"""<p>任务描述</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Description

    @Description.setter
    def Description(self, Description):
        self._Description = Description

    @property
    def AgentId(self):
        r"""<p>关联 Agent ID</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._AgentId

    @AgentId.setter
    def AgentId(self, AgentId):
        self._AgentId = AgentId

    @property
    def CronExpr(self):
        r"""<p>Cron 表达式</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._CronExpr

    @CronExpr.setter
    def CronExpr(self, CronExpr):
        self._CronExpr = CronExpr

    @property
    def Status(self):
        r"""<p>任务状态：ACTIVE（启用）/ PAUSED（暂停）/ DISABLED（停用）</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Status

    @Status.setter
    def Status(self, Status):
        self._Status = Status

    @property
    def LastRunTime(self):
        r"""<p>最近执行时间</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._LastRunTime

    @LastRunTime.setter
    def LastRunTime(self, LastRunTime):
        self._LastRunTime = LastRunTime

    @property
    def NextRunTime(self):
        r"""<p>下次执行时间</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._NextRunTime

    @NextRunTime.setter
    def NextRunTime(self, NextRunTime):
        self._NextRunTime = NextRunTime

    @property
    def CreatedTime(self):
        r"""<p>创建时间</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._CreatedTime

    @CreatedTime.setter
    def CreatedTime(self, CreatedTime):
        self._CreatedTime = CreatedTime

    @property
    def ModifiedTime(self):
        r"""<p>更新时间</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._ModifiedTime

    @ModifiedTime.setter
    def ModifiedTime(self, ModifiedTime):
        self._ModifiedTime = ModifiedTime

    @property
    def AgentConfig(self):
        r"""<p>任务 Agent 配置（Prompt/Model/AgentId）</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: :class:`tencentcloud.workbuddyenterprise.v20260709.models.AgentConfig`
        """
        return self._AgentConfig

    @AgentConfig.setter
    def AgentConfig(self, AgentConfig):
        self._AgentConfig = AgentConfig

    @property
    def EffectiveStart(self):
        r"""<p>生效日期开始时间（YYYY-MM-DD 格式），不传时不限制开始时间</p>
        :rtype: str
        """
        return self._EffectiveStart

    @EffectiveStart.setter
    def EffectiveStart(self, EffectiveStart):
        self._EffectiveStart = EffectiveStart

    @property
    def EffectiveEnd(self):
        r"""<p>生效日期结束时间（YYYY-MM-DD 格式），不传时不限制结束时间</p>
        :rtype: str
        """
        return self._EffectiveEnd

    @EffectiveEnd.setter
    def EffectiveEnd(self, EffectiveEnd):
        self._EffectiveEnd = EffectiveEnd

    @property
    def DeliveryTargetSet(self):
        r"""<p>投递目标集合（BOT_CHANNEL / WEBHOOK 可并存）</p>
        :rtype: list of DeliveryTarget
        """
        return self._DeliveryTargetSet

    @DeliveryTargetSet.setter
    def DeliveryTargetSet(self, DeliveryTargetSet):
        self._DeliveryTargetSet = DeliveryTargetSet

    @property
    def FrequencyType(self):
        r"""<p>调度类型：CRON（周期）/ ONCE（单次）</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._FrequencyType

    @FrequencyType.setter
    def FrequencyType(self, FrequencyType):
        self._FrequencyType = FrequencyType

    @property
    def ScheduleDesc(self):
        r"""<p>人类可读的调度描述，按请求语言本地化（如 每天 09:00 / Daily at 09:00）</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._ScheduleDesc

    @ScheduleDesc.setter
    def ScheduleDesc(self, ScheduleDesc):
        self._ScheduleDesc = ScheduleDesc

    @property
    def RequestId(self):
        r"""唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        self._TaskId = params.get("TaskId")
        self._TaskKey = params.get("TaskKey")
        self._TaskName = params.get("TaskName")
        self._Description = params.get("Description")
        self._AgentId = params.get("AgentId")
        self._CronExpr = params.get("CronExpr")
        self._Status = params.get("Status")
        self._LastRunTime = params.get("LastRunTime")
        self._NextRunTime = params.get("NextRunTime")
        self._CreatedTime = params.get("CreatedTime")
        self._ModifiedTime = params.get("ModifiedTime")
        if params.get("AgentConfig") is not None:
            self._AgentConfig = AgentConfig()
            self._AgentConfig._deserialize(params.get("AgentConfig"))
        self._EffectiveStart = params.get("EffectiveStart")
        self._EffectiveEnd = params.get("EffectiveEnd")
        if params.get("DeliveryTargetSet") is not None:
            self._DeliveryTargetSet = []
            for item in params.get("DeliveryTargetSet"):
                obj = DeliveryTarget()
                obj._deserialize(item)
                self._DeliveryTargetSet.append(obj)
        self._FrequencyType = params.get("FrequencyType")
        self._ScheduleDesc = params.get("ScheduleDesc")
        self._RequestId = params.get("RequestId")


class DescribeSessionArtifactDownloadUrlRequest(AbstractModel):
    r"""DescribeSessionArtifactDownloadUrl请求参数结构体

    """

    def __init__(self):
        r"""
        :param _ArtifactId: <p>物料ID</p>
        :type ArtifactId: str
        :param _ExpiredSeconds: <p>产物过期时间</p><p>单位：s</p>
        :type ExpiredSeconds: int
        """
        self._ArtifactId = None
        self._ExpiredSeconds = None

    @property
    def ArtifactId(self):
        r"""<p>物料ID</p>
        :rtype: str
        """
        return self._ArtifactId

    @ArtifactId.setter
    def ArtifactId(self, ArtifactId):
        self._ArtifactId = ArtifactId

    @property
    def ExpiredSeconds(self):
        r"""<p>产物过期时间</p><p>单位：s</p>
        :rtype: int
        """
        return self._ExpiredSeconds

    @ExpiredSeconds.setter
    def ExpiredSeconds(self, ExpiredSeconds):
        self._ExpiredSeconds = ExpiredSeconds


    def _deserialize(self, params):
        self._ArtifactId = params.get("ArtifactId")
        self._ExpiredSeconds = params.get("ExpiredSeconds")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeSessionArtifactDownloadUrlResponse(AbstractModel):
    r"""DescribeSessionArtifactDownloadUrl返回参数结构体

    """

    def __init__(self):
        r"""
        :param _DownloadUrl: <p>产物下载地址</p>
        :type DownloadUrl: str
        :param _ExpiredTime: <p>产物过期时间</p>
        :type ExpiredTime: str
        :param _FileName: <p>产物对应文件名</p>
        :type FileName: str
        :param _FileSizeBytes: <p>产物文件大小</p>
        :type FileSizeBytes: int
        :param _FileSha256: <p>文件摘要</p>
        :type FileSha256: str
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._DownloadUrl = None
        self._ExpiredTime = None
        self._FileName = None
        self._FileSizeBytes = None
        self._FileSha256 = None
        self._RequestId = None

    @property
    def DownloadUrl(self):
        r"""<p>产物下载地址</p>
        :rtype: str
        """
        return self._DownloadUrl

    @DownloadUrl.setter
    def DownloadUrl(self, DownloadUrl):
        self._DownloadUrl = DownloadUrl

    @property
    def ExpiredTime(self):
        r"""<p>产物过期时间</p>
        :rtype: str
        """
        return self._ExpiredTime

    @ExpiredTime.setter
    def ExpiredTime(self, ExpiredTime):
        self._ExpiredTime = ExpiredTime

    @property
    def FileName(self):
        r"""<p>产物对应文件名</p>
        :rtype: str
        """
        return self._FileName

    @FileName.setter
    def FileName(self, FileName):
        self._FileName = FileName

    @property
    def FileSizeBytes(self):
        r"""<p>产物文件大小</p>
        :rtype: int
        """
        return self._FileSizeBytes

    @FileSizeBytes.setter
    def FileSizeBytes(self, FileSizeBytes):
        self._FileSizeBytes = FileSizeBytes

    @property
    def FileSha256(self):
        r"""<p>文件摘要</p>
        :rtype: str
        """
        return self._FileSha256

    @FileSha256.setter
    def FileSha256(self, FileSha256):
        self._FileSha256 = FileSha256

    @property
    def RequestId(self):
        r"""唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        self._DownloadUrl = params.get("DownloadUrl")
        self._ExpiredTime = params.get("ExpiredTime")
        self._FileName = params.get("FileName")
        self._FileSizeBytes = params.get("FileSizeBytes")
        self._FileSha256 = params.get("FileSha256")
        self._RequestId = params.get("RequestId")


class DescribeSessionArtifactListRequest(AbstractModel):
    r"""DescribeSessionArtifactList请求参数结构体

    """

    def __init__(self):
        r"""
        :param _SessionId: <p>会话ID</p>
        :type SessionId: str
        :param _Offset: <p>偏移量，从 0 开始，默认 0（按 ID 批量查询时忽略）</p>
        :type Offset: int
        :param _Limit: <p>每页数量，默认 20，最大 200（按 ID 批量查询时忽略）</p>
        :type Limit: int
        :param _Filters: <p>标准过滤条件：ArtifactId（精确，多值 OR，携带即按 ID 批量查询，忽略分页）/ Keyword（模糊）</p>
        :type Filters: list of Filter
        """
        self._SessionId = None
        self._Offset = None
        self._Limit = None
        self._Filters = None

    @property
    def SessionId(self):
        r"""<p>会话ID</p>
        :rtype: str
        """
        return self._SessionId

    @SessionId.setter
    def SessionId(self, SessionId):
        self._SessionId = SessionId

    @property
    def Offset(self):
        r"""<p>偏移量，从 0 开始，默认 0（按 ID 批量查询时忽略）</p>
        :rtype: int
        """
        return self._Offset

    @Offset.setter
    def Offset(self, Offset):
        self._Offset = Offset

    @property
    def Limit(self):
        r"""<p>每页数量，默认 20，最大 200（按 ID 批量查询时忽略）</p>
        :rtype: int
        """
        return self._Limit

    @Limit.setter
    def Limit(self, Limit):
        self._Limit = Limit

    @property
    def Filters(self):
        r"""<p>标准过滤条件：ArtifactId（精确，多值 OR，携带即按 ID 批量查询，忽略分页）/ Keyword（模糊）</p>
        :rtype: list of Filter
        """
        return self._Filters

    @Filters.setter
    def Filters(self, Filters):
        self._Filters = Filters


    def _deserialize(self, params):
        self._SessionId = params.get("SessionId")
        self._Offset = params.get("Offset")
        self._Limit = params.get("Limit")
        if params.get("Filters") is not None:
            self._Filters = []
            for item in params.get("Filters"):
                obj = Filter()
                obj._deserialize(item)
                self._Filters.append(obj)
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeSessionArtifactListResponse(AbstractModel):
    r"""DescribeSessionArtifactList返回参数结构体

    """

    def __init__(self):
        r"""
        :param _TotalCount: <p>符合条件的物料总数（按 ID 批量时为实际命中数）</p>
        :type TotalCount: int
        :param _ArtifactSet: <p>返回的物料集合</p>
        :type ArtifactSet: list of SessionArtifactDetail
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._TotalCount = None
        self._ArtifactSet = None
        self._RequestId = None

    @property
    def TotalCount(self):
        r"""<p>符合条件的物料总数（按 ID 批量时为实际命中数）</p>
        :rtype: int
        """
        return self._TotalCount

    @TotalCount.setter
    def TotalCount(self, TotalCount):
        self._TotalCount = TotalCount

    @property
    def ArtifactSet(self):
        r"""<p>返回的物料集合</p>
        :rtype: list of SessionArtifactDetail
        """
        return self._ArtifactSet

    @ArtifactSet.setter
    def ArtifactSet(self, ArtifactSet):
        self._ArtifactSet = ArtifactSet

    @property
    def RequestId(self):
        r"""唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        self._TotalCount = params.get("TotalCount")
        if params.get("ArtifactSet") is not None:
            self._ArtifactSet = []
            for item in params.get("ArtifactSet"):
                obj = SessionArtifactDetail()
                obj._deserialize(item)
                self._ArtifactSet.append(obj)
        self._RequestId = params.get("RequestId")


class DescribeSkillListRequest(AbstractModel):
    r"""DescribeSkillList请求参数结构体

    """

    def __init__(self):
        r"""
        :param _Source: 技能来源，必填：BUILTIN（内置）/ CUSTOM（自建）/ AUTHORIZED（企业授权）。数据通路判别，非筛选条件
        :type Source: str
        :param _Filters: 标准过滤条件：SkillId（精确，多值 OR ≤100，携带即按 ID 批量查询）/ Keyword（模糊）/ PublishStatus（DRAFT/PUBLISHED/ALL）/ Status（ENABLED/DISABLED/ALL）
        :type Filters: list of Filter
        :param _Offset: 偏移量，默认 0（按 ID 批量查询时忽略）
        :type Offset: int
        :param _Limit: 每页数量，默认 20，最大 200（按 ID 批量查询时忽略）
        :type Limit: int
        :param _AccountId: 授权方企业账号标识；仅 Source=AUTHORIZED 时生效。不传则由后端用 Uin 推导全部已授权范围；未携带 SkillId 的分页查询必传
        :type AccountId: str
        :param _AgentId: 仅 Source=AUTHORIZED 时生效。Agent 绑定了 OneID 租户时，授权集合强制收窄到绑定租户；显式传入的 AccountId 必须等于绑定值，否则请求被拒绝。绑定 Agent 的分页查询可不传 AccountId（服务端按绑定值收窄到单一授权方）
        :type AgentId: str
        """
        self._Source = None
        self._Filters = None
        self._Offset = None
        self._Limit = None
        self._AccountId = None
        self._AgentId = None

    @property
    def Source(self):
        r"""技能来源，必填：BUILTIN（内置）/ CUSTOM（自建）/ AUTHORIZED（企业授权）。数据通路判别，非筛选条件
        :rtype: str
        """
        return self._Source

    @Source.setter
    def Source(self, Source):
        self._Source = Source

    @property
    def Filters(self):
        r"""标准过滤条件：SkillId（精确，多值 OR ≤100，携带即按 ID 批量查询）/ Keyword（模糊）/ PublishStatus（DRAFT/PUBLISHED/ALL）/ Status（ENABLED/DISABLED/ALL）
        :rtype: list of Filter
        """
        return self._Filters

    @Filters.setter
    def Filters(self, Filters):
        self._Filters = Filters

    @property
    def Offset(self):
        r"""偏移量，默认 0（按 ID 批量查询时忽略）
        :rtype: int
        """
        return self._Offset

    @Offset.setter
    def Offset(self, Offset):
        self._Offset = Offset

    @property
    def Limit(self):
        r"""每页数量，默认 20，最大 200（按 ID 批量查询时忽略）
        :rtype: int
        """
        return self._Limit

    @Limit.setter
    def Limit(self, Limit):
        self._Limit = Limit

    @property
    def AccountId(self):
        r"""授权方企业账号标识；仅 Source=AUTHORIZED 时生效。不传则由后端用 Uin 推导全部已授权范围；未携带 SkillId 的分页查询必传
        :rtype: str
        """
        return self._AccountId

    @AccountId.setter
    def AccountId(self, AccountId):
        self._AccountId = AccountId

    @property
    def AgentId(self):
        r"""仅 Source=AUTHORIZED 时生效。Agent 绑定了 OneID 租户时，授权集合强制收窄到绑定租户；显式传入的 AccountId 必须等于绑定值，否则请求被拒绝。绑定 Agent 的分页查询可不传 AccountId（服务端按绑定值收窄到单一授权方）
        :rtype: str
        """
        return self._AgentId

    @AgentId.setter
    def AgentId(self, AgentId):
        self._AgentId = AgentId


    def _deserialize(self, params):
        self._Source = params.get("Source")
        if params.get("Filters") is not None:
            self._Filters = []
            for item in params.get("Filters"):
                obj = Filter()
                obj._deserialize(item)
                self._Filters.append(obj)
        self._Offset = params.get("Offset")
        self._Limit = params.get("Limit")
        self._AccountId = params.get("AccountId")
        self._AgentId = params.get("AgentId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeSkillListResponse(AbstractModel):
    r"""DescribeSkillList返回参数结构体

    """

    def __init__(self):
        r"""
        :param _TotalCount: 符合条件的技能总数（按 ID 批量时为实际命中数）
        :type TotalCount: int
        :param _SkillSet: 技能列表（仅列表展示所需字段，完整信息走 DescribeSkill）
        :type SkillSet: list of SkillItem
        :param _Counts: 全局计数（不受 keyword 影响）
注意：此字段可能返回 null，表示取不到有效值。
        :type Counts: :class:`tencentcloud.workbuddyenterprise.v20260709.models.SkillCounts`
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._TotalCount = None
        self._SkillSet = None
        self._Counts = None
        self._RequestId = None

    @property
    def TotalCount(self):
        r"""符合条件的技能总数（按 ID 批量时为实际命中数）
        :rtype: int
        """
        return self._TotalCount

    @TotalCount.setter
    def TotalCount(self, TotalCount):
        self._TotalCount = TotalCount

    @property
    def SkillSet(self):
        r"""技能列表（仅列表展示所需字段，完整信息走 DescribeSkill）
        :rtype: list of SkillItem
        """
        return self._SkillSet

    @SkillSet.setter
    def SkillSet(self, SkillSet):
        self._SkillSet = SkillSet

    @property
    def Counts(self):
        r"""全局计数（不受 keyword 影响）
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: :class:`tencentcloud.workbuddyenterprise.v20260709.models.SkillCounts`
        """
        return self._Counts

    @Counts.setter
    def Counts(self, Counts):
        self._Counts = Counts

    @property
    def RequestId(self):
        r"""唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        self._TotalCount = params.get("TotalCount")
        if params.get("SkillSet") is not None:
            self._SkillSet = []
            for item in params.get("SkillSet"):
                obj = SkillItem()
                obj._deserialize(item)
                self._SkillSet.append(obj)
        if params.get("Counts") is not None:
            self._Counts = SkillCounts()
            self._Counts._deserialize(params.get("Counts"))
        self._RequestId = params.get("RequestId")


class DescribeUserAccessTokenRequest(AbstractModel):
    r"""DescribeUserAccessToken请求参数结构体

    """


class DescribeUserAccessTokenResponse(AbstractModel):
    r"""DescribeUserAccessToken返回参数结构体

    """

    def __init__(self):
        r"""
        :param _AccessToken: <p>OneID 颁发的用户级访问凭证</p>
        :type AccessToken: str
        :param _TokenType: <p>凭证类型，目前固定 Bearer</p>
        :type TokenType: str
        :param _ExpiresIn: <p>凭证有效期，单位：秒</p>
        :type ExpiresIn: int
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._AccessToken = None
        self._TokenType = None
        self._ExpiresIn = None
        self._RequestId = None

    @property
    def AccessToken(self):
        r"""<p>OneID 颁发的用户级访问凭证</p>
        :rtype: str
        """
        return self._AccessToken

    @AccessToken.setter
    def AccessToken(self, AccessToken):
        self._AccessToken = AccessToken

    @property
    def TokenType(self):
        r"""<p>凭证类型，目前固定 Bearer</p>
        :rtype: str
        """
        return self._TokenType

    @TokenType.setter
    def TokenType(self, TokenType):
        self._TokenType = TokenType

    @property
    def ExpiresIn(self):
        r"""<p>凭证有效期，单位：秒</p>
        :rtype: int
        """
        return self._ExpiresIn

    @ExpiresIn.setter
    def ExpiresIn(self, ExpiresIn):
        self._ExpiresIn = ExpiresIn

    @property
    def RequestId(self):
        r"""唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        self._AccessToken = params.get("AccessToken")
        self._TokenType = params.get("TokenType")
        self._ExpiresIn = params.get("ExpiresIn")
        self._RequestId = params.get("RequestId")


class ExpertCounts(AbstractModel):
    r"""全局专家计数

    """

    def __init__(self):
        r"""
        :param _Builtin: <p>内置专家数</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Builtin: int
        :param _Custom: <p>自建专家数</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Custom: int
        :param _Total: <p>总数</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Total: int
        """
        self._Builtin = None
        self._Custom = None
        self._Total = None

    @property
    def Builtin(self):
        r"""<p>内置专家数</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._Builtin

    @Builtin.setter
    def Builtin(self, Builtin):
        self._Builtin = Builtin

    @property
    def Custom(self):
        r"""<p>自建专家数</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._Custom

    @Custom.setter
    def Custom(self, Custom):
        self._Custom = Custom

    @property
    def Total(self):
        r"""<p>总数</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._Total

    @Total.setter
    def Total(self, Total):
        self._Total = Total


    def _deserialize(self, params):
        self._Builtin = params.get("Builtin")
        self._Custom = params.get("Custom")
        self._Total = params.get("Total")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ExpertItem(AbstractModel):
    r"""专家列表/详情项

    """

    def __init__(self):
        r"""
        :param _Source: <p>专家来源：builtin、custom</p>
        :type Source: str
        :param _DisplayName: <p>展示名</p>
        :type DisplayName: str
        :param _Description: <p>描述</p>
        :type Description: str
        :param _Icon: <p>图标 URL</p>
        :type Icon: str
        :param _Enabled: <p>是否启用</p>
        :type Enabled: bool
        :param _DownloadUrl: <p>下载 URL</p>
        :type DownloadUrl: str
        :param _ModifiedTime: <p>更新时间</p>
        :type ModifiedTime: str
        :param _Status: <p>启停状态：enabled、disabled</p>
        :type Status: str
        :param _ExpertId: <p>专家标识</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type ExpertId: str
        :param _ExpertVersion: <p>当前生效版本号</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type ExpertVersion: str
        """
        self._Source = None
        self._DisplayName = None
        self._Description = None
        self._Icon = None
        self._Enabled = None
        self._DownloadUrl = None
        self._ModifiedTime = None
        self._Status = None
        self._ExpertId = None
        self._ExpertVersion = None

    @property
    def Source(self):
        r"""<p>专家来源：builtin、custom</p>
        :rtype: str
        """
        return self._Source

    @Source.setter
    def Source(self, Source):
        self._Source = Source

    @property
    def DisplayName(self):
        r"""<p>展示名</p>
        :rtype: str
        """
        return self._DisplayName

    @DisplayName.setter
    def DisplayName(self, DisplayName):
        self._DisplayName = DisplayName

    @property
    def Description(self):
        r"""<p>描述</p>
        :rtype: str
        """
        return self._Description

    @Description.setter
    def Description(self, Description):
        self._Description = Description

    @property
    def Icon(self):
        r"""<p>图标 URL</p>
        :rtype: str
        """
        return self._Icon

    @Icon.setter
    def Icon(self, Icon):
        self._Icon = Icon

    @property
    def Enabled(self):
        r"""<p>是否启用</p>
        :rtype: bool
        """
        return self._Enabled

    @Enabled.setter
    def Enabled(self, Enabled):
        self._Enabled = Enabled

    @property
    def DownloadUrl(self):
        r"""<p>下载 URL</p>
        :rtype: str
        """
        return self._DownloadUrl

    @DownloadUrl.setter
    def DownloadUrl(self, DownloadUrl):
        self._DownloadUrl = DownloadUrl

    @property
    def ModifiedTime(self):
        r"""<p>更新时间</p>
        :rtype: str
        """
        return self._ModifiedTime

    @ModifiedTime.setter
    def ModifiedTime(self, ModifiedTime):
        self._ModifiedTime = ModifiedTime

    @property
    def Status(self):
        r"""<p>启停状态：enabled、disabled</p>
        :rtype: str
        """
        return self._Status

    @Status.setter
    def Status(self, Status):
        self._Status = Status

    @property
    def ExpertId(self):
        r"""<p>专家标识</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._ExpertId

    @ExpertId.setter
    def ExpertId(self, ExpertId):
        self._ExpertId = ExpertId

    @property
    def ExpertVersion(self):
        r"""<p>当前生效版本号</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._ExpertVersion

    @ExpertVersion.setter
    def ExpertVersion(self, ExpertVersion):
        self._ExpertVersion = ExpertVersion


    def _deserialize(self, params):
        self._Source = params.get("Source")
        self._DisplayName = params.get("DisplayName")
        self._Description = params.get("Description")
        self._Icon = params.get("Icon")
        self._Enabled = params.get("Enabled")
        self._DownloadUrl = params.get("DownloadUrl")
        self._ModifiedTime = params.get("ModifiedTime")
        self._Status = params.get("Status")
        self._ExpertId = params.get("ExpertId")
        self._ExpertVersion = params.get("ExpertVersion")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ExternalAgentInfo(AbstractModel):
    r"""外部 Agent 列表/详情项

    """

    def __init__(self):
        r"""
        :param _A2AAgentId: 外部 A2A agent ID
注意：此字段可能返回 null，表示取不到有效值。
        :type A2AAgentId: str
        :param _Name: 外部 Agent 名称
注意：此字段可能返回 null，表示取不到有效值。
        :type Name: str
        :param _Description: 描述
注意：此字段可能返回 null，表示取不到有效值。
        :type Description: str
        :param _Endpoint: 外部 A2A Server URL
注意：此字段可能返回 null，表示取不到有效值。
        :type Endpoint: str
        :param _BindingId: 绑定记录 ID（已绑定时返回）
注意：此字段可能返回 null，表示取不到有效值。
        :type BindingId: str
        :param _Bound: 是否已绑定到当前 Agent
注意：此字段可能返回 null，表示取不到有效值。
        :type Bound: bool
        :param _IconUrl: 头像地址（取自 provider card 的 iconUrl）
注意：此字段可能返回 null，表示取不到有效值。
        :type IconUrl: str
        :param _A2AVersion: 外部 agent card 声明的版本号
注意：此字段可能返回 null，表示取不到有效值。
        :type A2AVersion: str
        :param _LatestVersionName: 子 Agent 的最新版本名，返回版本存储名（default / test-N / prod-N），非 V1/V2 展示名。取值规则：有正式版本（prod）时取最新 prod，否则取最新 test，再否则取 default。仅企业 Agent 来源返回（其 A2AVersion 恒为 default）；其他来源或查询失败时不返回。注意：不代表 A2A 调用时实际执行的版本
注意：此字段可能返回 null，表示取不到有效值。
        :type LatestVersionName: str
        :param _A2ASkillSet: A2A card skills 集合
注意：此字段可能返回 null，表示取不到有效值。
        :type A2ASkillSet: list of A2ASkillItem
        """
        self._A2AAgentId = None
        self._Name = None
        self._Description = None
        self._Endpoint = None
        self._BindingId = None
        self._Bound = None
        self._IconUrl = None
        self._A2AVersion = None
        self._LatestVersionName = None
        self._A2ASkillSet = None

    @property
    def A2AAgentId(self):
        r"""外部 A2A agent ID
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._A2AAgentId

    @A2AAgentId.setter
    def A2AAgentId(self, A2AAgentId):
        self._A2AAgentId = A2AAgentId

    @property
    def Name(self):
        r"""外部 Agent 名称
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Name

    @Name.setter
    def Name(self, Name):
        self._Name = Name

    @property
    def Description(self):
        r"""描述
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Description

    @Description.setter
    def Description(self, Description):
        self._Description = Description

    @property
    def Endpoint(self):
        r"""外部 A2A Server URL
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Endpoint

    @Endpoint.setter
    def Endpoint(self, Endpoint):
        self._Endpoint = Endpoint

    @property
    def BindingId(self):
        r"""绑定记录 ID（已绑定时返回）
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._BindingId

    @BindingId.setter
    def BindingId(self, BindingId):
        self._BindingId = BindingId

    @property
    def Bound(self):
        r"""是否已绑定到当前 Agent
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: bool
        """
        return self._Bound

    @Bound.setter
    def Bound(self, Bound):
        self._Bound = Bound

    @property
    def IconUrl(self):
        r"""头像地址（取自 provider card 的 iconUrl）
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._IconUrl

    @IconUrl.setter
    def IconUrl(self, IconUrl):
        self._IconUrl = IconUrl

    @property
    def A2AVersion(self):
        r"""外部 agent card 声明的版本号
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._A2AVersion

    @A2AVersion.setter
    def A2AVersion(self, A2AVersion):
        self._A2AVersion = A2AVersion

    @property
    def LatestVersionName(self):
        r"""子 Agent 的最新版本名，返回版本存储名（default / test-N / prod-N），非 V1/V2 展示名。取值规则：有正式版本（prod）时取最新 prod，否则取最新 test，再否则取 default。仅企业 Agent 来源返回（其 A2AVersion 恒为 default）；其他来源或查询失败时不返回。注意：不代表 A2A 调用时实际执行的版本
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._LatestVersionName

    @LatestVersionName.setter
    def LatestVersionName(self, LatestVersionName):
        self._LatestVersionName = LatestVersionName

    @property
    def A2ASkillSet(self):
        r"""A2A card skills 集合
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of A2ASkillItem
        """
        return self._A2ASkillSet

    @A2ASkillSet.setter
    def A2ASkillSet(self, A2ASkillSet):
        self._A2ASkillSet = A2ASkillSet


    def _deserialize(self, params):
        self._A2AAgentId = params.get("A2AAgentId")
        self._Name = params.get("Name")
        self._Description = params.get("Description")
        self._Endpoint = params.get("Endpoint")
        self._BindingId = params.get("BindingId")
        self._Bound = params.get("Bound")
        self._IconUrl = params.get("IconUrl")
        self._A2AVersion = params.get("A2AVersion")
        self._LatestVersionName = params.get("LatestVersionName")
        if params.get("A2ASkillSet") is not None:
            self._A2ASkillSet = []
            for item in params.get("A2ASkillSet"):
                obj = A2ASkillItem()
                obj._deserialize(item)
                self._A2ASkillSet.append(obj)
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class Filter(AbstractModel):
    r"""云 API 通用过滤结构。多个 Filter 之间为 AND 关系；同一 Filter 内多个 Values 为 OR 关系。

    """

    def __init__(self):
        r"""
        :param _Name: 过滤属性名
注意：此字段可能返回 null，表示取不到有效值。
        :type Name: str
        :param _Values: 过滤值列表（同一 Filter 内多个值为 OR 关系）
注意：此字段可能返回 null，表示取不到有效值。
        :type Values: list of str
        :param _ExactMatch: 是否精确匹配，默认 false（模糊匹配）
注意：此字段可能返回 null，表示取不到有效值。
        :type ExactMatch: bool
        """
        self._Name = None
        self._Values = None
        self._ExactMatch = None

    @property
    def Name(self):
        r"""过滤属性名
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Name

    @Name.setter
    def Name(self, Name):
        self._Name = Name

    @property
    def Values(self):
        r"""过滤值列表（同一 Filter 内多个值为 OR 关系）
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of str
        """
        return self._Values

    @Values.setter
    def Values(self, Values):
        self._Values = Values

    @property
    def ExactMatch(self):
        r"""是否精确匹配，默认 false（模糊匹配）
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: bool
        """
        return self._ExactMatch

    @ExactMatch.setter
    def ExactMatch(self, ExactMatch):
        self._ExactMatch = ExactMatch


    def _deserialize(self, params):
        self._Name = params.get("Name")
        self._Values = params.get("Values")
        self._ExactMatch = params.get("ExactMatch")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class Header(AbstractModel):
    r"""自定义请求头键值对

    """

    def __init__(self):
        r"""
        :param _Key: <p>请求头名称</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Key: str
        :param _Value: <p>请求头值</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Value: str
        """
        self._Key = None
        self._Value = None

    @property
    def Key(self):
        r"""<p>请求头名称</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Key

    @Key.setter
    def Key(self, Key):
        self._Key = Key

    @property
    def Value(self):
        r"""<p>请求头值</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Value

    @Value.setter
    def Value(self, Value):
        self._Value = Value


    def _deserialize(self, params):
        self._Key = params.get("Key")
        self._Value = params.get("Value")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class MemberRef(AbstractModel):
    r"""记忆接口里的用户标识

    """

    def __init__(self):
        r"""
        :param _UserId: 用户 ID：云上为子账号 Uin，云下为 WB 用户 ID
注意：此字段可能返回 null，表示取不到有效值。
        :type UserId: str
        :param _UserIdType: 用户 ID 类型：TENCENTCLOUD（云上子账号 Uin）/ UID（云下 WB 用户 ID）
注意：此字段可能返回 null，表示取不到有效值。
        :type UserIdType: str
        :param _DisplayName: 展示名。仅云下 REST 返回（创建操作时快照）；云上不返回，由前端按用户 ID 反查
注意：此字段可能返回 null，表示取不到有效值。
        :type DisplayName: str
        """
        self._UserId = None
        self._UserIdType = None
        self._DisplayName = None

    @property
    def UserId(self):
        r"""用户 ID：云上为子账号 Uin，云下为 WB 用户 ID
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._UserId

    @UserId.setter
    def UserId(self, UserId):
        self._UserId = UserId

    @property
    def UserIdType(self):
        r"""用户 ID 类型：TENCENTCLOUD（云上子账号 Uin）/ UID（云下 WB 用户 ID）
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._UserIdType

    @UserIdType.setter
    def UserIdType(self, UserIdType):
        self._UserIdType = UserIdType

    @property
    def DisplayName(self):
        r"""展示名。仅云下 REST 返回（创建操作时快照）；云上不返回，由前端按用户 ID 反查
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._DisplayName

    @DisplayName.setter
    def DisplayName(self, DisplayName):
        self._DisplayName = DisplayName


    def _deserialize(self, params):
        self._UserId = params.get("UserId")
        self._UserIdType = params.get("UserIdType")
        self._DisplayName = params.get("DisplayName")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class MemoryConflictDecision(AbstractModel):
    r"""对一个冲突组的选择

    """

    def __init__(self):
        r"""
        :param _ConflictGroupId: 冲突组 ID
注意：此字段可能返回 null，表示取不到有效值。
        :type ConflictGroupId: str
        :param _Candidate: 选择：SIDE_N（N 为正整数），或 REJECT（整组驳回，不发布任何一方）
注意：此字段可能返回 null，表示取不到有效值。
        :type Candidate: str
        """
        self._ConflictGroupId = None
        self._Candidate = None

    @property
    def ConflictGroupId(self):
        r"""冲突组 ID
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._ConflictGroupId

    @ConflictGroupId.setter
    def ConflictGroupId(self, ConflictGroupId):
        self._ConflictGroupId = ConflictGroupId

    @property
    def Candidate(self):
        r"""选择：SIDE_N（N 为正整数），或 REJECT（整组驳回，不发布任何一方）
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Candidate

    @Candidate.setter
    def Candidate(self, Candidate):
        self._Candidate = Candidate


    def _deserialize(self, params):
        self._ConflictGroupId = params.get("ConflictGroupId")
        self._Candidate = params.get("Candidate")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class MemoryEditStatus(AbstractModel):
    r"""一次对话修改的状态

    """

    def __init__(self):
        r"""
        :param _Status: <p>对话修改状态：QUEUED（排队）/ RUNNING（处理中）/ SUCCEEDED（完成）/ NO_CHANGE（无需修改，合法结果而非失败）/ FAILED（失败）/ NEEDS_REVIEW（待核对）</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Status: str
        :param _FailureReason: <p>失败原因，仅 FAILED / NEEDS_REVIEW 返回：DREAM_UNAVAILABLE / RATE_LIMITED / TASK_FAILED / RECEIPT_EXPIRED / SUBMIT_INTERRUPTED</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type FailureReason: str
        :param _EntriesWritten: <p>写入的条目数，仅 SUCCEEDED / NO_CHANGE 返回；0 是合法值（字段缺失与 0 含义不同）</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type EntriesWritten: int
        :param _InstructionDigest: <p>指令的前 100 个字符</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type InstructionDigest: str
        :param _Operator: <p>操作人</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Operator: :class:`tencentcloud.workbuddyenterprise.v20260709.models.MemberRef`
        :param _CreatedTime: <p>创建时间（RFC3339，UTC）</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type CreatedTime: str
        :param _FinishedTime: <p>结束时间（RFC3339，UTC），未结束不返回</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type FinishedTime: str
        """
        self._Status = None
        self._FailureReason = None
        self._EntriesWritten = None
        self._InstructionDigest = None
        self._Operator = None
        self._CreatedTime = None
        self._FinishedTime = None

    @property
    def Status(self):
        r"""<p>对话修改状态：QUEUED（排队）/ RUNNING（处理中）/ SUCCEEDED（完成）/ NO_CHANGE（无需修改，合法结果而非失败）/ FAILED（失败）/ NEEDS_REVIEW（待核对）</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Status

    @Status.setter
    def Status(self, Status):
        self._Status = Status

    @property
    def FailureReason(self):
        r"""<p>失败原因，仅 FAILED / NEEDS_REVIEW 返回：DREAM_UNAVAILABLE / RATE_LIMITED / TASK_FAILED / RECEIPT_EXPIRED / SUBMIT_INTERRUPTED</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._FailureReason

    @FailureReason.setter
    def FailureReason(self, FailureReason):
        self._FailureReason = FailureReason

    @property
    def EntriesWritten(self):
        r"""<p>写入的条目数，仅 SUCCEEDED / NO_CHANGE 返回；0 是合法值（字段缺失与 0 含义不同）</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._EntriesWritten

    @EntriesWritten.setter
    def EntriesWritten(self, EntriesWritten):
        self._EntriesWritten = EntriesWritten

    @property
    def InstructionDigest(self):
        r"""<p>指令的前 100 个字符</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._InstructionDigest

    @InstructionDigest.setter
    def InstructionDigest(self, InstructionDigest):
        self._InstructionDigest = InstructionDigest

    @property
    def Operator(self):
        r"""<p>操作人</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: :class:`tencentcloud.workbuddyenterprise.v20260709.models.MemberRef`
        """
        return self._Operator

    @Operator.setter
    def Operator(self, Operator):
        self._Operator = Operator

    @property
    def CreatedTime(self):
        r"""<p>创建时间（RFC3339，UTC）</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._CreatedTime

    @CreatedTime.setter
    def CreatedTime(self, CreatedTime):
        self._CreatedTime = CreatedTime

    @property
    def FinishedTime(self):
        r"""<p>结束时间（RFC3339，UTC），未结束不返回</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._FinishedTime

    @FinishedTime.setter
    def FinishedTime(self, FinishedTime):
        self._FinishedTime = FinishedTime


    def _deserialize(self, params):
        self._Status = params.get("Status")
        self._FailureReason = params.get("FailureReason")
        self._EntriesWritten = params.get("EntriesWritten")
        self._InstructionDigest = params.get("InstructionDigest")
        if params.get("Operator") is not None:
            self._Operator = MemberRef()
            self._Operator._deserialize(params.get("Operator"))
        self._CreatedTime = params.get("CreatedTime")
        self._FinishedTime = params.get("FinishedTime")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class MemoryEvolution(AbstractModel):
    r"""一轮进化的概要

    """

    def __init__(self):
        r"""
        :param _EvolutionId: <p>进化记录 ID</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type EvolutionId: str
        :param _Status: <p>整体状态：GENERATING（生成中）/ PENDING_REVIEW（待审）/ SUBMITTING（提交中）/ SUCCEEDED（成功）/ REJECTED（已驳回）/ FAILED（失败）/ EXPIRED（已过期）</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Status: str
        :param _ReviewStatus: <p>审核状态：PENDING（待审核）/ APPROVED（已通过）/ PARTIALLY_APPROVED（部分通过）/ REJECTED（已驳回）/ INVALID（已失效）。由 Status 与审批记录派生，不适用时不返回</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type ReviewStatus: str
        :param _EffectStatus: <p>生效状态：APPLYING（生效中）/ EFFECTIVE（已生效）/ PARTIALLY_EFFECTIVE（部分生效，暂无数据来源，现阶段不会出现）/ FAILED（生效失败）。不适用时不返回；调用方对未知取值需兜底</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type EffectStatus: str
        :param _ChangeCount: <p>这一轮的变更总数</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type ChangeCount: int
        :param _RejectedChangeCount: <p>被单条驳回（本轮不发布）的变更数</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type RejectedChangeCount: int
        :param _UnconfirmedConflictGroupCount: <p>还没选边的冲突组数（被单条驳回的变更不计）。大于 0 时不能批准</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type UnconfirmedConflictGroupCount: int
        :param _CreatedTime: <p>创建时间（RFC3339，UTC）</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type CreatedTime: str
        :param _ExpiredTime: <p>到期时间（RFC3339，UTC），估算值：创建时间 + 72 小时</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type ExpiredTime: str
        """
        self._EvolutionId = None
        self._Status = None
        self._ReviewStatus = None
        self._EffectStatus = None
        self._ChangeCount = None
        self._RejectedChangeCount = None
        self._UnconfirmedConflictGroupCount = None
        self._CreatedTime = None
        self._ExpiredTime = None

    @property
    def EvolutionId(self):
        r"""<p>进化记录 ID</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._EvolutionId

    @EvolutionId.setter
    def EvolutionId(self, EvolutionId):
        self._EvolutionId = EvolutionId

    @property
    def Status(self):
        r"""<p>整体状态：GENERATING（生成中）/ PENDING_REVIEW（待审）/ SUBMITTING（提交中）/ SUCCEEDED（成功）/ REJECTED（已驳回）/ FAILED（失败）/ EXPIRED（已过期）</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Status

    @Status.setter
    def Status(self, Status):
        self._Status = Status

    @property
    def ReviewStatus(self):
        r"""<p>审核状态：PENDING（待审核）/ APPROVED（已通过）/ PARTIALLY_APPROVED（部分通过）/ REJECTED（已驳回）/ INVALID（已失效）。由 Status 与审批记录派生，不适用时不返回</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._ReviewStatus

    @ReviewStatus.setter
    def ReviewStatus(self, ReviewStatus):
        self._ReviewStatus = ReviewStatus

    @property
    def EffectStatus(self):
        r"""<p>生效状态：APPLYING（生效中）/ EFFECTIVE（已生效）/ PARTIALLY_EFFECTIVE（部分生效，暂无数据来源，现阶段不会出现）/ FAILED（生效失败）。不适用时不返回；调用方对未知取值需兜底</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._EffectStatus

    @EffectStatus.setter
    def EffectStatus(self, EffectStatus):
        self._EffectStatus = EffectStatus

    @property
    def ChangeCount(self):
        r"""<p>这一轮的变更总数</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._ChangeCount

    @ChangeCount.setter
    def ChangeCount(self, ChangeCount):
        self._ChangeCount = ChangeCount

    @property
    def RejectedChangeCount(self):
        r"""<p>被单条驳回（本轮不发布）的变更数</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._RejectedChangeCount

    @RejectedChangeCount.setter
    def RejectedChangeCount(self, RejectedChangeCount):
        self._RejectedChangeCount = RejectedChangeCount

    @property
    def UnconfirmedConflictGroupCount(self):
        r"""<p>还没选边的冲突组数（被单条驳回的变更不计）。大于 0 时不能批准</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._UnconfirmedConflictGroupCount

    @UnconfirmedConflictGroupCount.setter
    def UnconfirmedConflictGroupCount(self, UnconfirmedConflictGroupCount):
        self._UnconfirmedConflictGroupCount = UnconfirmedConflictGroupCount

    @property
    def CreatedTime(self):
        r"""<p>创建时间（RFC3339，UTC）</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._CreatedTime

    @CreatedTime.setter
    def CreatedTime(self, CreatedTime):
        self._CreatedTime = CreatedTime

    @property
    def ExpiredTime(self):
        r"""<p>到期时间（RFC3339，UTC），估算值：创建时间 + 72 小时</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._ExpiredTime

    @ExpiredTime.setter
    def ExpiredTime(self, ExpiredTime):
        self._ExpiredTime = ExpiredTime


    def _deserialize(self, params):
        self._EvolutionId = params.get("EvolutionId")
        self._Status = params.get("Status")
        self._ReviewStatus = params.get("ReviewStatus")
        self._EffectStatus = params.get("EffectStatus")
        self._ChangeCount = params.get("ChangeCount")
        self._RejectedChangeCount = params.get("RejectedChangeCount")
        self._UnconfirmedConflictGroupCount = params.get("UnconfirmedConflictGroupCount")
        self._CreatedTime = params.get("CreatedTime")
        self._ExpiredTime = params.get("ExpiredTime")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class MemoryEvolutionChange(AbstractModel):
    r"""一条待审变更

    """

    def __init__(self):
        r"""
        :param _ChangeId: <p>变更 ID，使用 kinfra 返回的 ID，只在所属进化记录下有效</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type ChangeId: str
        :param _Operation: <p>变更操作：ADD / UPDATE / DELETE。UPDATE / DELETE 暂无目标条目 ID 与修改前正文</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Operation: str
        :param _Domain: <p>领域标识（平台 kebab-case 标识，中文展示名的映射待定）</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Domain: str
        :param _Topic: <p>主题标识（平台 kebab-case 标识）</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Topic: str
        :param _Title: <p>标题</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Title: str
        :param _Body: <p>正文</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Body: str
        :param _Rationale: <p>变更理由</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Rationale: str
        :param _SupportCount: <p>支持这条变更的人数</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type SupportCount: int
        :param _Rejected: <p>true 表示本条在本轮不发布</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Rejected: bool
        :param _RejectReason: <p>驳回原因，Rejected 为 true 时有值</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type RejectReason: str
        :param _SourceSet: <p>脱敏来源</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type SourceSet: list of MemoryEvolutionSource
        :param _ConflictGroupSet: <p>冲突组；一条变更可以有多个</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type ConflictGroupSet: list of MemoryEvolutionConflict
        """
        self._ChangeId = None
        self._Operation = None
        self._Domain = None
        self._Topic = None
        self._Title = None
        self._Body = None
        self._Rationale = None
        self._SupportCount = None
        self._Rejected = None
        self._RejectReason = None
        self._SourceSet = None
        self._ConflictGroupSet = None

    @property
    def ChangeId(self):
        r"""<p>变更 ID，使用 kinfra 返回的 ID，只在所属进化记录下有效</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._ChangeId

    @ChangeId.setter
    def ChangeId(self, ChangeId):
        self._ChangeId = ChangeId

    @property
    def Operation(self):
        r"""<p>变更操作：ADD / UPDATE / DELETE。UPDATE / DELETE 暂无目标条目 ID 与修改前正文</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Operation

    @Operation.setter
    def Operation(self, Operation):
        self._Operation = Operation

    @property
    def Domain(self):
        r"""<p>领域标识（平台 kebab-case 标识，中文展示名的映射待定）</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Domain

    @Domain.setter
    def Domain(self, Domain):
        self._Domain = Domain

    @property
    def Topic(self):
        r"""<p>主题标识（平台 kebab-case 标识）</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Topic

    @Topic.setter
    def Topic(self, Topic):
        self._Topic = Topic

    @property
    def Title(self):
        r"""<p>标题</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Title

    @Title.setter
    def Title(self, Title):
        self._Title = Title

    @property
    def Body(self):
        r"""<p>正文</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Body

    @Body.setter
    def Body(self, Body):
        self._Body = Body

    @property
    def Rationale(self):
        r"""<p>变更理由</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Rationale

    @Rationale.setter
    def Rationale(self, Rationale):
        self._Rationale = Rationale

    @property
    def SupportCount(self):
        r"""<p>支持这条变更的人数</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._SupportCount

    @SupportCount.setter
    def SupportCount(self, SupportCount):
        self._SupportCount = SupportCount

    @property
    def Rejected(self):
        r"""<p>true 表示本条在本轮不发布</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: bool
        """
        return self._Rejected

    @Rejected.setter
    def Rejected(self, Rejected):
        self._Rejected = Rejected

    @property
    def RejectReason(self):
        r"""<p>驳回原因，Rejected 为 true 时有值</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._RejectReason

    @RejectReason.setter
    def RejectReason(self, RejectReason):
        self._RejectReason = RejectReason

    @property
    def SourceSet(self):
        r"""<p>脱敏来源</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of MemoryEvolutionSource
        """
        return self._SourceSet

    @SourceSet.setter
    def SourceSet(self, SourceSet):
        self._SourceSet = SourceSet

    @property
    def ConflictGroupSet(self):
        r"""<p>冲突组；一条变更可以有多个</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of MemoryEvolutionConflict
        """
        return self._ConflictGroupSet

    @ConflictGroupSet.setter
    def ConflictGroupSet(self, ConflictGroupSet):
        self._ConflictGroupSet = ConflictGroupSet


    def _deserialize(self, params):
        self._ChangeId = params.get("ChangeId")
        self._Operation = params.get("Operation")
        self._Domain = params.get("Domain")
        self._Topic = params.get("Topic")
        self._Title = params.get("Title")
        self._Body = params.get("Body")
        self._Rationale = params.get("Rationale")
        self._SupportCount = params.get("SupportCount")
        self._Rejected = params.get("Rejected")
        self._RejectReason = params.get("RejectReason")
        if params.get("SourceSet") is not None:
            self._SourceSet = []
            for item in params.get("SourceSet"):
                obj = MemoryEvolutionSource()
                obj._deserialize(item)
                self._SourceSet.append(obj)
        if params.get("ConflictGroupSet") is not None:
            self._ConflictGroupSet = []
            for item in params.get("ConflictGroupSet"):
                obj = MemoryEvolutionConflict()
                obj._deserialize(item)
                self._ConflictGroupSet.append(obj)
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class MemoryEvolutionConflict(AbstractModel):
    r"""一个冲突组

    """

    def __init__(self):
        r"""
        :param _ConflictGroupId: <p>冲突组 ID，只在所属进化记录下有效</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type ConflictGroupId: str
        :param _Point: <p>冲突点</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Point: str
        :param _SideSet: <p>冲突的各方</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type SideSet: list of MemoryEvolutionSide
        :param _DefaultCandidate: <p>默认候选：SIDE_N 或 REJECT</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type DefaultCandidate: str
        :param _ChosenCandidate: <p>已选候选：SIDE_N，或 REJECT（整组驳回，不发布任何一方）；空串表示还没选</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type ChosenCandidate: str
        :param _Confirmed: <p>是否已确认。批准前所有未被驳回的变更下的冲突组都必须已确认</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Confirmed: bool
        """
        self._ConflictGroupId = None
        self._Point = None
        self._SideSet = None
        self._DefaultCandidate = None
        self._ChosenCandidate = None
        self._Confirmed = None

    @property
    def ConflictGroupId(self):
        r"""<p>冲突组 ID，只在所属进化记录下有效</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._ConflictGroupId

    @ConflictGroupId.setter
    def ConflictGroupId(self, ConflictGroupId):
        self._ConflictGroupId = ConflictGroupId

    @property
    def Point(self):
        r"""<p>冲突点</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Point

    @Point.setter
    def Point(self, Point):
        self._Point = Point

    @property
    def SideSet(self):
        r"""<p>冲突的各方</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of MemoryEvolutionSide
        """
        return self._SideSet

    @SideSet.setter
    def SideSet(self, SideSet):
        self._SideSet = SideSet

    @property
    def DefaultCandidate(self):
        r"""<p>默认候选：SIDE_N 或 REJECT</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._DefaultCandidate

    @DefaultCandidate.setter
    def DefaultCandidate(self, DefaultCandidate):
        self._DefaultCandidate = DefaultCandidate

    @property
    def ChosenCandidate(self):
        r"""<p>已选候选：SIDE_N，或 REJECT（整组驳回，不发布任何一方）；空串表示还没选</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._ChosenCandidate

    @ChosenCandidate.setter
    def ChosenCandidate(self, ChosenCandidate):
        self._ChosenCandidate = ChosenCandidate

    @property
    def Confirmed(self):
        r"""<p>是否已确认。批准前所有未被驳回的变更下的冲突组都必须已确认</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: bool
        """
        return self._Confirmed

    @Confirmed.setter
    def Confirmed(self, Confirmed):
        self._Confirmed = Confirmed


    def _deserialize(self, params):
        self._ConflictGroupId = params.get("ConflictGroupId")
        self._Point = params.get("Point")
        if params.get("SideSet") is not None:
            self._SideSet = []
            for item in params.get("SideSet"):
                obj = MemoryEvolutionSide()
                obj._deserialize(item)
                self._SideSet.append(obj)
        self._DefaultCandidate = params.get("DefaultCandidate")
        self._ChosenCandidate = params.get("ChosenCandidate")
        self._Confirmed = params.get("Confirmed")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class MemoryEvolutionReview(AbstractModel):
    r"""一次审批的历史记录

    """

    def __init__(self):
        r"""
        :param _ReviewId: 审批 ID
注意：此字段可能返回 null，表示取不到有效值。
        :type ReviewId: str
        :param _Decision: 审批决定：APPROVE / REJECT
注意：此字段可能返回 null，表示取不到有效值。
        :type Decision: str
        :param _Reason: 审批理由
注意：此字段可能返回 null，表示取不到有效值。
        :type Reason: str
        :param _Reviewer: 审批人
注意：此字段可能返回 null，表示取不到有效值。
        :type Reviewer: :class:`tencentcloud.workbuddyenterprise.v20260709.models.MemberRef`
        :param _Result: 这次审批的最终结果：SUCCEEDED / REJECTED / FAILED / NEEDS_REVIEW；跟踪中为空串
注意：此字段可能返回 null，表示取不到有效值。
        :type Result: str
        :param _CreatedTime: 审批时间（RFC3339，UTC）
注意：此字段可能返回 null，表示取不到有效值。
        :type CreatedTime: str
        """
        self._ReviewId = None
        self._Decision = None
        self._Reason = None
        self._Reviewer = None
        self._Result = None
        self._CreatedTime = None

    @property
    def ReviewId(self):
        r"""审批 ID
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._ReviewId

    @ReviewId.setter
    def ReviewId(self, ReviewId):
        self._ReviewId = ReviewId

    @property
    def Decision(self):
        r"""审批决定：APPROVE / REJECT
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Decision

    @Decision.setter
    def Decision(self, Decision):
        self._Decision = Decision

    @property
    def Reason(self):
        r"""审批理由
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Reason

    @Reason.setter
    def Reason(self, Reason):
        self._Reason = Reason

    @property
    def Reviewer(self):
        r"""审批人
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: :class:`tencentcloud.workbuddyenterprise.v20260709.models.MemberRef`
        """
        return self._Reviewer

    @Reviewer.setter
    def Reviewer(self, Reviewer):
        self._Reviewer = Reviewer

    @property
    def Result(self):
        r"""这次审批的最终结果：SUCCEEDED / REJECTED / FAILED / NEEDS_REVIEW；跟踪中为空串
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Result

    @Result.setter
    def Result(self, Result):
        self._Result = Result

    @property
    def CreatedTime(self):
        r"""审批时间（RFC3339，UTC）
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._CreatedTime

    @CreatedTime.setter
    def CreatedTime(self, CreatedTime):
        self._CreatedTime = CreatedTime


    def _deserialize(self, params):
        self._ReviewId = params.get("ReviewId")
        self._Decision = params.get("Decision")
        self._Reason = params.get("Reason")
        if params.get("Reviewer") is not None:
            self._Reviewer = MemberRef()
            self._Reviewer._deserialize(params.get("Reviewer"))
        self._Result = params.get("Result")
        self._CreatedTime = params.get("CreatedTime")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class MemoryEvolutionSide(AbstractModel):
    r"""冲突的一方

    """

    def __init__(self):
        r"""
        :param _Candidate: 候选值：SIDE_1 / SIDE_2 / …
注意：此字段可能返回 null，表示取不到有效值。
        :type Candidate: str
        :param _Statement: 这一方的陈述
注意：此字段可能返回 null，表示取不到有效值。
        :type Statement: str
        :param _SupportCount: 支持这一方的人数
注意：此字段可能返回 null，表示取不到有效值。
        :type SupportCount: int
        """
        self._Candidate = None
        self._Statement = None
        self._SupportCount = None

    @property
    def Candidate(self):
        r"""候选值：SIDE_1 / SIDE_2 / …
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Candidate

    @Candidate.setter
    def Candidate(self, Candidate):
        self._Candidate = Candidate

    @property
    def Statement(self):
        r"""这一方的陈述
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Statement

    @Statement.setter
    def Statement(self, Statement):
        self._Statement = Statement

    @property
    def SupportCount(self):
        r"""支持这一方的人数
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._SupportCount

    @SupportCount.setter
    def SupportCount(self, SupportCount):
        self._SupportCount = SupportCount


    def _deserialize(self, params):
        self._Candidate = params.get("Candidate")
        self._Statement = params.get("Statement")
        self._SupportCount = params.get("SupportCount")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class MemoryEvolutionSource(AbstractModel):
    r"""变更的脱敏来源。不返回来源 Space（能反查到具体用户）

    """

    def __init__(self):
        r"""
        :param _Domain: 来源的领域标识（脱敏）
注意：此字段可能返回 null，表示取不到有效值。
        :type Domain: str
        :param _Topic: 来源的主题标识（脱敏）
注意：此字段可能返回 null，表示取不到有效值。
        :type Topic: str
        """
        self._Domain = None
        self._Topic = None

    @property
    def Domain(self):
        r"""来源的领域标识（脱敏）
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Domain

    @Domain.setter
    def Domain(self, Domain):
        self._Domain = Domain

    @property
    def Topic(self):
        r"""来源的主题标识（脱敏）
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Topic

    @Topic.setter
    def Topic(self, Topic):
        self._Topic = Topic


    def _deserialize(self, params):
        self._Domain = params.get("Domain")
        self._Topic = params.get("Topic")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class MemoryEvolutionTodo(AbstractModel):
    r"""跨 Agent 待办里的一轮进化：MemoryEvolution 的字段加上所属 Agent 与版本

    """

    def __init__(self):
        r"""
        :param _EvolutionId: <p>进化记录 ID</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type EvolutionId: str
        :param _Status: <p>整体状态：GENERATING（生成中）/ PENDING_REVIEW（待审）/ SUBMITTING（提交中）/ SUCCEEDED（成功）/ REJECTED（已驳回）/ FAILED（失败）/ EXPIRED（已过期）</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Status: str
        :param _ReviewStatus: <p>审核状态：PENDING（待审核）/ APPROVED（已通过）/ PARTIALLY_APPROVED（部分通过）/ REJECTED（已驳回）/ INVALID（已失效）。由 Status 与审批记录派生，不适用时不返回</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type ReviewStatus: str
        :param _EffectStatus: <p>生效状态：APPLYING（生效中）/ EFFECTIVE（已生效）/ PARTIALLY_EFFECTIVE（部分生效，暂无数据来源，现阶段不会出现）/ FAILED（生效失败）。不适用时不返回；调用方对未知取值需兜底</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type EffectStatus: str
        :param _ChangeCount: <p>这一轮的变更总数</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type ChangeCount: int
        :param _RejectedChangeCount: <p>被单条驳回（本轮不发布）的变更数</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type RejectedChangeCount: int
        :param _UnconfirmedConflictGroupCount: <p>还没选边的冲突组数（被单条驳回的变更不计）。大于 0 时不能批准</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type UnconfirmedConflictGroupCount: int
        :param _CreatedTime: <p>创建时间（RFC3339，UTC）</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type CreatedTime: str
        :param _ExpiredTime: <p>到期时间（RFC3339，UTC），估算值：创建时间 + 72 小时</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type ExpiredTime: str
        :param _AgentId: <p>Agent 业务 ID</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type AgentId: str
        :param _AgentName: <p>Agent 名称</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type AgentName: str
        :param _VersionId: <p>Agent 版本 ID（十进制字符串）</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type VersionId: str
        :param _VersionName: <p>版本名称，如 prod-3</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type VersionName: str
        """
        self._EvolutionId = None
        self._Status = None
        self._ReviewStatus = None
        self._EffectStatus = None
        self._ChangeCount = None
        self._RejectedChangeCount = None
        self._UnconfirmedConflictGroupCount = None
        self._CreatedTime = None
        self._ExpiredTime = None
        self._AgentId = None
        self._AgentName = None
        self._VersionId = None
        self._VersionName = None

    @property
    def EvolutionId(self):
        r"""<p>进化记录 ID</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._EvolutionId

    @EvolutionId.setter
    def EvolutionId(self, EvolutionId):
        self._EvolutionId = EvolutionId

    @property
    def Status(self):
        r"""<p>整体状态：GENERATING（生成中）/ PENDING_REVIEW（待审）/ SUBMITTING（提交中）/ SUCCEEDED（成功）/ REJECTED（已驳回）/ FAILED（失败）/ EXPIRED（已过期）</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Status

    @Status.setter
    def Status(self, Status):
        self._Status = Status

    @property
    def ReviewStatus(self):
        r"""<p>审核状态：PENDING（待审核）/ APPROVED（已通过）/ PARTIALLY_APPROVED（部分通过）/ REJECTED（已驳回）/ INVALID（已失效）。由 Status 与审批记录派生，不适用时不返回</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._ReviewStatus

    @ReviewStatus.setter
    def ReviewStatus(self, ReviewStatus):
        self._ReviewStatus = ReviewStatus

    @property
    def EffectStatus(self):
        r"""<p>生效状态：APPLYING（生效中）/ EFFECTIVE（已生效）/ PARTIALLY_EFFECTIVE（部分生效，暂无数据来源，现阶段不会出现）/ FAILED（生效失败）。不适用时不返回；调用方对未知取值需兜底</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._EffectStatus

    @EffectStatus.setter
    def EffectStatus(self, EffectStatus):
        self._EffectStatus = EffectStatus

    @property
    def ChangeCount(self):
        r"""<p>这一轮的变更总数</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._ChangeCount

    @ChangeCount.setter
    def ChangeCount(self, ChangeCount):
        self._ChangeCount = ChangeCount

    @property
    def RejectedChangeCount(self):
        r"""<p>被单条驳回（本轮不发布）的变更数</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._RejectedChangeCount

    @RejectedChangeCount.setter
    def RejectedChangeCount(self, RejectedChangeCount):
        self._RejectedChangeCount = RejectedChangeCount

    @property
    def UnconfirmedConflictGroupCount(self):
        r"""<p>还没选边的冲突组数（被单条驳回的变更不计）。大于 0 时不能批准</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._UnconfirmedConflictGroupCount

    @UnconfirmedConflictGroupCount.setter
    def UnconfirmedConflictGroupCount(self, UnconfirmedConflictGroupCount):
        self._UnconfirmedConflictGroupCount = UnconfirmedConflictGroupCount

    @property
    def CreatedTime(self):
        r"""<p>创建时间（RFC3339，UTC）</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._CreatedTime

    @CreatedTime.setter
    def CreatedTime(self, CreatedTime):
        self._CreatedTime = CreatedTime

    @property
    def ExpiredTime(self):
        r"""<p>到期时间（RFC3339，UTC），估算值：创建时间 + 72 小时</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._ExpiredTime

    @ExpiredTime.setter
    def ExpiredTime(self, ExpiredTime):
        self._ExpiredTime = ExpiredTime

    @property
    def AgentId(self):
        r"""<p>Agent 业务 ID</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._AgentId

    @AgentId.setter
    def AgentId(self, AgentId):
        self._AgentId = AgentId

    @property
    def AgentName(self):
        r"""<p>Agent 名称</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._AgentName

    @AgentName.setter
    def AgentName(self, AgentName):
        self._AgentName = AgentName

    @property
    def VersionId(self):
        r"""<p>Agent 版本 ID（十进制字符串）</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._VersionId

    @VersionId.setter
    def VersionId(self, VersionId):
        self._VersionId = VersionId

    @property
    def VersionName(self):
        r"""<p>版本名称，如 prod-3</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._VersionName

    @VersionName.setter
    def VersionName(self, VersionName):
        self._VersionName = VersionName


    def _deserialize(self, params):
        self._EvolutionId = params.get("EvolutionId")
        self._Status = params.get("Status")
        self._ReviewStatus = params.get("ReviewStatus")
        self._EffectStatus = params.get("EffectStatus")
        self._ChangeCount = params.get("ChangeCount")
        self._RejectedChangeCount = params.get("RejectedChangeCount")
        self._UnconfirmedConflictGroupCount = params.get("UnconfirmedConflictGroupCount")
        self._CreatedTime = params.get("CreatedTime")
        self._ExpiredTime = params.get("ExpiredTime")
        self._AgentId = params.get("AgentId")
        self._AgentName = params.get("AgentName")
        self._VersionId = params.get("VersionId")
        self._VersionName = params.get("VersionName")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class MemoryImportStatus(AbstractModel):
    r"""一次导入的状态

    """

    def __init__(self):
        r"""
        :param _ImportId: <p>导入 ID</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type ImportId: str
        :param _Status: <p>导入状态：RUNNING（处理中）/ SUCCEEDED（全部成功）/ PARTIAL_FAILED（部分段失败或未提交）/ FAILED（全部失败）/ NEEDS_REVIEW（待核对）。进入终态时概览已刷新（刷新重试用尽的情况除外）</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Status: str
        :param _SegmentCount: <p>切分后的总段数</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type SegmentCount: int
        :param _SubmittedCount: <p>已提交给平台的段数；小于 SegmentCount 说明提交中途失败</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type SubmittedCount: int
        :param _SucceededCount: <p>平台处理成功的段数。不等于写入的条目数</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type SucceededCount: int
        :param _FailedCount: <p>平台处理失败的段数</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type FailedCount: int
        :param _Operator: <p>操作人</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Operator: :class:`tencentcloud.workbuddyenterprise.v20260709.models.MemberRef`
        :param _CreatedTime: <p>创建时间（RFC3339，UTC）</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type CreatedTime: str
        :param _FinishedTime: <p>结束时间（RFC3339，UTC），未结束不返回</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type FinishedTime: str
        """
        self._ImportId = None
        self._Status = None
        self._SegmentCount = None
        self._SubmittedCount = None
        self._SucceededCount = None
        self._FailedCount = None
        self._Operator = None
        self._CreatedTime = None
        self._FinishedTime = None

    @property
    def ImportId(self):
        r"""<p>导入 ID</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._ImportId

    @ImportId.setter
    def ImportId(self, ImportId):
        self._ImportId = ImportId

    @property
    def Status(self):
        r"""<p>导入状态：RUNNING（处理中）/ SUCCEEDED（全部成功）/ PARTIAL_FAILED（部分段失败或未提交）/ FAILED（全部失败）/ NEEDS_REVIEW（待核对）。进入终态时概览已刷新（刷新重试用尽的情况除外）</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Status

    @Status.setter
    def Status(self, Status):
        self._Status = Status

    @property
    def SegmentCount(self):
        r"""<p>切分后的总段数</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._SegmentCount

    @SegmentCount.setter
    def SegmentCount(self, SegmentCount):
        self._SegmentCount = SegmentCount

    @property
    def SubmittedCount(self):
        r"""<p>已提交给平台的段数；小于 SegmentCount 说明提交中途失败</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._SubmittedCount

    @SubmittedCount.setter
    def SubmittedCount(self, SubmittedCount):
        self._SubmittedCount = SubmittedCount

    @property
    def SucceededCount(self):
        r"""<p>平台处理成功的段数。不等于写入的条目数</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._SucceededCount

    @SucceededCount.setter
    def SucceededCount(self, SucceededCount):
        self._SucceededCount = SucceededCount

    @property
    def FailedCount(self):
        r"""<p>平台处理失败的段数</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._FailedCount

    @FailedCount.setter
    def FailedCount(self, FailedCount):
        self._FailedCount = FailedCount

    @property
    def Operator(self):
        r"""<p>操作人</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: :class:`tencentcloud.workbuddyenterprise.v20260709.models.MemberRef`
        """
        return self._Operator

    @Operator.setter
    def Operator(self, Operator):
        self._Operator = Operator

    @property
    def CreatedTime(self):
        r"""<p>创建时间（RFC3339，UTC）</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._CreatedTime

    @CreatedTime.setter
    def CreatedTime(self, CreatedTime):
        self._CreatedTime = CreatedTime

    @property
    def FinishedTime(self):
        r"""<p>结束时间（RFC3339，UTC），未结束不返回</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._FinishedTime

    @FinishedTime.setter
    def FinishedTime(self, FinishedTime):
        self._FinishedTime = FinishedTime


    def _deserialize(self, params):
        self._ImportId = params.get("ImportId")
        self._Status = params.get("Status")
        self._SegmentCount = params.get("SegmentCount")
        self._SubmittedCount = params.get("SubmittedCount")
        self._SucceededCount = params.get("SucceededCount")
        self._FailedCount = params.get("FailedCount")
        if params.get("Operator") is not None:
            self._Operator = MemberRef()
            self._Operator._deserialize(params.get("Operator"))
        self._CreatedTime = params.get("CreatedTime")
        self._FinishedTime = params.get("FinishedTime")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class MemoryScopeSummary(AbstractModel):
    r"""一级记忆（Agent 级或个人级）的概览与最近一次修改 / 导入

    """

    def __init__(self):
        r"""
        :param _Visible: 调用者是否可见该级记忆。Agent 级仅创建人与管理员可见，其他人为 false 且不含任何内容
注意：此字段可能返回 null，表示取不到有效值。
        :type Visible: bool
        :param _Summary: 平台已保存的概览，空串表示尚未生成或还没有记忆。只读已保存的，不触发重新生成，可能落后于最新写入
注意：此字段可能返回 null，表示取不到有效值。
        :type Summary: str
        :param _GeneratedTime: 概览的生成时间（RFC3339，UTC）；没有概览时不返回
注意：此字段可能返回 null，表示取不到有效值。
        :type GeneratedTime: str
        :param _SummaryUnavailable: 为 true 表示读取概览失败（平台暂时不可用），应提示稍后重试，不能当作“尚无概览”；最近一次修改 / 导入来自本地记录，不受影响
注意：此字段可能返回 null，表示取不到有效值。
        :type SummaryUnavailable: bool
        :param _LatestEdit: 最近一次对话修改；没修改过不返回
注意：此字段可能返回 null，表示取不到有效值。
        :type LatestEdit: :class:`tencentcloud.workbuddyenterprise.v20260709.models.MemoryEditStatus`
        :param _LatestImport: 最近一次导入；没导入过不返回
注意：此字段可能返回 null，表示取不到有效值。
        :type LatestImport: :class:`tencentcloud.workbuddyenterprise.v20260709.models.MemoryImportStatus`
        """
        self._Visible = None
        self._Summary = None
        self._GeneratedTime = None
        self._SummaryUnavailable = None
        self._LatestEdit = None
        self._LatestImport = None

    @property
    def Visible(self):
        r"""调用者是否可见该级记忆。Agent 级仅创建人与管理员可见，其他人为 false 且不含任何内容
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: bool
        """
        return self._Visible

    @Visible.setter
    def Visible(self, Visible):
        self._Visible = Visible

    @property
    def Summary(self):
        r"""平台已保存的概览，空串表示尚未生成或还没有记忆。只读已保存的，不触发重新生成，可能落后于最新写入
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Summary

    @Summary.setter
    def Summary(self, Summary):
        self._Summary = Summary

    @property
    def GeneratedTime(self):
        r"""概览的生成时间（RFC3339，UTC）；没有概览时不返回
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._GeneratedTime

    @GeneratedTime.setter
    def GeneratedTime(self, GeneratedTime):
        self._GeneratedTime = GeneratedTime

    @property
    def SummaryUnavailable(self):
        r"""为 true 表示读取概览失败（平台暂时不可用），应提示稍后重试，不能当作“尚无概览”；最近一次修改 / 导入来自本地记录，不受影响
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: bool
        """
        return self._SummaryUnavailable

    @SummaryUnavailable.setter
    def SummaryUnavailable(self, SummaryUnavailable):
        self._SummaryUnavailable = SummaryUnavailable

    @property
    def LatestEdit(self):
        r"""最近一次对话修改；没修改过不返回
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: :class:`tencentcloud.workbuddyenterprise.v20260709.models.MemoryEditStatus`
        """
        return self._LatestEdit

    @LatestEdit.setter
    def LatestEdit(self, LatestEdit):
        self._LatestEdit = LatestEdit

    @property
    def LatestImport(self):
        r"""最近一次导入；没导入过不返回
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: :class:`tencentcloud.workbuddyenterprise.v20260709.models.MemoryImportStatus`
        """
        return self._LatestImport

    @LatestImport.setter
    def LatestImport(self, LatestImport):
        self._LatestImport = LatestImport


    def _deserialize(self, params):
        self._Visible = params.get("Visible")
        self._Summary = params.get("Summary")
        self._GeneratedTime = params.get("GeneratedTime")
        self._SummaryUnavailable = params.get("SummaryUnavailable")
        if params.get("LatestEdit") is not None:
            self._LatestEdit = MemoryEditStatus()
            self._LatestEdit._deserialize(params.get("LatestEdit"))
        if params.get("LatestImport") is not None:
            self._LatestImport = MemoryImportStatus()
            self._LatestImport._deserialize(params.get("LatestImport"))
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class MessageEvent(AbstractModel):
    r"""消息事件

    """

    def __init__(self):
        r"""
        :param _Sequence: <p>序号</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Sequence: int
        :param _EventType: <p>类型 USER/TOOL/ASSISTANT</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type EventType: str
        :param _OccurredAt: <p>发生时间 ISO8601</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type OccurredAt: str
        :param _Message: <p>消息内容</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Message: :class:`tencentcloud.workbuddyenterprise.v20260709.models.MessageEventMessage`
        :param _ToolCall: <p>工具调用</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type ToolCall: :class:`tencentcloud.workbuddyenterprise.v20260709.models.MessageEventToolCall`
        """
        self._Sequence = None
        self._EventType = None
        self._OccurredAt = None
        self._Message = None
        self._ToolCall = None

    @property
    def Sequence(self):
        r"""<p>序号</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._Sequence

    @Sequence.setter
    def Sequence(self, Sequence):
        self._Sequence = Sequence

    @property
    def EventType(self):
        r"""<p>类型 USER/TOOL/ASSISTANT</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._EventType

    @EventType.setter
    def EventType(self, EventType):
        self._EventType = EventType

    @property
    def OccurredAt(self):
        r"""<p>发生时间 ISO8601</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._OccurredAt

    @OccurredAt.setter
    def OccurredAt(self, OccurredAt):
        self._OccurredAt = OccurredAt

    @property
    def Message(self):
        r"""<p>消息内容</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: :class:`tencentcloud.workbuddyenterprise.v20260709.models.MessageEventMessage`
        """
        return self._Message

    @Message.setter
    def Message(self, Message):
        self._Message = Message

    @property
    def ToolCall(self):
        r"""<p>工具调用</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: :class:`tencentcloud.workbuddyenterprise.v20260709.models.MessageEventToolCall`
        """
        return self._ToolCall

    @ToolCall.setter
    def ToolCall(self, ToolCall):
        self._ToolCall = ToolCall


    def _deserialize(self, params):
        self._Sequence = params.get("Sequence")
        self._EventType = params.get("EventType")
        self._OccurredAt = params.get("OccurredAt")
        if params.get("Message") is not None:
            self._Message = MessageEventMessage()
            self._Message._deserialize(params.get("Message"))
        if params.get("ToolCall") is not None:
            self._ToolCall = MessageEventToolCall()
            self._ToolCall._deserialize(params.get("ToolCall"))
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class MessageEventContentBlock(AbstractModel):
    r"""消息中的文本片段或附件引用，按顺序组成用户可见内容。

    """

    def __init__(self):
        r"""
        :param _Type: <p>内容块类型，用于区分文本和附件。</p><p>枚举值：</p><ul><li>TEXT： 文本内容块，使用 Text 字段。</li><li>ATTACHMENT： 附件内容块，使用 ArtifactId 和 FileName 字段。</li></ul>
        :type Type: str
        :param _Text: <p>文本内容块的文本；Type 为 TEXT 时用于按顺序展示用户输入。</p>
        :type Text: str
        :param _ArtifactId: <p>附件对应的会话物料 ID，Type 为 ATTACHMENT 时用于识别附件并获取下载链接。</p>
        :type ArtifactId: str
        :param _FileName: <p>附件展示文件名，Type 为 ATTACHMENT 时可用于展示文件控件。</p>
        :type FileName: str
        """
        self._Type = None
        self._Text = None
        self._ArtifactId = None
        self._FileName = None

    @property
    def Type(self):
        r"""<p>内容块类型，用于区分文本和附件。</p><p>枚举值：</p><ul><li>TEXT： 文本内容块，使用 Text 字段。</li><li>ATTACHMENT： 附件内容块，使用 ArtifactId 和 FileName 字段。</li></ul>
        :rtype: str
        """
        return self._Type

    @Type.setter
    def Type(self, Type):
        self._Type = Type

    @property
    def Text(self):
        r"""<p>文本内容块的文本；Type 为 TEXT 时用于按顺序展示用户输入。</p>
        :rtype: str
        """
        return self._Text

    @Text.setter
    def Text(self, Text):
        self._Text = Text

    @property
    def ArtifactId(self):
        r"""<p>附件对应的会话物料 ID，Type 为 ATTACHMENT 时用于识别附件并获取下载链接。</p>
        :rtype: str
        """
        return self._ArtifactId

    @ArtifactId.setter
    def ArtifactId(self, ArtifactId):
        self._ArtifactId = ArtifactId

    @property
    def FileName(self):
        r"""<p>附件展示文件名，Type 为 ATTACHMENT 时可用于展示文件控件。</p>
        :rtype: str
        """
        return self._FileName

    @FileName.setter
    def FileName(self, FileName):
        self._FileName = FileName


    def _deserialize(self, params):
        self._Type = params.get("Type")
        self._Text = params.get("Text")
        self._ArtifactId = params.get("ArtifactId")
        self._FileName = params.get("FileName")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class MessageEventMessage(AbstractModel):
    r"""消息内容

    """

    def __init__(self):
        r"""
        :param _Content: <p>文本内容</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Content: str
        :param _TokenUsage: <p>Token用量</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type TokenUsage: :class:`tencentcloud.workbuddyenterprise.v20260709.models.TokenUsage`
        :param _ContentBlockSet: <p>用户消息的有序内容块列表，包含文本和附件。</p><p>按顺序渲染各内容块；Type 为 TEXT 时显示 Text，为 ATTACHMENT 时可根据 FileName 和 ArtifactId 显示附件控件。有内容块时避免重复渲染 Content；内容块缺省时回退显示 Content。旧消息只有文件名时不能从文本推断附件 ID。</p>
        :type ContentBlockSet: list of MessageEventContentBlock
        """
        self._Content = None
        self._TokenUsage = None
        self._ContentBlockSet = None

    @property
    def Content(self):
        r"""<p>文本内容</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Content

    @Content.setter
    def Content(self, Content):
        self._Content = Content

    @property
    def TokenUsage(self):
        r"""<p>Token用量</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: :class:`tencentcloud.workbuddyenterprise.v20260709.models.TokenUsage`
        """
        return self._TokenUsage

    @TokenUsage.setter
    def TokenUsage(self, TokenUsage):
        self._TokenUsage = TokenUsage

    @property
    def ContentBlockSet(self):
        r"""<p>用户消息的有序内容块列表，包含文本和附件。</p><p>按顺序渲染各内容块；Type 为 TEXT 时显示 Text，为 ATTACHMENT 时可根据 FileName 和 ArtifactId 显示附件控件。有内容块时避免重复渲染 Content；内容块缺省时回退显示 Content。旧消息只有文件名时不能从文本推断附件 ID。</p>
        :rtype: list of MessageEventContentBlock
        """
        return self._ContentBlockSet

    @ContentBlockSet.setter
    def ContentBlockSet(self, ContentBlockSet):
        self._ContentBlockSet = ContentBlockSet


    def _deserialize(self, params):
        self._Content = params.get("Content")
        if params.get("TokenUsage") is not None:
            self._TokenUsage = TokenUsage()
            self._TokenUsage._deserialize(params.get("TokenUsage"))
        if params.get("ContentBlockSet") is not None:
            self._ContentBlockSet = []
            for item in params.get("ContentBlockSet"):
                obj = MessageEventContentBlock()
                obj._deserialize(item)
                self._ContentBlockSet.append(obj)
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class MessageEventToolCall(AbstractModel):
    r"""工具调用

    """

    def __init__(self):
        r"""
        :param _ToolCallId: <p>调用ID</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type ToolCallId: str
        :param _ToolName: <p>工具名</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type ToolName: str
        :param _Status: <p>状态 PENDING/IN_PROGRESS/SUCCEEDED/FAILED</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Status: str
        :param _Input: <p>工具调用Input（已递归脱敏，JSON 字符串）</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Input: str
        :param _Output: <p>工具调用Output（已递归脱敏，JSON 字符串）</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Output: str
        :param _EndedAt: <p>结束时间</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type EndedAt: str
        :param _DurationMs: <p>耗时毫秒</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type DurationMs: int
        :param _StartedAt: <p>调用开始时间（RFC3339 格式）</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type StartedAt: str
        :param _ExpertId: 本次调用对应的业务专家 ID。
        :type ExpertId: str
        :param _ExpertName: 本次调用对应的专家名称。
        :type ExpertName: str
        :param _ExpertVersion: 执行时解析到的专家资源版本。
        :type ExpertVersion: str
        :param _SubAgentId: CBC 子代理执行实例 ID，可用于查询该次专家调用的消息事件。
        :type SubAgentId: str
        :param _SubAgentName: CBC 子代理定义名称。
        :type SubAgentName: str
        :param _ParentToolCallId: 父会话中触发本次子代理执行的工具调用 ID。
        :type ParentToolCallId: str
        """
        self._ToolCallId = None
        self._ToolName = None
        self._Status = None
        self._Input = None
        self._Output = None
        self._EndedAt = None
        self._DurationMs = None
        self._StartedAt = None
        self._ExpertId = None
        self._ExpertName = None
        self._ExpertVersion = None
        self._SubAgentId = None
        self._SubAgentName = None
        self._ParentToolCallId = None

    @property
    def ToolCallId(self):
        r"""<p>调用ID</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._ToolCallId

    @ToolCallId.setter
    def ToolCallId(self, ToolCallId):
        self._ToolCallId = ToolCallId

    @property
    def ToolName(self):
        r"""<p>工具名</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._ToolName

    @ToolName.setter
    def ToolName(self, ToolName):
        self._ToolName = ToolName

    @property
    def Status(self):
        r"""<p>状态 PENDING/IN_PROGRESS/SUCCEEDED/FAILED</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Status

    @Status.setter
    def Status(self, Status):
        self._Status = Status

    @property
    def Input(self):
        r"""<p>工具调用Input（已递归脱敏，JSON 字符串）</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Input

    @Input.setter
    def Input(self, Input):
        self._Input = Input

    @property
    def Output(self):
        r"""<p>工具调用Output（已递归脱敏，JSON 字符串）</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Output

    @Output.setter
    def Output(self, Output):
        self._Output = Output

    @property
    def EndedAt(self):
        r"""<p>结束时间</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._EndedAt

    @EndedAt.setter
    def EndedAt(self, EndedAt):
        self._EndedAt = EndedAt

    @property
    def DurationMs(self):
        r"""<p>耗时毫秒</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._DurationMs

    @DurationMs.setter
    def DurationMs(self, DurationMs):
        self._DurationMs = DurationMs

    @property
    def StartedAt(self):
        r"""<p>调用开始时间（RFC3339 格式）</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._StartedAt

    @StartedAt.setter
    def StartedAt(self, StartedAt):
        self._StartedAt = StartedAt

    @property
    def ExpertId(self):
        r"""本次调用对应的业务专家 ID。
        :rtype: str
        """
        return self._ExpertId

    @ExpertId.setter
    def ExpertId(self, ExpertId):
        self._ExpertId = ExpertId

    @property
    def ExpertName(self):
        r"""本次调用对应的专家名称。
        :rtype: str
        """
        return self._ExpertName

    @ExpertName.setter
    def ExpertName(self, ExpertName):
        self._ExpertName = ExpertName

    @property
    def ExpertVersion(self):
        r"""执行时解析到的专家资源版本。
        :rtype: str
        """
        return self._ExpertVersion

    @ExpertVersion.setter
    def ExpertVersion(self, ExpertVersion):
        self._ExpertVersion = ExpertVersion

    @property
    def SubAgentId(self):
        r"""CBC 子代理执行实例 ID，可用于查询该次专家调用的消息事件。
        :rtype: str
        """
        return self._SubAgentId

    @SubAgentId.setter
    def SubAgentId(self, SubAgentId):
        self._SubAgentId = SubAgentId

    @property
    def SubAgentName(self):
        r"""CBC 子代理定义名称。
        :rtype: str
        """
        return self._SubAgentName

    @SubAgentName.setter
    def SubAgentName(self, SubAgentName):
        self._SubAgentName = SubAgentName

    @property
    def ParentToolCallId(self):
        r"""父会话中触发本次子代理执行的工具调用 ID。
        :rtype: str
        """
        return self._ParentToolCallId

    @ParentToolCallId.setter
    def ParentToolCallId(self, ParentToolCallId):
        self._ParentToolCallId = ParentToolCallId


    def _deserialize(self, params):
        self._ToolCallId = params.get("ToolCallId")
        self._ToolName = params.get("ToolName")
        self._Status = params.get("Status")
        self._Input = params.get("Input")
        self._Output = params.get("Output")
        self._EndedAt = params.get("EndedAt")
        self._DurationMs = params.get("DurationMs")
        self._StartedAt = params.get("StartedAt")
        self._ExpertId = params.get("ExpertId")
        self._ExpertName = params.get("ExpertName")
        self._ExpertVersion = params.get("ExpertVersion")
        self._SubAgentId = params.get("SubAgentId")
        self._SubAgentName = params.get("SubAgentName")
        self._ParentToolCallId = params.get("ParentToolCallId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class MigrateAgentSessionRequest(AbstractModel):
    r"""MigrateAgentSession请求参数结构体

    """

    def __init__(self):
        r"""
        :param _SessionId: <p>待迁移的会话 ID（必填）</p>
        :type SessionId: str
        :param _AgentId: <p>目标 Agent 业务 ID（必填），必须与 Session 原 Agent 相同</p>
        :type AgentId: str
        :param _TargetVersionId: <p>目标版本 ID（必填，字符串形式）。需归属同一 Agent 且未被废弃</p>
        :type TargetVersionId: str
        """
        self._SessionId = None
        self._AgentId = None
        self._TargetVersionId = None

    @property
    def SessionId(self):
        r"""<p>待迁移的会话 ID（必填）</p>
        :rtype: str
        """
        return self._SessionId

    @SessionId.setter
    def SessionId(self, SessionId):
        self._SessionId = SessionId

    @property
    def AgentId(self):
        r"""<p>目标 Agent 业务 ID（必填），必须与 Session 原 Agent 相同</p>
        :rtype: str
        """
        return self._AgentId

    @AgentId.setter
    def AgentId(self, AgentId):
        self._AgentId = AgentId

    @property
    def TargetVersionId(self):
        r"""<p>目标版本 ID（必填，字符串形式）。需归属同一 Agent 且未被废弃</p>
        :rtype: str
        """
        return self._TargetVersionId

    @TargetVersionId.setter
    def TargetVersionId(self, TargetVersionId):
        self._TargetVersionId = TargetVersionId


    def _deserialize(self, params):
        self._SessionId = params.get("SessionId")
        self._AgentId = params.get("AgentId")
        self._TargetVersionId = params.get("TargetVersionId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class MigrateAgentSessionResponse(AbstractModel):
    r"""MigrateAgentSession返回参数结构体

    """

    def __init__(self):
        r"""
        :param _SessionId: <p>会话 ID（回显原值，保持不变）</p>
        :type SessionId: str
        :param _Status: <p>迁移后的会话状态</p>
        :type Status: str
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._SessionId = None
        self._Status = None
        self._RequestId = None

    @property
    def SessionId(self):
        r"""<p>会话 ID（回显原值，保持不变）</p>
        :rtype: str
        """
        return self._SessionId

    @SessionId.setter
    def SessionId(self, SessionId):
        self._SessionId = SessionId

    @property
    def Status(self):
        r"""<p>迁移后的会话状态</p>
        :rtype: str
        """
        return self._Status

    @Status.setter
    def Status(self, Status):
        self._Status = Status

    @property
    def RequestId(self):
        r"""唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        self._SessionId = params.get("SessionId")
        self._Status = params.get("Status")
        self._RequestId = params.get("RequestId")


class ModifyAgentA2AConfigRequest(AbstractModel):
    r"""ModifyAgentA2AConfig请求参数结构体

    """

    def __init__(self):
        r"""
        :param _AgentId: <p>Agent 业务 ID</p>
        :type AgentId: str
        :param _A2AEnabled: <p>Agent 级唯一 A2A 开关</p>
        :type A2AEnabled: bool
        :param _A2ASkillSet: <p>A2A 技能集合（原 A2ASkills）</p>
        :type A2ASkillSet: list of A2ASkillInput
        """
        self._AgentId = None
        self._A2AEnabled = None
        self._A2ASkillSet = None

    @property
    def AgentId(self):
        r"""<p>Agent 业务 ID</p>
        :rtype: str
        """
        return self._AgentId

    @AgentId.setter
    def AgentId(self, AgentId):
        self._AgentId = AgentId

    @property
    def A2AEnabled(self):
        r"""<p>Agent 级唯一 A2A 开关</p>
        :rtype: bool
        """
        return self._A2AEnabled

    @A2AEnabled.setter
    def A2AEnabled(self, A2AEnabled):
        self._A2AEnabled = A2AEnabled

    @property
    def A2ASkillSet(self):
        r"""<p>A2A 技能集合（原 A2ASkills）</p>
        :rtype: list of A2ASkillInput
        """
        return self._A2ASkillSet

    @A2ASkillSet.setter
    def A2ASkillSet(self, A2ASkillSet):
        self._A2ASkillSet = A2ASkillSet


    def _deserialize(self, params):
        self._AgentId = params.get("AgentId")
        self._A2AEnabled = params.get("A2AEnabled")
        if params.get("A2ASkillSet") is not None:
            self._A2ASkillSet = []
            for item in params.get("A2ASkillSet"):
                obj = A2ASkillInput()
                obj._deserialize(item)
                self._A2ASkillSet.append(obj)
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ModifyAgentA2AConfigResponse(AbstractModel):
    r"""ModifyAgentA2AConfig返回参数结构体

    """

    def __init__(self):
        r"""
        :param _AgentId: <p>Agent 业务 ID</p>
        :type AgentId: str
        :param _AgentName: <p>Agent 名称</p>
        :type AgentName: str
        :param _Description: <p>Agent 描述</p>
        :type Description: str
        :param _AvatarUrl: <p>头像 URL</p>
        :type AvatarUrl: str
        :param _IsDebug: <p>是否调试 Agent</p>
        :type IsDebug: bool
        :param _CreatedTime: <p>创建时间（RFC3339）</p>
        :type CreatedTime: str
        :param _ModifiedTime: <p>更新时间（RFC3339）</p>
        :type ModifiedTime: str
        :param _RoutingSet: <p>流量路由配置（VersionId 恒为字符串，防 JS 精度丢失）</p>
        :type RoutingSet: list of RoutingItem
        :param _A2AConfig: <p>A2A 对外互通配置与注册态（只读回显；原四个平铺字段收进结构）</p>
        :type A2AConfig: :class:`tencentcloud.workbuddyenterprise.v20260709.models.A2AConfig`
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._AgentId = None
        self._AgentName = None
        self._Description = None
        self._AvatarUrl = None
        self._IsDebug = None
        self._CreatedTime = None
        self._ModifiedTime = None
        self._RoutingSet = None
        self._A2AConfig = None
        self._RequestId = None

    @property
    def AgentId(self):
        r"""<p>Agent 业务 ID</p>
        :rtype: str
        """
        return self._AgentId

    @AgentId.setter
    def AgentId(self, AgentId):
        self._AgentId = AgentId

    @property
    def AgentName(self):
        r"""<p>Agent 名称</p>
        :rtype: str
        """
        return self._AgentName

    @AgentName.setter
    def AgentName(self, AgentName):
        self._AgentName = AgentName

    @property
    def Description(self):
        r"""<p>Agent 描述</p>
        :rtype: str
        """
        return self._Description

    @Description.setter
    def Description(self, Description):
        self._Description = Description

    @property
    def AvatarUrl(self):
        r"""<p>头像 URL</p>
        :rtype: str
        """
        return self._AvatarUrl

    @AvatarUrl.setter
    def AvatarUrl(self, AvatarUrl):
        self._AvatarUrl = AvatarUrl

    @property
    def IsDebug(self):
        r"""<p>是否调试 Agent</p>
        :rtype: bool
        """
        return self._IsDebug

    @IsDebug.setter
    def IsDebug(self, IsDebug):
        self._IsDebug = IsDebug

    @property
    def CreatedTime(self):
        r"""<p>创建时间（RFC3339）</p>
        :rtype: str
        """
        return self._CreatedTime

    @CreatedTime.setter
    def CreatedTime(self, CreatedTime):
        self._CreatedTime = CreatedTime

    @property
    def ModifiedTime(self):
        r"""<p>更新时间（RFC3339）</p>
        :rtype: str
        """
        return self._ModifiedTime

    @ModifiedTime.setter
    def ModifiedTime(self, ModifiedTime):
        self._ModifiedTime = ModifiedTime

    @property
    def RoutingSet(self):
        r"""<p>流量路由配置（VersionId 恒为字符串，防 JS 精度丢失）</p>
        :rtype: list of RoutingItem
        """
        return self._RoutingSet

    @RoutingSet.setter
    def RoutingSet(self, RoutingSet):
        self._RoutingSet = RoutingSet

    @property
    def A2AConfig(self):
        r"""<p>A2A 对外互通配置与注册态（只读回显；原四个平铺字段收进结构）</p>
        :rtype: :class:`tencentcloud.workbuddyenterprise.v20260709.models.A2AConfig`
        """
        return self._A2AConfig

    @A2AConfig.setter
    def A2AConfig(self, A2AConfig):
        self._A2AConfig = A2AConfig

    @property
    def RequestId(self):
        r"""唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        self._AgentId = params.get("AgentId")
        self._AgentName = params.get("AgentName")
        self._Description = params.get("Description")
        self._AvatarUrl = params.get("AvatarUrl")
        self._IsDebug = params.get("IsDebug")
        self._CreatedTime = params.get("CreatedTime")
        self._ModifiedTime = params.get("ModifiedTime")
        if params.get("RoutingSet") is not None:
            self._RoutingSet = []
            for item in params.get("RoutingSet"):
                obj = RoutingItem()
                obj._deserialize(item)
                self._RoutingSet.append(obj)
        if params.get("A2AConfig") is not None:
            self._A2AConfig = A2AConfig()
            self._A2AConfig._deserialize(params.get("A2AConfig"))
        self._RequestId = params.get("RequestId")


class ModifyAgentMemoryEvolutionChangeRequest(AbstractModel):
    r"""ModifyAgentMemoryEvolutionChange请求参数结构体

    """

    def __init__(self):
        r"""
        :param _AgentId: Agent 业务 ID
        :type AgentId: str
        :param _VersionId: Agent 版本 ID（十进制字符串，与 DescribeAgentVersionList 返回的一致）。必须属于该 Agent；记忆按版本隔离
        :type VersionId: str
        :param _EvolutionId: 进化记录 ID（DescribeAgentMemoryEvolutionList / DescribeMemoryEvolutionReviewList 返回）
        :type EvolutionId: str
        :param _ChangeId: 变更 ID（DescribeAgentMemoryEvolution 返回的 ChangeSet[].ChangeId）
        :type ChangeId: str
        :param _Title: 新标题；未传不改；去除首尾空白后不能为空，最长 200 个字符
        :type Title: str
        :param _Body: 新正文；未传不改；不能为空，最长 10000 个字符
        :type Body: str
        :param _Rejected: true 驳回本条（本轮不发布）；false 取消驳回；未传不改
        :type Rejected: bool
        :param _RejectReason: 驳回原因，只在 Rejected=true 时使用，最长 512 个字符（超出截断）
        :type RejectReason: str
        :param _ConflictDecisionSet: 给本条变更下的冲突组选边；同一冲突组不能重复
        :type ConflictDecisionSet: list of MemoryConflictDecision
        """
        self._AgentId = None
        self._VersionId = None
        self._EvolutionId = None
        self._ChangeId = None
        self._Title = None
        self._Body = None
        self._Rejected = None
        self._RejectReason = None
        self._ConflictDecisionSet = None

    @property
    def AgentId(self):
        r"""Agent 业务 ID
        :rtype: str
        """
        return self._AgentId

    @AgentId.setter
    def AgentId(self, AgentId):
        self._AgentId = AgentId

    @property
    def VersionId(self):
        r"""Agent 版本 ID（十进制字符串，与 DescribeAgentVersionList 返回的一致）。必须属于该 Agent；记忆按版本隔离
        :rtype: str
        """
        return self._VersionId

    @VersionId.setter
    def VersionId(self, VersionId):
        self._VersionId = VersionId

    @property
    def EvolutionId(self):
        r"""进化记录 ID（DescribeAgentMemoryEvolutionList / DescribeMemoryEvolutionReviewList 返回）
        :rtype: str
        """
        return self._EvolutionId

    @EvolutionId.setter
    def EvolutionId(self, EvolutionId):
        self._EvolutionId = EvolutionId

    @property
    def ChangeId(self):
        r"""变更 ID（DescribeAgentMemoryEvolution 返回的 ChangeSet[].ChangeId）
        :rtype: str
        """
        return self._ChangeId

    @ChangeId.setter
    def ChangeId(self, ChangeId):
        self._ChangeId = ChangeId

    @property
    def Title(self):
        r"""新标题；未传不改；去除首尾空白后不能为空，最长 200 个字符
        :rtype: str
        """
        return self._Title

    @Title.setter
    def Title(self, Title):
        self._Title = Title

    @property
    def Body(self):
        r"""新正文；未传不改；不能为空，最长 10000 个字符
        :rtype: str
        """
        return self._Body

    @Body.setter
    def Body(self, Body):
        self._Body = Body

    @property
    def Rejected(self):
        r"""true 驳回本条（本轮不发布）；false 取消驳回；未传不改
        :rtype: bool
        """
        return self._Rejected

    @Rejected.setter
    def Rejected(self, Rejected):
        self._Rejected = Rejected

    @property
    def RejectReason(self):
        r"""驳回原因，只在 Rejected=true 时使用，最长 512 个字符（超出截断）
        :rtype: str
        """
        return self._RejectReason

    @RejectReason.setter
    def RejectReason(self, RejectReason):
        self._RejectReason = RejectReason

    @property
    def ConflictDecisionSet(self):
        r"""给本条变更下的冲突组选边；同一冲突组不能重复
        :rtype: list of MemoryConflictDecision
        """
        return self._ConflictDecisionSet

    @ConflictDecisionSet.setter
    def ConflictDecisionSet(self, ConflictDecisionSet):
        self._ConflictDecisionSet = ConflictDecisionSet


    def _deserialize(self, params):
        self._AgentId = params.get("AgentId")
        self._VersionId = params.get("VersionId")
        self._EvolutionId = params.get("EvolutionId")
        self._ChangeId = params.get("ChangeId")
        self._Title = params.get("Title")
        self._Body = params.get("Body")
        self._Rejected = params.get("Rejected")
        self._RejectReason = params.get("RejectReason")
        if params.get("ConflictDecisionSet") is not None:
            self._ConflictDecisionSet = []
            for item in params.get("ConflictDecisionSet"):
                obj = MemoryConflictDecision()
                obj._deserialize(item)
                self._ConflictDecisionSet.append(obj)
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ModifyAgentMemoryEvolutionChangeResponse(AbstractModel):
    r"""ModifyAgentMemoryEvolutionChange返回参数结构体

    """

    def __init__(self):
        r"""
        :param _Change: 修正后的该条变更
        :type Change: :class:`tencentcloud.workbuddyenterprise.v20260709.models.MemoryEvolutionChange`
        :param _UnconfirmedConflictGroupCount: 修正后这一轮仍未确认的冲突组数
        :type UnconfirmedConflictGroupCount: int
        :param _RejectedChangeCount: 修正后这一轮被单条驳回的变更数
        :type RejectedChangeCount: int
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._Change = None
        self._UnconfirmedConflictGroupCount = None
        self._RejectedChangeCount = None
        self._RequestId = None

    @property
    def Change(self):
        r"""修正后的该条变更
        :rtype: :class:`tencentcloud.workbuddyenterprise.v20260709.models.MemoryEvolutionChange`
        """
        return self._Change

    @Change.setter
    def Change(self, Change):
        self._Change = Change

    @property
    def UnconfirmedConflictGroupCount(self):
        r"""修正后这一轮仍未确认的冲突组数
        :rtype: int
        """
        return self._UnconfirmedConflictGroupCount

    @UnconfirmedConflictGroupCount.setter
    def UnconfirmedConflictGroupCount(self, UnconfirmedConflictGroupCount):
        self._UnconfirmedConflictGroupCount = UnconfirmedConflictGroupCount

    @property
    def RejectedChangeCount(self):
        r"""修正后这一轮被单条驳回的变更数
        :rtype: int
        """
        return self._RejectedChangeCount

    @RejectedChangeCount.setter
    def RejectedChangeCount(self, RejectedChangeCount):
        self._RejectedChangeCount = RejectedChangeCount

    @property
    def RequestId(self):
        r"""唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        if params.get("Change") is not None:
            self._Change = MemoryEvolutionChange()
            self._Change._deserialize(params.get("Change"))
        self._UnconfirmedConflictGroupCount = params.get("UnconfirmedConflictGroupCount")
        self._RejectedChangeCount = params.get("RejectedChangeCount")
        self._RequestId = params.get("RequestId")


class ModifyAgentRequest(AbstractModel):
    r"""ModifyAgent请求参数结构体

    """

    def __init__(self):
        r"""
        :param _AgentId: <p>Agent 业务 ID</p>
        :type AgentId: str
        :param _AgentName: <p>Agent 名称（可选，仅传递需要更新的字段）</p>
        :type AgentName: str
        :param _Description: <p>Agent 描述（可选）</p>
        :type Description: str
        :param _AvatarUrl: <p>头像 URL（可选）</p>
        :type AvatarUrl: str
        :param _MemoryEnabled: <p>agent记忆功能开关</p>
        :type MemoryEnabled: bool
        :param _MemoryEvolutionEnabled: <p>agent记忆进化开关</p>
        :type MemoryEvolutionEnabled: bool
        """
        self._AgentId = None
        self._AgentName = None
        self._Description = None
        self._AvatarUrl = None
        self._MemoryEnabled = None
        self._MemoryEvolutionEnabled = None

    @property
    def AgentId(self):
        r"""<p>Agent 业务 ID</p>
        :rtype: str
        """
        return self._AgentId

    @AgentId.setter
    def AgentId(self, AgentId):
        self._AgentId = AgentId

    @property
    def AgentName(self):
        r"""<p>Agent 名称（可选，仅传递需要更新的字段）</p>
        :rtype: str
        """
        return self._AgentName

    @AgentName.setter
    def AgentName(self, AgentName):
        self._AgentName = AgentName

    @property
    def Description(self):
        r"""<p>Agent 描述（可选）</p>
        :rtype: str
        """
        return self._Description

    @Description.setter
    def Description(self, Description):
        self._Description = Description

    @property
    def AvatarUrl(self):
        r"""<p>头像 URL（可选）</p>
        :rtype: str
        """
        return self._AvatarUrl

    @AvatarUrl.setter
    def AvatarUrl(self, AvatarUrl):
        self._AvatarUrl = AvatarUrl

    @property
    def MemoryEnabled(self):
        r"""<p>agent记忆功能开关</p>
        :rtype: bool
        """
        return self._MemoryEnabled

    @MemoryEnabled.setter
    def MemoryEnabled(self, MemoryEnabled):
        self._MemoryEnabled = MemoryEnabled

    @property
    def MemoryEvolutionEnabled(self):
        r"""<p>agent记忆进化开关</p>
        :rtype: bool
        """
        return self._MemoryEvolutionEnabled

    @MemoryEvolutionEnabled.setter
    def MemoryEvolutionEnabled(self, MemoryEvolutionEnabled):
        self._MemoryEvolutionEnabled = MemoryEvolutionEnabled


    def _deserialize(self, params):
        self._AgentId = params.get("AgentId")
        self._AgentName = params.get("AgentName")
        self._Description = params.get("Description")
        self._AvatarUrl = params.get("AvatarUrl")
        self._MemoryEnabled = params.get("MemoryEnabled")
        self._MemoryEvolutionEnabled = params.get("MemoryEvolutionEnabled")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ModifyAgentResponse(AbstractModel):
    r"""ModifyAgent返回参数结构体

    """

    def __init__(self):
        r"""
        :param _AgentId: <p>Agent 业务 ID</p>
        :type AgentId: str
        :param _AgentName: <p>Agent 名称</p>
        :type AgentName: str
        :param _Description: <p>Agent 描述</p>
        :type Description: str
        :param _AvatarUrl: <p>头像 URL</p>
        :type AvatarUrl: str
        :param _IsDebug: <p>是否调试 Agent</p>
        :type IsDebug: bool
        :param _CreatedTime: <p>创建时间（RFC3339）</p>
        :type CreatedTime: str
        :param _ModifiedTime: <p>更新时间（RFC3339）</p>
        :type ModifiedTime: str
        :param _RoutingSet: <p>流量路由配置（VersionId 恒为字符串，防 JS 精度丢失）</p>
        :type RoutingSet: list of RoutingItem
        :param _A2AConfig: <p>A2A 对外互通配置与注册态（只读回显；原四个平铺字段收进结构）</p>
        :type A2AConfig: :class:`tencentcloud.workbuddyenterprise.v20260709.models.A2AConfig`
        :param _AccountId: <p>绑定的 OneID 企业账号 ID。允许为空：未绑定的存量与新建 Agent 该字段缺省，绑定后回显绑定值</p>
        :type AccountId: str
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._AgentId = None
        self._AgentName = None
        self._Description = None
        self._AvatarUrl = None
        self._IsDebug = None
        self._CreatedTime = None
        self._ModifiedTime = None
        self._RoutingSet = None
        self._A2AConfig = None
        self._AccountId = None
        self._RequestId = None

    @property
    def AgentId(self):
        r"""<p>Agent 业务 ID</p>
        :rtype: str
        """
        return self._AgentId

    @AgentId.setter
    def AgentId(self, AgentId):
        self._AgentId = AgentId

    @property
    def AgentName(self):
        r"""<p>Agent 名称</p>
        :rtype: str
        """
        return self._AgentName

    @AgentName.setter
    def AgentName(self, AgentName):
        self._AgentName = AgentName

    @property
    def Description(self):
        r"""<p>Agent 描述</p>
        :rtype: str
        """
        return self._Description

    @Description.setter
    def Description(self, Description):
        self._Description = Description

    @property
    def AvatarUrl(self):
        r"""<p>头像 URL</p>
        :rtype: str
        """
        return self._AvatarUrl

    @AvatarUrl.setter
    def AvatarUrl(self, AvatarUrl):
        self._AvatarUrl = AvatarUrl

    @property
    def IsDebug(self):
        r"""<p>是否调试 Agent</p>
        :rtype: bool
        """
        return self._IsDebug

    @IsDebug.setter
    def IsDebug(self, IsDebug):
        self._IsDebug = IsDebug

    @property
    def CreatedTime(self):
        r"""<p>创建时间（RFC3339）</p>
        :rtype: str
        """
        return self._CreatedTime

    @CreatedTime.setter
    def CreatedTime(self, CreatedTime):
        self._CreatedTime = CreatedTime

    @property
    def ModifiedTime(self):
        r"""<p>更新时间（RFC3339）</p>
        :rtype: str
        """
        return self._ModifiedTime

    @ModifiedTime.setter
    def ModifiedTime(self, ModifiedTime):
        self._ModifiedTime = ModifiedTime

    @property
    def RoutingSet(self):
        r"""<p>流量路由配置（VersionId 恒为字符串，防 JS 精度丢失）</p>
        :rtype: list of RoutingItem
        """
        return self._RoutingSet

    @RoutingSet.setter
    def RoutingSet(self, RoutingSet):
        self._RoutingSet = RoutingSet

    @property
    def A2AConfig(self):
        r"""<p>A2A 对外互通配置与注册态（只读回显；原四个平铺字段收进结构）</p>
        :rtype: :class:`tencentcloud.workbuddyenterprise.v20260709.models.A2AConfig`
        """
        return self._A2AConfig

    @A2AConfig.setter
    def A2AConfig(self, A2AConfig):
        self._A2AConfig = A2AConfig

    @property
    def AccountId(self):
        r"""<p>绑定的 OneID 企业账号 ID。允许为空：未绑定的存量与新建 Agent 该字段缺省，绑定后回显绑定值</p>
        :rtype: str
        """
        return self._AccountId

    @AccountId.setter
    def AccountId(self, AccountId):
        self._AccountId = AccountId

    @property
    def RequestId(self):
        r"""唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        self._AgentId = params.get("AgentId")
        self._AgentName = params.get("AgentName")
        self._Description = params.get("Description")
        self._AvatarUrl = params.get("AvatarUrl")
        self._IsDebug = params.get("IsDebug")
        self._CreatedTime = params.get("CreatedTime")
        self._ModifiedTime = params.get("ModifiedTime")
        if params.get("RoutingSet") is not None:
            self._RoutingSet = []
            for item in params.get("RoutingSet"):
                obj = RoutingItem()
                obj._deserialize(item)
                self._RoutingSet.append(obj)
        if params.get("A2AConfig") is not None:
            self._A2AConfig = A2AConfig()
            self._A2AConfig._deserialize(params.get("A2AConfig"))
        self._AccountId = params.get("AccountId")
        self._RequestId = params.get("RequestId")


class ModifyAgentRoutingRequest(AbstractModel):
    r"""ModifyAgentRouting请求参数结构体

    """

    def __init__(self):
        r"""
        :param _AgentId: Agent 业务 ID
        :type AgentId: str
        :param _RoutingSet: 路由配置，覆盖式写入（与出参 AgentInfo.RoutingSet 命名对齐）
        :type RoutingSet: list of RoutingItem
        """
        self._AgentId = None
        self._RoutingSet = None

    @property
    def AgentId(self):
        r"""Agent 业务 ID
        :rtype: str
        """
        return self._AgentId

    @AgentId.setter
    def AgentId(self, AgentId):
        self._AgentId = AgentId

    @property
    def RoutingSet(self):
        r"""路由配置，覆盖式写入（与出参 AgentInfo.RoutingSet 命名对齐）
        :rtype: list of RoutingItem
        """
        return self._RoutingSet

    @RoutingSet.setter
    def RoutingSet(self, RoutingSet):
        self._RoutingSet = RoutingSet


    def _deserialize(self, params):
        self._AgentId = params.get("AgentId")
        if params.get("RoutingSet") is not None:
            self._RoutingSet = []
            for item in params.get("RoutingSet"):
                obj = RoutingItem()
                obj._deserialize(item)
                self._RoutingSet.append(obj)
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ModifyAgentRoutingResponse(AbstractModel):
    r"""ModifyAgentRouting返回参数结构体

    """

    def __init__(self):
        r"""
        :param _AgentId: Agent 业务 ID
        :type AgentId: str
        :param _AgentName: Agent 名称
        :type AgentName: str
        :param _Description: Agent 描述
        :type Description: str
        :param _AvatarUrl: 头像 URL
        :type AvatarUrl: str
        :param _IsDebug: 是否调试 Agent
        :type IsDebug: bool
        :param _CreatedTime: 创建时间（RFC3339）
        :type CreatedTime: str
        :param _ModifiedTime: 更新时间（RFC3339）
        :type ModifiedTime: str
        :param _RoutingSet: 流量路由配置（VersionId 恒为字符串，防 JS 精度丢失）
        :type RoutingSet: list of RoutingItem
        :param _A2AConfig: A2A 对外互通配置与注册态（只读回显；原四个平铺字段收进结构）
        :type A2AConfig: :class:`tencentcloud.workbuddyenterprise.v20260709.models.A2AConfig`
        :param _AccountId: 绑定的 OneID 企业账号 ID。允许为空：未绑定的存量与新建 Agent 该字段缺省，绑定后回显绑定值
        :type AccountId: str
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._AgentId = None
        self._AgentName = None
        self._Description = None
        self._AvatarUrl = None
        self._IsDebug = None
        self._CreatedTime = None
        self._ModifiedTime = None
        self._RoutingSet = None
        self._A2AConfig = None
        self._AccountId = None
        self._RequestId = None

    @property
    def AgentId(self):
        r"""Agent 业务 ID
        :rtype: str
        """
        return self._AgentId

    @AgentId.setter
    def AgentId(self, AgentId):
        self._AgentId = AgentId

    @property
    def AgentName(self):
        r"""Agent 名称
        :rtype: str
        """
        return self._AgentName

    @AgentName.setter
    def AgentName(self, AgentName):
        self._AgentName = AgentName

    @property
    def Description(self):
        r"""Agent 描述
        :rtype: str
        """
        return self._Description

    @Description.setter
    def Description(self, Description):
        self._Description = Description

    @property
    def AvatarUrl(self):
        r"""头像 URL
        :rtype: str
        """
        return self._AvatarUrl

    @AvatarUrl.setter
    def AvatarUrl(self, AvatarUrl):
        self._AvatarUrl = AvatarUrl

    @property
    def IsDebug(self):
        r"""是否调试 Agent
        :rtype: bool
        """
        return self._IsDebug

    @IsDebug.setter
    def IsDebug(self, IsDebug):
        self._IsDebug = IsDebug

    @property
    def CreatedTime(self):
        r"""创建时间（RFC3339）
        :rtype: str
        """
        return self._CreatedTime

    @CreatedTime.setter
    def CreatedTime(self, CreatedTime):
        self._CreatedTime = CreatedTime

    @property
    def ModifiedTime(self):
        r"""更新时间（RFC3339）
        :rtype: str
        """
        return self._ModifiedTime

    @ModifiedTime.setter
    def ModifiedTime(self, ModifiedTime):
        self._ModifiedTime = ModifiedTime

    @property
    def RoutingSet(self):
        r"""流量路由配置（VersionId 恒为字符串，防 JS 精度丢失）
        :rtype: list of RoutingItem
        """
        return self._RoutingSet

    @RoutingSet.setter
    def RoutingSet(self, RoutingSet):
        self._RoutingSet = RoutingSet

    @property
    def A2AConfig(self):
        r"""A2A 对外互通配置与注册态（只读回显；原四个平铺字段收进结构）
        :rtype: :class:`tencentcloud.workbuddyenterprise.v20260709.models.A2AConfig`
        """
        return self._A2AConfig

    @A2AConfig.setter
    def A2AConfig(self, A2AConfig):
        self._A2AConfig = A2AConfig

    @property
    def AccountId(self):
        r"""绑定的 OneID 企业账号 ID。允许为空：未绑定的存量与新建 Agent 该字段缺省，绑定后回显绑定值
        :rtype: str
        """
        return self._AccountId

    @AccountId.setter
    def AccountId(self, AccountId):
        self._AccountId = AccountId

    @property
    def RequestId(self):
        r"""唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        self._AgentId = params.get("AgentId")
        self._AgentName = params.get("AgentName")
        self._Description = params.get("Description")
        self._AvatarUrl = params.get("AvatarUrl")
        self._IsDebug = params.get("IsDebug")
        self._CreatedTime = params.get("CreatedTime")
        self._ModifiedTime = params.get("ModifiedTime")
        if params.get("RoutingSet") is not None:
            self._RoutingSet = []
            for item in params.get("RoutingSet"):
                obj = RoutingItem()
                obj._deserialize(item)
                self._RoutingSet.append(obj)
        if params.get("A2AConfig") is not None:
            self._A2AConfig = A2AConfig()
            self._A2AConfig._deserialize(params.get("A2AConfig"))
        self._AccountId = params.get("AccountId")
        self._RequestId = params.get("RequestId")


class ModifyAgentSessionRequest(AbstractModel):
    r"""ModifyAgentSession请求参数结构体

    """

    def __init__(self):
        r"""
        :param _SessionId: 会话 ID（必填）
        :type SessionId: str
        :param _AgentId: Agent 业务 ID（必填），用于归属校验，必须与会话原绑定的 Agent 一致
        :type AgentId: str
        :param _SessionName: 新的会话名称（可选）。去除首尾空白后需同时满足不超过 60 个字符且不超过 128 字节（约 42 个汉字），不允许纯空白；只在 SessionConfig 不传时必填
        :type SessionName: str
        :param _SessionConfig: 会话级临时配置（可选），六类：Skills / Experts / Mcp / SystemPrompt / Model / Envs。
        :type SessionConfig: :class:`tencentcloud.workbuddyenterprise.v20260709.models.SessionConfig`
        """
        self._SessionId = None
        self._AgentId = None
        self._SessionName = None
        self._SessionConfig = None

    @property
    def SessionId(self):
        r"""会话 ID（必填）
        :rtype: str
        """
        return self._SessionId

    @SessionId.setter
    def SessionId(self, SessionId):
        self._SessionId = SessionId

    @property
    def AgentId(self):
        r"""Agent 业务 ID（必填），用于归属校验，必须与会话原绑定的 Agent 一致
        :rtype: str
        """
        return self._AgentId

    @AgentId.setter
    def AgentId(self, AgentId):
        self._AgentId = AgentId

    @property
    def SessionName(self):
        r"""新的会话名称（可选）。去除首尾空白后需同时满足不超过 60 个字符且不超过 128 字节（约 42 个汉字），不允许纯空白；只在 SessionConfig 不传时必填
        :rtype: str
        """
        return self._SessionName

    @SessionName.setter
    def SessionName(self, SessionName):
        self._SessionName = SessionName

    @property
    def SessionConfig(self):
        r"""会话级临时配置（可选），六类：Skills / Experts / Mcp / SystemPrompt / Model / Envs。
        :rtype: :class:`tencentcloud.workbuddyenterprise.v20260709.models.SessionConfig`
        """
        return self._SessionConfig

    @SessionConfig.setter
    def SessionConfig(self, SessionConfig):
        self._SessionConfig = SessionConfig


    def _deserialize(self, params):
        self._SessionId = params.get("SessionId")
        self._AgentId = params.get("AgentId")
        self._SessionName = params.get("SessionName")
        if params.get("SessionConfig") is not None:
            self._SessionConfig = SessionConfig()
            self._SessionConfig._deserialize(params.get("SessionConfig"))
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ModifyAgentSessionResponse(AbstractModel):
    r"""ModifyAgentSession返回参数结构体

    """

    def __init__(self):
        r"""
        :param _SessionId: 会话 ID
        :type SessionId: str
        :param _SessionName: 修改后的会话名称（已去除首尾空白）；只改配置时回显会话当前名称
        :type SessionName: str
        :param _SessionConfigProcessed: 本次请求的 SessionConfig 是否已被服务端处理；请求带了配置且处理成功时为 true，未携带配置时缺省
        :type SessionConfigProcessed: bool
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._SessionId = None
        self._SessionName = None
        self._SessionConfigProcessed = None
        self._RequestId = None

    @property
    def SessionId(self):
        r"""会话 ID
        :rtype: str
        """
        return self._SessionId

    @SessionId.setter
    def SessionId(self, SessionId):
        self._SessionId = SessionId

    @property
    def SessionName(self):
        r"""修改后的会话名称（已去除首尾空白）；只改配置时回显会话当前名称
        :rtype: str
        """
        return self._SessionName

    @SessionName.setter
    def SessionName(self, SessionName):
        self._SessionName = SessionName

    @property
    def SessionConfigProcessed(self):
        r"""本次请求的 SessionConfig 是否已被服务端处理；请求带了配置且处理成功时为 true，未携带配置时缺省
        :rtype: bool
        """
        return self._SessionConfigProcessed

    @SessionConfigProcessed.setter
    def SessionConfigProcessed(self, SessionConfigProcessed):
        self._SessionConfigProcessed = SessionConfigProcessed

    @property
    def RequestId(self):
        r"""唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        self._SessionId = params.get("SessionId")
        self._SessionName = params.get("SessionName")
        self._SessionConfigProcessed = params.get("SessionConfigProcessed")
        self._RequestId = params.get("RequestId")


class ModifyAgentVersionRequest(AbstractModel):
    r"""ModifyAgentVersion请求参数结构体

    """

    def __init__(self):
        r"""
        :param _AgentId: <p>Agent 业务 ID</p>
        :type AgentId: str
        :param _VersionId: <p>版本 ID（仅 default 或 test 版本可原地更新，prod 拒绝）</p>
        :type VersionId: str
        :param _Manifest: <p>Manifest v2.0 原文（可选；Manifest / Model / Description / SandboxTemplateId / ConnectorSet 五个可选字段至少提供一个）</p>
        :type Manifest: str
        :param _Model: <p>模型标识（可选）</p>
        :type Model: str
        :param _Description: <p>版本变更说明（可选）</p>
        :type Description: str
        :param _SandboxTemplateId: <p>沙箱模板 ID。可选，patch 语义：null 不修改；空串解绑（恢复系统默认模板）；非空时模板须属于当前企业且可用（未删除、状态正常）。</p>
        :type SandboxTemplateId: str
        :param _ConnectorSet: <p>该版本最终绑定的连接器集合（全量覆盖语义）：缺省 = 本次不改动连接器绑定；空数组 = 解绑全部连接器；非空 = 物化为 manifest v2 mcp_servers 网关条目，manifest 中不在本集合内的连接器条目会被移除（解绑在服务端闭环，无需调用方改写 Manifest）</p>
        :type ConnectorSet: list of ConnectorRefInput
        """
        self._AgentId = None
        self._VersionId = None
        self._Manifest = None
        self._Model = None
        self._Description = None
        self._SandboxTemplateId = None
        self._ConnectorSet = None

    @property
    def AgentId(self):
        r"""<p>Agent 业务 ID</p>
        :rtype: str
        """
        return self._AgentId

    @AgentId.setter
    def AgentId(self, AgentId):
        self._AgentId = AgentId

    @property
    def VersionId(self):
        r"""<p>版本 ID（仅 default 或 test 版本可原地更新，prod 拒绝）</p>
        :rtype: str
        """
        return self._VersionId

    @VersionId.setter
    def VersionId(self, VersionId):
        self._VersionId = VersionId

    @property
    def Manifest(self):
        r"""<p>Manifest v2.0 原文（可选；Manifest / Model / Description / SandboxTemplateId / ConnectorSet 五个可选字段至少提供一个）</p>
        :rtype: str
        """
        return self._Manifest

    @Manifest.setter
    def Manifest(self, Manifest):
        self._Manifest = Manifest

    @property
    def Model(self):
        r"""<p>模型标识（可选）</p>
        :rtype: str
        """
        return self._Model

    @Model.setter
    def Model(self, Model):
        self._Model = Model

    @property
    def Description(self):
        r"""<p>版本变更说明（可选）</p>
        :rtype: str
        """
        return self._Description

    @Description.setter
    def Description(self, Description):
        self._Description = Description

    @property
    def SandboxTemplateId(self):
        r"""<p>沙箱模板 ID。可选，patch 语义：null 不修改；空串解绑（恢复系统默认模板）；非空时模板须属于当前企业且可用（未删除、状态正常）。</p>
        :rtype: str
        """
        return self._SandboxTemplateId

    @SandboxTemplateId.setter
    def SandboxTemplateId(self, SandboxTemplateId):
        self._SandboxTemplateId = SandboxTemplateId

    @property
    def ConnectorSet(self):
        r"""<p>该版本最终绑定的连接器集合（全量覆盖语义）：缺省 = 本次不改动连接器绑定；空数组 = 解绑全部连接器；非空 = 物化为 manifest v2 mcp_servers 网关条目，manifest 中不在本集合内的连接器条目会被移除（解绑在服务端闭环，无需调用方改写 Manifest）</p>
        :rtype: list of ConnectorRefInput
        """
        return self._ConnectorSet

    @ConnectorSet.setter
    def ConnectorSet(self, ConnectorSet):
        self._ConnectorSet = ConnectorSet


    def _deserialize(self, params):
        self._AgentId = params.get("AgentId")
        self._VersionId = params.get("VersionId")
        self._Manifest = params.get("Manifest")
        self._Model = params.get("Model")
        self._Description = params.get("Description")
        self._SandboxTemplateId = params.get("SandboxTemplateId")
        if params.get("ConnectorSet") is not None:
            self._ConnectorSet = []
            for item in params.get("ConnectorSet"):
                obj = ConnectorRefInput()
                obj._deserialize(item)
                self._ConnectorSet.append(obj)
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ModifyAgentVersionResponse(AbstractModel):
    r"""ModifyAgentVersion返回参数结构体

    """

    def __init__(self):
        r"""
        :param _VersionId: <p>版本 ID</p>
        :type VersionId: str
        :param _AgentId: <p>Agent 业务 ID</p>
        :type AgentId: str
        :param _VersionName: <p>版本名称</p>
        :type VersionName: str
        :param _VersionType: <p>版本类型：DEFAULT / TEST / PROD</p>
        :type VersionType: str
        :param _Description: <p>版本变更说明</p>
        :type Description: str
        :param _Model: <p>模型标识</p>
        :type Model: str
        :param _Manifest: <p>Manifest v2.0 精简 manifest 原文（JSON 字符串）</p>
        :type Manifest: str
        :param _Status: <p>版本状态：DRAFT / ENABLED / DISABLED</p>
        :type Status: str
        :param _CreatedTime: <p>创建时间</p>
        :type CreatedTime: str
        :param _ModifiedTime: <p>更新时间</p>
        :type ModifiedTime: str
        :param _SandboxTemplateId: <p>绑定的沙箱模板 ID；未绑定时为空，创建会话沙箱使用系统默认模板。</p>
        :type SandboxTemplateId: str
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._VersionId = None
        self._AgentId = None
        self._VersionName = None
        self._VersionType = None
        self._Description = None
        self._Model = None
        self._Manifest = None
        self._Status = None
        self._CreatedTime = None
        self._ModifiedTime = None
        self._SandboxTemplateId = None
        self._RequestId = None

    @property
    def VersionId(self):
        r"""<p>版本 ID</p>
        :rtype: str
        """
        return self._VersionId

    @VersionId.setter
    def VersionId(self, VersionId):
        self._VersionId = VersionId

    @property
    def AgentId(self):
        r"""<p>Agent 业务 ID</p>
        :rtype: str
        """
        return self._AgentId

    @AgentId.setter
    def AgentId(self, AgentId):
        self._AgentId = AgentId

    @property
    def VersionName(self):
        r"""<p>版本名称</p>
        :rtype: str
        """
        return self._VersionName

    @VersionName.setter
    def VersionName(self, VersionName):
        self._VersionName = VersionName

    @property
    def VersionType(self):
        r"""<p>版本类型：DEFAULT / TEST / PROD</p>
        :rtype: str
        """
        return self._VersionType

    @VersionType.setter
    def VersionType(self, VersionType):
        self._VersionType = VersionType

    @property
    def Description(self):
        r"""<p>版本变更说明</p>
        :rtype: str
        """
        return self._Description

    @Description.setter
    def Description(self, Description):
        self._Description = Description

    @property
    def Model(self):
        r"""<p>模型标识</p>
        :rtype: str
        """
        return self._Model

    @Model.setter
    def Model(self, Model):
        self._Model = Model

    @property
    def Manifest(self):
        r"""<p>Manifest v2.0 精简 manifest 原文（JSON 字符串）</p>
        :rtype: str
        """
        return self._Manifest

    @Manifest.setter
    def Manifest(self, Manifest):
        self._Manifest = Manifest

    @property
    def Status(self):
        r"""<p>版本状态：DRAFT / ENABLED / DISABLED</p>
        :rtype: str
        """
        return self._Status

    @Status.setter
    def Status(self, Status):
        self._Status = Status

    @property
    def CreatedTime(self):
        r"""<p>创建时间</p>
        :rtype: str
        """
        return self._CreatedTime

    @CreatedTime.setter
    def CreatedTime(self, CreatedTime):
        self._CreatedTime = CreatedTime

    @property
    def ModifiedTime(self):
        r"""<p>更新时间</p>
        :rtype: str
        """
        return self._ModifiedTime

    @ModifiedTime.setter
    def ModifiedTime(self, ModifiedTime):
        self._ModifiedTime = ModifiedTime

    @property
    def SandboxTemplateId(self):
        r"""<p>绑定的沙箱模板 ID；未绑定时为空，创建会话沙箱使用系统默认模板。</p>
        :rtype: str
        """
        return self._SandboxTemplateId

    @SandboxTemplateId.setter
    def SandboxTemplateId(self, SandboxTemplateId):
        self._SandboxTemplateId = SandboxTemplateId

    @property
    def RequestId(self):
        r"""唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        self._VersionId = params.get("VersionId")
        self._AgentId = params.get("AgentId")
        self._VersionName = params.get("VersionName")
        self._VersionType = params.get("VersionType")
        self._Description = params.get("Description")
        self._Model = params.get("Model")
        self._Manifest = params.get("Manifest")
        self._Status = params.get("Status")
        self._CreatedTime = params.get("CreatedTime")
        self._ModifiedTime = params.get("ModifiedTime")
        self._SandboxTemplateId = params.get("SandboxTemplateId")
        self._RequestId = params.get("RequestId")


class ModifyScheduledTaskRequest(AbstractModel):
    r"""ModifyScheduledTask请求参数结构体

    """

    def __init__(self):
        r"""
        :param _TaskId: <p>任务 ID</p>
        :type TaskId: str
        :param _TaskName: <p>任务名称</p>
        :type TaskName: str
        :param _Description: <p>任务描述</p>
        :type Description: str
        :param _AgentConfig: <p>任务关联的 Agent 配置</p>
        :type AgentConfig: :class:`tencentcloud.workbuddyenterprise.v20260709.models.AgentConfig`
        :param _CronExpr: <p>Cron 表达式</p>
        :type CronExpr: str
        :param _Status: <p>任务状态：ACTIVE（启用）/ PAUSED（暂停）/ DISABLED（停用）</p>
        :type Status: str
        :param _EffectiveStart: <p>生效日期开始时间（YYYY-MM-DD 格式），传空串清除，不传保持原值</p>
        :type EffectiveStart: str
        :param _EffectiveEnd: <p>生效日期结束时间（YYYY-MM-DD 格式），传空串清除，不传保持原值</p>
        :type EffectiveEnd: str
        :param _DeliveryTargetSet: <p>投递目标集合（部分更新时整体替换）</p>
        :type DeliveryTargetSet: list of DeliveryTarget
        """
        self._TaskId = None
        self._TaskName = None
        self._Description = None
        self._AgentConfig = None
        self._CronExpr = None
        self._Status = None
        self._EffectiveStart = None
        self._EffectiveEnd = None
        self._DeliveryTargetSet = None

    @property
    def TaskId(self):
        r"""<p>任务 ID</p>
        :rtype: str
        """
        return self._TaskId

    @TaskId.setter
    def TaskId(self, TaskId):
        self._TaskId = TaskId

    @property
    def TaskName(self):
        r"""<p>任务名称</p>
        :rtype: str
        """
        return self._TaskName

    @TaskName.setter
    def TaskName(self, TaskName):
        self._TaskName = TaskName

    @property
    def Description(self):
        r"""<p>任务描述</p>
        :rtype: str
        """
        return self._Description

    @Description.setter
    def Description(self, Description):
        self._Description = Description

    @property
    def AgentConfig(self):
        r"""<p>任务关联的 Agent 配置</p>
        :rtype: :class:`tencentcloud.workbuddyenterprise.v20260709.models.AgentConfig`
        """
        return self._AgentConfig

    @AgentConfig.setter
    def AgentConfig(self, AgentConfig):
        self._AgentConfig = AgentConfig

    @property
    def CronExpr(self):
        r"""<p>Cron 表达式</p>
        :rtype: str
        """
        return self._CronExpr

    @CronExpr.setter
    def CronExpr(self, CronExpr):
        self._CronExpr = CronExpr

    @property
    def Status(self):
        r"""<p>任务状态：ACTIVE（启用）/ PAUSED（暂停）/ DISABLED（停用）</p>
        :rtype: str
        """
        return self._Status

    @Status.setter
    def Status(self, Status):
        self._Status = Status

    @property
    def EffectiveStart(self):
        r"""<p>生效日期开始时间（YYYY-MM-DD 格式），传空串清除，不传保持原值</p>
        :rtype: str
        """
        return self._EffectiveStart

    @EffectiveStart.setter
    def EffectiveStart(self, EffectiveStart):
        self._EffectiveStart = EffectiveStart

    @property
    def EffectiveEnd(self):
        r"""<p>生效日期结束时间（YYYY-MM-DD 格式），传空串清除，不传保持原值</p>
        :rtype: str
        """
        return self._EffectiveEnd

    @EffectiveEnd.setter
    def EffectiveEnd(self, EffectiveEnd):
        self._EffectiveEnd = EffectiveEnd

    @property
    def DeliveryTargetSet(self):
        r"""<p>投递目标集合（部分更新时整体替换）</p>
        :rtype: list of DeliveryTarget
        """
        return self._DeliveryTargetSet

    @DeliveryTargetSet.setter
    def DeliveryTargetSet(self, DeliveryTargetSet):
        self._DeliveryTargetSet = DeliveryTargetSet


    def _deserialize(self, params):
        self._TaskId = params.get("TaskId")
        self._TaskName = params.get("TaskName")
        self._Description = params.get("Description")
        if params.get("AgentConfig") is not None:
            self._AgentConfig = AgentConfig()
            self._AgentConfig._deserialize(params.get("AgentConfig"))
        self._CronExpr = params.get("CronExpr")
        self._Status = params.get("Status")
        self._EffectiveStart = params.get("EffectiveStart")
        self._EffectiveEnd = params.get("EffectiveEnd")
        if params.get("DeliveryTargetSet") is not None:
            self._DeliveryTargetSet = []
            for item in params.get("DeliveryTargetSet"):
                obj = DeliveryTarget()
                obj._deserialize(item)
                self._DeliveryTargetSet.append(obj)
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ModifyScheduledTaskResponse(AbstractModel):
    r"""ModifyScheduledTask返回参数结构体

    """

    def __init__(self):
        r"""
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._RequestId = None

    @property
    def RequestId(self):
        r"""唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        self._RequestId = params.get("RequestId")


class RoutingItem(AbstractModel):
    r"""路由项

    """

    def __init__(self):
        r"""
        :param _VersionId: 版本 ID
注意：此字段可能返回 null，表示取不到有效值。
        :type VersionId: str
        :param _Weight: 权重，(0, 1] 之间的浮点百分比
注意：此字段可能返回 null，表示取不到有效值。
        :type Weight: float
        """
        self._VersionId = None
        self._Weight = None

    @property
    def VersionId(self):
        r"""版本 ID
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._VersionId

    @VersionId.setter
    def VersionId(self, VersionId):
        self._VersionId = VersionId

    @property
    def Weight(self):
        r"""权重，(0, 1] 之间的浮点百分比
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: float
        """
        return self._Weight

    @Weight.setter
    def Weight(self, Weight):
        self._Weight = Weight


    def _deserialize(self, params):
        self._VersionId = params.get("VersionId")
        self._Weight = params.get("Weight")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ScheduledTaskLogStats(AbstractModel):
    r"""定时任务执行聚合统计

    """

    def __init__(self):
        r"""
        :param _TotalCount: <p>总执行次数</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type TotalCount: int
        :param _SuccessCount: <p>成功次数</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type SuccessCount: int
        :param _FailedCount: <p>失败次数</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type FailedCount: int
        :param _AvgDurationMs: <p>平均执行时长（毫秒）</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type AvgDurationMs: int
        """
        self._TotalCount = None
        self._SuccessCount = None
        self._FailedCount = None
        self._AvgDurationMs = None

    @property
    def TotalCount(self):
        r"""<p>总执行次数</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._TotalCount

    @TotalCount.setter
    def TotalCount(self, TotalCount):
        self._TotalCount = TotalCount

    @property
    def SuccessCount(self):
        r"""<p>成功次数</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._SuccessCount

    @SuccessCount.setter
    def SuccessCount(self, SuccessCount):
        self._SuccessCount = SuccessCount

    @property
    def FailedCount(self):
        r"""<p>失败次数</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._FailedCount

    @FailedCount.setter
    def FailedCount(self, FailedCount):
        self._FailedCount = FailedCount

    @property
    def AvgDurationMs(self):
        r"""<p>平均执行时长（毫秒）</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._AvgDurationMs

    @AvgDurationMs.setter
    def AvgDurationMs(self, AvgDurationMs):
        self._AvgDurationMs = AvgDurationMs


    def _deserialize(self, params):
        self._TotalCount = params.get("TotalCount")
        self._SuccessCount = params.get("SuccessCount")
        self._FailedCount = params.get("FailedCount")
        self._AvgDurationMs = params.get("AvgDurationMs")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ScheduledTaskLogSummary(AbstractModel):
    r"""定时任务执行日志列表项

    """

    def __init__(self):
        r"""
        :param _LogId: <p>执行日志 ID</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type LogId: str
        :param _TaskKey: <p>任务唯一标识</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type TaskKey: str
        :param _TriggerType: <p>触发类型：MANUAL（手动）/ CRON（定时）</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type TriggerType: str
        :param _Status: <p>执行状态</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Status: str
        :param _StartTime: <p>开始时间</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type StartTime: str
        :param _EndTime: <p>结束时间</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type EndTime: str
        :param _DurationMs: <p>执行时长（毫秒）</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type DurationMs: int
        :param _DeliveryStatus: <p>投递状态</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type DeliveryStatus: str
        :param _SessionId: <p>关联会话 ID</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type SessionId: str
        :param _ErrorMessage: <p>失败原因</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type ErrorMessage: str
        :param _SessionName: <p>会话名称（AgentOS 侧生成的 AI 标题 / 用户改名）；缺失时为空，调用方可兜底展示 SessionId 后缀</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type SessionName: str
        :param _Result: <p>执行结果预览（前 50 字符），仅用于列表页展示；完整结果请调用 DescribeScheduledTaskLog</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Result: str
        :param _Creator: <p>日志所属任务的创建者（内部用户 UUID，与过滤条件 UserId 同源）</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Creator: str
        """
        self._LogId = None
        self._TaskKey = None
        self._TriggerType = None
        self._Status = None
        self._StartTime = None
        self._EndTime = None
        self._DurationMs = None
        self._DeliveryStatus = None
        self._SessionId = None
        self._ErrorMessage = None
        self._SessionName = None
        self._Result = None
        self._Creator = None

    @property
    def LogId(self):
        r"""<p>执行日志 ID</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._LogId

    @LogId.setter
    def LogId(self, LogId):
        self._LogId = LogId

    @property
    def TaskKey(self):
        r"""<p>任务唯一标识</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._TaskKey

    @TaskKey.setter
    def TaskKey(self, TaskKey):
        self._TaskKey = TaskKey

    @property
    def TriggerType(self):
        r"""<p>触发类型：MANUAL（手动）/ CRON（定时）</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._TriggerType

    @TriggerType.setter
    def TriggerType(self, TriggerType):
        self._TriggerType = TriggerType

    @property
    def Status(self):
        r"""<p>执行状态</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Status

    @Status.setter
    def Status(self, Status):
        self._Status = Status

    @property
    def StartTime(self):
        r"""<p>开始时间</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._StartTime

    @StartTime.setter
    def StartTime(self, StartTime):
        self._StartTime = StartTime

    @property
    def EndTime(self):
        r"""<p>结束时间</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._EndTime

    @EndTime.setter
    def EndTime(self, EndTime):
        self._EndTime = EndTime

    @property
    def DurationMs(self):
        r"""<p>执行时长（毫秒）</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._DurationMs

    @DurationMs.setter
    def DurationMs(self, DurationMs):
        self._DurationMs = DurationMs

    @property
    def DeliveryStatus(self):
        r"""<p>投递状态</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._DeliveryStatus

    @DeliveryStatus.setter
    def DeliveryStatus(self, DeliveryStatus):
        self._DeliveryStatus = DeliveryStatus

    @property
    def SessionId(self):
        r"""<p>关联会话 ID</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._SessionId

    @SessionId.setter
    def SessionId(self, SessionId):
        self._SessionId = SessionId

    @property
    def ErrorMessage(self):
        r"""<p>失败原因</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._ErrorMessage

    @ErrorMessage.setter
    def ErrorMessage(self, ErrorMessage):
        self._ErrorMessage = ErrorMessage

    @property
    def SessionName(self):
        r"""<p>会话名称（AgentOS 侧生成的 AI 标题 / 用户改名）；缺失时为空，调用方可兜底展示 SessionId 后缀</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._SessionName

    @SessionName.setter
    def SessionName(self, SessionName):
        self._SessionName = SessionName

    @property
    def Result(self):
        r"""<p>执行结果预览（前 50 字符），仅用于列表页展示；完整结果请调用 DescribeScheduledTaskLog</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Result

    @Result.setter
    def Result(self, Result):
        self._Result = Result

    @property
    def Creator(self):
        r"""<p>日志所属任务的创建者（内部用户 UUID，与过滤条件 UserId 同源）</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Creator

    @Creator.setter
    def Creator(self, Creator):
        self._Creator = Creator


    def _deserialize(self, params):
        self._LogId = params.get("LogId")
        self._TaskKey = params.get("TaskKey")
        self._TriggerType = params.get("TriggerType")
        self._Status = params.get("Status")
        self._StartTime = params.get("StartTime")
        self._EndTime = params.get("EndTime")
        self._DurationMs = params.get("DurationMs")
        self._DeliveryStatus = params.get("DeliveryStatus")
        self._SessionId = params.get("SessionId")
        self._ErrorMessage = params.get("ErrorMessage")
        self._SessionName = params.get("SessionName")
        self._Result = params.get("Result")
        self._Creator = params.get("Creator")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ScheduledTaskSummary(AbstractModel):
    r"""定时任务列表项

    """

    def __init__(self):
        r"""
        :param _TaskId: <p>任务 ID</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type TaskId: str
        :param _TaskKey: <p>任务唯一标识</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type TaskKey: str
        :param _TaskName: <p>任务名称</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type TaskName: str
        :param _AgentId: <p>关联 Agent ID</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type AgentId: str
        :param _CronExpr: <p>Cron 表达式</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type CronExpr: str
        :param _Status: <p>任务状态：ACTIVE（启用）/ PAUSED（暂停）/ DISABLED（停用）</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Status: str
        :param _LastRunTime: <p>最近执行时间</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type LastRunTime: str
        :param _NextRunTime: <p>下次执行时间</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type NextRunTime: str
        :param _CreatedTime: <p>创建时间</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type CreatedTime: str
        :param _AgentConfig: <p>任务 Agent 配置（Prompt/Model/AgentId）</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type AgentConfig: :class:`tencentcloud.workbuddyenterprise.v20260709.models.AgentConfig`
        :param _Description: <p>任务描述，与 DescribeScheduledTask 详情同源；有描述返回原文，无描述返回空字符串并保留该键，最长 2000 字符</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Description: str
        :param _FrequencyType: <p>调度类型：CRON（周期）/ ONCE（单次）</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type FrequencyType: str
        :param _ScheduleDesc: <p>人类可读的调度描述，按请求语言本地化（如 每天 09:00 / Daily at 09:00）</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type ScheduleDesc: str
        :param _Creator: <p>任务创建者（内部用户 UUID，与过滤条件 UserId 同源）</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Creator: str
        """
        self._TaskId = None
        self._TaskKey = None
        self._TaskName = None
        self._AgentId = None
        self._CronExpr = None
        self._Status = None
        self._LastRunTime = None
        self._NextRunTime = None
        self._CreatedTime = None
        self._AgentConfig = None
        self._Description = None
        self._FrequencyType = None
        self._ScheduleDesc = None
        self._Creator = None

    @property
    def TaskId(self):
        r"""<p>任务 ID</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._TaskId

    @TaskId.setter
    def TaskId(self, TaskId):
        self._TaskId = TaskId

    @property
    def TaskKey(self):
        r"""<p>任务唯一标识</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._TaskKey

    @TaskKey.setter
    def TaskKey(self, TaskKey):
        self._TaskKey = TaskKey

    @property
    def TaskName(self):
        r"""<p>任务名称</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._TaskName

    @TaskName.setter
    def TaskName(self, TaskName):
        self._TaskName = TaskName

    @property
    def AgentId(self):
        r"""<p>关联 Agent ID</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._AgentId

    @AgentId.setter
    def AgentId(self, AgentId):
        self._AgentId = AgentId

    @property
    def CronExpr(self):
        r"""<p>Cron 表达式</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._CronExpr

    @CronExpr.setter
    def CronExpr(self, CronExpr):
        self._CronExpr = CronExpr

    @property
    def Status(self):
        r"""<p>任务状态：ACTIVE（启用）/ PAUSED（暂停）/ DISABLED（停用）</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Status

    @Status.setter
    def Status(self, Status):
        self._Status = Status

    @property
    def LastRunTime(self):
        r"""<p>最近执行时间</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._LastRunTime

    @LastRunTime.setter
    def LastRunTime(self, LastRunTime):
        self._LastRunTime = LastRunTime

    @property
    def NextRunTime(self):
        r"""<p>下次执行时间</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._NextRunTime

    @NextRunTime.setter
    def NextRunTime(self, NextRunTime):
        self._NextRunTime = NextRunTime

    @property
    def CreatedTime(self):
        r"""<p>创建时间</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._CreatedTime

    @CreatedTime.setter
    def CreatedTime(self, CreatedTime):
        self._CreatedTime = CreatedTime

    @property
    def AgentConfig(self):
        r"""<p>任务 Agent 配置（Prompt/Model/AgentId）</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: :class:`tencentcloud.workbuddyenterprise.v20260709.models.AgentConfig`
        """
        return self._AgentConfig

    @AgentConfig.setter
    def AgentConfig(self, AgentConfig):
        self._AgentConfig = AgentConfig

    @property
    def Description(self):
        r"""<p>任务描述，与 DescribeScheduledTask 详情同源；有描述返回原文，无描述返回空字符串并保留该键，最长 2000 字符</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Description

    @Description.setter
    def Description(self, Description):
        self._Description = Description

    @property
    def FrequencyType(self):
        r"""<p>调度类型：CRON（周期）/ ONCE（单次）</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._FrequencyType

    @FrequencyType.setter
    def FrequencyType(self, FrequencyType):
        self._FrequencyType = FrequencyType

    @property
    def ScheduleDesc(self):
        r"""<p>人类可读的调度描述，按请求语言本地化（如 每天 09:00 / Daily at 09:00）</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._ScheduleDesc

    @ScheduleDesc.setter
    def ScheduleDesc(self, ScheduleDesc):
        self._ScheduleDesc = ScheduleDesc

    @property
    def Creator(self):
        r"""<p>任务创建者（内部用户 UUID，与过滤条件 UserId 同源）</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Creator

    @Creator.setter
    def Creator(self, Creator):
        self._Creator = Creator


    def _deserialize(self, params):
        self._TaskId = params.get("TaskId")
        self._TaskKey = params.get("TaskKey")
        self._TaskName = params.get("TaskName")
        self._AgentId = params.get("AgentId")
        self._CronExpr = params.get("CronExpr")
        self._Status = params.get("Status")
        self._LastRunTime = params.get("LastRunTime")
        self._NextRunTime = params.get("NextRunTime")
        self._CreatedTime = params.get("CreatedTime")
        if params.get("AgentConfig") is not None:
            self._AgentConfig = AgentConfig()
            self._AgentConfig._deserialize(params.get("AgentConfig"))
        self._Description = params.get("Description")
        self._FrequencyType = params.get("FrequencyType")
        self._ScheduleDesc = params.get("ScheduleDesc")
        self._Creator = params.get("Creator")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class SessionArtifactDetail(AbstractModel):
    r"""会话物料结构

    """

    def __init__(self):
        r"""
        :param _ArtifactId: <p>物料ID</p>
        :type ArtifactId: str
        :param _SessionId: <p>会话ID</p>
        :type SessionId: str
        :param _AgentId: <p>AgentID</p>
        :type AgentId: str
        :param _FileName: <p>文件名</p>
        :type FileName: str
        :param _FilePath: <p>文件沙箱内路径</p>
        :type FilePath: str
        :param _FileSizeBytes: <p>文件字节数</p>
        :type FileSizeBytes: int
        :param _FileSha256: <p>文件摘要值(Sha256)</p>
        :type FileSha256: str
        :param _Status: <p>物料状态</p><p>枚举值：</p><ul><li>PENDING： 处理中</li><li>READY： 准备完毕</li><li>FAILED： 失败</li></ul>
        :type Status: str
        :param _CreatedTime: <p>创建时间</p><p>参数格式：RFC3339 UTC</p>
        :type CreatedTime: str
        :param _UploadedTime: <p>更新时间</p><p>参数格式：RFC3339 UTC</p>
        :type UploadedTime: str
        :param _ExpiredTime: <p>过期时间</p><p>参数格式：RFC3339 UTC</p>
        :type ExpiredTime: str
        """
        self._ArtifactId = None
        self._SessionId = None
        self._AgentId = None
        self._FileName = None
        self._FilePath = None
        self._FileSizeBytes = None
        self._FileSha256 = None
        self._Status = None
        self._CreatedTime = None
        self._UploadedTime = None
        self._ExpiredTime = None

    @property
    def ArtifactId(self):
        r"""<p>物料ID</p>
        :rtype: str
        """
        return self._ArtifactId

    @ArtifactId.setter
    def ArtifactId(self, ArtifactId):
        self._ArtifactId = ArtifactId

    @property
    def SessionId(self):
        r"""<p>会话ID</p>
        :rtype: str
        """
        return self._SessionId

    @SessionId.setter
    def SessionId(self, SessionId):
        self._SessionId = SessionId

    @property
    def AgentId(self):
        r"""<p>AgentID</p>
        :rtype: str
        """
        return self._AgentId

    @AgentId.setter
    def AgentId(self, AgentId):
        self._AgentId = AgentId

    @property
    def FileName(self):
        r"""<p>文件名</p>
        :rtype: str
        """
        return self._FileName

    @FileName.setter
    def FileName(self, FileName):
        self._FileName = FileName

    @property
    def FilePath(self):
        r"""<p>文件沙箱内路径</p>
        :rtype: str
        """
        return self._FilePath

    @FilePath.setter
    def FilePath(self, FilePath):
        self._FilePath = FilePath

    @property
    def FileSizeBytes(self):
        r"""<p>文件字节数</p>
        :rtype: int
        """
        return self._FileSizeBytes

    @FileSizeBytes.setter
    def FileSizeBytes(self, FileSizeBytes):
        self._FileSizeBytes = FileSizeBytes

    @property
    def FileSha256(self):
        r"""<p>文件摘要值(Sha256)</p>
        :rtype: str
        """
        return self._FileSha256

    @FileSha256.setter
    def FileSha256(self, FileSha256):
        self._FileSha256 = FileSha256

    @property
    def Status(self):
        r"""<p>物料状态</p><p>枚举值：</p><ul><li>PENDING： 处理中</li><li>READY： 准备完毕</li><li>FAILED： 失败</li></ul>
        :rtype: str
        """
        return self._Status

    @Status.setter
    def Status(self, Status):
        self._Status = Status

    @property
    def CreatedTime(self):
        r"""<p>创建时间</p><p>参数格式：RFC3339 UTC</p>
        :rtype: str
        """
        return self._CreatedTime

    @CreatedTime.setter
    def CreatedTime(self, CreatedTime):
        self._CreatedTime = CreatedTime

    @property
    def UploadedTime(self):
        r"""<p>更新时间</p><p>参数格式：RFC3339 UTC</p>
        :rtype: str
        """
        return self._UploadedTime

    @UploadedTime.setter
    def UploadedTime(self, UploadedTime):
        self._UploadedTime = UploadedTime

    @property
    def ExpiredTime(self):
        r"""<p>过期时间</p><p>参数格式：RFC3339 UTC</p>
        :rtype: str
        """
        return self._ExpiredTime

    @ExpiredTime.setter
    def ExpiredTime(self, ExpiredTime):
        self._ExpiredTime = ExpiredTime


    def _deserialize(self, params):
        self._ArtifactId = params.get("ArtifactId")
        self._SessionId = params.get("SessionId")
        self._AgentId = params.get("AgentId")
        self._FileName = params.get("FileName")
        self._FilePath = params.get("FilePath")
        self._FileSizeBytes = params.get("FileSizeBytes")
        self._FileSha256 = params.get("FileSha256")
        self._Status = params.get("Status")
        self._CreatedTime = params.get("CreatedTime")
        self._UploadedTime = params.get("UploadedTime")
        self._ExpiredTime = params.get("ExpiredTime")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class SessionConfig(AbstractModel):
    r"""会话级临时配置（可选），六类：Skills / Experts / Mcp / SystemPrompt / Model / Envs；只叠加到当前会话，不改 Agent 发布版本、不影响其他会话。

    """

    def __init__(self):
        r"""
        :param _Skills: 会话级 Skill 声明集合；不传=不动
注意：此字段可能返回 null，表示取不到有效值。
        :type Skills: :class:`tencentcloud.workbuddyenterprise.v20260709.models.SessionConfigSkillSet`
        :param _Experts: 会话级专家声明集合；不传=不动
注意：此字段可能返回 null，表示取不到有效值。
        :type Experts: :class:`tencentcloud.workbuddyenterprise.v20260709.models.SessionConfigExpertSet`
        :param _Mcp: 会话级 MCP 声明集合（connectorId 简写或自定义 mcpJson）；不传=不动
注意：此字段可能返回 null，表示取不到有效值。
        :type Mcp: :class:`tencentcloud.workbuddyenterprise.v20260709.models.SessionConfigMCPSet`
        :param _SystemPrompt: 会话级系统提示词调整；不传=不动
注意：此字段可能返回 null，表示取不到有效值。
        :type SystemPrompt: :class:`tencentcloud.workbuddyenterprise.v20260709.models.SessionConfigSystemPrompt`
        :param _Model: 会话级临时模型覆盖（单值，只有覆盖语义）；空串=不动
注意：此字段可能返回 null，表示取不到有效值。
        :type Model: str
        :param _Envs: 会话级环境变量集合；不传=不动
注意：此字段可能返回 null，表示取不到有效值。
        :type Envs: :class:`tencentcloud.workbuddyenterprise.v20260709.models.SessionConfigEnvSet`
        """
        self._Skills = None
        self._Experts = None
        self._Mcp = None
        self._SystemPrompt = None
        self._Model = None
        self._Envs = None

    @property
    def Skills(self):
        r"""会话级 Skill 声明集合；不传=不动
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: :class:`tencentcloud.workbuddyenterprise.v20260709.models.SessionConfigSkillSet`
        """
        return self._Skills

    @Skills.setter
    def Skills(self, Skills):
        self._Skills = Skills

    @property
    def Experts(self):
        r"""会话级专家声明集合；不传=不动
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: :class:`tencentcloud.workbuddyenterprise.v20260709.models.SessionConfigExpertSet`
        """
        return self._Experts

    @Experts.setter
    def Experts(self, Experts):
        self._Experts = Experts

    @property
    def Mcp(self):
        r"""会话级 MCP 声明集合（connectorId 简写或自定义 mcpJson）；不传=不动
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: :class:`tencentcloud.workbuddyenterprise.v20260709.models.SessionConfigMCPSet`
        """
        return self._Mcp

    @Mcp.setter
    def Mcp(self, Mcp):
        self._Mcp = Mcp

    @property
    def SystemPrompt(self):
        r"""会话级系统提示词调整；不传=不动
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: :class:`tencentcloud.workbuddyenterprise.v20260709.models.SessionConfigSystemPrompt`
        """
        return self._SystemPrompt

    @SystemPrompt.setter
    def SystemPrompt(self, SystemPrompt):
        self._SystemPrompt = SystemPrompt

    @property
    def Model(self):
        r"""会话级临时模型覆盖（单值，只有覆盖语义）；空串=不动
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Model

    @Model.setter
    def Model(self, Model):
        self._Model = Model

    @property
    def Envs(self):
        r"""会话级环境变量集合；不传=不动
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: :class:`tencentcloud.workbuddyenterprise.v20260709.models.SessionConfigEnvSet`
        """
        return self._Envs

    @Envs.setter
    def Envs(self, Envs):
        self._Envs = Envs


    def _deserialize(self, params):
        if params.get("Skills") is not None:
            self._Skills = SessionConfigSkillSet()
            self._Skills._deserialize(params.get("Skills"))
        if params.get("Experts") is not None:
            self._Experts = SessionConfigExpertSet()
            self._Experts._deserialize(params.get("Experts"))
        if params.get("Mcp") is not None:
            self._Mcp = SessionConfigMCPSet()
            self._Mcp._deserialize(params.get("Mcp"))
        if params.get("SystemPrompt") is not None:
            self._SystemPrompt = SessionConfigSystemPrompt()
            self._SystemPrompt._deserialize(params.get("SystemPrompt"))
        self._Model = params.get("Model")
        if params.get("Envs") is not None:
            self._Envs = SessionConfigEnvSet()
            self._Envs._deserialize(params.get("Envs"))
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class SessionConfigEnv(AbstractModel):
    r"""一条会话级环境变量

    """

    def __init__(self):
        r"""
        :param _Key: 环境变量名
注意：此字段可能返回 null，表示取不到有效值。
        :type Key: str
        :param _Value: 环境变量值
注意：此字段可能返回 null，表示取不到有效值。
        :type Value: str
        """
        self._Key = None
        self._Value = None

    @property
    def Key(self):
        r"""环境变量名
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Key

    @Key.setter
    def Key(self, Key):
        self._Key = Key

    @property
    def Value(self):
        r"""环境变量值
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Value

    @Value.setter
    def Value(self, Value):
        self._Value = Value


    def _deserialize(self, params):
        self._Key = params.get("Key")
        self._Value = params.get("Value")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class SessionConfigEnvSet(AbstractModel):
    r"""会话级环境变量集合

    """

    def __init__(self):
        r"""
        :param _Mode: append（默认）| override；env 仅同 key 覆盖
注意：此字段可能返回 null，表示取不到有效值。
        :type Mode: str
        :param _Items: 环境变量条目列表；缺省=不动，[]=按 mode 执行
注意：此字段可能返回 null，表示取不到有效值。
        :type Items: list of SessionConfigEnv
        """
        self._Mode = None
        self._Items = None

    @property
    def Mode(self):
        r"""append（默认）| override；env 仅同 key 覆盖
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Mode

    @Mode.setter
    def Mode(self, Mode):
        self._Mode = Mode

    @property
    def Items(self):
        r"""环境变量条目列表；缺省=不动，[]=按 mode 执行
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of SessionConfigEnv
        """
        return self._Items

    @Items.setter
    def Items(self, Items):
        self._Items = Items


    def _deserialize(self, params):
        self._Mode = params.get("Mode")
        if params.get("Items") is not None:
            self._Items = []
            for item in params.get("Items"):
                obj = SessionConfigEnv()
                obj._deserialize(item)
                self._Items.append(obj)
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class SessionConfigExpert(AbstractModel):
    r"""一条会话级专家声明

    """

    def __init__(self):
        r"""
        :param _Id: 专家标识（必填）
注意：此字段可能返回 null，表示取不到有效值。
        :type Id: str
        :param _Source: 专家来源：market（市场/内置）| custom（本企业自建），空=market
注意：此字段可能返回 null，表示取不到有效值。
        :type Source: str
        """
        self._Id = None
        self._Source = None

    @property
    def Id(self):
        r"""专家标识（必填）
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Id

    @Id.setter
    def Id(self, Id):
        self._Id = Id

    @property
    def Source(self):
        r"""专家来源：market（市场/内置）| custom（本企业自建），空=market
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Source

    @Source.setter
    def Source(self, Source):
        self._Source = Source


    def _deserialize(self, params):
        self._Id = params.get("Id")
        self._Source = params.get("Source")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class SessionConfigExpertSet(AbstractModel):
    r"""会话级专家声明集合

    """

    def __init__(self):
        r"""
        :param _Mode: append（默认）追加 | override 覆盖
注意：此字段可能返回 null，表示取不到有效值。
        :type Mode: str
        :param _Items: 专家条目列表；缺省=不动，[]=按 mode 执行
注意：此字段可能返回 null，表示取不到有效值。
        :type Items: list of SessionConfigExpert
        """
        self._Mode = None
        self._Items = None

    @property
    def Mode(self):
        r"""append（默认）追加 | override 覆盖
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Mode

    @Mode.setter
    def Mode(self, Mode):
        self._Mode = Mode

    @property
    def Items(self):
        r"""专家条目列表；缺省=不动，[]=按 mode 执行
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of SessionConfigExpert
        """
        return self._Items

    @Items.setter
    def Items(self, Items):
        self._Items = Items


    def _deserialize(self, params):
        self._Mode = params.get("Mode")
        if params.get("Items") is not None:
            self._Items = []
            for item in params.get("Items"):
                obj = SessionConfigExpert()
                obj._deserialize(item)
                self._Items.append(obj)
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class SessionConfigMCP(AbstractModel):
    r"""一条会话级 MCP 声明，connectorId 与 name+mcpJson 二选一

    """

    def __init__(self):
        r"""
        :param _ConnectorId: 连接器 id（简写形态必填，与 mcpJson 互斥）
注意：此字段可能返回 null，表示取不到有效值。
        :type ConnectorId: str
        :param _Name: 条目名（自定义形态必填）
注意：此字段可能返回 null，表示取不到有效值。
        :type Name: str
        :param _McpJson: 自定义 MCP 配置原文（对象形态，≤64KB，{"mcpServers":{...}}）
注意：此字段可能返回 null，表示取不到有效值。
        :type McpJson: :class:`tencentcloud.workbuddyenterprise.v20260709.models.SessionConfigMCPJson`
        """
        self._ConnectorId = None
        self._Name = None
        self._McpJson = None

    @property
    def ConnectorId(self):
        r"""连接器 id（简写形态必填，与 mcpJson 互斥）
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._ConnectorId

    @ConnectorId.setter
    def ConnectorId(self, ConnectorId):
        self._ConnectorId = ConnectorId

    @property
    def Name(self):
        r"""条目名（自定义形态必填）
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Name

    @Name.setter
    def Name(self, Name):
        self._Name = Name

    @property
    def McpJson(self):
        r"""自定义 MCP 配置原文（对象形态，≤64KB，{"mcpServers":{...}}）
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: :class:`tencentcloud.workbuddyenterprise.v20260709.models.SessionConfigMCPJson`
        """
        return self._McpJson

    @McpJson.setter
    def McpJson(self, McpJson):
        self._McpJson = McpJson


    def _deserialize(self, params):
        self._ConnectorId = params.get("ConnectorId")
        self._Name = params.get("Name")
        if params.get("McpJson") is not None:
            self._McpJson = SessionConfigMCPJson()
            self._McpJson._deserialize(params.get("McpJson"))
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class SessionConfigMCPJson(AbstractModel):
    r"""自定义 MCP 配置原文（JSON 对象，仅允许 mcpServers，形如 {"mcpServers":{...}}）

    """

    def __init__(self):
        r"""
        :param _McpServers: mcpServers 映射（JSON Map：key 为 server 名，value 为 {type,url,headers} 对象）
注意：此字段可能返回 null，表示取不到有效值。
        :type McpServers: str
        """
        self._McpServers = None

    @property
    def McpServers(self):
        r"""mcpServers 映射（JSON Map：key 为 server 名，value 为 {type,url,headers} 对象）
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._McpServers

    @McpServers.setter
    def McpServers(self, McpServers):
        self._McpServers = McpServers


    def _deserialize(self, params):
        self._McpServers = params.get("McpServers")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class SessionConfigMCPSet(AbstractModel):
    r"""会话级 MCP 声明集合

    """

    def __init__(self):
        r"""
        :param _Mode: append（默认）追加 | override 覆盖
注意：此字段可能返回 null，表示取不到有效值。
        :type Mode: str
        :param _Items: MCP 条目列表；缺省=不动，[]=按 mode 执行
注意：此字段可能返回 null，表示取不到有效值。
        :type Items: list of SessionConfigMCP
        """
        self._Mode = None
        self._Items = None

    @property
    def Mode(self):
        r"""append（默认）追加 | override 覆盖
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Mode

    @Mode.setter
    def Mode(self, Mode):
        self._Mode = Mode

    @property
    def Items(self):
        r"""MCP 条目列表；缺省=不动，[]=按 mode 执行
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of SessionConfigMCP
        """
        return self._Items

    @Items.setter
    def Items(self, Items):
        self._Items = Items


    def _deserialize(self, params):
        self._Mode = params.get("Mode")
        if params.get("Items") is not None:
            self._Items = []
            for item in params.get("Items"):
                obj = SessionConfigMCP()
                obj._deserialize(item)
                self._Items.append(obj)
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class SessionConfigSkill(AbstractModel):
    r"""一条会话级 Skill 声明

    """

    def __init__(self):
        r"""
        :param _Type: 资源来源：builtin（平台内置/市场）| custom（本企业自建）
注意：此字段可能返回 null，表示取不到有效值。
        :type Type: str
        :param _Id: 资源标识（必填）
注意：此字段可能返回 null，表示取不到有效值。
        :type Id: str
        :param _Version: 期望版本（可选，空=最新可用）
注意：此字段可能返回 null，表示取不到有效值。
        :type Version: str
        :param _AuthEnterpriseId: 授权方企业 ID（仅 authorized 使用，本期保留字段）
注意：此字段可能返回 null，表示取不到有效值。
        :type AuthEnterpriseId: str
        """
        self._Type = None
        self._Id = None
        self._Version = None
        self._AuthEnterpriseId = None

    @property
    def Type(self):
        r"""资源来源：builtin（平台内置/市场）| custom（本企业自建）
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Type

    @Type.setter
    def Type(self, Type):
        self._Type = Type

    @property
    def Id(self):
        r"""资源标识（必填）
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Id

    @Id.setter
    def Id(self, Id):
        self._Id = Id

    @property
    def Version(self):
        r"""期望版本（可选，空=最新可用）
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Version

    @Version.setter
    def Version(self, Version):
        self._Version = Version

    @property
    def AuthEnterpriseId(self):
        r"""授权方企业 ID（仅 authorized 使用，本期保留字段）
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._AuthEnterpriseId

    @AuthEnterpriseId.setter
    def AuthEnterpriseId(self, AuthEnterpriseId):
        self._AuthEnterpriseId = AuthEnterpriseId


    def _deserialize(self, params):
        self._Type = params.get("Type")
        self._Id = params.get("Id")
        self._Version = params.get("Version")
        self._AuthEnterpriseId = params.get("AuthEnterpriseId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class SessionConfigSkillSet(AbstractModel):
    r"""会话级 Skill 声明集合

    """

    def __init__(self):
        r"""
        :param _Mode: append（默认）追加 | override 覆盖
注意：此字段可能返回 null，表示取不到有效值。
        :type Mode: str
        :param _Items: Skill 条目列表；缺省=不动，[]=按 mode 执行
注意：此字段可能返回 null，表示取不到有效值。
        :type Items: list of SessionConfigSkill
        """
        self._Mode = None
        self._Items = None

    @property
    def Mode(self):
        r"""append（默认）追加 | override 覆盖
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Mode

    @Mode.setter
    def Mode(self, Mode):
        self._Mode = Mode

    @property
    def Items(self):
        r"""Skill 条目列表；缺省=不动，[]=按 mode 执行
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of SessionConfigSkill
        """
        return self._Items

    @Items.setter
    def Items(self, Items):
        self._Items = Items


    def _deserialize(self, params):
        self._Mode = params.get("Mode")
        if params.get("Items") is not None:
            self._Items = []
            for item in params.get("Items"):
                obj = SessionConfigSkill()
                obj._deserialize(item)
                self._Items.append(obj)
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class SessionConfigSystemPrompt(AbstractModel):
    r"""会话级系统提示词调整

    """

    def __init__(self):
        r"""
        :param _Mode: append（默认，拼在基础 SP 之后）| replace（整体替换基础 SP）
注意：此字段可能返回 null，表示取不到有效值。
        :type Mode: str
        :param _Content: 追加或替换的内容
注意：此字段可能返回 null，表示取不到有效值。
        :type Content: str
        """
        self._Mode = None
        self._Content = None

    @property
    def Mode(self):
        r"""append（默认，拼在基础 SP 之后）| replace（整体替换基础 SP）
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Mode

    @Mode.setter
    def Mode(self, Mode):
        self._Mode = Mode

    @property
    def Content(self):
        r"""追加或替换的内容
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Content

    @Content.setter
    def Content(self, Content):
        self._Content = Content


    def _deserialize(self, params):
        self._Mode = params.get("Mode")
        self._Content = params.get("Content")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class SessionItem(AbstractModel):
    r"""会话列表项

    """

    def __init__(self):
        r"""
        :param _SessionId: 会话 ID
注意：此字段可能返回 null，表示取不到有效值。
        :type SessionId: str
        :param _SessionName: 会话名称（AI 生成标题或用户改名；缺失时为空）
注意：此字段可能返回 null，表示取不到有效值。
        :type SessionName: str
        :param _AgentId: Agent 业务 ID
注意：此字段可能返回 null，表示取不到有效值。
        :type AgentId: str
        :param _AgentName: Agent 名称
注意：此字段可能返回 null，表示取不到有效值。
        :type AgentName: str
        :param _VersionName: 会话使用的版本名称（与 VersionId 区分：此为版本名，非 ID；原 AgentVersion）
注意：此字段可能返回 null，表示取不到有效值。
        :type VersionName: str
        :param _VersionId: 会话使用的 Agent 版本 ID
注意：此字段可能返回 null，表示取不到有效值。
        :type VersionId: str
        :param _Status: 会话状态
注意：此字段可能返回 null，表示取不到有效值。
        :type Status: str
        :param _Creator: 创建者 Uin
注意：此字段可能返回 null，表示取不到有效值。
        :type Creator: str
        :param _Source: 会话来源
注意：此字段可能返回 null，表示取不到有效值。
        :type Source: str
        :param _CreatedTime: 创建时间（RFC3339）
注意：此字段可能返回 null，表示取不到有效值。
        :type CreatedTime: str
        :param _ModifiedTime: 更新时间（RFC3339）
注意：此字段可能返回 null，表示取不到有效值。
        :type ModifiedTime: str
        """
        self._SessionId = None
        self._SessionName = None
        self._AgentId = None
        self._AgentName = None
        self._VersionName = None
        self._VersionId = None
        self._Status = None
        self._Creator = None
        self._Source = None
        self._CreatedTime = None
        self._ModifiedTime = None

    @property
    def SessionId(self):
        r"""会话 ID
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._SessionId

    @SessionId.setter
    def SessionId(self, SessionId):
        self._SessionId = SessionId

    @property
    def SessionName(self):
        r"""会话名称（AI 生成标题或用户改名；缺失时为空）
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._SessionName

    @SessionName.setter
    def SessionName(self, SessionName):
        self._SessionName = SessionName

    @property
    def AgentId(self):
        r"""Agent 业务 ID
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._AgentId

    @AgentId.setter
    def AgentId(self, AgentId):
        self._AgentId = AgentId

    @property
    def AgentName(self):
        r"""Agent 名称
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._AgentName

    @AgentName.setter
    def AgentName(self, AgentName):
        self._AgentName = AgentName

    @property
    def VersionName(self):
        r"""会话使用的版本名称（与 VersionId 区分：此为版本名，非 ID；原 AgentVersion）
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._VersionName

    @VersionName.setter
    def VersionName(self, VersionName):
        self._VersionName = VersionName

    @property
    def VersionId(self):
        r"""会话使用的 Agent 版本 ID
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._VersionId

    @VersionId.setter
    def VersionId(self, VersionId):
        self._VersionId = VersionId

    @property
    def Status(self):
        r"""会话状态
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Status

    @Status.setter
    def Status(self, Status):
        self._Status = Status

    @property
    def Creator(self):
        r"""创建者 Uin
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Creator

    @Creator.setter
    def Creator(self, Creator):
        self._Creator = Creator

    @property
    def Source(self):
        r"""会话来源
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Source

    @Source.setter
    def Source(self, Source):
        self._Source = Source

    @property
    def CreatedTime(self):
        r"""创建时间（RFC3339）
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._CreatedTime

    @CreatedTime.setter
    def CreatedTime(self, CreatedTime):
        self._CreatedTime = CreatedTime

    @property
    def ModifiedTime(self):
        r"""更新时间（RFC3339）
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._ModifiedTime

    @ModifiedTime.setter
    def ModifiedTime(self, ModifiedTime):
        self._ModifiedTime = ModifiedTime


    def _deserialize(self, params):
        self._SessionId = params.get("SessionId")
        self._SessionName = params.get("SessionName")
        self._AgentId = params.get("AgentId")
        self._AgentName = params.get("AgentName")
        self._VersionName = params.get("VersionName")
        self._VersionId = params.get("VersionId")
        self._Status = params.get("Status")
        self._Creator = params.get("Creator")
        self._Source = params.get("Source")
        self._CreatedTime = params.get("CreatedTime")
        self._ModifiedTime = params.get("ModifiedTime")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class SkillCounts(AbstractModel):
    r"""全局技能计数

    """

    def __init__(self):
        r"""
        :param _Builtin: 内置技能数
注意：此字段可能返回 null，表示取不到有效值。
        :type Builtin: int
        :param _Custom: 自建技能数
注意：此字段可能返回 null，表示取不到有效值。
        :type Custom: int
        :param _Total: 总数
注意：此字段可能返回 null，表示取不到有效值。
        :type Total: int
        """
        self._Builtin = None
        self._Custom = None
        self._Total = None

    @property
    def Builtin(self):
        r"""内置技能数
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._Builtin

    @Builtin.setter
    def Builtin(self, Builtin):
        self._Builtin = Builtin

    @property
    def Custom(self):
        r"""自建技能数
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._Custom

    @Custom.setter
    def Custom(self, Custom):
        self._Custom = Custom

    @property
    def Total(self):
        r"""总数
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._Total

    @Total.setter
    def Total(self, Total):
        self._Total = Total


    def _deserialize(self, params):
        self._Builtin = params.get("Builtin")
        self._Custom = params.get("Custom")
        self._Total = params.get("Total")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class SkillItem(AbstractModel):
    r"""Skill 列表项（按列表页展示裁剪：名称/版本/描述/状态/操作五列 + 编排所需的 Source 与 DownloadUrl）

    """

    def __init__(self):
        r"""
        :param _Source: <p>技能来源：builtin、custom</p>
        :type Source: str
        :param _Name: <p>slug（仅 custom 返回）</p>
        :type Name: str
        :param _DisplayName: <p>展示名</p>
        :type DisplayName: str
        :param _Description: <p>描述</p>
        :type Description: str
        :param _Icon: <p>图标 URL</p>
        :type Icon: str
        :param _Enabled: <p>是否启用</p>
        :type Enabled: bool
        :param _DownloadUrl: <p>下载 URL</p>
        :type DownloadUrl: str
        :param _SkillId: <p>技能标识</p>
        :type SkillId: str
        :param _SkillVersion: <p>当前生效版本号</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type SkillVersion: str
        :param _CreateTime: <p>创建时间</p><p>参数格式：YYYY-mm-dd HH:mm:ss</p>
        :type CreateTime: str
        :param _UpdateTime: <p>更新时间</p><p>参数格式：YYYY-mm-dd HH:mm:ss</p>
        :type UpdateTime: str
        :param _Status: <p>启停状态：enabled、disabled</p>
        :type Status: str
        :param _ScanStatus: <p>扫描状态</p><p>枚举值：</p><ul><li>CHECKING： 检查中</li><li>INVALID： 失效</li><li>READY： 已准备</li></ul>
        :type ScanStatus: str
        """
        self._Source = None
        self._Name = None
        self._DisplayName = None
        self._Description = None
        self._Icon = None
        self._Enabled = None
        self._DownloadUrl = None
        self._SkillId = None
        self._SkillVersion = None
        self._CreateTime = None
        self._UpdateTime = None
        self._Status = None
        self._ScanStatus = None

    @property
    def Source(self):
        r"""<p>技能来源：builtin、custom</p>
        :rtype: str
        """
        return self._Source

    @Source.setter
    def Source(self, Source):
        self._Source = Source

    @property
    def Name(self):
        r"""<p>slug（仅 custom 返回）</p>
        :rtype: str
        """
        return self._Name

    @Name.setter
    def Name(self, Name):
        self._Name = Name

    @property
    def DisplayName(self):
        r"""<p>展示名</p>
        :rtype: str
        """
        return self._DisplayName

    @DisplayName.setter
    def DisplayName(self, DisplayName):
        self._DisplayName = DisplayName

    @property
    def Description(self):
        r"""<p>描述</p>
        :rtype: str
        """
        return self._Description

    @Description.setter
    def Description(self, Description):
        self._Description = Description

    @property
    def Icon(self):
        r"""<p>图标 URL</p>
        :rtype: str
        """
        return self._Icon

    @Icon.setter
    def Icon(self, Icon):
        self._Icon = Icon

    @property
    def Enabled(self):
        r"""<p>是否启用</p>
        :rtype: bool
        """
        return self._Enabled

    @Enabled.setter
    def Enabled(self, Enabled):
        self._Enabled = Enabled

    @property
    def DownloadUrl(self):
        r"""<p>下载 URL</p>
        :rtype: str
        """
        return self._DownloadUrl

    @DownloadUrl.setter
    def DownloadUrl(self, DownloadUrl):
        self._DownloadUrl = DownloadUrl

    @property
    def SkillId(self):
        r"""<p>技能标识</p>
        :rtype: str
        """
        return self._SkillId

    @SkillId.setter
    def SkillId(self, SkillId):
        self._SkillId = SkillId

    @property
    def SkillVersion(self):
        r"""<p>当前生效版本号</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._SkillVersion

    @SkillVersion.setter
    def SkillVersion(self, SkillVersion):
        self._SkillVersion = SkillVersion

    @property
    def CreateTime(self):
        r"""<p>创建时间</p><p>参数格式：YYYY-mm-dd HH:mm:ss</p>
        :rtype: str
        """
        return self._CreateTime

    @CreateTime.setter
    def CreateTime(self, CreateTime):
        self._CreateTime = CreateTime

    @property
    def UpdateTime(self):
        r"""<p>更新时间</p><p>参数格式：YYYY-mm-dd HH:mm:ss</p>
        :rtype: str
        """
        return self._UpdateTime

    @UpdateTime.setter
    def UpdateTime(self, UpdateTime):
        self._UpdateTime = UpdateTime

    @property
    def Status(self):
        r"""<p>启停状态：enabled、disabled</p>
        :rtype: str
        """
        return self._Status

    @Status.setter
    def Status(self, Status):
        self._Status = Status

    @property
    def ScanStatus(self):
        r"""<p>扫描状态</p><p>枚举值：</p><ul><li>CHECKING： 检查中</li><li>INVALID： 失效</li><li>READY： 已准备</li></ul>
        :rtype: str
        """
        return self._ScanStatus

    @ScanStatus.setter
    def ScanStatus(self, ScanStatus):
        self._ScanStatus = ScanStatus


    def _deserialize(self, params):
        self._Source = params.get("Source")
        self._Name = params.get("Name")
        self._DisplayName = params.get("DisplayName")
        self._Description = params.get("Description")
        self._Icon = params.get("Icon")
        self._Enabled = params.get("Enabled")
        self._DownloadUrl = params.get("DownloadUrl")
        self._SkillId = params.get("SkillId")
        self._SkillVersion = params.get("SkillVersion")
        self._CreateTime = params.get("CreateTime")
        self._UpdateTime = params.get("UpdateTime")
        self._Status = params.get("Status")
        self._ScanStatus = params.get("ScanStatus")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class TargetOptions(AbstractModel):
    r"""投递目标配置，按 Type 选用不同字段组

    """

    def __init__(self):
        r"""
        :param _ChannelType: <p>渠道类型（BOT_CHANNEL 必填）：FEISHU / DINGTALK / QQ / WECOM_NEW / WECOM_AIBOT / WECHAT_KF</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type ChannelType: str
        :param _ChannelId: <p>渠道标识（BOT_CHANNEL 必填）：飞书 appId / 钉钉 appKey / QQ appId / 企微 corpId:agentId</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type ChannelId: str
        :param _Url: <p>回调 URL（WEBHOOK 必填）：仅允许 http/https，禁止内网地址（SSRF 防护）</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Url: str
        :param _Headers: <p>自定义请求头列表，与默认 Content-Type: application/json 合并</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Headers: list of Header
        :param _Secret: <p>HMAC-SHA256 签名密钥（WEBHOOK 可选）</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Secret: str
        :param _RecipientIdSet: <p>接收目标 ID 集合（群 ID / 用户 ID / 频道 ID），BOT_CHANNEL 模式必填，至少一个</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type RecipientIdSet: list of str
        """
        self._ChannelType = None
        self._ChannelId = None
        self._Url = None
        self._Headers = None
        self._Secret = None
        self._RecipientIdSet = None

    @property
    def ChannelType(self):
        r"""<p>渠道类型（BOT_CHANNEL 必填）：FEISHU / DINGTALK / QQ / WECOM_NEW / WECOM_AIBOT / WECHAT_KF</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._ChannelType

    @ChannelType.setter
    def ChannelType(self, ChannelType):
        self._ChannelType = ChannelType

    @property
    def ChannelId(self):
        r"""<p>渠道标识（BOT_CHANNEL 必填）：飞书 appId / 钉钉 appKey / QQ appId / 企微 corpId:agentId</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._ChannelId

    @ChannelId.setter
    def ChannelId(self, ChannelId):
        self._ChannelId = ChannelId

    @property
    def Url(self):
        r"""<p>回调 URL（WEBHOOK 必填）：仅允许 http/https，禁止内网地址（SSRF 防护）</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Url

    @Url.setter
    def Url(self, Url):
        self._Url = Url

    @property
    def Headers(self):
        r"""<p>自定义请求头列表，与默认 Content-Type: application/json 合并</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of Header
        """
        return self._Headers

    @Headers.setter
    def Headers(self, Headers):
        self._Headers = Headers

    @property
    def Secret(self):
        r"""<p>HMAC-SHA256 签名密钥（WEBHOOK 可选）</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Secret

    @Secret.setter
    def Secret(self, Secret):
        self._Secret = Secret

    @property
    def RecipientIdSet(self):
        r"""<p>接收目标 ID 集合（群 ID / 用户 ID / 频道 ID），BOT_CHANNEL 模式必填，至少一个</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of str
        """
        return self._RecipientIdSet

    @RecipientIdSet.setter
    def RecipientIdSet(self, RecipientIdSet):
        self._RecipientIdSet = RecipientIdSet


    def _deserialize(self, params):
        self._ChannelType = params.get("ChannelType")
        self._ChannelId = params.get("ChannelId")
        self._Url = params.get("Url")
        if params.get("Headers") is not None:
            self._Headers = []
            for item in params.get("Headers"):
                obj = Header()
                obj._deserialize(item)
                self._Headers.append(obj)
        self._Secret = params.get("Secret")
        self._RecipientIdSet = params.get("RecipientIdSet")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class TokenUsage(AbstractModel):
    r"""Token用量

    """

    def __init__(self):
        r"""
        :param _InputTokens: <p>输入Token</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type InputTokens: int
        :param _OutputTokens: <p>输出Token</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type OutputTokens: int
        :param _TotalTokens: <p>总Token</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type TotalTokens: int
        :param _Scope: <p>统计口径</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Scope: str
        """
        self._InputTokens = None
        self._OutputTokens = None
        self._TotalTokens = None
        self._Scope = None

    @property
    def InputTokens(self):
        r"""<p>输入Token</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._InputTokens

    @InputTokens.setter
    def InputTokens(self, InputTokens):
        self._InputTokens = InputTokens

    @property
    def OutputTokens(self):
        r"""<p>输出Token</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._OutputTokens

    @OutputTokens.setter
    def OutputTokens(self, OutputTokens):
        self._OutputTokens = OutputTokens

    @property
    def TotalTokens(self):
        r"""<p>总Token</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._TotalTokens

    @TotalTokens.setter
    def TotalTokens(self, TotalTokens):
        self._TotalTokens = TotalTokens

    @property
    def Scope(self):
        r"""<p>统计口径</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Scope

    @Scope.setter
    def Scope(self, Scope):
        self._Scope = Scope


    def _deserialize(self, params):
        self._InputTokens = params.get("InputTokens")
        self._OutputTokens = params.get("OutputTokens")
        self._TotalTokens = params.get("TotalTokens")
        self._Scope = params.get("Scope")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class TriggerScheduledTaskRequest(AbstractModel):
    r"""TriggerScheduledTask请求参数结构体

    """

    def __init__(self):
        r"""
        :param _TaskId: <p>任务 ID</p>
        :type TaskId: str
        :param _OverridePrompt: <p>覆盖 Prompt，为空则使用任务原 Prompt</p>
        :type OverridePrompt: str
        """
        self._TaskId = None
        self._OverridePrompt = None

    @property
    def TaskId(self):
        r"""<p>任务 ID</p>
        :rtype: str
        """
        return self._TaskId

    @TaskId.setter
    def TaskId(self, TaskId):
        self._TaskId = TaskId

    @property
    def OverridePrompt(self):
        r"""<p>覆盖 Prompt，为空则使用任务原 Prompt</p>
        :rtype: str
        """
        return self._OverridePrompt

    @OverridePrompt.setter
    def OverridePrompt(self, OverridePrompt):
        self._OverridePrompt = OverridePrompt


    def _deserialize(self, params):
        self._TaskId = params.get("TaskId")
        self._OverridePrompt = params.get("OverridePrompt")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class TriggerScheduledTaskResponse(AbstractModel):
    r"""TriggerScheduledTask返回参数结构体

    """

    def __init__(self):
        r"""
        :param _LogId: <p>本次触发产生的执行日志 ID</p>
        :type LogId: str
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._LogId = None
        self._RequestId = None

    @property
    def LogId(self):
        r"""<p>本次触发产生的执行日志 ID</p>
        :rtype: str
        """
        return self._LogId

    @LogId.setter
    def LogId(self, LogId):
        self._LogId = LogId

    @property
    def RequestId(self):
        r"""唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        self._LogId = params.get("LogId")
        self._RequestId = params.get("RequestId")


class UnbindExternalAgentRequest(AbstractModel):
    r"""UnbindExternalAgent请求参数结构体

    """

    def __init__(self):
        r"""
        :param _AgentId: TMA managed agent 业务 ID
        :type AgentId: str
        :param _A2AAgentId: 已绑定的外部 A2A agent ID
        :type A2AAgentId: str
        :param _BindingId: 绑定记录 ID（自增 ID 字符串）
        :type BindingId: str
        :param _VersionId: 版本 ID
        :type VersionId: str
        """
        self._AgentId = None
        self._A2AAgentId = None
        self._BindingId = None
        self._VersionId = None

    @property
    def AgentId(self):
        r"""TMA managed agent 业务 ID
        :rtype: str
        """
        return self._AgentId

    @AgentId.setter
    def AgentId(self, AgentId):
        self._AgentId = AgentId

    @property
    def A2AAgentId(self):
        r"""已绑定的外部 A2A agent ID
        :rtype: str
        """
        return self._A2AAgentId

    @A2AAgentId.setter
    def A2AAgentId(self, A2AAgentId):
        self._A2AAgentId = A2AAgentId

    @property
    def BindingId(self):
        r"""绑定记录 ID（自增 ID 字符串）
        :rtype: str
        """
        return self._BindingId

    @BindingId.setter
    def BindingId(self, BindingId):
        self._BindingId = BindingId

    @property
    def VersionId(self):
        r"""版本 ID
        :rtype: str
        """
        return self._VersionId

    @VersionId.setter
    def VersionId(self, VersionId):
        self._VersionId = VersionId


    def _deserialize(self, params):
        self._AgentId = params.get("AgentId")
        self._A2AAgentId = params.get("A2AAgentId")
        self._BindingId = params.get("BindingId")
        self._VersionId = params.get("VersionId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class UnbindExternalAgentResponse(AbstractModel):
    r"""UnbindExternalAgent返回参数结构体

    """

    def __init__(self):
        r"""
        :param _Status: 操作结果状态（大写枚举）：BOUND=已绑定 / UNBOUND=已解绑
注意：此字段可能返回 null，表示取不到有效值。
        :type Status: str
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._Status = None
        self._RequestId = None

    @property
    def Status(self):
        r"""操作结果状态（大写枚举）：BOUND=已绑定 / UNBOUND=已解绑
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Status

    @Status.setter
    def Status(self, Status):
        self._Status = Status

    @property
    def RequestId(self):
        r"""唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        self._Status = params.get("Status")
        self._RequestId = params.get("RequestId")


class UploadHeader(AbstractModel):
    r"""直传 PUT 需要原样携带的请求头

    """

    def __init__(self):
        r"""
        :param _Name: <p>请求头名称</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Name: str
        :param _Value: <p>请求头取值</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Value: str
        """
        self._Name = None
        self._Value = None

    @property
    def Name(self):
        r"""<p>请求头名称</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Name

    @Name.setter
    def Name(self, Name):
        self._Name = Name

    @property
    def Value(self):
        r"""<p>请求头取值</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Value

    @Value.setter
    def Value(self, Value):
        self._Value = Value


    def _deserialize(self, params):
        self._Name = params.get("Name")
        self._Value = params.get("Value")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class UploadSessionAttachmentRequest(AbstractModel):
    r"""UploadSessionAttachment请求参数结构体

    """

    def __init__(self):
        r"""
        :param _SessionId: <p>目标会话 ID。内容、登记、确认三种模式都必须传。</p>
        :type SessionId: str
        :param _FileName: <p>文件名，含扩展名；服务端只取 basename，会剥掉路径。内容模式与登记模式必填，确认模式可省略。</p>
        :type FileName: str
        :param _FileContent: <p>文件原始字节的标准 Base64（去掉 data:...;base64, 前缀），空字符串表示空文件。仅内容模式使用：与 FileSize、ArtifactId 三者互斥。受云 API 请求包 10 MB 限制，原文件约 7.5 MB 以内；更大的文件改用 FileSize 登记直传。</p>
        :type FileContent: str
        :param _FileSize: <p>登记模式必填：声明的文件字节数，必须与实际上传的字节数一致，也是直传 PUT 的长度约束。与 FileContent、ArtifactId 互斥。超过服务端上限返回 InvalidParameterValue.AttachmentTooLarge。</p>
        :type FileSize: int
        :param _ArtifactId: <p>确认模式必填：登记步骤返回的产物 ID。确认成功后该 ID 才能随 ACP session/prompt 引用。与 FileContent、FileSize 互斥；同一 ID 可重复确认（幂等）。</p>
        :type ArtifactId: str
        :param _ContentType: <p>文件 MIME 类型，未知时可省略，省略时按扩展名推断。登记模式下该值写入直传签名，PUT 时必须原样带上同一个值，否则存储拒绝。</p>
        :type ContentType: str
        """
        self._SessionId = None
        self._FileName = None
        self._FileContent = None
        self._FileSize = None
        self._ArtifactId = None
        self._ContentType = None

    @property
    def SessionId(self):
        r"""<p>目标会话 ID。内容、登记、确认三种模式都必须传。</p>
        :rtype: str
        """
        return self._SessionId

    @SessionId.setter
    def SessionId(self, SessionId):
        self._SessionId = SessionId

    @property
    def FileName(self):
        r"""<p>文件名，含扩展名；服务端只取 basename，会剥掉路径。内容模式与登记模式必填，确认模式可省略。</p>
        :rtype: str
        """
        return self._FileName

    @FileName.setter
    def FileName(self, FileName):
        self._FileName = FileName

    @property
    def FileContent(self):
        r"""<p>文件原始字节的标准 Base64（去掉 data:...;base64, 前缀），空字符串表示空文件。仅内容模式使用：与 FileSize、ArtifactId 三者互斥。受云 API 请求包 10 MB 限制，原文件约 7.5 MB 以内；更大的文件改用 FileSize 登记直传。</p>
        :rtype: str
        """
        return self._FileContent

    @FileContent.setter
    def FileContent(self, FileContent):
        self._FileContent = FileContent

    @property
    def FileSize(self):
        r"""<p>登记模式必填：声明的文件字节数，必须与实际上传的字节数一致，也是直传 PUT 的长度约束。与 FileContent、ArtifactId 互斥。超过服务端上限返回 InvalidParameterValue.AttachmentTooLarge。</p>
        :rtype: int
        """
        return self._FileSize

    @FileSize.setter
    def FileSize(self, FileSize):
        self._FileSize = FileSize

    @property
    def ArtifactId(self):
        r"""<p>确认模式必填：登记步骤返回的产物 ID。确认成功后该 ID 才能随 ACP session/prompt 引用。与 FileContent、FileSize 互斥；同一 ID 可重复确认（幂等）。</p>
        :rtype: str
        """
        return self._ArtifactId

    @ArtifactId.setter
    def ArtifactId(self, ArtifactId):
        self._ArtifactId = ArtifactId

    @property
    def ContentType(self):
        r"""<p>文件 MIME 类型，未知时可省略，省略时按扩展名推断。登记模式下该值写入直传签名，PUT 时必须原样带上同一个值，否则存储拒绝。</p>
        :rtype: str
        """
        return self._ContentType

    @ContentType.setter
    def ContentType(self, ContentType):
        self._ContentType = ContentType


    def _deserialize(self, params):
        self._SessionId = params.get("SessionId")
        self._FileName = params.get("FileName")
        self._FileContent = params.get("FileContent")
        self._FileSize = params.get("FileSize")
        self._ArtifactId = params.get("ArtifactId")
        self._ContentType = params.get("ContentType")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class UploadSessionAttachmentResponse(AbstractModel):
    r"""UploadSessionAttachment返回参数结构体

    """

    def __init__(self):
        r"""
        :param _ArtifactId: <p>会话产物 ID，随 ACP session/prompt 的 _meta[&quot;codebuddy.ai&quot;].artifactIds 下发；三种模式都会返回。</p>
        :type ArtifactId: str
        :param _UploadUrl: <p>仅登记模式返回：COS 预签名上传地址。含签名凭据，禁止写日志或持久化。前端对该地址发 PUT，body 为文件本身。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type UploadUrl: str
        :param _UploadHeaders: <p>仅登记模式返回：PUT 必须原样携带的请求头。当前只含 Content-Type；Content-Length 由浏览器自动生成，其值必须等于登记时的 FileSize。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type UploadHeaders: list of UploadHeader
        :param _UploadExpiredTime: <p>仅登记模式返回：UploadUrl 的失效时间，RFC3339 UTC，默认登记后 30 分钟。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type UploadExpiredTime: str
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._ArtifactId = None
        self._UploadUrl = None
        self._UploadHeaders = None
        self._UploadExpiredTime = None
        self._RequestId = None

    @property
    def ArtifactId(self):
        r"""<p>会话产物 ID，随 ACP session/prompt 的 _meta[&quot;codebuddy.ai&quot;].artifactIds 下发；三种模式都会返回。</p>
        :rtype: str
        """
        return self._ArtifactId

    @ArtifactId.setter
    def ArtifactId(self, ArtifactId):
        self._ArtifactId = ArtifactId

    @property
    def UploadUrl(self):
        r"""<p>仅登记模式返回：COS 预签名上传地址。含签名凭据，禁止写日志或持久化。前端对该地址发 PUT，body 为文件本身。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._UploadUrl

    @UploadUrl.setter
    def UploadUrl(self, UploadUrl):
        self._UploadUrl = UploadUrl

    @property
    def UploadHeaders(self):
        r"""<p>仅登记模式返回：PUT 必须原样携带的请求头。当前只含 Content-Type；Content-Length 由浏览器自动生成，其值必须等于登记时的 FileSize。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of UploadHeader
        """
        return self._UploadHeaders

    @UploadHeaders.setter
    def UploadHeaders(self, UploadHeaders):
        self._UploadHeaders = UploadHeaders

    @property
    def UploadExpiredTime(self):
        r"""<p>仅登记模式返回：UploadUrl 的失效时间，RFC3339 UTC，默认登记后 30 分钟。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._UploadExpiredTime

    @UploadExpiredTime.setter
    def UploadExpiredTime(self, UploadExpiredTime):
        self._UploadExpiredTime = UploadExpiredTime

    @property
    def RequestId(self):
        r"""唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :rtype: str
        """
        return self._RequestId

    @RequestId.setter
    def RequestId(self, RequestId):
        self._RequestId = RequestId


    def _deserialize(self, params):
        self._ArtifactId = params.get("ArtifactId")
        self._UploadUrl = params.get("UploadUrl")
        if params.get("UploadHeaders") is not None:
            self._UploadHeaders = []
            for item in params.get("UploadHeaders"):
                obj = UploadHeader()
                obj._deserialize(item)
                self._UploadHeaders.append(obj)
        self._UploadExpiredTime = params.get("UploadExpiredTime")
        self._RequestId = params.get("RequestId")