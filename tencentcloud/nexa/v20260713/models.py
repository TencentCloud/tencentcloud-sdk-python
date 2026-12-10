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


class AccountInfo(AbstractModel):
    r"""<p>AccountInfo 实例账号信息 账号最大连接数限制与过期时间本期不支持，已从请求与响应中移除。</p>

    """

    def __init__(self):
        r"""
        :param _Name: <p>账号名</p>
        :type Name: str
        :param _Host: <p>可登录主机，% 表示不限制来源</p>
        :type Host: str
        :param _Status: <p>账号状态。取值：normal-正常、locked-已锁定（锁定后禁止登录，账号保留）</p>
        :type Status: str
        """
        self._Name = None
        self._Host = None
        self._Status = None

    @property
    def Name(self):
        r"""<p>账号名</p>
        :rtype: str
        """
        return self._Name

    @Name.setter
    def Name(self, Name):
        self._Name = Name

    @property
    def Host(self):
        r"""<p>可登录主机，% 表示不限制来源</p>
        :rtype: str
        """
        return self._Host

    @Host.setter
    def Host(self, Host):
        self._Host = Host

    @property
    def Status(self):
        r"""<p>账号状态。取值：normal-正常、locked-已锁定（锁定后禁止登录，账号保留）</p>
        :rtype: str
        """
        return self._Status

    @Status.setter
    def Status(self, Status):
        self._Status = Status


    def _deserialize(self, params):
        self._Name = params.get("Name")
        self._Host = params.get("Host")
        self._Status = params.get("Status")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class AiEngineSpec(AbstractModel):
    r"""<p>AiEngineSpec AI 计算引擎（Ray 算力底座）购买参数。仅 Enable=true 时开通，开通作为创建流程的阻塞子步骤。</p>

    """

    def __init__(self):
        r"""
        :param _Enable: <p>是否开通 AI 计算引擎。开通作为创建流程的阻塞子步骤，实例需等 AI 引擎就绪后才置为 running，开通失败实例进入 blocked。</p>
        :type Enable: bool
        :param _SecurityGroupIds: <p>AI 计算引擎使用的安全组ID列表，元素格式为 sg- 加 1-40 位字母或数字，最多 5 个，重复项自动去重；不传时使用平台默认配置。格式非法或超过 5 个返回 InvalidParameterValue.SecurityGroupIds。</p>
        :type SecurityGroupIds: list of str
        """
        self._Enable = None
        self._SecurityGroupIds = None

    @property
    def Enable(self):
        r"""<p>是否开通 AI 计算引擎。开通作为创建流程的阻塞子步骤，实例需等 AI 引擎就绪后才置为 running，开通失败实例进入 blocked。</p>
        :rtype: bool
        """
        return self._Enable

    @Enable.setter
    def Enable(self, Enable):
        self._Enable = Enable

    @property
    def SecurityGroupIds(self):
        r"""<p>AI 计算引擎使用的安全组ID列表，元素格式为 sg- 加 1-40 位字母或数字，最多 5 个，重复项自动去重；不传时使用平台默认配置。格式非法或超过 5 个返回 InvalidParameterValue.SecurityGroupIds。</p>
        :rtype: list of str
        """
        return self._SecurityGroupIds

    @SecurityGroupIds.setter
    def SecurityGroupIds(self, SecurityGroupIds):
        self._SecurityGroupIds = SecurityGroupIds


    def _deserialize(self, params):
        self._Enable = params.get("Enable")
        self._SecurityGroupIds = params.get("SecurityGroupIds")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class AnalysisSpec(AbstractModel):
    r"""<p>AnalysisSpec 分析引擎规格（analysiscatalog + sqle 组件）。传入本结构即视为启用分析引擎；Cpu 与 Memory 须命中 DescribeSpecs（Engine=Analysis）返回的售卖档位；TDE 透明数据加密开关在本结构内。</p>

    """

    def __init__(self):
        r"""
        :param _Enable: <p>是否启用分析引擎。注意：创建流程按 Analysis 结构是否存在判断，传入本结构即启用，本字段当前不参与判断。</p>
        :type Enable: bool
        :param _Cpu: <p>分析引擎数据面组件的 CPU 核数，单位：核。必填，须为大于 0 的整数，且与 Memory 组合命中 DescribeSpecs（Engine=Analysis）返回的档位，否则返回 InvalidParameterValue.Spec。</p>
        :type Cpu: int
        :param _Memory: <p>分析引擎数据面组件的内存大小，单位：GB。必填，须为大于 0 的整数，且与 Cpu 组合命中售卖档位。</p>
        :type Memory: int
        :param _NodeCount: <p>分析引擎数据面组件的节点数，单位：个，最小 1。analysiscatalog 管控组件的副本数由实例的 DeployMode 决定（高可用版 3、单节点版 1）。</p>
        :type NodeCount: int
        :param _DiskSize: <p>分析引擎数据面组件的磁盘容量，单位：GB；不传时使用默认值 20GB。仅作用于分析引擎数据面，管控组件使用默认磁盘。</p>
        :type DiskSize: int
        :param _StorageType: <p>Analysis 数据面组件的存储类型，取值须在该引擎 DescribeSpecs（Engine=Analysis）返回的 DiskTypes 内，常见 CLOUD_PREMIUM、CLOUD_SSD、CLOUD_HSSD、LOCAL_SSD。不传默认 CLOUD_SSD，不会沿用实例顶层 DiskType</p>
        :type StorageType: str
        :param _EnableEncryption: <p>是否开启 TDE 透明数据加密，默认 false，开启后实例生命周期内不可关闭（内核约束）。仅启用分析引擎时可开启：开启时校验 CAM 服务角色授权，未授权返回 AuthFailure.TDEKmsRole；并在客户账号下幂等创建 KMS CMK，失败返回 FailedOperation.TDECreateKey；TDE 地域未配置时返回 UnsupportedOperation.TDEVersion。</p>
        :type EnableEncryption: bool
        """
        self._Enable = None
        self._Cpu = None
        self._Memory = None
        self._NodeCount = None
        self._DiskSize = None
        self._StorageType = None
        self._EnableEncryption = None

    @property
    def Enable(self):
        r"""<p>是否启用分析引擎。注意：创建流程按 Analysis 结构是否存在判断，传入本结构即启用，本字段当前不参与判断。</p>
        :rtype: bool
        """
        return self._Enable

    @Enable.setter
    def Enable(self, Enable):
        self._Enable = Enable

    @property
    def Cpu(self):
        r"""<p>分析引擎数据面组件的 CPU 核数，单位：核。必填，须为大于 0 的整数，且与 Memory 组合命中 DescribeSpecs（Engine=Analysis）返回的档位，否则返回 InvalidParameterValue.Spec。</p>
        :rtype: int
        """
        return self._Cpu

    @Cpu.setter
    def Cpu(self, Cpu):
        self._Cpu = Cpu

    @property
    def Memory(self):
        r"""<p>分析引擎数据面组件的内存大小，单位：GB。必填，须为大于 0 的整数，且与 Cpu 组合命中售卖档位。</p>
        :rtype: int
        """
        return self._Memory

    @Memory.setter
    def Memory(self, Memory):
        self._Memory = Memory

    @property
    def NodeCount(self):
        r"""<p>分析引擎数据面组件的节点数，单位：个，最小 1。analysiscatalog 管控组件的副本数由实例的 DeployMode 决定（高可用版 3、单节点版 1）。</p>
        :rtype: int
        """
        return self._NodeCount

    @NodeCount.setter
    def NodeCount(self, NodeCount):
        self._NodeCount = NodeCount

    @property
    def DiskSize(self):
        r"""<p>分析引擎数据面组件的磁盘容量，单位：GB；不传时使用默认值 20GB。仅作用于分析引擎数据面，管控组件使用默认磁盘。</p>
        :rtype: int
        """
        return self._DiskSize

    @DiskSize.setter
    def DiskSize(self, DiskSize):
        self._DiskSize = DiskSize

    @property
    def StorageType(self):
        r"""<p>Analysis 数据面组件的存储类型，取值须在该引擎 DescribeSpecs（Engine=Analysis）返回的 DiskTypes 内，常见 CLOUD_PREMIUM、CLOUD_SSD、CLOUD_HSSD、LOCAL_SSD。不传默认 CLOUD_SSD，不会沿用实例顶层 DiskType</p>
        :rtype: str
        """
        return self._StorageType

    @StorageType.setter
    def StorageType(self, StorageType):
        self._StorageType = StorageType

    @property
    def EnableEncryption(self):
        r"""<p>是否开启 TDE 透明数据加密，默认 false，开启后实例生命周期内不可关闭（内核约束）。仅启用分析引擎时可开启：开启时校验 CAM 服务角色授权，未授权返回 AuthFailure.TDEKmsRole；并在客户账号下幂等创建 KMS CMK，失败返回 FailedOperation.TDECreateKey；TDE 地域未配置时返回 UnsupportedOperation.TDEVersion。</p>
        :rtype: bool
        """
        return self._EnableEncryption

    @EnableEncryption.setter
    def EnableEncryption(self, EnableEncryption):
        self._EnableEncryption = EnableEncryption


    def _deserialize(self, params):
        self._Enable = params.get("Enable")
        self._Cpu = params.get("Cpu")
        self._Memory = params.get("Memory")
        self._NodeCount = params.get("NodeCount")
        self._DiskSize = params.get("DiskSize")
        self._StorageType = params.get("StorageType")
        self._EnableEncryption = params.get("EnableEncryption")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ConnectionEndpoint(AbstractModel):
    r"""<p>ConnectionEndpoint 单个连接端点，对应控制台连接信息中的一个条目。Address 为空表示还没有可用地址：Status=opening 时正在开通（此时也刻意不给地址），Status=closed 时未开启或引擎未启用</p>

    """

    def __init__(self):
        r"""
        :param _Name: <p>连接方式英文标识，如 MySQL、ArrowFlightSQL、LanceDB、IcebergREST、OpenSearch、SearchDashboard</p>
        :type Name: str
        :param _Title: <p>连接方式标题（控制台条目名称），如 MySQL 协议、Arrow Flight SQL</p>
        :type Title: str
        :param _Description: <p>连接方式说明文案，描述该接入方式适用的场景</p>
        :type Description: str
        :param _Address: <p>连接地址，格式为 {VIP}:{端口}，如 10.0.15.25:3306。未开启（closed）或开启中（opening）时为空字符串</p>
        :type Address: str
        :param _Status: <p>开通状态。取值：closed-未开启、opening-开启中（已提交开通，云巢尚未完成绑定）、opened-已开启</p>
        :type Status: str
        :param _StatusDesc: <p>开通状态中文描述，与 Status 对应：未开启 / 开启中 / 已开启</p>
        :type StatusDesc: str
        """
        self._Name = None
        self._Title = None
        self._Description = None
        self._Address = None
        self._Status = None
        self._StatusDesc = None

    @property
    def Name(self):
        r"""<p>连接方式英文标识，如 MySQL、ArrowFlightSQL、LanceDB、IcebergREST、OpenSearch、SearchDashboard</p>
        :rtype: str
        """
        return self._Name

    @Name.setter
    def Name(self, Name):
        self._Name = Name

    @property
    def Title(self):
        r"""<p>连接方式标题（控制台条目名称），如 MySQL 协议、Arrow Flight SQL</p>
        :rtype: str
        """
        return self._Title

    @Title.setter
    def Title(self, Title):
        self._Title = Title

    @property
    def Description(self):
        r"""<p>连接方式说明文案，描述该接入方式适用的场景</p>
        :rtype: str
        """
        return self._Description

    @Description.setter
    def Description(self, Description):
        self._Description = Description

    @property
    def Address(self):
        r"""<p>连接地址，格式为 {VIP}:{端口}，如 10.0.15.25:3306。未开启（closed）或开启中（opening）时为空字符串</p>
        :rtype: str
        """
        return self._Address

    @Address.setter
    def Address(self, Address):
        self._Address = Address

    @property
    def Status(self):
        r"""<p>开通状态。取值：closed-未开启、opening-开启中（已提交开通，云巢尚未完成绑定）、opened-已开启</p>
        :rtype: str
        """
        return self._Status

    @Status.setter
    def Status(self, Status):
        self._Status = Status

    @property
    def StatusDesc(self):
        r"""<p>开通状态中文描述，与 Status 对应：未开启 / 开启中 / 已开启</p>
        :rtype: str
        """
        return self._StatusDesc

    @StatusDesc.setter
    def StatusDesc(self, StatusDesc):
        self._StatusDesc = StatusDesc


    def _deserialize(self, params):
        self._Name = params.get("Name")
        self._Title = params.get("Title")
        self._Description = params.get("Description")
        self._Address = params.get("Address")
        self._Status = params.get("Status")
        self._StatusDesc = params.get("StatusDesc")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class CreateInstanceAccountRequest(AbstractModel):
    r"""CreateInstanceAccount请求参数结构体

    """

    def __init__(self):
        r"""
        :param _InstanceId: <p>实例ID</p>
        :type InstanceId: str
        :param _Name: <p>账号名，长度 1-32 个字符</p>
        :type Name: str
        :param _Password: <p>账号密码，长度 8-64 个字符。复杂度不做前置校验，由引擎的密码策略决定，不合规时返回 FailedOperation.DownstreamError</p>
        :type Password: str
        :param _Host: <p>可登录主机，默认 %（不限制来源）。传具体主机时仅该主机可登录</p>
        :type Host: str
        """
        self._InstanceId = None
        self._Name = None
        self._Password = None
        self._Host = None

    @property
    def InstanceId(self):
        r"""<p>实例ID</p>
        :rtype: str
        """
        return self._InstanceId

    @InstanceId.setter
    def InstanceId(self, InstanceId):
        self._InstanceId = InstanceId

    @property
    def Name(self):
        r"""<p>账号名，长度 1-32 个字符</p>
        :rtype: str
        """
        return self._Name

    @Name.setter
    def Name(self, Name):
        self._Name = Name

    @property
    def Password(self):
        r"""<p>账号密码，长度 8-64 个字符。复杂度不做前置校验，由引擎的密码策略决定，不合规时返回 FailedOperation.DownstreamError</p>
        :rtype: str
        """
        return self._Password

    @Password.setter
    def Password(self, Password):
        self._Password = Password

    @property
    def Host(self):
        r"""<p>可登录主机，默认 %（不限制来源）。传具体主机时仅该主机可登录</p>
        :rtype: str
        """
        return self._Host

    @Host.setter
    def Host(self, Host):
        self._Host = Host


    def _deserialize(self, params):
        self._InstanceId = params.get("InstanceId")
        self._Name = params.get("Name")
        self._Password = params.get("Password")
        self._Host = params.get("Host")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class CreateInstanceAccountResponse(AbstractModel):
    r"""CreateInstanceAccount返回参数结构体

    """

    def __init__(self):
        r"""
        :param _AccountId: <p>账号ID，格式为 {账号名}@{主机}，如 app_user@%</p>
        :type AccountId: str
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._AccountId = None
        self._RequestId = None

    @property
    def AccountId(self):
        r"""<p>账号ID，格式为 {账号名}@{主机}，如 app_user@%</p>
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
        self._AccountId = params.get("AccountId")
        self._RequestId = params.get("RequestId")


class CreateInstancesRequest(AbstractModel):
    r"""CreateInstances请求参数结构体

    """

    def __init__(self):
        r"""
        :param _VpcId: <p>实例所属私有网络ID，如 vpc-qiw9x3c7。必填，须为 Region 下已存在的私有网络，且与 SubnetId 同属一个 VPC。</p>
        :type VpcId: str
        :param _SubnetId: <p>实例所属子网ID，如 subnet-fqjveegs。必填，须属于 VpcId 指定的私有网络，且其可用区覆盖 Zone 或 Zones 中的可用区。</p>
        :type SubnetId: str
        :param _Cpu: <p>实例数据库引擎（Nexa runtime 组件）的 CPU 核数，单位：核。必填，须为大于 0 的整数；与 Memory 的组合必须是 DescribeSpecs（Engine=Nexa）返回的售卖档位之一，否则返回 InvalidParameterValue.Spec。</p>
        :type Cpu: int
        :param _Memory: <p>实例数据库引擎的内存大小，单位：GB。必填，须为大于 0 的整数；与 Cpu 的组合必须是 DescribeSpecs（Engine=Nexa）返回的售卖档位之一，否则返回 InvalidParameterValue.Spec。</p>
        :type Memory: int
        :param _DiskSize: <p>实例数据库引擎的磁盘容量，单位：GB。必填，须为大于 0 的整数，并落在该档位的磁盘上下限（DescribeSpecs 返回的 DiskMin～DiskMax）之间。</p>
        :type DiskSize: int
        :param _DiskType: <p>实例数据库引擎的磁盘类型。必填，取值：CLOUD_SSD-云盘、CLOUD_HSSD-增强型云盘、LOCAL_SSD-本地SSD盘，传入其他值返回 InvalidParameterValue。注意：DescribeSaleInfo 返回的 DiskTypes 可能包含 CLOUD_PREMIUM，本接口当前不接受该盘型</p>
        :type DiskType: str
        :param _InstanceName: <p>实例名称，长度 0-64 个字符。不传或传空字符串时，默认取本次生成的实例ID（tdsqlnexa- 开头）。</p>
        :type InstanceName: str
        :param _Zone: <p>主可用区，如 ap-guangzhou-7。与 Zones 至少传一个，两者同时传入时以 Zones 为准；须为 Region 下已开放售卖的可用区（见 DescribeSaleInfo），否则返回 InvalidParameterValue.Zone。</p>
        :type Zone: str
        :param _Zones: <p>可用区列表，1-3 个元素，元素不可重复，须与 Region 同地域。首元素为主可用区，各组件的多副本按顺序轮询均分到这些可用区。与 Zone 至少传一个，同时传入时以本字段为准；超过 3 个或含重复值返回 InvalidParameterValue.Zone。高可用版（DeployMode=HighAvailability）建议传入多个可用区以获得跨可用区容灾。</p>
        :type Zones: list of str
        :param _NodeCount: <p>Nexa 数据面（runtime）节点数，单位：个，默认 1，最小 1。管控组件 catalog 的副本数由 DeployMode 决定（高可用版 3、单节点版 1），不取本字段。</p>
        :type NodeCount: int
        :param _AdminPassword: <p>实例 root 账号密码，长度 8-64 位，须同时包含大写字母、小写字母、数字和特殊字符（如 !@#&*_+-）；不能包含空白字符，也不能包含 % $ = 三个字符（连接串与格式串场景会被转义或截断）。不传时由系统随机生成并加密保存。不符合规则返回 InvalidParameterValue.AdminPassword。</p>
        :type AdminPassword: str
        :param _GoodsNum: <p>创建数量，默认 1，取值 1-100（超出范围按参数校验失败返回 InvalidParameterValue）。注意：当前实现只按第一个实例创建记录并启动创建流程，返回值中其余实例ID不会被真正创建，请固定传 1。</p>
        :type GoodsNum: int
        :param _Port: <p>服务端口，当前版本不生效：端口由创建流程固定分配（MySQL 协议业务端口为 3306），本字段不参与创建。</p>
        :type Port: int
        :param _KernelVersion: <p>内核版本号，如 1.2507.1.0，可通过 DescribeVersions 查询可选版本。不传时自动选取该产品最新启用的版本；传入的版本不存在或未启用时返回 InvalidParameterValue.KernelVersion。</p>
        :type KernelVersion: str
        :param _DeployMode: <p>可用性配置，取值：HighAvailability-高可用版（管控组件 3 副本）、SingleNode-单节点版（管控组件 1 副本）。不传默认 SingleNode，传入其他值返回 InvalidParameterValue。</p>
        :type DeployMode: str
        :param _EnableNexa: <p>是否启用 Nexa 数据面引擎（AS 组件），不传默认 true。为 false 时不创建 Nexa 引擎及其管控组件，此时 Cpu、Memory 也不再用于匹配 Nexa 售卖规格。</p>
        :type EnableNexa: bool
        :param _Search: <p>搜索引擎规格，不传则不启用。传入后按 SearchSpec 创建 searchmaster、search 组件，可选 SearchDashboard；Cpu 与 Memory 须命中 DescribeSpecs（Engine=Search）返回的档位。</p>
        :type Search: :class:`tencentcloud.nexa.v20260713.models.SearchSpec`
        :param _Analysis: <p>分析引擎规格，不传则不启用。传入后创建 analysiscatalog 与 sqle 组件；TDE 透明数据加密开关在本结构的 EnableEncryption 中。</p>
        :type Analysis: :class:`tencentcloud.nexa.v20260713.models.AnalysisSpec`
        :param _WideTable: <p>宽表引擎规格，不传则不启用。启用时由 Nexa 代持创建外部 TDSQL-B 集群（用户不感知该集群），规格与盘型按上游档位目录校验，NodeCount 须与 DeployMode 匹配，不合法返回 InvalidParameterValue.Spec。</p>
        :type WideTable: :class:`tencentcloud.nexa.v20260713.models.WideTableSpec`
        :param _NTS: <p>NTS 传输服务规格，不传则不启用。ntsmaster 固定 2 节点，NodeCount 作为 nts 组件的节点数，Cpu 与 Memory 由两个组件共用。</p>
        :type NTS: :class:`tencentcloud.nexa.v20260713.models.NTSSpec`
        :param _EnableGooseFS: <p>是否启用 GooseFS 缓存加速，默认 false。创建时据此从 COS 资源池分配桶：启用时只匹配已配置 GooseFS 的桶，未启用时只匹配未配置 GooseFS 的桶。</p>
        :type EnableGooseFS: bool
        :param _AiEngine: <p>AI 计算引擎（MCE Ray 算力底座）购买选项，不传则不开通。开通作为创建流程的阻塞子步骤，实例需等 AI 引擎就绪后才置为 running，开通失败实例进入 blocked。</p>
        :type AiEngine: :class:`tencentcloud.nexa.v20260713.models.AiEngineSpec`
        """
        self._VpcId = None
        self._SubnetId = None
        self._Cpu = None
        self._Memory = None
        self._DiskSize = None
        self._DiskType = None
        self._InstanceName = None
        self._Zone = None
        self._Zones = None
        self._NodeCount = None
        self._AdminPassword = None
        self._GoodsNum = None
        self._Port = None
        self._KernelVersion = None
        self._DeployMode = None
        self._EnableNexa = None
        self._Search = None
        self._Analysis = None
        self._WideTable = None
        self._NTS = None
        self._EnableGooseFS = None
        self._AiEngine = None

    @property
    def VpcId(self):
        r"""<p>实例所属私有网络ID，如 vpc-qiw9x3c7。必填，须为 Region 下已存在的私有网络，且与 SubnetId 同属一个 VPC。</p>
        :rtype: str
        """
        return self._VpcId

    @VpcId.setter
    def VpcId(self, VpcId):
        self._VpcId = VpcId

    @property
    def SubnetId(self):
        r"""<p>实例所属子网ID，如 subnet-fqjveegs。必填，须属于 VpcId 指定的私有网络，且其可用区覆盖 Zone 或 Zones 中的可用区。</p>
        :rtype: str
        """
        return self._SubnetId

    @SubnetId.setter
    def SubnetId(self, SubnetId):
        self._SubnetId = SubnetId

    @property
    def Cpu(self):
        r"""<p>实例数据库引擎（Nexa runtime 组件）的 CPU 核数，单位：核。必填，须为大于 0 的整数；与 Memory 的组合必须是 DescribeSpecs（Engine=Nexa）返回的售卖档位之一，否则返回 InvalidParameterValue.Spec。</p>
        :rtype: int
        """
        return self._Cpu

    @Cpu.setter
    def Cpu(self, Cpu):
        self._Cpu = Cpu

    @property
    def Memory(self):
        r"""<p>实例数据库引擎的内存大小，单位：GB。必填，须为大于 0 的整数；与 Cpu 的组合必须是 DescribeSpecs（Engine=Nexa）返回的售卖档位之一，否则返回 InvalidParameterValue.Spec。</p>
        :rtype: int
        """
        return self._Memory

    @Memory.setter
    def Memory(self, Memory):
        self._Memory = Memory

    @property
    def DiskSize(self):
        r"""<p>实例数据库引擎的磁盘容量，单位：GB。必填，须为大于 0 的整数，并落在该档位的磁盘上下限（DescribeSpecs 返回的 DiskMin～DiskMax）之间。</p>
        :rtype: int
        """
        return self._DiskSize

    @DiskSize.setter
    def DiskSize(self, DiskSize):
        self._DiskSize = DiskSize

    @property
    def DiskType(self):
        r"""<p>实例数据库引擎的磁盘类型。必填，取值：CLOUD_SSD-云盘、CLOUD_HSSD-增强型云盘、LOCAL_SSD-本地SSD盘，传入其他值返回 InvalidParameterValue。注意：DescribeSaleInfo 返回的 DiskTypes 可能包含 CLOUD_PREMIUM，本接口当前不接受该盘型</p>
        :rtype: str
        """
        return self._DiskType

    @DiskType.setter
    def DiskType(self, DiskType):
        self._DiskType = DiskType

    @property
    def InstanceName(self):
        r"""<p>实例名称，长度 0-64 个字符。不传或传空字符串时，默认取本次生成的实例ID（tdsqlnexa- 开头）。</p>
        :rtype: str
        """
        return self._InstanceName

    @InstanceName.setter
    def InstanceName(self, InstanceName):
        self._InstanceName = InstanceName

    @property
    def Zone(self):
        r"""<p>主可用区，如 ap-guangzhou-7。与 Zones 至少传一个，两者同时传入时以 Zones 为准；须为 Region 下已开放售卖的可用区（见 DescribeSaleInfo），否则返回 InvalidParameterValue.Zone。</p>
        :rtype: str
        """
        return self._Zone

    @Zone.setter
    def Zone(self, Zone):
        self._Zone = Zone

    @property
    def Zones(self):
        r"""<p>可用区列表，1-3 个元素，元素不可重复，须与 Region 同地域。首元素为主可用区，各组件的多副本按顺序轮询均分到这些可用区。与 Zone 至少传一个，同时传入时以本字段为准；超过 3 个或含重复值返回 InvalidParameterValue.Zone。高可用版（DeployMode=HighAvailability）建议传入多个可用区以获得跨可用区容灾。</p>
        :rtype: list of str
        """
        return self._Zones

    @Zones.setter
    def Zones(self, Zones):
        self._Zones = Zones

    @property
    def NodeCount(self):
        r"""<p>Nexa 数据面（runtime）节点数，单位：个，默认 1，最小 1。管控组件 catalog 的副本数由 DeployMode 决定（高可用版 3、单节点版 1），不取本字段。</p>
        :rtype: int
        """
        return self._NodeCount

    @NodeCount.setter
    def NodeCount(self, NodeCount):
        self._NodeCount = NodeCount

    @property
    def AdminPassword(self):
        r"""<p>实例 root 账号密码，长度 8-64 位，须同时包含大写字母、小写字母、数字和特殊字符（如 !@#&*_+-）；不能包含空白字符，也不能包含 % $ = 三个字符（连接串与格式串场景会被转义或截断）。不传时由系统随机生成并加密保存。不符合规则返回 InvalidParameterValue.AdminPassword。</p>
        :rtype: str
        """
        return self._AdminPassword

    @AdminPassword.setter
    def AdminPassword(self, AdminPassword):
        self._AdminPassword = AdminPassword

    @property
    def GoodsNum(self):
        r"""<p>创建数量，默认 1，取值 1-100（超出范围按参数校验失败返回 InvalidParameterValue）。注意：当前实现只按第一个实例创建记录并启动创建流程，返回值中其余实例ID不会被真正创建，请固定传 1。</p>
        :rtype: int
        """
        return self._GoodsNum

    @GoodsNum.setter
    def GoodsNum(self, GoodsNum):
        self._GoodsNum = GoodsNum

    @property
    def Port(self):
        r"""<p>服务端口，当前版本不生效：端口由创建流程固定分配（MySQL 协议业务端口为 3306），本字段不参与创建。</p>
        :rtype: int
        """
        return self._Port

    @Port.setter
    def Port(self, Port):
        self._Port = Port

    @property
    def KernelVersion(self):
        r"""<p>内核版本号，如 1.2507.1.0，可通过 DescribeVersions 查询可选版本。不传时自动选取该产品最新启用的版本；传入的版本不存在或未启用时返回 InvalidParameterValue.KernelVersion。</p>
        :rtype: str
        """
        return self._KernelVersion

    @KernelVersion.setter
    def KernelVersion(self, KernelVersion):
        self._KernelVersion = KernelVersion

    @property
    def DeployMode(self):
        r"""<p>可用性配置，取值：HighAvailability-高可用版（管控组件 3 副本）、SingleNode-单节点版（管控组件 1 副本）。不传默认 SingleNode，传入其他值返回 InvalidParameterValue。</p>
        :rtype: str
        """
        return self._DeployMode

    @DeployMode.setter
    def DeployMode(self, DeployMode):
        self._DeployMode = DeployMode

    @property
    def EnableNexa(self):
        r"""<p>是否启用 Nexa 数据面引擎（AS 组件），不传默认 true。为 false 时不创建 Nexa 引擎及其管控组件，此时 Cpu、Memory 也不再用于匹配 Nexa 售卖规格。</p>
        :rtype: bool
        """
        return self._EnableNexa

    @EnableNexa.setter
    def EnableNexa(self, EnableNexa):
        self._EnableNexa = EnableNexa

    @property
    def Search(self):
        r"""<p>搜索引擎规格，不传则不启用。传入后按 SearchSpec 创建 searchmaster、search 组件，可选 SearchDashboard；Cpu 与 Memory 须命中 DescribeSpecs（Engine=Search）返回的档位。</p>
        :rtype: :class:`tencentcloud.nexa.v20260713.models.SearchSpec`
        """
        return self._Search

    @Search.setter
    def Search(self, Search):
        self._Search = Search

    @property
    def Analysis(self):
        r"""<p>分析引擎规格，不传则不启用。传入后创建 analysiscatalog 与 sqle 组件；TDE 透明数据加密开关在本结构的 EnableEncryption 中。</p>
        :rtype: :class:`tencentcloud.nexa.v20260713.models.AnalysisSpec`
        """
        return self._Analysis

    @Analysis.setter
    def Analysis(self, Analysis):
        self._Analysis = Analysis

    @property
    def WideTable(self):
        r"""<p>宽表引擎规格，不传则不启用。启用时由 Nexa 代持创建外部 TDSQL-B 集群（用户不感知该集群），规格与盘型按上游档位目录校验，NodeCount 须与 DeployMode 匹配，不合法返回 InvalidParameterValue.Spec。</p>
        :rtype: :class:`tencentcloud.nexa.v20260713.models.WideTableSpec`
        """
        return self._WideTable

    @WideTable.setter
    def WideTable(self, WideTable):
        self._WideTable = WideTable

    @property
    def NTS(self):
        r"""<p>NTS 传输服务规格，不传则不启用。ntsmaster 固定 2 节点，NodeCount 作为 nts 组件的节点数，Cpu 与 Memory 由两个组件共用。</p>
        :rtype: :class:`tencentcloud.nexa.v20260713.models.NTSSpec`
        """
        return self._NTS

    @NTS.setter
    def NTS(self, NTS):
        self._NTS = NTS

    @property
    def EnableGooseFS(self):
        r"""<p>是否启用 GooseFS 缓存加速，默认 false。创建时据此从 COS 资源池分配桶：启用时只匹配已配置 GooseFS 的桶，未启用时只匹配未配置 GooseFS 的桶。</p>
        :rtype: bool
        """
        return self._EnableGooseFS

    @EnableGooseFS.setter
    def EnableGooseFS(self, EnableGooseFS):
        self._EnableGooseFS = EnableGooseFS

    @property
    def AiEngine(self):
        r"""<p>AI 计算引擎（MCE Ray 算力底座）购买选项，不传则不开通。开通作为创建流程的阻塞子步骤，实例需等 AI 引擎就绪后才置为 running，开通失败实例进入 blocked。</p>
        :rtype: :class:`tencentcloud.nexa.v20260713.models.AiEngineSpec`
        """
        return self._AiEngine

    @AiEngine.setter
    def AiEngine(self, AiEngine):
        self._AiEngine = AiEngine


    def _deserialize(self, params):
        self._VpcId = params.get("VpcId")
        self._SubnetId = params.get("SubnetId")
        self._Cpu = params.get("Cpu")
        self._Memory = params.get("Memory")
        self._DiskSize = params.get("DiskSize")
        self._DiskType = params.get("DiskType")
        self._InstanceName = params.get("InstanceName")
        self._Zone = params.get("Zone")
        self._Zones = params.get("Zones")
        self._NodeCount = params.get("NodeCount")
        self._AdminPassword = params.get("AdminPassword")
        self._GoodsNum = params.get("GoodsNum")
        self._Port = params.get("Port")
        self._KernelVersion = params.get("KernelVersion")
        self._DeployMode = params.get("DeployMode")
        self._EnableNexa = params.get("EnableNexa")
        if params.get("Search") is not None:
            self._Search = SearchSpec()
            self._Search._deserialize(params.get("Search"))
        if params.get("Analysis") is not None:
            self._Analysis = AnalysisSpec()
            self._Analysis._deserialize(params.get("Analysis"))
        if params.get("WideTable") is not None:
            self._WideTable = WideTableSpec()
            self._WideTable._deserialize(params.get("WideTable"))
        if params.get("NTS") is not None:
            self._NTS = NTSSpec()
            self._NTS._deserialize(params.get("NTS"))
        self._EnableGooseFS = params.get("EnableGooseFS")
        if params.get("AiEngine") is not None:
            self._AiEngine = AiEngineSpec()
            self._AiEngine._deserialize(params.get("AiEngine"))
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class CreateInstancesResponse(AbstractModel):
    r"""CreateInstances返回参数结构体

    """

    def __init__(self):
        r"""
        :param _InstanceIds: <p>本次创建的实例ID列表，元素格式为 tdsqlnexa- 加 10 位 base36 字符，如 tdsqlnexa-fyglwl6kti。当前版本一次请求只创建一个实例，正常返回 1 个元素。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type InstanceIds: list of str
        :param _FlowId: <p>创建流程的异步任务ID，格式为 {InstanceId}-create-instance-{唯一后缀}，用于在流程日志中追踪本次创建；实例进度请按 InstanceId 调用 DescribeInstances 或 DescribeInstanceDetail 查询。</p>
        :type FlowId: str
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._InstanceIds = None
        self._FlowId = None
        self._RequestId = None

    @property
    def InstanceIds(self):
        r"""<p>本次创建的实例ID列表，元素格式为 tdsqlnexa- 加 10 位 base36 字符，如 tdsqlnexa-fyglwl6kti。当前版本一次请求只创建一个实例，正常返回 1 个元素。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of str
        """
        return self._InstanceIds

    @InstanceIds.setter
    def InstanceIds(self, InstanceIds):
        self._InstanceIds = InstanceIds

    @property
    def FlowId(self):
        r"""<p>创建流程的异步任务ID，格式为 {InstanceId}-create-instance-{唯一后缀}，用于在流程日志中追踪本次创建；实例进度请按 InstanceId 调用 DescribeInstances 或 DescribeInstanceDetail 查询。</p>
        :rtype: str
        """
        return self._FlowId

    @FlowId.setter
    def FlowId(self, FlowId):
        self._FlowId = FlowId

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
        self._InstanceIds = params.get("InstanceIds")
        self._FlowId = params.get("FlowId")
        self._RequestId = params.get("RequestId")


class DescribeInstanceAccountsRequest(AbstractModel):
    r"""DescribeInstanceAccounts请求参数结构体

    """

    def __init__(self):
        r"""
        :param _InstanceId: <p>实例ID</p>
        :type InstanceId: str
        :param _Name: <p>账号名筛选，精确匹配（引擎侧按 User 等值过滤），不传返回全部</p>
        :type Name: str
        :param _Offset: <p>分页偏移量，从 0 开始，表示跳过前 N 条记录，默认 0</p>
        :type Offset: int
        :param _Limit: <p>单次返回的记录数，取值范围 1-100，默认 10，超出范围返回 InvalidParameterValue</p>
        :type Limit: int
        """
        self._InstanceId = None
        self._Name = None
        self._Offset = None
        self._Limit = None

    @property
    def InstanceId(self):
        r"""<p>实例ID</p>
        :rtype: str
        """
        return self._InstanceId

    @InstanceId.setter
    def InstanceId(self, InstanceId):
        self._InstanceId = InstanceId

    @property
    def Name(self):
        r"""<p>账号名筛选，精确匹配（引擎侧按 User 等值过滤），不传返回全部</p>
        :rtype: str
        """
        return self._Name

    @Name.setter
    def Name(self, Name):
        self._Name = Name

    @property
    def Offset(self):
        r"""<p>分页偏移量，从 0 开始，表示跳过前 N 条记录，默认 0</p>
        :rtype: int
        """
        return self._Offset

    @Offset.setter
    def Offset(self, Offset):
        self._Offset = Offset

    @property
    def Limit(self):
        r"""<p>单次返回的记录数，取值范围 1-100，默认 10，超出范围返回 InvalidParameterValue</p>
        :rtype: int
        """
        return self._Limit

    @Limit.setter
    def Limit(self, Limit):
        self._Limit = Limit


    def _deserialize(self, params):
        self._InstanceId = params.get("InstanceId")
        self._Name = params.get("Name")
        self._Offset = params.get("Offset")
        self._Limit = params.get("Limit")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeInstanceAccountsResponse(AbstractModel):
    r"""DescribeInstanceAccounts返回参数结构体

    """

    def __init__(self):
        r"""
        :param _TotalCount: <p>符合条件的账号总数，不受 Offset/Limit 影响</p>
        :type TotalCount: int
        :param _Items: <p>当前页的账号列表，不含引擎内置账号</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Items: list of AccountInfo
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._TotalCount = None
        self._Items = None
        self._RequestId = None

    @property
    def TotalCount(self):
        r"""<p>符合条件的账号总数，不受 Offset/Limit 影响</p>
        :rtype: int
        """
        return self._TotalCount

    @TotalCount.setter
    def TotalCount(self, TotalCount):
        self._TotalCount = TotalCount

    @property
    def Items(self):
        r"""<p>当前页的账号列表，不含引擎内置账号</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of AccountInfo
        """
        return self._Items

    @Items.setter
    def Items(self, Items):
        self._Items = Items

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
        if params.get("Items") is not None:
            self._Items = []
            for item in params.get("Items"):
                obj = AccountInfo()
                obj._deserialize(item)
                self._Items.append(obj)
        self._RequestId = params.get("RequestId")


class DescribeInstanceConnectionRequest(AbstractModel):
    r"""DescribeInstanceConnection请求参数结构体

    """

    def __init__(self):
        r"""
        :param _InstanceId: <p>实例ID</p>
        :type InstanceId: str
        """
        self._InstanceId = None

    @property
    def InstanceId(self):
        r"""<p>实例ID</p>
        :rtype: str
        """
        return self._InstanceId

    @InstanceId.setter
    def InstanceId(self, InstanceId):
        self._InstanceId = InstanceId


    def _deserialize(self, params):
        self._InstanceId = params.get("InstanceId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeInstanceConnectionResponse(AbstractModel):
    r"""DescribeInstanceConnection返回参数结构体

    """

    def __init__(self):
        r"""
        :param _Nexa: <p>Nexa 引擎连接端点。Nexa 引擎按固定顺序返回 4 个连接端点。默认连接端点随实例创建开通；其余端点默认未开启，状态（Status）为 closed，连接地址（Address）为空。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Nexa: list of ConnectionEndpoint
        :param _Search: <p>Search 引擎连接端点列表</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Search: list of ConnectionEndpoint
        :param _Analysis: <p>Analysis 引擎连接端点列表</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Analysis: list of ConnectionEndpoint
        :param _WideTable: <p>宽表引擎 连接端点。宽表引擎未启用或尚未建成时，返回空数组。连接开通中会返回一个端点，但连接地址（Address）为空；连接开通后，该端点会提供用于读写宽表数据的连接地址。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type WideTable: list of ConnectionEndpoint
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._Nexa = None
        self._Search = None
        self._Analysis = None
        self._WideTable = None
        self._RequestId = None

    @property
    def Nexa(self):
        r"""<p>Nexa 引擎连接端点。Nexa 引擎按固定顺序返回 4 个连接端点。默认连接端点随实例创建开通；其余端点默认未开启，状态（Status）为 closed，连接地址（Address）为空。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of ConnectionEndpoint
        """
        return self._Nexa

    @Nexa.setter
    def Nexa(self, Nexa):
        self._Nexa = Nexa

    @property
    def Search(self):
        r"""<p>Search 引擎连接端点列表</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of ConnectionEndpoint
        """
        return self._Search

    @Search.setter
    def Search(self, Search):
        self._Search = Search

    @property
    def Analysis(self):
        r"""<p>Analysis 引擎连接端点列表</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of ConnectionEndpoint
        """
        return self._Analysis

    @Analysis.setter
    def Analysis(self, Analysis):
        self._Analysis = Analysis

    @property
    def WideTable(self):
        r"""<p>宽表引擎 连接端点。宽表引擎未启用或尚未建成时，返回空数组。连接开通中会返回一个端点，但连接地址（Address）为空；连接开通后，该端点会提供用于读写宽表数据的连接地址。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of ConnectionEndpoint
        """
        return self._WideTable

    @WideTable.setter
    def WideTable(self, WideTable):
        self._WideTable = WideTable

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
        if params.get("Nexa") is not None:
            self._Nexa = []
            for item in params.get("Nexa"):
                obj = ConnectionEndpoint()
                obj._deserialize(item)
                self._Nexa.append(obj)
        if params.get("Search") is not None:
            self._Search = []
            for item in params.get("Search"):
                obj = ConnectionEndpoint()
                obj._deserialize(item)
                self._Search.append(obj)
        if params.get("Analysis") is not None:
            self._Analysis = []
            for item in params.get("Analysis"):
                obj = ConnectionEndpoint()
                obj._deserialize(item)
                self._Analysis.append(obj)
        if params.get("WideTable") is not None:
            self._WideTable = []
            for item in params.get("WideTable"):
                obj = ConnectionEndpoint()
                obj._deserialize(item)
                self._WideTable.append(obj)
        self._RequestId = params.get("RequestId")


class DescribeInstanceDetailRequest(AbstractModel):
    r"""DescribeInstanceDetail请求参数结构体

    """

    def __init__(self):
        r"""
        :param _InstanceId: <p>实例ID，必填，长度 1-64 个字符，格式为 tdsqlnexa- 加 10 位 base36 字符，如 tdsqlnexa-3wu8sxzosu；未传或长度超出范围返回 InvalidParameterValue，实例不存在返回 ResourceNotFound.Instance</p>
        :type InstanceId: str
        """
        self._InstanceId = None

    @property
    def InstanceId(self):
        r"""<p>实例ID，必填，长度 1-64 个字符，格式为 tdsqlnexa- 加 10 位 base36 字符，如 tdsqlnexa-3wu8sxzosu；未传或长度超出范围返回 InvalidParameterValue，实例不存在返回 ResourceNotFound.Instance</p>
        :rtype: str
        """
        return self._InstanceId

    @InstanceId.setter
    def InstanceId(self, InstanceId):
        self._InstanceId = InstanceId


    def _deserialize(self, params):
        self._InstanceId = params.get("InstanceId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeInstanceDetailResponse(AbstractModel):
    r"""DescribeInstanceDetail返回参数结构体

    """

    def __init__(self):
        r"""
        :param _InstanceId: <p>实例ID，全局唯一，格式为 tdsqlnexa- 加 10 位 base36 字符，如 tdsqlnexa-3wu8sxzosu</p>
        :type InstanceId: str
        :param _InstanceName: <p>实例名称，长度 0-64 个字符；创建时未指定则由系统自动生成</p>
        :type InstanceName: str
        :param _Region: <p>实例所在地域，如 ap-guangzhou</p>
        :type Region: str
        :param _Zone: <p>实例主可用区，如 ap-guangzhou-7</p>
        :type Zone: str
        :param _Zones: <p>实例的可用区列表，单可用区实例为单元素，多可用区实例返回多个可用区</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Zones: list of str
        :param _Status: <p>实例状态。取值：creating-创建中、running-运行中、modifying-变配中、adding_engines-添加引擎中、removing_engines-移除引擎中、modifying_dashboard-变更Dashboard中、isolating-隔离中、isolated-已隔离、destroying-销毁中、destroyed-已销毁</p>
        :type Status: str
        :param _StatusDesc: <p>实例状态的中文描述，与 Status 一一对应，如 创建中、运行中</p>
        :type StatusDesc: str
        :param _NodeCount: <p>实例的节点总数，单位：个，按实例下所有组件的 node_count 求和，含管控组件副本（高可用版 catalog、analysiscatalog 各 3 个），因此可能大于 Engines 中节点数之和；组件记录缺失或查询失败时返回 0</p>
        :type NodeCount: int
        :param _Cpu: <p>实例CPU核数，单位：核，取数据库引擎（runtime 组件）的规格</p>
        :type Cpu: int
        :param _Memory: <p>实例内存大小，单位：GB，取数据库引擎（runtime 组件）的规格</p>
        :type Memory: int
        :param _DiskSize: <p>实例磁盘大小，单位：GB，取数据库引擎（runtime 组件）的规格</p>
        :type DiskSize: int
        :param _DiskType: <p>实例磁盘类型。取值：CLOUD_PREMIUM-高性能云盘、CLOUD_SSD-云盘、CLOUD_HSSD-增强型云盘</p>
        :type DiskType: str
        :param _KernelVersion: <p>实例内核版本，如 1.2507.1.0，取实例创建时选定的引擎版本</p>
        :type KernelVersion: str
        :param _VpcId: <p>实例所属私有网络ID，如 vpc-777724wx，取数据库引擎（runtime 组件）业务端口 3306 的网络记录</p>
        :type VpcId: str
        :param _SubnetId: <p>实例所属子网ID，如 subnet-f2mnqyt4，取数据库引擎（runtime 组件）业务端口 3306 的网络记录</p>
        :type SubnetId: str
        :param _Vip: <p>实例的内网访问地址（VIP），控制台与业务连接使用该地址</p>
        :type Vip: str
        :param _VPort: <p>实例的内网服务端口，固定为 3306（MySQL 协议业务端口）；查询不到 runtime 网络记录时为 0</p>
        :type VPort: int
        :param _DeployMode: <p>可用性配置。取值：HighAvailability-高可用版、SingleNode-单节点版</p>
        :type DeployMode: str
        :param _Engines: <p>该实例已启用的引擎配置列表，未启用的引擎不返回；无引擎信息时为空数组</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Engines: list of EngineConfig
        :param _EnableGooseFS: <p>是否开启 GooseFS 加速。取值：true-已开启、false-未开启</p>
        :type EnableGooseFS: bool
        :param _EnableEncryption: <p>是否开启 TDE 透明数据加密。取值：true-已开启、false-未开启；开启后实例生命周期内不可关闭</p>
        :type EnableEncryption: bool
        :param _AllowedActions: <p>当前状态下允许对该实例执行的操作名称列表，用于控制台按钮展示，与 DescribeInstances 返回同一份；含增删引擎、变配等，当前状态不满足前置条件的操作不会出现在列表中</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type AllowedActions: list of str
        :param _CreateTime: <p>实例创建时间，格式为 YYYY-MM-DD HH:mm:ss</p>
        :type CreateTime: str
        :param _UpdateTime: <p>实例最后更新时间，格式为 YYYY-MM-DD HH:mm:ss</p>
        :type UpdateTime: str
        :param _ExpireTime: <p>实例到期时间，格式为 YYYY-MM-DD HH:mm:ss；未设置到期时间时不返回该字段</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type ExpireTime: str
        :param _IsolatedTime: <p>实例隔离时间，格式为 YYYY-MM-DD HH:mm:ss；未隔离时不返回该字段</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type IsolatedTime: str
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._InstanceId = None
        self._InstanceName = None
        self._Region = None
        self._Zone = None
        self._Zones = None
        self._Status = None
        self._StatusDesc = None
        self._NodeCount = None
        self._Cpu = None
        self._Memory = None
        self._DiskSize = None
        self._DiskType = None
        self._KernelVersion = None
        self._VpcId = None
        self._SubnetId = None
        self._Vip = None
        self._VPort = None
        self._DeployMode = None
        self._Engines = None
        self._EnableGooseFS = None
        self._EnableEncryption = None
        self._AllowedActions = None
        self._CreateTime = None
        self._UpdateTime = None
        self._ExpireTime = None
        self._IsolatedTime = None
        self._RequestId = None

    @property
    def InstanceId(self):
        r"""<p>实例ID，全局唯一，格式为 tdsqlnexa- 加 10 位 base36 字符，如 tdsqlnexa-3wu8sxzosu</p>
        :rtype: str
        """
        return self._InstanceId

    @InstanceId.setter
    def InstanceId(self, InstanceId):
        self._InstanceId = InstanceId

    @property
    def InstanceName(self):
        r"""<p>实例名称，长度 0-64 个字符；创建时未指定则由系统自动生成</p>
        :rtype: str
        """
        return self._InstanceName

    @InstanceName.setter
    def InstanceName(self, InstanceName):
        self._InstanceName = InstanceName

    @property
    def Region(self):
        r"""<p>实例所在地域，如 ap-guangzhou</p>
        :rtype: str
        """
        return self._Region

    @Region.setter
    def Region(self, Region):
        self._Region = Region

    @property
    def Zone(self):
        r"""<p>实例主可用区，如 ap-guangzhou-7</p>
        :rtype: str
        """
        return self._Zone

    @Zone.setter
    def Zone(self, Zone):
        self._Zone = Zone

    @property
    def Zones(self):
        r"""<p>实例的可用区列表，单可用区实例为单元素，多可用区实例返回多个可用区</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of str
        """
        return self._Zones

    @Zones.setter
    def Zones(self, Zones):
        self._Zones = Zones

    @property
    def Status(self):
        r"""<p>实例状态。取值：creating-创建中、running-运行中、modifying-变配中、adding_engines-添加引擎中、removing_engines-移除引擎中、modifying_dashboard-变更Dashboard中、isolating-隔离中、isolated-已隔离、destroying-销毁中、destroyed-已销毁</p>
        :rtype: str
        """
        return self._Status

    @Status.setter
    def Status(self, Status):
        self._Status = Status

    @property
    def StatusDesc(self):
        r"""<p>实例状态的中文描述，与 Status 一一对应，如 创建中、运行中</p>
        :rtype: str
        """
        return self._StatusDesc

    @StatusDesc.setter
    def StatusDesc(self, StatusDesc):
        self._StatusDesc = StatusDesc

    @property
    def NodeCount(self):
        r"""<p>实例的节点总数，单位：个，按实例下所有组件的 node_count 求和，含管控组件副本（高可用版 catalog、analysiscatalog 各 3 个），因此可能大于 Engines 中节点数之和；组件记录缺失或查询失败时返回 0</p>
        :rtype: int
        """
        return self._NodeCount

    @NodeCount.setter
    def NodeCount(self, NodeCount):
        self._NodeCount = NodeCount

    @property
    def Cpu(self):
        r"""<p>实例CPU核数，单位：核，取数据库引擎（runtime 组件）的规格</p>
        :rtype: int
        """
        return self._Cpu

    @Cpu.setter
    def Cpu(self, Cpu):
        self._Cpu = Cpu

    @property
    def Memory(self):
        r"""<p>实例内存大小，单位：GB，取数据库引擎（runtime 组件）的规格</p>
        :rtype: int
        """
        return self._Memory

    @Memory.setter
    def Memory(self, Memory):
        self._Memory = Memory

    @property
    def DiskSize(self):
        r"""<p>实例磁盘大小，单位：GB，取数据库引擎（runtime 组件）的规格</p>
        :rtype: int
        """
        return self._DiskSize

    @DiskSize.setter
    def DiskSize(self, DiskSize):
        self._DiskSize = DiskSize

    @property
    def DiskType(self):
        r"""<p>实例磁盘类型。取值：CLOUD_PREMIUM-高性能云盘、CLOUD_SSD-云盘、CLOUD_HSSD-增强型云盘</p>
        :rtype: str
        """
        return self._DiskType

    @DiskType.setter
    def DiskType(self, DiskType):
        self._DiskType = DiskType

    @property
    def KernelVersion(self):
        r"""<p>实例内核版本，如 1.2507.1.0，取实例创建时选定的引擎版本</p>
        :rtype: str
        """
        return self._KernelVersion

    @KernelVersion.setter
    def KernelVersion(self, KernelVersion):
        self._KernelVersion = KernelVersion

    @property
    def VpcId(self):
        r"""<p>实例所属私有网络ID，如 vpc-777724wx，取数据库引擎（runtime 组件）业务端口 3306 的网络记录</p>
        :rtype: str
        """
        return self._VpcId

    @VpcId.setter
    def VpcId(self, VpcId):
        self._VpcId = VpcId

    @property
    def SubnetId(self):
        r"""<p>实例所属子网ID，如 subnet-f2mnqyt4，取数据库引擎（runtime 组件）业务端口 3306 的网络记录</p>
        :rtype: str
        """
        return self._SubnetId

    @SubnetId.setter
    def SubnetId(self, SubnetId):
        self._SubnetId = SubnetId

    @property
    def Vip(self):
        r"""<p>实例的内网访问地址（VIP），控制台与业务连接使用该地址</p>
        :rtype: str
        """
        return self._Vip

    @Vip.setter
    def Vip(self, Vip):
        self._Vip = Vip

    @property
    def VPort(self):
        r"""<p>实例的内网服务端口，固定为 3306（MySQL 协议业务端口）；查询不到 runtime 网络记录时为 0</p>
        :rtype: int
        """
        return self._VPort

    @VPort.setter
    def VPort(self, VPort):
        self._VPort = VPort

    @property
    def DeployMode(self):
        r"""<p>可用性配置。取值：HighAvailability-高可用版、SingleNode-单节点版</p>
        :rtype: str
        """
        return self._DeployMode

    @DeployMode.setter
    def DeployMode(self, DeployMode):
        self._DeployMode = DeployMode

    @property
    def Engines(self):
        r"""<p>该实例已启用的引擎配置列表，未启用的引擎不返回；无引擎信息时为空数组</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of EngineConfig
        """
        return self._Engines

    @Engines.setter
    def Engines(self, Engines):
        self._Engines = Engines

    @property
    def EnableGooseFS(self):
        r"""<p>是否开启 GooseFS 加速。取值：true-已开启、false-未开启</p>
        :rtype: bool
        """
        return self._EnableGooseFS

    @EnableGooseFS.setter
    def EnableGooseFS(self, EnableGooseFS):
        self._EnableGooseFS = EnableGooseFS

    @property
    def EnableEncryption(self):
        r"""<p>是否开启 TDE 透明数据加密。取值：true-已开启、false-未开启；开启后实例生命周期内不可关闭</p>
        :rtype: bool
        """
        return self._EnableEncryption

    @EnableEncryption.setter
    def EnableEncryption(self, EnableEncryption):
        self._EnableEncryption = EnableEncryption

    @property
    def AllowedActions(self):
        r"""<p>当前状态下允许对该实例执行的操作名称列表，用于控制台按钮展示，与 DescribeInstances 返回同一份；含增删引擎、变配等，当前状态不满足前置条件的操作不会出现在列表中</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of str
        """
        return self._AllowedActions

    @AllowedActions.setter
    def AllowedActions(self, AllowedActions):
        self._AllowedActions = AllowedActions

    @property
    def CreateTime(self):
        r"""<p>实例创建时间，格式为 YYYY-MM-DD HH:mm:ss</p>
        :rtype: str
        """
        return self._CreateTime

    @CreateTime.setter
    def CreateTime(self, CreateTime):
        self._CreateTime = CreateTime

    @property
    def UpdateTime(self):
        r"""<p>实例最后更新时间，格式为 YYYY-MM-DD HH:mm:ss</p>
        :rtype: str
        """
        return self._UpdateTime

    @UpdateTime.setter
    def UpdateTime(self, UpdateTime):
        self._UpdateTime = UpdateTime

    @property
    def ExpireTime(self):
        r"""<p>实例到期时间，格式为 YYYY-MM-DD HH:mm:ss；未设置到期时间时不返回该字段</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._ExpireTime

    @ExpireTime.setter
    def ExpireTime(self, ExpireTime):
        self._ExpireTime = ExpireTime

    @property
    def IsolatedTime(self):
        r"""<p>实例隔离时间，格式为 YYYY-MM-DD HH:mm:ss；未隔离时不返回该字段</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._IsolatedTime

    @IsolatedTime.setter
    def IsolatedTime(self, IsolatedTime):
        self._IsolatedTime = IsolatedTime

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
        self._InstanceId = params.get("InstanceId")
        self._InstanceName = params.get("InstanceName")
        self._Region = params.get("Region")
        self._Zone = params.get("Zone")
        self._Zones = params.get("Zones")
        self._Status = params.get("Status")
        self._StatusDesc = params.get("StatusDesc")
        self._NodeCount = params.get("NodeCount")
        self._Cpu = params.get("Cpu")
        self._Memory = params.get("Memory")
        self._DiskSize = params.get("DiskSize")
        self._DiskType = params.get("DiskType")
        self._KernelVersion = params.get("KernelVersion")
        self._VpcId = params.get("VpcId")
        self._SubnetId = params.get("SubnetId")
        self._Vip = params.get("Vip")
        self._VPort = params.get("VPort")
        self._DeployMode = params.get("DeployMode")
        if params.get("Engines") is not None:
            self._Engines = []
            for item in params.get("Engines"):
                obj = EngineConfig()
                obj._deserialize(item)
                self._Engines.append(obj)
        self._EnableGooseFS = params.get("EnableGooseFS")
        self._EnableEncryption = params.get("EnableEncryption")
        self._AllowedActions = params.get("AllowedActions")
        self._CreateTime = params.get("CreateTime")
        self._UpdateTime = params.get("UpdateTime")
        self._ExpireTime = params.get("ExpireTime")
        self._IsolatedTime = params.get("IsolatedTime")
        self._RequestId = params.get("RequestId")


class DescribeInstanceEnginesRequest(AbstractModel):
    r"""DescribeInstanceEngines请求参数结构体

    """

    def __init__(self):
        r"""
        :param _InstanceId: <p>实例ID</p>
        :type InstanceId: str
        :param _EngineType: <p>引擎类型筛选，区分大小写。取值：Nexa-数据库引擎、Analysis-分析引擎、Search-搜索引擎。不传返回全部引擎。不支持按 WideTable 筛选，传其他值返回 InvalidParameterValue</p>
        :type EngineType: str
        """
        self._InstanceId = None
        self._EngineType = None

    @property
    def InstanceId(self):
        r"""<p>实例ID</p>
        :rtype: str
        """
        return self._InstanceId

    @InstanceId.setter
    def InstanceId(self, InstanceId):
        self._InstanceId = InstanceId

    @property
    def EngineType(self):
        r"""<p>引擎类型筛选，区分大小写。取值：Nexa-数据库引擎、Analysis-分析引擎、Search-搜索引擎。不传返回全部引擎。不支持按 WideTable 筛选，传其他值返回 InvalidParameterValue</p>
        :rtype: str
        """
        return self._EngineType

    @EngineType.setter
    def EngineType(self, EngineType):
        self._EngineType = EngineType


    def _deserialize(self, params):
        self._InstanceId = params.get("InstanceId")
        self._EngineType = params.get("EngineType")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeInstanceEnginesResponse(AbstractModel):
    r"""DescribeInstanceEngines返回参数结构体

    """

    def __init__(self):
        r"""
        :param _TotalCount: <p>引擎总数，等于筛选后的 Items 长度</p>
        :type TotalCount: int
        :param _Items: <p>引擎配置列表，仅包含已启用的引擎</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Items: list of EngineConfig
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._TotalCount = None
        self._Items = None
        self._RequestId = None

    @property
    def TotalCount(self):
        r"""<p>引擎总数，等于筛选后的 Items 长度</p>
        :rtype: int
        """
        return self._TotalCount

    @TotalCount.setter
    def TotalCount(self, TotalCount):
        self._TotalCount = TotalCount

    @property
    def Items(self):
        r"""<p>引擎配置列表，仅包含已启用的引擎</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of EngineConfig
        """
        return self._Items

    @Items.setter
    def Items(self, Items):
        self._Items = Items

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
        if params.get("Items") is not None:
            self._Items = []
            for item in params.get("Items"):
                obj = EngineConfig()
                obj._deserialize(item)
                self._Items.append(obj)
        self._RequestId = params.get("RequestId")


class DescribeInstanceNTSRequest(AbstractModel):
    r"""DescribeInstanceNTS请求参数结构体

    """

    def __init__(self):
        r"""
        :param _InstanceId: <p>实例ID</p>
        :type InstanceId: str
        """
        self._InstanceId = None

    @property
    def InstanceId(self):
        r"""<p>实例ID</p>
        :rtype: str
        """
        return self._InstanceId

    @InstanceId.setter
    def InstanceId(self, InstanceId):
        self._InstanceId = InstanceId


    def _deserialize(self, params):
        self._InstanceId = params.get("InstanceId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeInstanceNTSResponse(AbstractModel):
    r"""DescribeInstanceNTS返回参数结构体

    """

    def __init__(self):
        r"""
        :param _InstanceId: <p>实例ID</p>
        :type InstanceId: str
        :param _Status: <p>服务状态。取值：running-运行中、enabling-开启中、disabling-关闭中、modifying-调整规格中、failed-异常（开启/关闭流程失败）、disabled-未开启</p>
        :type Status: str
        :param _StatusDesc: <p>服务状态中文描述，可直接展示：运行中 / 开启中 / 关闭中 / 调整规格中 / 异常 / 未开启</p>
        :type StatusDesc: str
        :param _Cpu: <p>单节点 CPU 核数，ntsmaster 与 nts 组件共用；未开启时为 0</p>
        :type Cpu: float
        :param _Memory: <p>单节点内存大小(GB)，ntsmaster 与 nts 组件共用；未开启时为 0</p>
        :type Memory: float
        :param _NodeCount: <p>节点总数，为 ntsmaster（固定 2）与 nts 组件节点数之和；未开启时为 0</p>
        :type NodeCount: int
        :param _Version: <p>服务版本，取实例内核版本</p>
        :type Version: str
        :param _CreateTime: <p>开通时间，为组件最近一次开启或调整规格的时间，格式 YYYY-MM-DD HH:mm:ss；未开启时为空字符串</p>
        :type CreateTime: str
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._InstanceId = None
        self._Status = None
        self._StatusDesc = None
        self._Cpu = None
        self._Memory = None
        self._NodeCount = None
        self._Version = None
        self._CreateTime = None
        self._RequestId = None

    @property
    def InstanceId(self):
        r"""<p>实例ID</p>
        :rtype: str
        """
        return self._InstanceId

    @InstanceId.setter
    def InstanceId(self, InstanceId):
        self._InstanceId = InstanceId

    @property
    def Status(self):
        r"""<p>服务状态。取值：running-运行中、enabling-开启中、disabling-关闭中、modifying-调整规格中、failed-异常（开启/关闭流程失败）、disabled-未开启</p>
        :rtype: str
        """
        return self._Status

    @Status.setter
    def Status(self, Status):
        self._Status = Status

    @property
    def StatusDesc(self):
        r"""<p>服务状态中文描述，可直接展示：运行中 / 开启中 / 关闭中 / 调整规格中 / 异常 / 未开启</p>
        :rtype: str
        """
        return self._StatusDesc

    @StatusDesc.setter
    def StatusDesc(self, StatusDesc):
        self._StatusDesc = StatusDesc

    @property
    def Cpu(self):
        r"""<p>单节点 CPU 核数，ntsmaster 与 nts 组件共用；未开启时为 0</p>
        :rtype: float
        """
        return self._Cpu

    @Cpu.setter
    def Cpu(self, Cpu):
        self._Cpu = Cpu

    @property
    def Memory(self):
        r"""<p>单节点内存大小(GB)，ntsmaster 与 nts 组件共用；未开启时为 0</p>
        :rtype: float
        """
        return self._Memory

    @Memory.setter
    def Memory(self, Memory):
        self._Memory = Memory

    @property
    def NodeCount(self):
        r"""<p>节点总数，为 ntsmaster（固定 2）与 nts 组件节点数之和；未开启时为 0</p>
        :rtype: int
        """
        return self._NodeCount

    @NodeCount.setter
    def NodeCount(self, NodeCount):
        self._NodeCount = NodeCount

    @property
    def Version(self):
        r"""<p>服务版本，取实例内核版本</p>
        :rtype: str
        """
        return self._Version

    @Version.setter
    def Version(self, Version):
        self._Version = Version

    @property
    def CreateTime(self):
        r"""<p>开通时间，为组件最近一次开启或调整规格的时间，格式 YYYY-MM-DD HH:mm:ss；未开启时为空字符串</p>
        :rtype: str
        """
        return self._CreateTime

    @CreateTime.setter
    def CreateTime(self, CreateTime):
        self._CreateTime = CreateTime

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
        self._InstanceId = params.get("InstanceId")
        self._Status = params.get("Status")
        self._StatusDesc = params.get("StatusDesc")
        self._Cpu = params.get("Cpu")
        self._Memory = params.get("Memory")
        self._NodeCount = params.get("NodeCount")
        self._Version = params.get("Version")
        self._CreateTime = params.get("CreateTime")
        self._RequestId = params.get("RequestId")


class DescribeInstancesRequest(AbstractModel):
    r"""DescribeInstances请求参数结构体

    """

    def __init__(self):
        r"""
        :param _InstanceId: <p>实例ID筛选，按包含关系模糊匹配，可只传实例ID的一部分，如传 tdsqlnexa 可匹配全部实例；不传时不做该条件过滤</p>
        :type InstanceId: str
        :param _InstanceName: <p>实例名称筛选，按包含关系模糊匹配，不区分大小写；不传时不做该条件过滤</p>
        :type InstanceName: str
        :param _Status: <p>状态筛选，精确匹配。取值：creating-创建中、running-运行中、modifying-变配中、adding_engines-添加引擎中、removing_engines-移除引擎中、modifying_dashboard-变更Dashboard中、isolating-隔离中、isolated-已隔离、destroying-销毁中、destroyed-已销毁。传入枚举外的值返回 InvalidParameterValue.Status。不传时默认排除已销毁（destroyed）的实例</p>
        :type Status: str
        :param _OrderBy: <p>排序字段，区分大小写，默认值：id。取值：id-实例主键、create_time-创建时间、update_time-更新时间、instance_name-实例名称、instance_id-实例ID、status-实例状态。传入白名单外的值返回 InvalidParameterValue.OrderBy。按非唯一字段排序时会自动追加 id 作为次级排序键，保证分页结果稳定</p>
        :type OrderBy: str
        :param _OrderType: <p>排序方向，默认值：DESC。取值：ASC-正序、DESC-倒序。传入其他值返回 InvalidParameterValue</p>
        :type OrderType: str
        :param _Offset: <p>分页偏移量，从 0 开始，表示跳过前 N 条记录，需与 Limit 配合使用。默认值：0</p>
        :type Offset: int
        :param _Limit: <p>单次返回的记录数。取值范围：1-100，默认值：10，超出范围返回 InvalidParameterValue</p>
        :type Limit: int
        """
        self._InstanceId = None
        self._InstanceName = None
        self._Status = None
        self._OrderBy = None
        self._OrderType = None
        self._Offset = None
        self._Limit = None

    @property
    def InstanceId(self):
        r"""<p>实例ID筛选，按包含关系模糊匹配，可只传实例ID的一部分，如传 tdsqlnexa 可匹配全部实例；不传时不做该条件过滤</p>
        :rtype: str
        """
        return self._InstanceId

    @InstanceId.setter
    def InstanceId(self, InstanceId):
        self._InstanceId = InstanceId

    @property
    def InstanceName(self):
        r"""<p>实例名称筛选，按包含关系模糊匹配，不区分大小写；不传时不做该条件过滤</p>
        :rtype: str
        """
        return self._InstanceName

    @InstanceName.setter
    def InstanceName(self, InstanceName):
        self._InstanceName = InstanceName

    @property
    def Status(self):
        r"""<p>状态筛选，精确匹配。取值：creating-创建中、running-运行中、modifying-变配中、adding_engines-添加引擎中、removing_engines-移除引擎中、modifying_dashboard-变更Dashboard中、isolating-隔离中、isolated-已隔离、destroying-销毁中、destroyed-已销毁。传入枚举外的值返回 InvalidParameterValue.Status。不传时默认排除已销毁（destroyed）的实例</p>
        :rtype: str
        """
        return self._Status

    @Status.setter
    def Status(self, Status):
        self._Status = Status

    @property
    def OrderBy(self):
        r"""<p>排序字段，区分大小写，默认值：id。取值：id-实例主键、create_time-创建时间、update_time-更新时间、instance_name-实例名称、instance_id-实例ID、status-实例状态。传入白名单外的值返回 InvalidParameterValue.OrderBy。按非唯一字段排序时会自动追加 id 作为次级排序键，保证分页结果稳定</p>
        :rtype: str
        """
        return self._OrderBy

    @OrderBy.setter
    def OrderBy(self, OrderBy):
        self._OrderBy = OrderBy

    @property
    def OrderType(self):
        r"""<p>排序方向，默认值：DESC。取值：ASC-正序、DESC-倒序。传入其他值返回 InvalidParameterValue</p>
        :rtype: str
        """
        return self._OrderType

    @OrderType.setter
    def OrderType(self, OrderType):
        self._OrderType = OrderType

    @property
    def Offset(self):
        r"""<p>分页偏移量，从 0 开始，表示跳过前 N 条记录，需与 Limit 配合使用。默认值：0</p>
        :rtype: int
        """
        return self._Offset

    @Offset.setter
    def Offset(self, Offset):
        self._Offset = Offset

    @property
    def Limit(self):
        r"""<p>单次返回的记录数。取值范围：1-100，默认值：10，超出范围返回 InvalidParameterValue</p>
        :rtype: int
        """
        return self._Limit

    @Limit.setter
    def Limit(self, Limit):
        self._Limit = Limit


    def _deserialize(self, params):
        self._InstanceId = params.get("InstanceId")
        self._InstanceName = params.get("InstanceName")
        self._Status = params.get("Status")
        self._OrderBy = params.get("OrderBy")
        self._OrderType = params.get("OrderType")
        self._Offset = params.get("Offset")
        self._Limit = params.get("Limit")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeInstancesResponse(AbstractModel):
    r"""DescribeInstances返回参数结构体

    """

    def __init__(self):
        r"""
        :param _TotalCount: <p>符合条件的实例总数，不受 Offset/Limit 影响，可与 Limit 配合计算总页数；筛选条件变化时会随之变化</p>
        :type TotalCount: int
        :param _Items: <p>当前页的实例列表，按 OrderBy/OrderType 排序；无符合条件的实例时返回空数组</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Items: list of InstanceListItem
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._TotalCount = None
        self._Items = None
        self._RequestId = None

    @property
    def TotalCount(self):
        r"""<p>符合条件的实例总数，不受 Offset/Limit 影响，可与 Limit 配合计算总页数；筛选条件变化时会随之变化</p>
        :rtype: int
        """
        return self._TotalCount

    @TotalCount.setter
    def TotalCount(self, TotalCount):
        self._TotalCount = TotalCount

    @property
    def Items(self):
        r"""<p>当前页的实例列表，按 OrderBy/OrderType 排序；无符合条件的实例时返回空数组</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of InstanceListItem
        """
        return self._Items

    @Items.setter
    def Items(self, Items):
        self._Items = Items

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
        if params.get("Items") is not None:
            self._Items = []
            for item in params.get("Items"):
                obj = InstanceListItem()
                obj._deserialize(item)
                self._Items.append(obj)
        self._RequestId = params.get("RequestId")


class DescribeSaleInfoRequest(AbstractModel):
    r"""DescribeSaleInfo请求参数结构体

    """


class DescribeSaleInfoResponse(AbstractModel):
    r"""DescribeSaleInfo返回参数结构体

    """

    def __init__(self):
        r"""
        :param _RegionList: <p>可售卖地域列表，仅包含已开放售卖的地域</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type RegionList: list of SaleRegionInfo
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._RegionList = None
        self._RequestId = None

    @property
    def RegionList(self):
        r"""<p>可售卖地域列表，仅包含已开放售卖的地域</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of SaleRegionInfo
        """
        return self._RegionList

    @RegionList.setter
    def RegionList(self, RegionList):
        self._RegionList = RegionList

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
        if params.get("RegionList") is not None:
            self._RegionList = []
            for item in params.get("RegionList"):
                obj = SaleRegionInfo()
                obj._deserialize(item)
                self._RegionList.append(obj)
        self._RequestId = params.get("RequestId")


class DescribeSpecsRequest(AbstractModel):
    r"""DescribeSpecs请求参数结构体

    """

    def __init__(self):
        r"""
        :param _Engine: <p>引擎类型，区分大小写。取值：Nexa-数据库引擎、Analysis-分析引擎、Search-搜索引擎、WideTable-宽表引擎、NTS-传输服务。不传或传空字符串时按 Nexa 处理</p>
        :type Engine: str
        """
        self._Engine = None

    @property
    def Engine(self):
        r"""<p>引擎类型，区分大小写。取值：Nexa-数据库引擎、Analysis-分析引擎、Search-搜索引擎、WideTable-宽表引擎、NTS-传输服务。不传或传空字符串时按 Nexa 处理</p>
        :rtype: str
        """
        return self._Engine

    @Engine.setter
    def Engine(self, Engine):
        self._Engine = Engine


    def _deserialize(self, params):
        self._Engine = params.get("Engine")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeSpecsResponse(AbstractModel):
    r"""DescribeSpecs返回参数结构体

    """

    def __init__(self):
        r"""
        :param _SpecSet: <p>售卖规格列表。宽表以外的引擎按 CPU 从低到高、内存从低到高返回；宽表按上游返回顺序</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type SpecSet: list of SpecItem
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._SpecSet = None
        self._RequestId = None

    @property
    def SpecSet(self):
        r"""<p>售卖规格列表。宽表以外的引擎按 CPU 从低到高、内存从低到高返回；宽表按上游返回顺序</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of SpecItem
        """
        return self._SpecSet

    @SpecSet.setter
    def SpecSet(self, SpecSet):
        self._SpecSet = SpecSet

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
        if params.get("SpecSet") is not None:
            self._SpecSet = []
            for item in params.get("SpecSet"):
                obj = SpecItem()
                obj._deserialize(item)
                self._SpecSet.append(obj)
        self._RequestId = params.get("RequestId")


class DescribeVersionsRequest(AbstractModel):
    r"""DescribeVersions请求参数结构体

    """


class DescribeVersionsResponse(AbstractModel):
    r"""DescribeVersions返回参数结构体

    """

    def __init__(self):
        r"""
        :param _TotalCount: <p>可用版本总数</p>
        :type TotalCount: int
        :param _Items: <p>可用版本列表，仅包含已开放使用的版本，新录入的版本排在前面</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Items: list of VersionInfo
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._TotalCount = None
        self._Items = None
        self._RequestId = None

    @property
    def TotalCount(self):
        r"""<p>可用版本总数</p>
        :rtype: int
        """
        return self._TotalCount

    @TotalCount.setter
    def TotalCount(self, TotalCount):
        self._TotalCount = TotalCount

    @property
    def Items(self):
        r"""<p>可用版本列表，仅包含已开放使用的版本，新录入的版本排在前面</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of VersionInfo
        """
        return self._Items

    @Items.setter
    def Items(self, Items):
        self._Items = Items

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
        if params.get("Items") is not None:
            self._Items = []
            for item in params.get("Items"):
                obj = VersionInfo()
                obj._deserialize(item)
                self._Items.append(obj)
        self._RequestId = params.get("RequestId")


class DescribeWideTableEngineRequest(AbstractModel):
    r"""DescribeWideTableEngine请求参数结构体

    """

    def __init__(self):
        r"""
        :param _InstanceId: <p>实例ID（Nexa 实例，tdsqlnexa- 开头）</p>
        :type InstanceId: str
        """
        self._InstanceId = None

    @property
    def InstanceId(self):
        r"""<p>实例ID（Nexa 实例，tdsqlnexa- 开头）</p>
        :rtype: str
        """
        return self._InstanceId

    @InstanceId.setter
    def InstanceId(self, InstanceId):
        self._InstanceId = InstanceId


    def _deserialize(self, params):
        self._InstanceId = params.get("InstanceId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeWideTableEngineResponse(AbstractModel):
    r"""DescribeWideTableEngine返回参数结构体

    """

    def __init__(self):
        r"""
        :param _Enabled: <p>是否已启用并建成宽表引擎。为 false 时其余字段均为空值或 0</p>
        :type Enabled: bool
        :param _Charset: <p>宽表集群字符集，创建时固定为 utf8mb4</p>
        :type Charset: str
        :param _Vip: <p>宽表引擎内网连接地址（VIP），未启用时为空</p>
        :type Vip: str
        :param _VPort: <p>宽表引擎连接端口，固定为 4408；未启用时为 0</p>
        :type VPort: int
        :param _Status: <p>宽表引擎状态。取值：creating-创建中、running-运行中、modifying-变配中、restarting-重启中、modifying_params-改参中、removing-摘除中、removed-已摘除</p>
        :type Status: str
        :param _StorageType: <p>宽表存储类型。取值：CLOUD_SSD-云盘、LOCAL_SSD-本地SSD盘</p>
        :type StorageType: str
        :param _CreateTime: <p>宽表集群创建时间，格式 YYYY-MM-DD HH:mm:ss；未启用时为空</p>
        :type CreateTime: str
        :param _KernelVersion: <p>宽表集群内核版本（上游 TDSQL-B 创建的版本），上游不可达时为空</p>
        :type KernelVersion: str
        :param _Cpu: <p>宽表单节点 CPU 核数，上游不可达时为 0</p>
        :type Cpu: int
        :param _Memory: <p>宽表单节点内存(GB)，上游不可达时为 0</p>
        :type Memory: int
        :param _NodeCount: <p>宽表数据节点数量，上游不可达时为 0</p>
        :type NodeCount: int
        :param _NodeItems: <p>宽表数据节点明细，仅包含数据节点（hybrid），MC 管控节点不展示；上游不可达时为空数组</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type NodeItems: list of WideTableNodeInfo
        :param _UpstreamUnreachable: <p>上游 TDSQL-B 是否不可达。为 true 时 KernelVersion、Cpu、Memory、NodeCount、NodeItems 等上游来源字段为零值，本地字段（Status、Vip、VPort、StorageType 等）仍可用</p>
        :type UpstreamUnreachable: bool
        :param _InstanceId: <p>宽表集群实例ID（TDSQL-B 侧，tdsql3- 开头），与请求中的 Nexa 实例ID 不同；未启用时为空</p>
        :type InstanceId: str
        :param _Region: <p>宽表集群所在地域，未启用时为空</p>
        :type Region: str
        :param _AppId: <p>宽表集群归属的应用ID，未启用时为 0</p>
        :type AppId: int
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._Enabled = None
        self._Charset = None
        self._Vip = None
        self._VPort = None
        self._Status = None
        self._StorageType = None
        self._CreateTime = None
        self._KernelVersion = None
        self._Cpu = None
        self._Memory = None
        self._NodeCount = None
        self._NodeItems = None
        self._UpstreamUnreachable = None
        self._InstanceId = None
        self._Region = None
        self._AppId = None
        self._RequestId = None

    @property
    def Enabled(self):
        r"""<p>是否已启用并建成宽表引擎。为 false 时其余字段均为空值或 0</p>
        :rtype: bool
        """
        return self._Enabled

    @Enabled.setter
    def Enabled(self, Enabled):
        self._Enabled = Enabled

    @property
    def Charset(self):
        r"""<p>宽表集群字符集，创建时固定为 utf8mb4</p>
        :rtype: str
        """
        return self._Charset

    @Charset.setter
    def Charset(self, Charset):
        self._Charset = Charset

    @property
    def Vip(self):
        r"""<p>宽表引擎内网连接地址（VIP），未启用时为空</p>
        :rtype: str
        """
        return self._Vip

    @Vip.setter
    def Vip(self, Vip):
        self._Vip = Vip

    @property
    def VPort(self):
        r"""<p>宽表引擎连接端口，固定为 4408；未启用时为 0</p>
        :rtype: int
        """
        return self._VPort

    @VPort.setter
    def VPort(self, VPort):
        self._VPort = VPort

    @property
    def Status(self):
        r"""<p>宽表引擎状态。取值：creating-创建中、running-运行中、modifying-变配中、restarting-重启中、modifying_params-改参中、removing-摘除中、removed-已摘除</p>
        :rtype: str
        """
        return self._Status

    @Status.setter
    def Status(self, Status):
        self._Status = Status

    @property
    def StorageType(self):
        r"""<p>宽表存储类型。取值：CLOUD_SSD-云盘、LOCAL_SSD-本地SSD盘</p>
        :rtype: str
        """
        return self._StorageType

    @StorageType.setter
    def StorageType(self, StorageType):
        self._StorageType = StorageType

    @property
    def CreateTime(self):
        r"""<p>宽表集群创建时间，格式 YYYY-MM-DD HH:mm:ss；未启用时为空</p>
        :rtype: str
        """
        return self._CreateTime

    @CreateTime.setter
    def CreateTime(self, CreateTime):
        self._CreateTime = CreateTime

    @property
    def KernelVersion(self):
        r"""<p>宽表集群内核版本（上游 TDSQL-B 创建的版本），上游不可达时为空</p>
        :rtype: str
        """
        return self._KernelVersion

    @KernelVersion.setter
    def KernelVersion(self, KernelVersion):
        self._KernelVersion = KernelVersion

    @property
    def Cpu(self):
        r"""<p>宽表单节点 CPU 核数，上游不可达时为 0</p>
        :rtype: int
        """
        return self._Cpu

    @Cpu.setter
    def Cpu(self, Cpu):
        self._Cpu = Cpu

    @property
    def Memory(self):
        r"""<p>宽表单节点内存(GB)，上游不可达时为 0</p>
        :rtype: int
        """
        return self._Memory

    @Memory.setter
    def Memory(self, Memory):
        self._Memory = Memory

    @property
    def NodeCount(self):
        r"""<p>宽表数据节点数量，上游不可达时为 0</p>
        :rtype: int
        """
        return self._NodeCount

    @NodeCount.setter
    def NodeCount(self, NodeCount):
        self._NodeCount = NodeCount

    @property
    def NodeItems(self):
        r"""<p>宽表数据节点明细，仅包含数据节点（hybrid），MC 管控节点不展示；上游不可达时为空数组</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of WideTableNodeInfo
        """
        return self._NodeItems

    @NodeItems.setter
    def NodeItems(self, NodeItems):
        self._NodeItems = NodeItems

    @property
    def UpstreamUnreachable(self):
        r"""<p>上游 TDSQL-B 是否不可达。为 true 时 KernelVersion、Cpu、Memory、NodeCount、NodeItems 等上游来源字段为零值，本地字段（Status、Vip、VPort、StorageType 等）仍可用</p>
        :rtype: bool
        """
        return self._UpstreamUnreachable

    @UpstreamUnreachable.setter
    def UpstreamUnreachable(self, UpstreamUnreachable):
        self._UpstreamUnreachable = UpstreamUnreachable

    @property
    def InstanceId(self):
        r"""<p>宽表集群实例ID（TDSQL-B 侧，tdsql3- 开头），与请求中的 Nexa 实例ID 不同；未启用时为空</p>
        :rtype: str
        """
        return self._InstanceId

    @InstanceId.setter
    def InstanceId(self, InstanceId):
        self._InstanceId = InstanceId

    @property
    def Region(self):
        r"""<p>宽表集群所在地域，未启用时为空</p>
        :rtype: str
        """
        return self._Region

    @Region.setter
    def Region(self, Region):
        self._Region = Region

    @property
    def AppId(self):
        r"""<p>宽表集群归属的应用ID，未启用时为 0</p>
        :rtype: int
        """
        return self._AppId

    @AppId.setter
    def AppId(self, AppId):
        self._AppId = AppId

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
        self._Enabled = params.get("Enabled")
        self._Charset = params.get("Charset")
        self._Vip = params.get("Vip")
        self._VPort = params.get("VPort")
        self._Status = params.get("Status")
        self._StorageType = params.get("StorageType")
        self._CreateTime = params.get("CreateTime")
        self._KernelVersion = params.get("KernelVersion")
        self._Cpu = params.get("Cpu")
        self._Memory = params.get("Memory")
        self._NodeCount = params.get("NodeCount")
        if params.get("NodeItems") is not None:
            self._NodeItems = []
            for item in params.get("NodeItems"):
                obj = WideTableNodeInfo()
                obj._deserialize(item)
                self._NodeItems.append(obj)
        self._UpstreamUnreachable = params.get("UpstreamUnreachable")
        self._InstanceId = params.get("InstanceId")
        self._Region = params.get("Region")
        self._AppId = params.get("AppId")
        self._RequestId = params.get("RequestId")


class DestroyInstancesRequest(AbstractModel):
    r"""DestroyInstances请求参数结构体

    """

    def __init__(self):
        r"""
        :param _InstanceIds: <p>待销毁的实例ID列表，至少 1 个。不存在的实例当前会被静默跳过，建议调用后按实例ID查询状态确认</p>
        :type InstanceIds: list of str
        """
        self._InstanceIds = None

    @property
    def InstanceIds(self):
        r"""<p>待销毁的实例ID列表，至少 1 个。不存在的实例当前会被静默跳过，建议调用后按实例ID查询状态确认</p>
        :rtype: list of str
        """
        return self._InstanceIds

    @InstanceIds.setter
    def InstanceIds(self, InstanceIds):
        self._InstanceIds = InstanceIds


    def _deserialize(self, params):
        self._InstanceIds = params.get("InstanceIds")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DestroyInstancesResponse(AbstractModel):
    r"""DestroyInstances返回参数结构体

    """

    def __init__(self):
        r"""
        :param _FlowId: <p>异步任务流ID，格式为 {InstanceId}-destroy-instance-{唯一后缀}。批量销毁时按请求中第一个实例ID生成，仅用于日志追踪，不代表整批任务的进度</p>
        :type FlowId: str
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._FlowId = None
        self._RequestId = None

    @property
    def FlowId(self):
        r"""<p>异步任务流ID，格式为 {InstanceId}-destroy-instance-{唯一后缀}。批量销毁时按请求中第一个实例ID生成，仅用于日志追踪，不代表整批任务的进度</p>
        :rtype: str
        """
        return self._FlowId

    @FlowId.setter
    def FlowId(self, FlowId):
        self._FlowId = FlowId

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
        self._FlowId = params.get("FlowId")
        self._RequestId = params.get("RequestId")


class EngineConfig(AbstractModel):
    r"""<p>EngineConfig 引擎配置，列表页、详情页与引擎管理共用。仅包含已启用的引擎（未启用的不返回），故无 Enable 标记；宽表引擎未建成时不返回</p>

    """

    def __init__(self):
        r"""
        :param _EngineType: <p>引擎类型。取值：Nexa-数据库引擎、Analysis-分析引擎、Search-搜索引擎、WideTable-宽表引擎</p>
        :type EngineType: str
        :param _Cpu: <p>该引擎的CPU核数，单位：核，取该引擎数据面组件的规格；无数据面组件时取管控组件的规格</p>
        :type Cpu: int
        :param _Memory: <p>该引擎的内存大小，单位：GB，取该引擎数据面组件的规格；无数据面组件时取管控组件的规格</p>
        :type Memory: int
        :param _NodeCount: <p>该引擎的节点数量，单位：个，仅统计数据面节点，不含管控组件副本</p>
        :type NodeCount: int
        :param _KernelVersion: <p>该引擎的内核版本，如 1.2507.1.0，取自实例创建时选定的引擎版本；宽表引擎返回上游确认的集群版本</p>
        :type KernelVersion: str
        :param _DiskSize: <p>该引擎的磁盘大小，单位：GB，取该引擎数据面组件的规格；无数据面组件时取管控组件的规格</p>
        :type DiskSize: int
        :param _DiskType: <p>该引擎的磁盘类型。取值：CLOUD_PREMIUM-高性能云盘、CLOUD_SSD-云盘、CLOUD_HSSD-增强型云盘</p>
        :type DiskType: str
        :param _Vip: <p>该引擎的内网访问地址（VIP），取该引擎数据面组件的网络记录；无网络记录时为空字符串</p>
        :type Vip: str
        :param _VPort: <p>该引擎的服务端口，各引擎监听端口不同：Nexa 为 3306、Analysis 为 6008、Search 为 9200；无网络记录时为 0</p>
        :type VPort: int
        :param _CreateTime: <p>该引擎的创建时间，取该引擎下最早创建的组件时间，格式为 YYYY-MM-DD HH:mm:ss</p>
        :type CreateTime: str
        :param _EnableEncryption: <p>该引擎是否开启 TDE 透明数据加密。取值：true-已开启、false-未开启。TDE 归属分析引擎，故仅 Analysis 引擎会返回 true，其余引擎不返回该字段</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type EnableEncryption: bool
        """
        self._EngineType = None
        self._Cpu = None
        self._Memory = None
        self._NodeCount = None
        self._KernelVersion = None
        self._DiskSize = None
        self._DiskType = None
        self._Vip = None
        self._VPort = None
        self._CreateTime = None
        self._EnableEncryption = None

    @property
    def EngineType(self):
        r"""<p>引擎类型。取值：Nexa-数据库引擎、Analysis-分析引擎、Search-搜索引擎、WideTable-宽表引擎</p>
        :rtype: str
        """
        return self._EngineType

    @EngineType.setter
    def EngineType(self, EngineType):
        self._EngineType = EngineType

    @property
    def Cpu(self):
        r"""<p>该引擎的CPU核数，单位：核，取该引擎数据面组件的规格；无数据面组件时取管控组件的规格</p>
        :rtype: int
        """
        return self._Cpu

    @Cpu.setter
    def Cpu(self, Cpu):
        self._Cpu = Cpu

    @property
    def Memory(self):
        r"""<p>该引擎的内存大小，单位：GB，取该引擎数据面组件的规格；无数据面组件时取管控组件的规格</p>
        :rtype: int
        """
        return self._Memory

    @Memory.setter
    def Memory(self, Memory):
        self._Memory = Memory

    @property
    def NodeCount(self):
        r"""<p>该引擎的节点数量，单位：个，仅统计数据面节点，不含管控组件副本</p>
        :rtype: int
        """
        return self._NodeCount

    @NodeCount.setter
    def NodeCount(self, NodeCount):
        self._NodeCount = NodeCount

    @property
    def KernelVersion(self):
        r"""<p>该引擎的内核版本，如 1.2507.1.0，取自实例创建时选定的引擎版本；宽表引擎返回上游确认的集群版本</p>
        :rtype: str
        """
        return self._KernelVersion

    @KernelVersion.setter
    def KernelVersion(self, KernelVersion):
        self._KernelVersion = KernelVersion

    @property
    def DiskSize(self):
        r"""<p>该引擎的磁盘大小，单位：GB，取该引擎数据面组件的规格；无数据面组件时取管控组件的规格</p>
        :rtype: int
        """
        return self._DiskSize

    @DiskSize.setter
    def DiskSize(self, DiskSize):
        self._DiskSize = DiskSize

    @property
    def DiskType(self):
        r"""<p>该引擎的磁盘类型。取值：CLOUD_PREMIUM-高性能云盘、CLOUD_SSD-云盘、CLOUD_HSSD-增强型云盘</p>
        :rtype: str
        """
        return self._DiskType

    @DiskType.setter
    def DiskType(self, DiskType):
        self._DiskType = DiskType

    @property
    def Vip(self):
        r"""<p>该引擎的内网访问地址（VIP），取该引擎数据面组件的网络记录；无网络记录时为空字符串</p>
        :rtype: str
        """
        return self._Vip

    @Vip.setter
    def Vip(self, Vip):
        self._Vip = Vip

    @property
    def VPort(self):
        r"""<p>该引擎的服务端口，各引擎监听端口不同：Nexa 为 3306、Analysis 为 6008、Search 为 9200；无网络记录时为 0</p>
        :rtype: int
        """
        return self._VPort

    @VPort.setter
    def VPort(self, VPort):
        self._VPort = VPort

    @property
    def CreateTime(self):
        r"""<p>该引擎的创建时间，取该引擎下最早创建的组件时间，格式为 YYYY-MM-DD HH:mm:ss</p>
        :rtype: str
        """
        return self._CreateTime

    @CreateTime.setter
    def CreateTime(self, CreateTime):
        self._CreateTime = CreateTime

    @property
    def EnableEncryption(self):
        r"""<p>该引擎是否开启 TDE 透明数据加密。取值：true-已开启、false-未开启。TDE 归属分析引擎，故仅 Analysis 引擎会返回 true，其余引擎不返回该字段</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: bool
        """
        return self._EnableEncryption

    @EnableEncryption.setter
    def EnableEncryption(self, EnableEncryption):
        self._EnableEncryption = EnableEncryption


    def _deserialize(self, params):
        self._EngineType = params.get("EngineType")
        self._Cpu = params.get("Cpu")
        self._Memory = params.get("Memory")
        self._NodeCount = params.get("NodeCount")
        self._KernelVersion = params.get("KernelVersion")
        self._DiskSize = params.get("DiskSize")
        self._DiskType = params.get("DiskType")
        self._Vip = params.get("Vip")
        self._VPort = params.get("VPort")
        self._CreateTime = params.get("CreateTime")
        self._EnableEncryption = params.get("EnableEncryption")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class InstanceListItem(AbstractModel):
    r"""<p>InstanceListItem 实例列表项，仅包含列表页展示所需字段；实例的完整配置信息请调用 DescribeInstanceDetail 查询</p>

    """

    def __init__(self):
        r"""
        :param _InstanceId: <p>实例ID，全局唯一，格式为 tdsqlnexa- 加 10 位 base36 字符，如 tdsqlnexa-3wu8sxzosu</p>
        :type InstanceId: str
        :param _InstanceName: <p>实例名称，长度 0-64 个字符；创建时未指定则由系统自动生成</p>
        :type InstanceName: str
        :param _Status: <p>实例状态。取值：creating-创建中、running-运行中、modifying-变配中、adding_engines-添加引擎中、removing_engines-移除引擎中、modifying_dashboard-变更Dashboard中、isolating-隔离中、isolated-已隔离、destroying-销毁中、destroyed-已销毁</p>
        :type Status: str
        :param _StatusDesc: <p>实例状态的中文描述，与 Status 一一对应，如 创建中、运行中</p>
        :type StatusDesc: str
        :param _Region: <p>实例所在地域，如 ap-guangzhou</p>
        :type Region: str
        :param _Zone: <p>实例主可用区，如 ap-guangzhou-7</p>
        :type Zone: str
        :param _Zones: <p>实例的可用区列表，单可用区实例为单元素，多可用区实例返回多个可用区</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Zones: list of str
        :param _VpcId: <p>实例所属私有网络ID，如 vpc-777724wx</p>
        :type VpcId: str
        :param _SubnetId: <p>实例所属子网ID，如 subnet-f2mnqyt4</p>
        :type SubnetId: str
        :param _Vip: <p>实例的内网访问地址（VIP），控制台与业务连接使用该地址</p>
        :type Vip: str
        :param _VPort: <p>实例的内网服务端口，固定为 3306（MySQL 协议业务端口）</p>
        :type VPort: int
        :param _Cpu: <p>实例CPU核数，单位：核，取数据库引擎（runtime 组件）的规格</p>
        :type Cpu: int
        :param _Memory: <p>实例内存大小，单位：GB，取数据库引擎（runtime 组件）的规格</p>
        :type Memory: int
        :param _DiskSize: <p>实例磁盘大小，单位：GB，取数据库引擎（runtime 组件）的规格</p>
        :type DiskSize: int
        :param _DiskType: <p>实例磁盘类型。取值：CLOUD_PREMIUM-高性能云盘、CLOUD_SSD-云盘、CLOUD_HSSD-增强型云盘</p>
        :type DiskType: str
        :param _DeployMode: <p>可用性配置。取值：HighAvailability-高可用版、SingleNode-单节点版</p>
        :type DeployMode: str
        :param _Engines: <p>该实例已启用的引擎配置列表，未启用的引擎不返回；无引擎信息时为空数组</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Engines: list of EngineConfig
        :param _CreateTime: <p>实例创建时间，格式为 YYYY-MM-DD HH:mm:ss</p>
        :type CreateTime: str
        :param _AllowedActions: <p>当前状态下允许对该实例执行的操作名称列表，用于控制台按钮展示；当前状态不满足前置条件的操作不会出现在列表中</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type AllowedActions: list of str
        """
        self._InstanceId = None
        self._InstanceName = None
        self._Status = None
        self._StatusDesc = None
        self._Region = None
        self._Zone = None
        self._Zones = None
        self._VpcId = None
        self._SubnetId = None
        self._Vip = None
        self._VPort = None
        self._Cpu = None
        self._Memory = None
        self._DiskSize = None
        self._DiskType = None
        self._DeployMode = None
        self._Engines = None
        self._CreateTime = None
        self._AllowedActions = None

    @property
    def InstanceId(self):
        r"""<p>实例ID，全局唯一，格式为 tdsqlnexa- 加 10 位 base36 字符，如 tdsqlnexa-3wu8sxzosu</p>
        :rtype: str
        """
        return self._InstanceId

    @InstanceId.setter
    def InstanceId(self, InstanceId):
        self._InstanceId = InstanceId

    @property
    def InstanceName(self):
        r"""<p>实例名称，长度 0-64 个字符；创建时未指定则由系统自动生成</p>
        :rtype: str
        """
        return self._InstanceName

    @InstanceName.setter
    def InstanceName(self, InstanceName):
        self._InstanceName = InstanceName

    @property
    def Status(self):
        r"""<p>实例状态。取值：creating-创建中、running-运行中、modifying-变配中、adding_engines-添加引擎中、removing_engines-移除引擎中、modifying_dashboard-变更Dashboard中、isolating-隔离中、isolated-已隔离、destroying-销毁中、destroyed-已销毁</p>
        :rtype: str
        """
        return self._Status

    @Status.setter
    def Status(self, Status):
        self._Status = Status

    @property
    def StatusDesc(self):
        r"""<p>实例状态的中文描述，与 Status 一一对应，如 创建中、运行中</p>
        :rtype: str
        """
        return self._StatusDesc

    @StatusDesc.setter
    def StatusDesc(self, StatusDesc):
        self._StatusDesc = StatusDesc

    @property
    def Region(self):
        r"""<p>实例所在地域，如 ap-guangzhou</p>
        :rtype: str
        """
        return self._Region

    @Region.setter
    def Region(self, Region):
        self._Region = Region

    @property
    def Zone(self):
        r"""<p>实例主可用区，如 ap-guangzhou-7</p>
        :rtype: str
        """
        return self._Zone

    @Zone.setter
    def Zone(self, Zone):
        self._Zone = Zone

    @property
    def Zones(self):
        r"""<p>实例的可用区列表，单可用区实例为单元素，多可用区实例返回多个可用区</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of str
        """
        return self._Zones

    @Zones.setter
    def Zones(self, Zones):
        self._Zones = Zones

    @property
    def VpcId(self):
        r"""<p>实例所属私有网络ID，如 vpc-777724wx</p>
        :rtype: str
        """
        return self._VpcId

    @VpcId.setter
    def VpcId(self, VpcId):
        self._VpcId = VpcId

    @property
    def SubnetId(self):
        r"""<p>实例所属子网ID，如 subnet-f2mnqyt4</p>
        :rtype: str
        """
        return self._SubnetId

    @SubnetId.setter
    def SubnetId(self, SubnetId):
        self._SubnetId = SubnetId

    @property
    def Vip(self):
        r"""<p>实例的内网访问地址（VIP），控制台与业务连接使用该地址</p>
        :rtype: str
        """
        return self._Vip

    @Vip.setter
    def Vip(self, Vip):
        self._Vip = Vip

    @property
    def VPort(self):
        r"""<p>实例的内网服务端口，固定为 3306（MySQL 协议业务端口）</p>
        :rtype: int
        """
        return self._VPort

    @VPort.setter
    def VPort(self, VPort):
        self._VPort = VPort

    @property
    def Cpu(self):
        r"""<p>实例CPU核数，单位：核，取数据库引擎（runtime 组件）的规格</p>
        :rtype: int
        """
        return self._Cpu

    @Cpu.setter
    def Cpu(self, Cpu):
        self._Cpu = Cpu

    @property
    def Memory(self):
        r"""<p>实例内存大小，单位：GB，取数据库引擎（runtime 组件）的规格</p>
        :rtype: int
        """
        return self._Memory

    @Memory.setter
    def Memory(self, Memory):
        self._Memory = Memory

    @property
    def DiskSize(self):
        r"""<p>实例磁盘大小，单位：GB，取数据库引擎（runtime 组件）的规格</p>
        :rtype: int
        """
        return self._DiskSize

    @DiskSize.setter
    def DiskSize(self, DiskSize):
        self._DiskSize = DiskSize

    @property
    def DiskType(self):
        r"""<p>实例磁盘类型。取值：CLOUD_PREMIUM-高性能云盘、CLOUD_SSD-云盘、CLOUD_HSSD-增强型云盘</p>
        :rtype: str
        """
        return self._DiskType

    @DiskType.setter
    def DiskType(self, DiskType):
        self._DiskType = DiskType

    @property
    def DeployMode(self):
        r"""<p>可用性配置。取值：HighAvailability-高可用版、SingleNode-单节点版</p>
        :rtype: str
        """
        return self._DeployMode

    @DeployMode.setter
    def DeployMode(self, DeployMode):
        self._DeployMode = DeployMode

    @property
    def Engines(self):
        r"""<p>该实例已启用的引擎配置列表，未启用的引擎不返回；无引擎信息时为空数组</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of EngineConfig
        """
        return self._Engines

    @Engines.setter
    def Engines(self, Engines):
        self._Engines = Engines

    @property
    def CreateTime(self):
        r"""<p>实例创建时间，格式为 YYYY-MM-DD HH:mm:ss</p>
        :rtype: str
        """
        return self._CreateTime

    @CreateTime.setter
    def CreateTime(self, CreateTime):
        self._CreateTime = CreateTime

    @property
    def AllowedActions(self):
        r"""<p>当前状态下允许对该实例执行的操作名称列表，用于控制台按钮展示；当前状态不满足前置条件的操作不会出现在列表中</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of str
        """
        return self._AllowedActions

    @AllowedActions.setter
    def AllowedActions(self, AllowedActions):
        self._AllowedActions = AllowedActions


    def _deserialize(self, params):
        self._InstanceId = params.get("InstanceId")
        self._InstanceName = params.get("InstanceName")
        self._Status = params.get("Status")
        self._StatusDesc = params.get("StatusDesc")
        self._Region = params.get("Region")
        self._Zone = params.get("Zone")
        self._Zones = params.get("Zones")
        self._VpcId = params.get("VpcId")
        self._SubnetId = params.get("SubnetId")
        self._Vip = params.get("Vip")
        self._VPort = params.get("VPort")
        self._Cpu = params.get("Cpu")
        self._Memory = params.get("Memory")
        self._DiskSize = params.get("DiskSize")
        self._DiskType = params.get("DiskType")
        self._DeployMode = params.get("DeployMode")
        if params.get("Engines") is not None:
            self._Engines = []
            for item in params.get("Engines"):
                obj = EngineConfig()
                obj._deserialize(item)
                self._Engines.append(obj)
        self._CreateTime = params.get("CreateTime")
        self._AllowedActions = params.get("AllowedActions")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class IsolateInstancesRequest(AbstractModel):
    r"""IsolateInstances请求参数结构体

    """

    def __init__(self):
        r"""
        :param _InstanceIds: <p>待隔离的实例ID列表，至少 1 个。只有状态为 running 的实例会被隔离；实例不存在或状态不是 running 时当前实现不会报错</p>
        :type InstanceIds: list of str
        """
        self._InstanceIds = None

    @property
    def InstanceIds(self):
        r"""<p>待隔离的实例ID列表，至少 1 个。只有状态为 running 的实例会被隔离；实例不存在或状态不是 running 时当前实现不会报错</p>
        :rtype: list of str
        """
        return self._InstanceIds

    @InstanceIds.setter
    def InstanceIds(self, InstanceIds):
        self._InstanceIds = InstanceIds


    def _deserialize(self, params):
        self._InstanceIds = params.get("InstanceIds")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class IsolateInstancesResponse(AbstractModel):
    r"""IsolateInstances返回参数结构体

    """

    def __init__(self):
        r"""
        :param _SuccessInstanceIds: <p>隔离成功的实例ID列表</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type SuccessInstanceIds: list of str
        :param _FailedInstanceIds: <p>隔离失败的实例ID列表，当前实现仅在数据库更新报错时计入；实例不存在或状态不满足时更新 0 行，仍会计入成功列表</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type FailedInstanceIds: list of str
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._SuccessInstanceIds = None
        self._FailedInstanceIds = None
        self._RequestId = None

    @property
    def SuccessInstanceIds(self):
        r"""<p>隔离成功的实例ID列表</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of str
        """
        return self._SuccessInstanceIds

    @SuccessInstanceIds.setter
    def SuccessInstanceIds(self, SuccessInstanceIds):
        self._SuccessInstanceIds = SuccessInstanceIds

    @property
    def FailedInstanceIds(self):
        r"""<p>隔离失败的实例ID列表，当前实现仅在数据库更新报错时计入；实例不存在或状态不满足时更新 0 行，仍会计入成功列表</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of str
        """
        return self._FailedInstanceIds

    @FailedInstanceIds.setter
    def FailedInstanceIds(self, FailedInstanceIds):
        self._FailedInstanceIds = FailedInstanceIds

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
        self._SuccessInstanceIds = params.get("SuccessInstanceIds")
        self._FailedInstanceIds = params.get("FailedInstanceIds")
        self._RequestId = params.get("RequestId")


class ModifyInstanceAccountPasswordRequest(AbstractModel):
    r"""ModifyInstanceAccountPassword请求参数结构体

    """

    def __init__(self):
        r"""
        :param _InstanceId: <p>实例ID</p>
        :type InstanceId: str
        :param _Name: <p>账号名，长度 1-32 个字符。内置 root 账号不允许修改</p>
        :type Name: str
        :param _Password: <p>新密码，长度 8-64 个字符。复杂度不做前置校验，由引擎的密码策略决定，不合规时返回 FailedOperation.DownstreamError</p>
        :type Password: str
        :param _Host: <p>可登录主机，默认 %（不限制来源），需与创建账号时的 Host 一致，否则定位不到账号</p>
        :type Host: str
        """
        self._InstanceId = None
        self._Name = None
        self._Password = None
        self._Host = None

    @property
    def InstanceId(self):
        r"""<p>实例ID</p>
        :rtype: str
        """
        return self._InstanceId

    @InstanceId.setter
    def InstanceId(self, InstanceId):
        self._InstanceId = InstanceId

    @property
    def Name(self):
        r"""<p>账号名，长度 1-32 个字符。内置 root 账号不允许修改</p>
        :rtype: str
        """
        return self._Name

    @Name.setter
    def Name(self, Name):
        self._Name = Name

    @property
    def Password(self):
        r"""<p>新密码，长度 8-64 个字符。复杂度不做前置校验，由引擎的密码策略决定，不合规时返回 FailedOperation.DownstreamError</p>
        :rtype: str
        """
        return self._Password

    @Password.setter
    def Password(self, Password):
        self._Password = Password

    @property
    def Host(self):
        r"""<p>可登录主机，默认 %（不限制来源），需与创建账号时的 Host 一致，否则定位不到账号</p>
        :rtype: str
        """
        return self._Host

    @Host.setter
    def Host(self, Host):
        self._Host = Host


    def _deserialize(self, params):
        self._InstanceId = params.get("InstanceId")
        self._Name = params.get("Name")
        self._Password = params.get("Password")
        self._Host = params.get("Host")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ModifyInstanceAccountPasswordResponse(AbstractModel):
    r"""ModifyInstanceAccountPassword返回参数结构体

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


class NTSSpec(AbstractModel):
    r"""<p>NTSSpec NTS 传输服务规格（ntsmaster + nts 组件）。传入本结构即视为启用 NTS；ntsmaster 固定 2 个节点，NodeCount 全部作为 nts 组件的节点数；Cpu 与 Memory 两个组件共用同一份规格，与 ModifyInstanceNTSSpec 口径一致。</p>

    """

    def __init__(self):
        r"""
        :param _Enable: <p>是否启用 NTS 传输服务。注意：创建流程按 NTS 结构是否存在判断，传入本结构即启用，本字段当前不参与判断。</p>
        :type Enable: bool
        :param _Cpu: <p>ntsmaster 与 nts 组件共用的 CPU 核数，单位：核。</p>
        :type Cpu: int
        :param _Memory: <p>ntsmaster 与 nts 组件共用的内存大小，单位：GB。</p>
        :type Memory: int
        :param _NodeCount: <p>nts 组件的节点数，单位：个；ntsmaster 固定 2 节点，由系统分配，不占用本字段。</p>
        :type NodeCount: int
        :param _DiskSize: <p>各 NTS 组件的磁盘容量，单位：GB；不传时使用默认值 20GB。NTS 挂盘只存日志，盘型固定为 CLOUD_SSD，不对外提供。</p>
        :type DiskSize: int
        """
        self._Enable = None
        self._Cpu = None
        self._Memory = None
        self._NodeCount = None
        self._DiskSize = None

    @property
    def Enable(self):
        r"""<p>是否启用 NTS 传输服务。注意：创建流程按 NTS 结构是否存在判断，传入本结构即启用，本字段当前不参与判断。</p>
        :rtype: bool
        """
        return self._Enable

    @Enable.setter
    def Enable(self, Enable):
        self._Enable = Enable

    @property
    def Cpu(self):
        r"""<p>ntsmaster 与 nts 组件共用的 CPU 核数，单位：核。</p>
        :rtype: int
        """
        return self._Cpu

    @Cpu.setter
    def Cpu(self, Cpu):
        self._Cpu = Cpu

    @property
    def Memory(self):
        r"""<p>ntsmaster 与 nts 组件共用的内存大小，单位：GB。</p>
        :rtype: int
        """
        return self._Memory

    @Memory.setter
    def Memory(self, Memory):
        self._Memory = Memory

    @property
    def NodeCount(self):
        r"""<p>nts 组件的节点数，单位：个；ntsmaster 固定 2 节点，由系统分配，不占用本字段。</p>
        :rtype: int
        """
        return self._NodeCount

    @NodeCount.setter
    def NodeCount(self, NodeCount):
        self._NodeCount = NodeCount

    @property
    def DiskSize(self):
        r"""<p>各 NTS 组件的磁盘容量，单位：GB；不传时使用默认值 20GB。NTS 挂盘只存日志，盘型固定为 CLOUD_SSD，不对外提供。</p>
        :rtype: int
        """
        return self._DiskSize

    @DiskSize.setter
    def DiskSize(self, DiskSize):
        self._DiskSize = DiskSize


    def _deserialize(self, params):
        self._Enable = params.get("Enable")
        self._Cpu = params.get("Cpu")
        self._Memory = params.get("Memory")
        self._NodeCount = params.get("NodeCount")
        self._DiskSize = params.get("DiskSize")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ReleaseIsolatedInstancesRequest(AbstractModel):
    r"""ReleaseIsolatedInstances请求参数结构体

    """

    def __init__(self):
        r"""
        :param _InstanceIds: <p>待解隔离的实例ID列表，至少 1 个。只有状态为 isolated 的实例会被恢复；实例不存在或状态不是 isolated 时当前实现不会报错</p>
        :type InstanceIds: list of str
        """
        self._InstanceIds = None

    @property
    def InstanceIds(self):
        r"""<p>待解隔离的实例ID列表，至少 1 个。只有状态为 isolated 的实例会被恢复；实例不存在或状态不是 isolated 时当前实现不会报错</p>
        :rtype: list of str
        """
        return self._InstanceIds

    @InstanceIds.setter
    def InstanceIds(self, InstanceIds):
        self._InstanceIds = InstanceIds


    def _deserialize(self, params):
        self._InstanceIds = params.get("InstanceIds")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ReleaseIsolatedInstancesResponse(AbstractModel):
    r"""ReleaseIsolatedInstances返回参数结构体

    """

    def __init__(self):
        r"""
        :param _SuccessInstanceIds: <p>解隔离成功的实例ID列表</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type SuccessInstanceIds: list of str
        :param _FailedInstanceIds: <p>解隔离失败的实例ID列表，当前实现仅在数据库更新报错时计入；实例不存在或状态不满足时更新 0 行，仍会计入成功列表</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type FailedInstanceIds: list of str
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._SuccessInstanceIds = None
        self._FailedInstanceIds = None
        self._RequestId = None

    @property
    def SuccessInstanceIds(self):
        r"""<p>解隔离成功的实例ID列表</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of str
        """
        return self._SuccessInstanceIds

    @SuccessInstanceIds.setter
    def SuccessInstanceIds(self, SuccessInstanceIds):
        self._SuccessInstanceIds = SuccessInstanceIds

    @property
    def FailedInstanceIds(self):
        r"""<p>解隔离失败的实例ID列表，当前实现仅在数据库更新报错时计入；实例不存在或状态不满足时更新 0 行，仍会计入成功列表</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of str
        """
        return self._FailedInstanceIds

    @FailedInstanceIds.setter
    def FailedInstanceIds(self, FailedInstanceIds):
        self._FailedInstanceIds = FailedInstanceIds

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
        self._SuccessInstanceIds = params.get("SuccessInstanceIds")
        self._FailedInstanceIds = params.get("FailedInstanceIds")
        self._RequestId = params.get("RequestId")


class SaleRegionInfo(AbstractModel):
    r"""<p>SaleRegionInfo 售卖地域信息</p>

    """

    def __init__(self):
        r"""
        :param _Region: <p>地域标识，如 ap-guangzhou</p>
        :type Region: str
        :param _RegionName: <p>地域名称，如 广州地域</p>
        :type RegionName: str
        :param _Enable: <p>地域是否开放售卖。取值：1-可售卖，0-不可售卖</p>
        :type Enable: int
        :param _ZoneList: <p>该地域下的可用区列表，仅包含已开放售卖的可用区</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type ZoneList: list of SaleZoneInfo
        """
        self._Region = None
        self._RegionName = None
        self._Enable = None
        self._ZoneList = None

    @property
    def Region(self):
        r"""<p>地域标识，如 ap-guangzhou</p>
        :rtype: str
        """
        return self._Region

    @Region.setter
    def Region(self, Region):
        self._Region = Region

    @property
    def RegionName(self):
        r"""<p>地域名称，如 广州地域</p>
        :rtype: str
        """
        return self._RegionName

    @RegionName.setter
    def RegionName(self, RegionName):
        self._RegionName = RegionName

    @property
    def Enable(self):
        r"""<p>地域是否开放售卖。取值：1-可售卖，0-不可售卖</p>
        :rtype: int
        """
        return self._Enable

    @Enable.setter
    def Enable(self, Enable):
        self._Enable = Enable

    @property
    def ZoneList(self):
        r"""<p>该地域下的可用区列表，仅包含已开放售卖的可用区</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of SaleZoneInfo
        """
        return self._ZoneList

    @ZoneList.setter
    def ZoneList(self, ZoneList):
        self._ZoneList = ZoneList


    def _deserialize(self, params):
        self._Region = params.get("Region")
        self._RegionName = params.get("RegionName")
        self._Enable = params.get("Enable")
        if params.get("ZoneList") is not None:
            self._ZoneList = []
            for item in params.get("ZoneList"):
                obj = SaleZoneInfo()
                obj._deserialize(item)
                self._ZoneList.append(obj)
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class SaleZoneInfo(AbstractModel):
    r"""<p>SaleZoneInfo 售卖可用区信息</p>

    """

    def __init__(self):
        r"""
        :param _Zone: <p>可用区标识，如 ap-guangzhou-6</p>
        :type Zone: str
        :param _ZoneName: <p>可用区名称，如 广州六区</p>
        :type ZoneName: str
        :param _Enable: <p>可用区是否开放售卖。取值：1-可售卖，0-不可售卖</p>
        :type Enable: int
        :param _DiskTypes: <p>该可用区支持的磁盘类型。取值：CLOUD_PREMIUM-高性能云盘、CLOUD_SSD-云盘、CLOUD_HSSD-增强型云盘。创建实例时 DiskType 只能取本字段返回的值</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type DiskTypes: list of str
        """
        self._Zone = None
        self._ZoneName = None
        self._Enable = None
        self._DiskTypes = None

    @property
    def Zone(self):
        r"""<p>可用区标识，如 ap-guangzhou-6</p>
        :rtype: str
        """
        return self._Zone

    @Zone.setter
    def Zone(self, Zone):
        self._Zone = Zone

    @property
    def ZoneName(self):
        r"""<p>可用区名称，如 广州六区</p>
        :rtype: str
        """
        return self._ZoneName

    @ZoneName.setter
    def ZoneName(self, ZoneName):
        self._ZoneName = ZoneName

    @property
    def Enable(self):
        r"""<p>可用区是否开放售卖。取值：1-可售卖，0-不可售卖</p>
        :rtype: int
        """
        return self._Enable

    @Enable.setter
    def Enable(self, Enable):
        self._Enable = Enable

    @property
    def DiskTypes(self):
        r"""<p>该可用区支持的磁盘类型。取值：CLOUD_PREMIUM-高性能云盘、CLOUD_SSD-云盘、CLOUD_HSSD-增强型云盘。创建实例时 DiskType 只能取本字段返回的值</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of str
        """
        return self._DiskTypes

    @DiskTypes.setter
    def DiskTypes(self, DiskTypes):
        self._DiskTypes = DiskTypes


    def _deserialize(self, params):
        self._Zone = params.get("Zone")
        self._ZoneName = params.get("ZoneName")
        self._Enable = params.get("Enable")
        self._DiskTypes = params.get("DiskTypes")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class SearchSpec(AbstractModel):
    r"""<p>SearchSpec 搜索引擎规格（searchmaster + search + searchDashboard 三类组件）。传入本结构即视为启用搜索引擎；Cpu 与 Memory 须命中 DescribeSpecs（Engine=Search）返回的售卖档位，searchmaster 的副本数由实例的 DeployMode 决定。</p>

    """

    def __init__(self):
        r"""
        :param _Enable: <p>是否启用搜索引擎。注意：创建流程按 Search 结构是否存在判断，传入本结构即启用，本字段当前不参与判断。</p>
        :type Enable: bool
        :param _Cpu: <p>search 数据面组件的 CPU 核数，单位：核。必填，须为大于 0 的整数，且与 Memory 组合命中 DescribeSpecs（Engine=Search）返回的档位，否则返回 InvalidParameterValue.Spec。</p>
        :type Cpu: int
        :param _Memory: <p>search 数据面组件的内存大小，单位：GB。必填，须为大于 0 的整数，且与 Cpu 组合命中售卖档位。</p>
        :type Memory: int
        :param _NodeCount: <p>search 数据面组件的节点数，单位：个，最小 1。searchmaster 为管控组件，其副本数由实例的 DeployMode 决定（高可用版 3、单节点版 1），不取本字段。</p>
        :type NodeCount: int
        :param _DiskSize: <p>search 数据面组件的磁盘容量，单位：GB；不传时使用默认值 20GB。仅作用于 search 组件，searchmaster 始终使用管控侧默认磁盘。</p>
        :type DiskSize: int
        :param _StorageType: <p>Search 数据面组件的存储类型，取值须在该引擎 DescribeSpecs（Engine=Search）返回的 DiskTypes 内，常见 CLOUD_PREMIUM、CLOUD_SSD、CLOUD_HSSD、LOCAL_SSD。不传默认 CLOUD_SSD，不会沿用实例顶层 DiskType</p>
        :type StorageType: str
        :param _EnableDashboard: <p>是否额外部署 SearchDashboard（Kibana 类）组件，默认 false。该组件规格固定为 1C1G 单节点，不接受调用方指定。</p>
        :type EnableDashboard: bool
        """
        self._Enable = None
        self._Cpu = None
        self._Memory = None
        self._NodeCount = None
        self._DiskSize = None
        self._StorageType = None
        self._EnableDashboard = None

    @property
    def Enable(self):
        r"""<p>是否启用搜索引擎。注意：创建流程按 Search 结构是否存在判断，传入本结构即启用，本字段当前不参与判断。</p>
        :rtype: bool
        """
        return self._Enable

    @Enable.setter
    def Enable(self, Enable):
        self._Enable = Enable

    @property
    def Cpu(self):
        r"""<p>search 数据面组件的 CPU 核数，单位：核。必填，须为大于 0 的整数，且与 Memory 组合命中 DescribeSpecs（Engine=Search）返回的档位，否则返回 InvalidParameterValue.Spec。</p>
        :rtype: int
        """
        return self._Cpu

    @Cpu.setter
    def Cpu(self, Cpu):
        self._Cpu = Cpu

    @property
    def Memory(self):
        r"""<p>search 数据面组件的内存大小，单位：GB。必填，须为大于 0 的整数，且与 Cpu 组合命中售卖档位。</p>
        :rtype: int
        """
        return self._Memory

    @Memory.setter
    def Memory(self, Memory):
        self._Memory = Memory

    @property
    def NodeCount(self):
        r"""<p>search 数据面组件的节点数，单位：个，最小 1。searchmaster 为管控组件，其副本数由实例的 DeployMode 决定（高可用版 3、单节点版 1），不取本字段。</p>
        :rtype: int
        """
        return self._NodeCount

    @NodeCount.setter
    def NodeCount(self, NodeCount):
        self._NodeCount = NodeCount

    @property
    def DiskSize(self):
        r"""<p>search 数据面组件的磁盘容量，单位：GB；不传时使用默认值 20GB。仅作用于 search 组件，searchmaster 始终使用管控侧默认磁盘。</p>
        :rtype: int
        """
        return self._DiskSize

    @DiskSize.setter
    def DiskSize(self, DiskSize):
        self._DiskSize = DiskSize

    @property
    def StorageType(self):
        r"""<p>Search 数据面组件的存储类型，取值须在该引擎 DescribeSpecs（Engine=Search）返回的 DiskTypes 内，常见 CLOUD_PREMIUM、CLOUD_SSD、CLOUD_HSSD、LOCAL_SSD。不传默认 CLOUD_SSD，不会沿用实例顶层 DiskType</p>
        :rtype: str
        """
        return self._StorageType

    @StorageType.setter
    def StorageType(self, StorageType):
        self._StorageType = StorageType

    @property
    def EnableDashboard(self):
        r"""<p>是否额外部署 SearchDashboard（Kibana 类）组件，默认 false。该组件规格固定为 1C1G 单节点，不接受调用方指定。</p>
        :rtype: bool
        """
        return self._EnableDashboard

    @EnableDashboard.setter
    def EnableDashboard(self, EnableDashboard):
        self._EnableDashboard = EnableDashboard


    def _deserialize(self, params):
        self._Enable = params.get("Enable")
        self._Cpu = params.get("Cpu")
        self._Memory = params.get("Memory")
        self._NodeCount = params.get("NodeCount")
        self._DiskSize = params.get("DiskSize")
        self._StorageType = params.get("StorageType")
        self._EnableDashboard = params.get("EnableDashboard")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class SpecItem(AbstractModel):
    r"""<p>SpecItem 售卖规格项。StorageType、SpecType 仅 Engine=WideTable 时返回，其余字段各引擎通用</p>

    """

    def __init__(self):
        r"""
        :param _SpecCode: <p>规格编码，格式为 {CPU}C{内存}G，如 1C2G。宽表引擎下同一编码可能对应云盘和本地盘两种档位，需结合 StorageType 区分</p>
        :type SpecCode: str
        :param _SpecName: <p>规格名称。宽表引擎当前不返回名称，该字段为空字符串</p>
        :type SpecName: str
        :param _Cpu: <p>CPU 核数</p>
        :type Cpu: int
        :param _Memory: <p>内存大小(GB)</p>
        :type Memory: int
        :param _Disk: <p>默认磁盘大小(GB)</p>
        :type Disk: int
        :param _DiskMin: <p>磁盘大小下限(GB)，创建实例时 DiskSize 的取值下限</p>
        :type DiskMin: int
        :param _DiskMax: <p>磁盘大小上限(GB)，创建实例时 DiskSize 的取值上限</p>
        :type DiskMax: int
        :param _NodeMin: <p>节点数下限，创建实例时 NodeCount 的取值下限</p>
        :type NodeMin: int
        :param _NodeMax: <p>节点数上限，创建实例时 NodeCount 的取值上限</p>
        :type NodeMax: int
        :param _DiskTypes: <p>支持的磁盘类型。取值：CLOUD_PREMIUM-高性能云盘、CLOUD_SSD-云盘、CLOUD_HSSD-增强型云盘。宽表引擎固定返回空数组，盘型请看 StorageType</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type DiskTypes: list of str
        :param _StorageType: <p>宽表盘型，仅 Engine=WideTable 时返回。取值：CLOUD_SSD-云盘、LOCAL_SSD-本地SSD盘</p>
        :type StorageType: str
        :param _SpecType: <p>宽表规格类型（CPU:内存），仅 Engine=WideTable 时返回。取值：1:2、1:4，仅供展示筛选，创建实例时无需传入</p>
        :type SpecType: str
        """
        self._SpecCode = None
        self._SpecName = None
        self._Cpu = None
        self._Memory = None
        self._Disk = None
        self._DiskMin = None
        self._DiskMax = None
        self._NodeMin = None
        self._NodeMax = None
        self._DiskTypes = None
        self._StorageType = None
        self._SpecType = None

    @property
    def SpecCode(self):
        r"""<p>规格编码，格式为 {CPU}C{内存}G，如 1C2G。宽表引擎下同一编码可能对应云盘和本地盘两种档位，需结合 StorageType 区分</p>
        :rtype: str
        """
        return self._SpecCode

    @SpecCode.setter
    def SpecCode(self, SpecCode):
        self._SpecCode = SpecCode

    @property
    def SpecName(self):
        r"""<p>规格名称。宽表引擎当前不返回名称，该字段为空字符串</p>
        :rtype: str
        """
        return self._SpecName

    @SpecName.setter
    def SpecName(self, SpecName):
        self._SpecName = SpecName

    @property
    def Cpu(self):
        r"""<p>CPU 核数</p>
        :rtype: int
        """
        return self._Cpu

    @Cpu.setter
    def Cpu(self, Cpu):
        self._Cpu = Cpu

    @property
    def Memory(self):
        r"""<p>内存大小(GB)</p>
        :rtype: int
        """
        return self._Memory

    @Memory.setter
    def Memory(self, Memory):
        self._Memory = Memory

    @property
    def Disk(self):
        r"""<p>默认磁盘大小(GB)</p>
        :rtype: int
        """
        return self._Disk

    @Disk.setter
    def Disk(self, Disk):
        self._Disk = Disk

    @property
    def DiskMin(self):
        r"""<p>磁盘大小下限(GB)，创建实例时 DiskSize 的取值下限</p>
        :rtype: int
        """
        return self._DiskMin

    @DiskMin.setter
    def DiskMin(self, DiskMin):
        self._DiskMin = DiskMin

    @property
    def DiskMax(self):
        r"""<p>磁盘大小上限(GB)，创建实例时 DiskSize 的取值上限</p>
        :rtype: int
        """
        return self._DiskMax

    @DiskMax.setter
    def DiskMax(self, DiskMax):
        self._DiskMax = DiskMax

    @property
    def NodeMin(self):
        r"""<p>节点数下限，创建实例时 NodeCount 的取值下限</p>
        :rtype: int
        """
        return self._NodeMin

    @NodeMin.setter
    def NodeMin(self, NodeMin):
        self._NodeMin = NodeMin

    @property
    def NodeMax(self):
        r"""<p>节点数上限，创建实例时 NodeCount 的取值上限</p>
        :rtype: int
        """
        return self._NodeMax

    @NodeMax.setter
    def NodeMax(self, NodeMax):
        self._NodeMax = NodeMax

    @property
    def DiskTypes(self):
        r"""<p>支持的磁盘类型。取值：CLOUD_PREMIUM-高性能云盘、CLOUD_SSD-云盘、CLOUD_HSSD-增强型云盘。宽表引擎固定返回空数组，盘型请看 StorageType</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of str
        """
        return self._DiskTypes

    @DiskTypes.setter
    def DiskTypes(self, DiskTypes):
        self._DiskTypes = DiskTypes

    @property
    def StorageType(self):
        r"""<p>宽表盘型，仅 Engine=WideTable 时返回。取值：CLOUD_SSD-云盘、LOCAL_SSD-本地SSD盘</p>
        :rtype: str
        """
        return self._StorageType

    @StorageType.setter
    def StorageType(self, StorageType):
        self._StorageType = StorageType

    @property
    def SpecType(self):
        r"""<p>宽表规格类型（CPU:内存），仅 Engine=WideTable 时返回。取值：1:2、1:4，仅供展示筛选，创建实例时无需传入</p>
        :rtype: str
        """
        return self._SpecType

    @SpecType.setter
    def SpecType(self, SpecType):
        self._SpecType = SpecType


    def _deserialize(self, params):
        self._SpecCode = params.get("SpecCode")
        self._SpecName = params.get("SpecName")
        self._Cpu = params.get("Cpu")
        self._Memory = params.get("Memory")
        self._Disk = params.get("Disk")
        self._DiskMin = params.get("DiskMin")
        self._DiskMax = params.get("DiskMax")
        self._NodeMin = params.get("NodeMin")
        self._NodeMax = params.get("NodeMax")
        self._DiskTypes = params.get("DiskTypes")
        self._StorageType = params.get("StorageType")
        self._SpecType = params.get("SpecType")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class VersionInfo(AbstractModel):
    r"""<p>VersionInfo 版本信息</p>

    """

    def __init__(self):
        r"""
        :param _Version: <p>内核版本号，可直接作为创建实例的 KernelVersion 参数传入</p>
        :type Version: str
        :param _Tag: <p>版本标签。取值：stable-稳定版，beta-测试版</p>
        :type Tag: str
        :param _ReleaseTime: <p>版本发布时间，格式 YYYY-MM-DD HH:mm:ss；未记录时为空字符串</p>
        :type ReleaseTime: str
        """
        self._Version = None
        self._Tag = None
        self._ReleaseTime = None

    @property
    def Version(self):
        r"""<p>内核版本号，可直接作为创建实例的 KernelVersion 参数传入</p>
        :rtype: str
        """
        return self._Version

    @Version.setter
    def Version(self, Version):
        self._Version = Version

    @property
    def Tag(self):
        r"""<p>版本标签。取值：stable-稳定版，beta-测试版</p>
        :rtype: str
        """
        return self._Tag

    @Tag.setter
    def Tag(self, Tag):
        self._Tag = Tag

    @property
    def ReleaseTime(self):
        r"""<p>版本发布时间，格式 YYYY-MM-DD HH:mm:ss；未记录时为空字符串</p>
        :rtype: str
        """
        return self._ReleaseTime

    @ReleaseTime.setter
    def ReleaseTime(self, ReleaseTime):
        self._ReleaseTime = ReleaseTime


    def _deserialize(self, params):
        self._Version = params.get("Version")
        self._Tag = params.get("Tag")
        self._ReleaseTime = params.get("ReleaseTime")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class WideTableNodeInfo(AbstractModel):
    r"""<p>WideTableNodeInfo 宽表数据节点明细，逐节点一行。磁盘为节点配置容量维度，实时用量待存储监控接入</p>

    """

    def __init__(self):
        r"""
        :param _NodeName: <p>节点名（pod 名）</p>
        :type NodeName: str
        :param _Ip: <p>节点 IP 地址</p>
        :type Ip: str
        :param _NodeStatus: <p>节点状态（上游视角），如 running</p>
        :type NodeStatus: str
        :param _DataDisk: <p>数据盘容量(GB)</p>
        :type DataDisk: int
        :param _LogDisk: <p>日志盘容量(GB)</p>
        :type LogDisk: int
        :param _NodeId: <p>节点ID（上游 TDSQL-B 节点标识）</p>
        :type NodeId: str
        """
        self._NodeName = None
        self._Ip = None
        self._NodeStatus = None
        self._DataDisk = None
        self._LogDisk = None
        self._NodeId = None

    @property
    def NodeName(self):
        r"""<p>节点名（pod 名）</p>
        :rtype: str
        """
        return self._NodeName

    @NodeName.setter
    def NodeName(self, NodeName):
        self._NodeName = NodeName

    @property
    def Ip(self):
        r"""<p>节点 IP 地址</p>
        :rtype: str
        """
        return self._Ip

    @Ip.setter
    def Ip(self, Ip):
        self._Ip = Ip

    @property
    def NodeStatus(self):
        r"""<p>节点状态（上游视角），如 running</p>
        :rtype: str
        """
        return self._NodeStatus

    @NodeStatus.setter
    def NodeStatus(self, NodeStatus):
        self._NodeStatus = NodeStatus

    @property
    def DataDisk(self):
        r"""<p>数据盘容量(GB)</p>
        :rtype: int
        """
        return self._DataDisk

    @DataDisk.setter
    def DataDisk(self, DataDisk):
        self._DataDisk = DataDisk

    @property
    def LogDisk(self):
        r"""<p>日志盘容量(GB)</p>
        :rtype: int
        """
        return self._LogDisk

    @LogDisk.setter
    def LogDisk(self, LogDisk):
        self._LogDisk = LogDisk

    @property
    def NodeId(self):
        r"""<p>节点ID（上游 TDSQL-B 节点标识）</p>
        :rtype: str
        """
        return self._NodeId

    @NodeId.setter
    def NodeId(self, NodeId):
        self._NodeId = NodeId


    def _deserialize(self, params):
        self._NodeName = params.get("NodeName")
        self._Ip = params.get("Ip")
        self._NodeStatus = params.get("NodeStatus")
        self._DataDisk = params.get("DataDisk")
        self._LogDisk = params.get("LogDisk")
        self._NodeId = params.get("NodeId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class WideTableSpec(AbstractModel):
    r"""<p>WideTableSpec 宽表引擎规格的对外契约，创建实例与添加引擎两个入口共用。宽表引擎由 Nexa 代持创建外部 TDSQL-B 集群，用户不感知该集群；StorageType、Cpu、Memory、DiskSize 须命中 DescribeSpecs（Engine=WideTable）返回的盘型与档位，NodeCount 须与实例的 DeployMode 匹配。流程内部规格见 workflow/types.WideTableSpec。</p>

    """

    def __init__(self):
        r"""
        :param _StorageType: <p>宽表存储类型。取值：CLOUD_SSD-云盘、LOCAL_SSD-本地SSD盘；兼容别名 CLOUD_HSSD、CLOUD_TCS（内部归一化为对应盘型）。必填，且该盘型须出现在上游档位目录中，否则返回 InvalidParameterValue.Spec。</p>
        :type StorageType: str
        :param _Cpu: <p>单节点 CPU 核数（整数核），必填。Cpu 与 Memory 必须命中 DescribeSpecs（Engine=WideTable）返回的档位，且内存需为 CPU 的 2 倍或 4 倍，否则返回 InvalidParameterValue.Spec。</p>
        :type Cpu: int
        :param _Memory: <p>单节点内存大小，单位：GB，必填。需与 Cpu 组成上游档位目录中真实存在的规格。</p>
        :type Memory: int
        :param _DiskSize: <p>单节点磁盘容量，单位：GB，必填；须落在该档位的磁盘上下限（DescribeSpecs 返回的 DiskMin～DiskMax）之间，实例总容量 = 单节点容量 × 节点数。</p>
        :type DiskSize: int
        :param _NodeCount: <p>宽表数据节点数：基础版（DeployMode=SingleNode）必须为 1；高可用版（DeployMode=HighAvailability）必须至少 3，须显式传入。超出该档位的节点数范围时返回 InvalidParameterValue.Spec。</p>
        :type NodeCount: int
        """
        self._StorageType = None
        self._Cpu = None
        self._Memory = None
        self._DiskSize = None
        self._NodeCount = None

    @property
    def StorageType(self):
        r"""<p>宽表存储类型。取值：CLOUD_SSD-云盘、LOCAL_SSD-本地SSD盘；兼容别名 CLOUD_HSSD、CLOUD_TCS（内部归一化为对应盘型）。必填，且该盘型须出现在上游档位目录中，否则返回 InvalidParameterValue.Spec。</p>
        :rtype: str
        """
        return self._StorageType

    @StorageType.setter
    def StorageType(self, StorageType):
        self._StorageType = StorageType

    @property
    def Cpu(self):
        r"""<p>单节点 CPU 核数（整数核），必填。Cpu 与 Memory 必须命中 DescribeSpecs（Engine=WideTable）返回的档位，且内存需为 CPU 的 2 倍或 4 倍，否则返回 InvalidParameterValue.Spec。</p>
        :rtype: int
        """
        return self._Cpu

    @Cpu.setter
    def Cpu(self, Cpu):
        self._Cpu = Cpu

    @property
    def Memory(self):
        r"""<p>单节点内存大小，单位：GB，必填。需与 Cpu 组成上游档位目录中真实存在的规格。</p>
        :rtype: int
        """
        return self._Memory

    @Memory.setter
    def Memory(self, Memory):
        self._Memory = Memory

    @property
    def DiskSize(self):
        r"""<p>单节点磁盘容量，单位：GB，必填；须落在该档位的磁盘上下限（DescribeSpecs 返回的 DiskMin～DiskMax）之间，实例总容量 = 单节点容量 × 节点数。</p>
        :rtype: int
        """
        return self._DiskSize

    @DiskSize.setter
    def DiskSize(self, DiskSize):
        self._DiskSize = DiskSize

    @property
    def NodeCount(self):
        r"""<p>宽表数据节点数：基础版（DeployMode=SingleNode）必须为 1；高可用版（DeployMode=HighAvailability）必须至少 3，须显式传入。超出该档位的节点数范围时返回 InvalidParameterValue.Spec。</p>
        :rtype: int
        """
        return self._NodeCount

    @NodeCount.setter
    def NodeCount(self, NodeCount):
        self._NodeCount = NodeCount


    def _deserialize(self, params):
        self._StorageType = params.get("StorageType")
        self._Cpu = params.get("Cpu")
        self._Memory = params.get("Memory")
        self._DiskSize = params.get("DiskSize")
        self._NodeCount = params.get("NodeCount")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        