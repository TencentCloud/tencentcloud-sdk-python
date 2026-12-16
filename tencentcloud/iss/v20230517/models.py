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


class AddDeviceData(AbstractModel):
    r"""增加设备接口返回数据

    """

    def __init__(self):
        r"""
        :param _DeviceId: <p>设备iD</p>
        :type DeviceId: str
        :param _Code: <p>设备编码（国标设备即我们为设备生成的20位国标编码，rtmp 设备为10 位设备编码）</p>
        :type Code: str
        :param _Name: <p>设备名称</p>
        :type Name: str
        :param _AccessProtocol: <p>设备接入协议，1:RTMP,2:GB</p><p>枚举值：</p><ul><li>1： RTMP</li><li>2： GB</li><li>6： ISUP</li></ul>
        :type AccessProtocol: int
        :param _Type: <p>设备类型，1:IPC,2:NVR</p>
        :type Type: int
        :param _ClusterId: <p>设备接入服务节点ID</p>
        :type ClusterId: str
        :param _ClusterName: <p>设备接入服务节点名称</p>
        :type ClusterName: str
        :param _TransportProtocol: <p>设备流传输协议，1:UDP,2:TCP</p>
        :type TransportProtocol: int
        :param _Password: <p>设备密码</p>
        :type Password: str
        :param _Description: <p>设备描述</p>
        :type Description: str
        :param _Status: <p>设备状态，0:未注册,1:在线,2:离线,3:禁用</p>
        :type Status: int
        :param _OrganizationId: <p>设备所属组织ID</p>
        :type OrganizationId: int
        :param _GatewayId: <p>设备接入网关ID（已不再使用，保留用于兼容，可忽略）</p>
        :type GatewayId: str
        :param _ProtocolType: <p>网关接入协议类型（已不再使用，保留用于兼容，可忽略）</p>
        :type ProtocolType: int
        :param _Ip: <p>设备接入IP（已不再使用，保留用于兼容，可忽略）</p>
        :type Ip: str
        :param _Port: <p>设备Port（已不再使用，保留用于兼容，可忽略）</p>
        :type Port: int
        :param _Username: <p>设备用户名（已不再使用，保留用于兼容，可忽略）</p>
        :type Username: str
        :param _AppId: <p>用户ID</p>
        :type AppId: int
        """
        self._DeviceId = None
        self._Code = None
        self._Name = None
        self._AccessProtocol = None
        self._Type = None
        self._ClusterId = None
        self._ClusterName = None
        self._TransportProtocol = None
        self._Password = None
        self._Description = None
        self._Status = None
        self._OrganizationId = None
        self._GatewayId = None
        self._ProtocolType = None
        self._Ip = None
        self._Port = None
        self._Username = None
        self._AppId = None

    @property
    def DeviceId(self):
        r"""<p>设备iD</p>
        :rtype: str
        """
        return self._DeviceId

    @DeviceId.setter
    def DeviceId(self, DeviceId):
        self._DeviceId = DeviceId

    @property
    def Code(self):
        r"""<p>设备编码（国标设备即我们为设备生成的20位国标编码，rtmp 设备为10 位设备编码）</p>
        :rtype: str
        """
        return self._Code

    @Code.setter
    def Code(self, Code):
        self._Code = Code

    @property
    def Name(self):
        r"""<p>设备名称</p>
        :rtype: str
        """
        return self._Name

    @Name.setter
    def Name(self, Name):
        self._Name = Name

    @property
    def AccessProtocol(self):
        r"""<p>设备接入协议，1:RTMP,2:GB</p><p>枚举值：</p><ul><li>1： RTMP</li><li>2： GB</li><li>6： ISUP</li></ul>
        :rtype: int
        """
        return self._AccessProtocol

    @AccessProtocol.setter
    def AccessProtocol(self, AccessProtocol):
        self._AccessProtocol = AccessProtocol

    @property
    def Type(self):
        r"""<p>设备类型，1:IPC,2:NVR</p>
        :rtype: int
        """
        return self._Type

    @Type.setter
    def Type(self, Type):
        self._Type = Type

    @property
    def ClusterId(self):
        r"""<p>设备接入服务节点ID</p>
        :rtype: str
        """
        return self._ClusterId

    @ClusterId.setter
    def ClusterId(self, ClusterId):
        self._ClusterId = ClusterId

    @property
    def ClusterName(self):
        r"""<p>设备接入服务节点名称</p>
        :rtype: str
        """
        return self._ClusterName

    @ClusterName.setter
    def ClusterName(self, ClusterName):
        self._ClusterName = ClusterName

    @property
    def TransportProtocol(self):
        r"""<p>设备流传输协议，1:UDP,2:TCP</p>
        :rtype: int
        """
        return self._TransportProtocol

    @TransportProtocol.setter
    def TransportProtocol(self, TransportProtocol):
        self._TransportProtocol = TransportProtocol

    @property
    def Password(self):
        r"""<p>设备密码</p>
        :rtype: str
        """
        return self._Password

    @Password.setter
    def Password(self, Password):
        self._Password = Password

    @property
    def Description(self):
        r"""<p>设备描述</p>
        :rtype: str
        """
        return self._Description

    @Description.setter
    def Description(self, Description):
        self._Description = Description

    @property
    def Status(self):
        r"""<p>设备状态，0:未注册,1:在线,2:离线,3:禁用</p>
        :rtype: int
        """
        return self._Status

    @Status.setter
    def Status(self, Status):
        self._Status = Status

    @property
    def OrganizationId(self):
        r"""<p>设备所属组织ID</p>
        :rtype: int
        """
        return self._OrganizationId

    @OrganizationId.setter
    def OrganizationId(self, OrganizationId):
        self._OrganizationId = OrganizationId

    @property
    def GatewayId(self):
        r"""<p>设备接入网关ID（已不再使用，保留用于兼容，可忽略）</p>
        :rtype: str
        """
        return self._GatewayId

    @GatewayId.setter
    def GatewayId(self, GatewayId):
        self._GatewayId = GatewayId

    @property
    def ProtocolType(self):
        r"""<p>网关接入协议类型（已不再使用，保留用于兼容，可忽略）</p>
        :rtype: int
        """
        return self._ProtocolType

    @ProtocolType.setter
    def ProtocolType(self, ProtocolType):
        self._ProtocolType = ProtocolType

    @property
    def Ip(self):
        r"""<p>设备接入IP（已不再使用，保留用于兼容，可忽略）</p>
        :rtype: str
        """
        return self._Ip

    @Ip.setter
    def Ip(self, Ip):
        self._Ip = Ip

    @property
    def Port(self):
        r"""<p>设备Port（已不再使用，保留用于兼容，可忽略）</p>
        :rtype: int
        """
        return self._Port

    @Port.setter
    def Port(self, Port):
        self._Port = Port

    @property
    def Username(self):
        r"""<p>设备用户名（已不再使用，保留用于兼容，可忽略）</p>
        :rtype: str
        """
        return self._Username

    @Username.setter
    def Username(self, Username):
        self._Username = Username

    @property
    def AppId(self):
        r"""<p>用户ID</p>
        :rtype: int
        """
        return self._AppId

    @AppId.setter
    def AppId(self, AppId):
        self._AppId = AppId


    def _deserialize(self, params):
        self._DeviceId = params.get("DeviceId")
        self._Code = params.get("Code")
        self._Name = params.get("Name")
        self._AccessProtocol = params.get("AccessProtocol")
        self._Type = params.get("Type")
        self._ClusterId = params.get("ClusterId")
        self._ClusterName = params.get("ClusterName")
        self._TransportProtocol = params.get("TransportProtocol")
        self._Password = params.get("Password")
        self._Description = params.get("Description")
        self._Status = params.get("Status")
        self._OrganizationId = params.get("OrganizationId")
        self._GatewayId = params.get("GatewayId")
        self._ProtocolType = params.get("ProtocolType")
        self._Ip = params.get("Ip")
        self._Port = params.get("Port")
        self._Username = params.get("Username")
        self._AppId = params.get("AppId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class AddOrgData(AbstractModel):
    r"""增加组织接口返回数据

    """

    def __init__(self):
        r"""
        :param _OrganizationId: 组织 ID
        :type OrganizationId: str
        :param _Name: 组织名称
        :type Name: str
        :param _ParentId: 组织父节点 ID
        :type ParentId: str
        :param _Level: 组织层级
        :type Level: int
        :param _AppId: 用户ID
        :type AppId: int
        :param _ParentIds: 组织结构
        :type ParentIds: str
        :param _Total: 设备总数
        :type Total: int
        :param _Online: 设备在线数量
        :type Online: int
        """
        self._OrganizationId = None
        self._Name = None
        self._ParentId = None
        self._Level = None
        self._AppId = None
        self._ParentIds = None
        self._Total = None
        self._Online = None

    @property
    def OrganizationId(self):
        r"""组织 ID
        :rtype: str
        """
        return self._OrganizationId

    @OrganizationId.setter
    def OrganizationId(self, OrganizationId):
        self._OrganizationId = OrganizationId

    @property
    def Name(self):
        r"""组织名称
        :rtype: str
        """
        return self._Name

    @Name.setter
    def Name(self, Name):
        self._Name = Name

    @property
    def ParentId(self):
        r"""组织父节点 ID
        :rtype: str
        """
        return self._ParentId

    @ParentId.setter
    def ParentId(self, ParentId):
        self._ParentId = ParentId

    @property
    def Level(self):
        r"""组织层级
        :rtype: int
        """
        return self._Level

    @Level.setter
    def Level(self, Level):
        self._Level = Level

    @property
    def AppId(self):
        r"""用户ID
        :rtype: int
        """
        return self._AppId

    @AppId.setter
    def AppId(self, AppId):
        self._AppId = AppId

    @property
    def ParentIds(self):
        r"""组织结构
        :rtype: str
        """
        return self._ParentIds

    @ParentIds.setter
    def ParentIds(self, ParentIds):
        self._ParentIds = ParentIds

    @property
    def Total(self):
        r"""设备总数
        :rtype: int
        """
        return self._Total

    @Total.setter
    def Total(self, Total):
        self._Total = Total

    @property
    def Online(self):
        r"""设备在线数量
        :rtype: int
        """
        return self._Online

    @Online.setter
    def Online(self, Online):
        self._Online = Online


    def _deserialize(self, params):
        self._OrganizationId = params.get("OrganizationId")
        self._Name = params.get("Name")
        self._ParentId = params.get("ParentId")
        self._Level = params.get("Level")
        self._AppId = params.get("AppId")
        self._ParentIds = params.get("ParentIds")
        self._Total = params.get("Total")
        self._Online = params.get("Online")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class AddOrganizationRequest(AbstractModel):
    r"""AddOrganization请求参数结构体

    """

    def __init__(self):
        r"""
        :param _Name: 组织名称（仅支持中文、英文、数字、空格、中英文括号、_、-, 长度不超过64位，且组织名称不能重复）
        :type Name: str
        :param _ParentId: 组织父节点 ID（从查询组织接口DescribeOrganization中获取，填0代表根组织）
        :type ParentId: str
        """
        self._Name = None
        self._ParentId = None

    @property
    def Name(self):
        r"""组织名称（仅支持中文、英文、数字、空格、中英文括号、_、-, 长度不超过64位，且组织名称不能重复）
        :rtype: str
        """
        return self._Name

    @Name.setter
    def Name(self, Name):
        self._Name = Name

    @property
    def ParentId(self):
        r"""组织父节点 ID（从查询组织接口DescribeOrganization中获取，填0代表根组织）
        :rtype: str
        """
        return self._ParentId

    @ParentId.setter
    def ParentId(self, ParentId):
        self._ParentId = ParentId


    def _deserialize(self, params):
        self._Name = params.get("Name")
        self._ParentId = params.get("ParentId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class AddOrganizationResponse(AbstractModel):
    r"""AddOrganization返回参数结构体

    """

    def __init__(self):
        r"""
        :param _Data: 增加组织接口返回数据
        :type Data: :class:`tencentcloud.iss.v20230517.models.AddOrgData`
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._Data = None
        self._RequestId = None

    @property
    def Data(self):
        r"""增加组织接口返回数据
        :rtype: :class:`tencentcloud.iss.v20230517.models.AddOrgData`
        """
        return self._Data

    @Data.setter
    def Data(self, Data):
        self._Data = Data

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
        if params.get("Data") is not None:
            self._Data = AddOrgData()
            self._Data._deserialize(params.get("Data"))
        self._RequestId = params.get("RequestId")


class AddRecordBackupPlanData(AbstractModel):
    r"""新增录像上云计划返回数据

    """

    def __init__(self):
        r"""
        :param _PlanId: 录像上云计划ID
        :type PlanId: str
        :param _PlanName: 录像上云计划名称
        :type PlanName: str
        :param _TemplateId: 录像上云模板ID
        :type TemplateId: str
        :param _Describe: 录像上云计划描述
        :type Describe: str
        :param _LifeCycle: 云文件生命周期
        :type LifeCycle: :class:`tencentcloud.iss.v20230517.models.LifeCycleData`
        :param _Status: 录像上云计划状态，1:正常使用中，0:删除中，无法使用
        :type Status: int
        :param _ChannelCount: 通道数量
        :type ChannelCount: int
        :param _CreateAt: 创建时间
        :type CreateAt: str
        :param _UpdateAt: 修改时间
        :type UpdateAt: str
        """
        self._PlanId = None
        self._PlanName = None
        self._TemplateId = None
        self._Describe = None
        self._LifeCycle = None
        self._Status = None
        self._ChannelCount = None
        self._CreateAt = None
        self._UpdateAt = None

    @property
    def PlanId(self):
        r"""录像上云计划ID
        :rtype: str
        """
        return self._PlanId

    @PlanId.setter
    def PlanId(self, PlanId):
        self._PlanId = PlanId

    @property
    def PlanName(self):
        r"""录像上云计划名称
        :rtype: str
        """
        return self._PlanName

    @PlanName.setter
    def PlanName(self, PlanName):
        self._PlanName = PlanName

    @property
    def TemplateId(self):
        r"""录像上云模板ID
        :rtype: str
        """
        return self._TemplateId

    @TemplateId.setter
    def TemplateId(self, TemplateId):
        self._TemplateId = TemplateId

    @property
    def Describe(self):
        r"""录像上云计划描述
        :rtype: str
        """
        return self._Describe

    @Describe.setter
    def Describe(self, Describe):
        self._Describe = Describe

    @property
    def LifeCycle(self):
        r"""云文件生命周期
        :rtype: :class:`tencentcloud.iss.v20230517.models.LifeCycleData`
        """
        return self._LifeCycle

    @LifeCycle.setter
    def LifeCycle(self, LifeCycle):
        self._LifeCycle = LifeCycle

    @property
    def Status(self):
        r"""录像上云计划状态，1:正常使用中，0:删除中，无法使用
        :rtype: int
        """
        return self._Status

    @Status.setter
    def Status(self, Status):
        self._Status = Status

    @property
    def ChannelCount(self):
        r"""通道数量
        :rtype: int
        """
        return self._ChannelCount

    @ChannelCount.setter
    def ChannelCount(self, ChannelCount):
        self._ChannelCount = ChannelCount

    @property
    def CreateAt(self):
        r"""创建时间
        :rtype: str
        """
        return self._CreateAt

    @CreateAt.setter
    def CreateAt(self, CreateAt):
        self._CreateAt = CreateAt

    @property
    def UpdateAt(self):
        r"""修改时间
        :rtype: str
        """
        return self._UpdateAt

    @UpdateAt.setter
    def UpdateAt(self, UpdateAt):
        self._UpdateAt = UpdateAt


    def _deserialize(self, params):
        self._PlanId = params.get("PlanId")
        self._PlanName = params.get("PlanName")
        self._TemplateId = params.get("TemplateId")
        self._Describe = params.get("Describe")
        if params.get("LifeCycle") is not None:
            self._LifeCycle = LifeCycleData()
            self._LifeCycle._deserialize(params.get("LifeCycle"))
        self._Status = params.get("Status")
        self._ChannelCount = params.get("ChannelCount")
        self._CreateAt = params.get("CreateAt")
        self._UpdateAt = params.get("UpdateAt")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class AddRecordBackupPlanRequest(AbstractModel):
    r"""AddRecordBackupPlan请求参数结构体

    """

    def __init__(self):
        r"""
        :param _TemplateId: 录制模板ID（录像计划关联的模板ID，从查询录像上云模板列表接口ListRecordBackupTemplates中获取）
        :type TemplateId: str
        :param _PlanName: 录像计划名称（仅支持中文、英文、数字、_、-，长度不超过32个字符，计划名称全局唯一，不能为空，不能重复）
        :type PlanName: str
        :param _Describe: 录像计划描述（仅支持中文、英文、数字、_、-，长度不超过128个字符）
        :type Describe: str
        :param _LifeCycle: 生命周期（录像文件生命周期设置，管理文件冷、热存储的时间）
        :type LifeCycle: :class:`tencentcloud.iss.v20230517.models.LifeCycleData`
        :param _Channels: 通道及通道所属设备（添加录像的设备的通道信息，一次添加通道总数不超过5000个，包括组织目录下的通道数量）
        :type Channels: list of ChannelInfo
        :param _OrganizationId: 添加组织目录下所有设备通道（Json数组，可以为空，通道总数量不超过5000个（包括Channel字段的数量））
        :type OrganizationId: list of str
        """
        self._TemplateId = None
        self._PlanName = None
        self._Describe = None
        self._LifeCycle = None
        self._Channels = None
        self._OrganizationId = None

    @property
    def TemplateId(self):
        r"""录制模板ID（录像计划关联的模板ID，从查询录像上云模板列表接口ListRecordBackupTemplates中获取）
        :rtype: str
        """
        return self._TemplateId

    @TemplateId.setter
    def TemplateId(self, TemplateId):
        self._TemplateId = TemplateId

    @property
    def PlanName(self):
        r"""录像计划名称（仅支持中文、英文、数字、_、-，长度不超过32个字符，计划名称全局唯一，不能为空，不能重复）
        :rtype: str
        """
        return self._PlanName

    @PlanName.setter
    def PlanName(self, PlanName):
        self._PlanName = PlanName

    @property
    def Describe(self):
        r"""录像计划描述（仅支持中文、英文、数字、_、-，长度不超过128个字符）
        :rtype: str
        """
        return self._Describe

    @Describe.setter
    def Describe(self, Describe):
        self._Describe = Describe

    @property
    def LifeCycle(self):
        r"""生命周期（录像文件生命周期设置，管理文件冷、热存储的时间）
        :rtype: :class:`tencentcloud.iss.v20230517.models.LifeCycleData`
        """
        return self._LifeCycle

    @LifeCycle.setter
    def LifeCycle(self, LifeCycle):
        self._LifeCycle = LifeCycle

    @property
    def Channels(self):
        r"""通道及通道所属设备（添加录像的设备的通道信息，一次添加通道总数不超过5000个，包括组织目录下的通道数量）
        :rtype: list of ChannelInfo
        """
        return self._Channels

    @Channels.setter
    def Channels(self, Channels):
        self._Channels = Channels

    @property
    def OrganizationId(self):
        r"""添加组织目录下所有设备通道（Json数组，可以为空，通道总数量不超过5000个（包括Channel字段的数量））
        :rtype: list of str
        """
        return self._OrganizationId

    @OrganizationId.setter
    def OrganizationId(self, OrganizationId):
        self._OrganizationId = OrganizationId


    def _deserialize(self, params):
        self._TemplateId = params.get("TemplateId")
        self._PlanName = params.get("PlanName")
        self._Describe = params.get("Describe")
        if params.get("LifeCycle") is not None:
            self._LifeCycle = LifeCycleData()
            self._LifeCycle._deserialize(params.get("LifeCycle"))
        if params.get("Channels") is not None:
            self._Channels = []
            for item in params.get("Channels"):
                obj = ChannelInfo()
                obj._deserialize(item)
                self._Channels.append(obj)
        self._OrganizationId = params.get("OrganizationId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class AddRecordBackupPlanResponse(AbstractModel):
    r"""AddRecordBackupPlan返回参数结构体

    """

    def __init__(self):
        r"""
        :param _Data: 返回数据
        :type Data: :class:`tencentcloud.iss.v20230517.models.AddRecordBackupPlanData`
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._Data = None
        self._RequestId = None

    @property
    def Data(self):
        r"""返回数据
        :rtype: :class:`tencentcloud.iss.v20230517.models.AddRecordBackupPlanData`
        """
        return self._Data

    @Data.setter
    def Data(self, Data):
        self._Data = Data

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
        if params.get("Data") is not None:
            self._Data = AddRecordBackupPlanData()
            self._Data._deserialize(params.get("Data"))
        self._RequestId = params.get("RequestId")


class AddRecordBackupTemplateData(AbstractModel):
    r"""新增录像上云模板返回数据

    """

    def __init__(self):
        r"""
        :param _TemplateId: <p>模板ID</p>
        :type TemplateId: str
        :param _TemplateName: <p>模板名称</p>
        :type TemplateName: str
        :param _TimeSections: <p>上云时间段（按周进行设置，支持一天设置多个时间段，每个时间段不小于10分钟）</p>
        :type TimeSections: list of RecordTemplateTimeSections
        :param _DevTimeSections: <p>录像时间段（按周进行设置，支持一天设置多个时间段，每个时间段不小于10分钟）</p>
        :type DevTimeSections: list of RecordTemplateTimeSections
        :param _Scale: <p>上云倍速（支持1，2，4倍速）</p>
        :type Scale: int
        :param _CreateAt: <p>创建时间</p>
        :type CreateAt: str
        :param _UpdateAt: <p>更新时间</p>
        :type UpdateAt: str
        :param _DayOffset: <p>周期偏移量，默认1，表示拉取昨天的设备录像，0表示取去今天的设备录像，3表示拉取前天的设备录像</p><p>默认值：1</p>
        :type DayOffset: int
        """
        self._TemplateId = None
        self._TemplateName = None
        self._TimeSections = None
        self._DevTimeSections = None
        self._Scale = None
        self._CreateAt = None
        self._UpdateAt = None
        self._DayOffset = None

    @property
    def TemplateId(self):
        r"""<p>模板ID</p>
        :rtype: str
        """
        return self._TemplateId

    @TemplateId.setter
    def TemplateId(self, TemplateId):
        self._TemplateId = TemplateId

    @property
    def TemplateName(self):
        r"""<p>模板名称</p>
        :rtype: str
        """
        return self._TemplateName

    @TemplateName.setter
    def TemplateName(self, TemplateName):
        self._TemplateName = TemplateName

    @property
    def TimeSections(self):
        r"""<p>上云时间段（按周进行设置，支持一天设置多个时间段，每个时间段不小于10分钟）</p>
        :rtype: list of RecordTemplateTimeSections
        """
        return self._TimeSections

    @TimeSections.setter
    def TimeSections(self, TimeSections):
        self._TimeSections = TimeSections

    @property
    def DevTimeSections(self):
        r"""<p>录像时间段（按周进行设置，支持一天设置多个时间段，每个时间段不小于10分钟）</p>
        :rtype: list of RecordTemplateTimeSections
        """
        return self._DevTimeSections

    @DevTimeSections.setter
    def DevTimeSections(self, DevTimeSections):
        self._DevTimeSections = DevTimeSections

    @property
    def Scale(self):
        r"""<p>上云倍速（支持1，2，4倍速）</p>
        :rtype: int
        """
        return self._Scale

    @Scale.setter
    def Scale(self, Scale):
        self._Scale = Scale

    @property
    def CreateAt(self):
        r"""<p>创建时间</p>
        :rtype: str
        """
        return self._CreateAt

    @CreateAt.setter
    def CreateAt(self, CreateAt):
        self._CreateAt = CreateAt

    @property
    def UpdateAt(self):
        r"""<p>更新时间</p>
        :rtype: str
        """
        return self._UpdateAt

    @UpdateAt.setter
    def UpdateAt(self, UpdateAt):
        self._UpdateAt = UpdateAt

    @property
    def DayOffset(self):
        r"""<p>周期偏移量，默认1，表示拉取昨天的设备录像，0表示取去今天的设备录像，3表示拉取前天的设备录像</p><p>默认值：1</p>
        :rtype: int
        """
        return self._DayOffset

    @DayOffset.setter
    def DayOffset(self, DayOffset):
        self._DayOffset = DayOffset


    def _deserialize(self, params):
        self._TemplateId = params.get("TemplateId")
        self._TemplateName = params.get("TemplateName")
        if params.get("TimeSections") is not None:
            self._TimeSections = []
            for item in params.get("TimeSections"):
                obj = RecordTemplateTimeSections()
                obj._deserialize(item)
                self._TimeSections.append(obj)
        if params.get("DevTimeSections") is not None:
            self._DevTimeSections = []
            for item in params.get("DevTimeSections"):
                obj = RecordTemplateTimeSections()
                obj._deserialize(item)
                self._DevTimeSections.append(obj)
        self._Scale = params.get("Scale")
        self._CreateAt = params.get("CreateAt")
        self._UpdateAt = params.get("UpdateAt")
        self._DayOffset = params.get("DayOffset")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class AddRecordBackupTemplateRequest(AbstractModel):
    r"""AddRecordBackupTemplate请求参数结构体

    """

    def __init__(self):
        r"""
        :param _TemplateName: <p>模板名称（仅支持中文、英文、数字、_、-，长度不超过32个字符，模板名称全局唯一，不能为空，不能重复）</p>
        :type TemplateName: str
        :param _TimeSections: <p>上云时间段（按周进行设置，支持一天设置多个时间段，每个时间段不小于10分钟）</p>
        :type TimeSections: list of RecordTemplateTimeSections
        :param _DevTimeSections: <p>录像时间段（按周进行设置，支持一天设置多个时间段，每个时间段不小于10分钟）</p>
        :type DevTimeSections: list of RecordTemplateTimeSections
        :param _Scale: <p>上云倍速（支持1，2，4倍速）</p>
        :type Scale: int
        :param _DayOffset: <p>周期偏移量，默认1，表示拉取昨天的设备录像，0表示拉取今天的设备录像，3表示拉取前天的设备录像</p><p>取值范围：[0, 90]</p><p>默认值：1</p>
        :type DayOffset: int
        """
        self._TemplateName = None
        self._TimeSections = None
        self._DevTimeSections = None
        self._Scale = None
        self._DayOffset = None

    @property
    def TemplateName(self):
        r"""<p>模板名称（仅支持中文、英文、数字、_、-，长度不超过32个字符，模板名称全局唯一，不能为空，不能重复）</p>
        :rtype: str
        """
        return self._TemplateName

    @TemplateName.setter
    def TemplateName(self, TemplateName):
        self._TemplateName = TemplateName

    @property
    def TimeSections(self):
        r"""<p>上云时间段（按周进行设置，支持一天设置多个时间段，每个时间段不小于10分钟）</p>
        :rtype: list of RecordTemplateTimeSections
        """
        return self._TimeSections

    @TimeSections.setter
    def TimeSections(self, TimeSections):
        self._TimeSections = TimeSections

    @property
    def DevTimeSections(self):
        r"""<p>录像时间段（按周进行设置，支持一天设置多个时间段，每个时间段不小于10分钟）</p>
        :rtype: list of RecordTemplateTimeSections
        """
        return self._DevTimeSections

    @DevTimeSections.setter
    def DevTimeSections(self, DevTimeSections):
        self._DevTimeSections = DevTimeSections

    @property
    def Scale(self):
        r"""<p>上云倍速（支持1，2，4倍速）</p>
        :rtype: int
        """
        return self._Scale

    @Scale.setter
    def Scale(self, Scale):
        self._Scale = Scale

    @property
    def DayOffset(self):
        r"""<p>周期偏移量，默认1，表示拉取昨天的设备录像，0表示拉取今天的设备录像，3表示拉取前天的设备录像</p><p>取值范围：[0, 90]</p><p>默认值：1</p>
        :rtype: int
        """
        return self._DayOffset

    @DayOffset.setter
    def DayOffset(self, DayOffset):
        self._DayOffset = DayOffset


    def _deserialize(self, params):
        self._TemplateName = params.get("TemplateName")
        if params.get("TimeSections") is not None:
            self._TimeSections = []
            for item in params.get("TimeSections"):
                obj = RecordTemplateTimeSections()
                obj._deserialize(item)
                self._TimeSections.append(obj)
        if params.get("DevTimeSections") is not None:
            self._DevTimeSections = []
            for item in params.get("DevTimeSections"):
                obj = RecordTemplateTimeSections()
                obj._deserialize(item)
                self._DevTimeSections.append(obj)
        self._Scale = params.get("Scale")
        self._DayOffset = params.get("DayOffset")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class AddRecordBackupTemplateResponse(AbstractModel):
    r"""AddRecordBackupTemplate返回参数结构体

    """

    def __init__(self):
        r"""
        :param _Data: <p>返回数据</p>
        :type Data: :class:`tencentcloud.iss.v20230517.models.AddRecordBackupTemplateData`
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._Data = None
        self._RequestId = None

    @property
    def Data(self):
        r"""<p>返回数据</p>
        :rtype: :class:`tencentcloud.iss.v20230517.models.AddRecordBackupTemplateData`
        """
        return self._Data

    @Data.setter
    def Data(self, Data):
        self._Data = Data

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
        if params.get("Data") is not None:
            self._Data = AddRecordBackupTemplateData()
            self._Data._deserialize(params.get("Data"))
        self._RequestId = params.get("RequestId")


class AddRecordPlanRequest(AbstractModel):
    r"""AddRecordPlan请求参数结构体

    """

    def __init__(self):
        r"""
        :param _PlanName: 实时上云计划名称，仅支持中文、英文、数字、_、-，长度不超过32个字符，计划名称全局唯一，不能为空，不能重复
        :type PlanName: str
        :param _TemplateId: 实时上云模板ID
        :type TemplateId: str
        :param _LifeCycle: 生命周期
        :type LifeCycle: :class:`tencentcloud.iss.v20230517.models.LifeCycleData`
        :param _Describe: 上云计划描述，仅支持中文、英文、数字、_、-，长度不超过128个字符 
        :type Describe: str
        :param _StreamType: 码流类型，default:不指定码流类型，以设备默认推送类型为主， main:主码流，sub:子码流，其他根据设备能力集自定义，不填按默认类型处理，长度不能超过32个字节
        :type StreamType: str
        :param _Channels: 添加录像的设备的通道信息，一次添加通道总数不超过5000个，包括组织目录下的通道数量
        :type Channels: list of ChannelInfo
        :param _OrganizationId: 添加组织目录下所有设备通道，Json数组，可以为空，通道总数量不超过5000个（包括Channel字段的数量）
        :type OrganizationId: list of str
        :param _RepairMode: 录像补录模式（0:不启用，1:启用），无该字段，默认不启用
        :type RepairMode: int
        """
        self._PlanName = None
        self._TemplateId = None
        self._LifeCycle = None
        self._Describe = None
        self._StreamType = None
        self._Channels = None
        self._OrganizationId = None
        self._RepairMode = None

    @property
    def PlanName(self):
        r"""实时上云计划名称，仅支持中文、英文、数字、_、-，长度不超过32个字符，计划名称全局唯一，不能为空，不能重复
        :rtype: str
        """
        return self._PlanName

    @PlanName.setter
    def PlanName(self, PlanName):
        self._PlanName = PlanName

    @property
    def TemplateId(self):
        r"""实时上云模板ID
        :rtype: str
        """
        return self._TemplateId

    @TemplateId.setter
    def TemplateId(self, TemplateId):
        self._TemplateId = TemplateId

    @property
    def LifeCycle(self):
        r"""生命周期
        :rtype: :class:`tencentcloud.iss.v20230517.models.LifeCycleData`
        """
        return self._LifeCycle

    @LifeCycle.setter
    def LifeCycle(self, LifeCycle):
        self._LifeCycle = LifeCycle

    @property
    def Describe(self):
        r"""上云计划描述，仅支持中文、英文、数字、_、-，长度不超过128个字符 
        :rtype: str
        """
        return self._Describe

    @Describe.setter
    def Describe(self, Describe):
        self._Describe = Describe

    @property
    def StreamType(self):
        r"""码流类型，default:不指定码流类型，以设备默认推送类型为主， main:主码流，sub:子码流，其他根据设备能力集自定义，不填按默认类型处理，长度不能超过32个字节
        :rtype: str
        """
        return self._StreamType

    @StreamType.setter
    def StreamType(self, StreamType):
        self._StreamType = StreamType

    @property
    def Channels(self):
        r"""添加录像的设备的通道信息，一次添加通道总数不超过5000个，包括组织目录下的通道数量
        :rtype: list of ChannelInfo
        """
        return self._Channels

    @Channels.setter
    def Channels(self, Channels):
        self._Channels = Channels

    @property
    def OrganizationId(self):
        r"""添加组织目录下所有设备通道，Json数组，可以为空，通道总数量不超过5000个（包括Channel字段的数量）
        :rtype: list of str
        """
        return self._OrganizationId

    @OrganizationId.setter
    def OrganizationId(self, OrganizationId):
        self._OrganizationId = OrganizationId

    @property
    def RepairMode(self):
        r"""录像补录模式（0:不启用，1:启用），无该字段，默认不启用
        :rtype: int
        """
        return self._RepairMode

    @RepairMode.setter
    def RepairMode(self, RepairMode):
        self._RepairMode = RepairMode


    def _deserialize(self, params):
        self._PlanName = params.get("PlanName")
        self._TemplateId = params.get("TemplateId")
        if params.get("LifeCycle") is not None:
            self._LifeCycle = LifeCycleData()
            self._LifeCycle._deserialize(params.get("LifeCycle"))
        self._Describe = params.get("Describe")
        self._StreamType = params.get("StreamType")
        if params.get("Channels") is not None:
            self._Channels = []
            for item in params.get("Channels"):
                obj = ChannelInfo()
                obj._deserialize(item)
                self._Channels.append(obj)
        self._OrganizationId = params.get("OrganizationId")
        self._RepairMode = params.get("RepairMode")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class AddRecordPlanResponse(AbstractModel):
    r"""AddRecordPlan返回参数结构体

    """

    def __init__(self):
        r"""
        :param _Data: 返回结果
        :type Data: :class:`tencentcloud.iss.v20230517.models.RecordPlanOptData`
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._Data = None
        self._RequestId = None

    @property
    def Data(self):
        r"""返回结果
        :rtype: :class:`tencentcloud.iss.v20230517.models.RecordPlanOptData`
        """
        return self._Data

    @Data.setter
    def Data(self, Data):
        self._Data = Data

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
        if params.get("Data") is not None:
            self._Data = RecordPlanOptData()
            self._Data._deserialize(params.get("Data"))
        self._RequestId = params.get("RequestId")


class AddRecordRetrieveTaskData(AbstractModel):
    r"""查询取回任务详情返回数据

    """

    def __init__(self):
        r"""
        :param _TaskId: 任务ID
        :type TaskId: str
        :param _TaskName: 任务名称
        :type TaskName: str
        :param _StartTime: 取回录像的开始时间
        :type StartTime: int
        :param _EndTime: 取回录像的结束时间
        :type EndTime: int
        :param _Mode: 取回模式，1:极速模式，其他暂不支持
        :type Mode: int
        :param _Expiration: 副本有效期
        :type Expiration: int
        :param _Status: 任务状态，0:已取回，1:取回中，2:待取回
        :type Status: int
        :param _Capacity: 取回容量，单位MB
        :type Capacity: float
        :param _Describe: 任务描述
        :type Describe: str
        """
        self._TaskId = None
        self._TaskName = None
        self._StartTime = None
        self._EndTime = None
        self._Mode = None
        self._Expiration = None
        self._Status = None
        self._Capacity = None
        self._Describe = None

    @property
    def TaskId(self):
        r"""任务ID
        :rtype: str
        """
        return self._TaskId

    @TaskId.setter
    def TaskId(self, TaskId):
        self._TaskId = TaskId

    @property
    def TaskName(self):
        r"""任务名称
        :rtype: str
        """
        return self._TaskName

    @TaskName.setter
    def TaskName(self, TaskName):
        self._TaskName = TaskName

    @property
    def StartTime(self):
        r"""取回录像的开始时间
        :rtype: int
        """
        return self._StartTime

    @StartTime.setter
    def StartTime(self, StartTime):
        self._StartTime = StartTime

    @property
    def EndTime(self):
        r"""取回录像的结束时间
        :rtype: int
        """
        return self._EndTime

    @EndTime.setter
    def EndTime(self, EndTime):
        self._EndTime = EndTime

    @property
    def Mode(self):
        r"""取回模式，1:极速模式，其他暂不支持
        :rtype: int
        """
        return self._Mode

    @Mode.setter
    def Mode(self, Mode):
        self._Mode = Mode

    @property
    def Expiration(self):
        r"""副本有效期
        :rtype: int
        """
        return self._Expiration

    @Expiration.setter
    def Expiration(self, Expiration):
        self._Expiration = Expiration

    @property
    def Status(self):
        r"""任务状态，0:已取回，1:取回中，2:待取回
        :rtype: int
        """
        return self._Status

    @Status.setter
    def Status(self, Status):
        self._Status = Status

    @property
    def Capacity(self):
        r"""取回容量，单位MB
        :rtype: float
        """
        return self._Capacity

    @Capacity.setter
    def Capacity(self, Capacity):
        self._Capacity = Capacity

    @property
    def Describe(self):
        r"""任务描述
        :rtype: str
        """
        return self._Describe

    @Describe.setter
    def Describe(self, Describe):
        self._Describe = Describe


    def _deserialize(self, params):
        self._TaskId = params.get("TaskId")
        self._TaskName = params.get("TaskName")
        self._StartTime = params.get("StartTime")
        self._EndTime = params.get("EndTime")
        self._Mode = params.get("Mode")
        self._Expiration = params.get("Expiration")
        self._Status = params.get("Status")
        self._Capacity = params.get("Capacity")
        self._Describe = params.get("Describe")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class AddRecordRetrieveTaskRequest(AbstractModel):
    r"""AddRecordRetrieveTask请求参数结构体

    """

    def __init__(self):
        r"""
        :param _TaskName: 任务名称，仅支持中文、英文、数字、_、-，长度不超过32个字符，名称全局唯一，不能为空，不能重复
        :type TaskName: str
        :param _StartTime: 取回录像的开始时间，UTC秒数，例如：1662114146，开始和结束时间段最长为一天，且不能跨天
        :type StartTime: int
        :param _EndTime: 取回录像的结束时间，UTC秒数，例如：1662114146，开始和结束时间段最长为一天，且不能跨天
        :type EndTime: int
        :param _Mode: 取回模式， 1:极速模式，其他暂不支持
        :type Mode: int
        :param _Expiration: 取回录像副本有效期，最小为1天，最大为365天
        :type Expiration: int
        :param _Channels: 设备通道，一个任务最多32个设备通道
        :type Channels: list of ChannelInfo
        :param _Describe: 取回任务描述
        :type Describe: str
        """
        self._TaskName = None
        self._StartTime = None
        self._EndTime = None
        self._Mode = None
        self._Expiration = None
        self._Channels = None
        self._Describe = None

    @property
    def TaskName(self):
        r"""任务名称，仅支持中文、英文、数字、_、-，长度不超过32个字符，名称全局唯一，不能为空，不能重复
        :rtype: str
        """
        return self._TaskName

    @TaskName.setter
    def TaskName(self, TaskName):
        self._TaskName = TaskName

    @property
    def StartTime(self):
        r"""取回录像的开始时间，UTC秒数，例如：1662114146，开始和结束时间段最长为一天，且不能跨天
        :rtype: int
        """
        return self._StartTime

    @StartTime.setter
    def StartTime(self, StartTime):
        self._StartTime = StartTime

    @property
    def EndTime(self):
        r"""取回录像的结束时间，UTC秒数，例如：1662114146，开始和结束时间段最长为一天，且不能跨天
        :rtype: int
        """
        return self._EndTime

    @EndTime.setter
    def EndTime(self, EndTime):
        self._EndTime = EndTime

    @property
    def Mode(self):
        r"""取回模式， 1:极速模式，其他暂不支持
        :rtype: int
        """
        return self._Mode

    @Mode.setter
    def Mode(self, Mode):
        self._Mode = Mode

    @property
    def Expiration(self):
        r"""取回录像副本有效期，最小为1天，最大为365天
        :rtype: int
        """
        return self._Expiration

    @Expiration.setter
    def Expiration(self, Expiration):
        self._Expiration = Expiration

    @property
    def Channels(self):
        r"""设备通道，一个任务最多32个设备通道
        :rtype: list of ChannelInfo
        """
        return self._Channels

    @Channels.setter
    def Channels(self, Channels):
        self._Channels = Channels

    @property
    def Describe(self):
        r"""取回任务描述
        :rtype: str
        """
        return self._Describe

    @Describe.setter
    def Describe(self, Describe):
        self._Describe = Describe


    def _deserialize(self, params):
        self._TaskName = params.get("TaskName")
        self._StartTime = params.get("StartTime")
        self._EndTime = params.get("EndTime")
        self._Mode = params.get("Mode")
        self._Expiration = params.get("Expiration")
        if params.get("Channels") is not None:
            self._Channels = []
            for item in params.get("Channels"):
                obj = ChannelInfo()
                obj._deserialize(item)
                self._Channels.append(obj)
        self._Describe = params.get("Describe")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class AddRecordRetrieveTaskResponse(AbstractModel):
    r"""AddRecordRetrieveTask返回参数结构体

    """

    def __init__(self):
        r"""
        :param _Data: 返回结果
        :type Data: :class:`tencentcloud.iss.v20230517.models.AddRecordRetrieveTaskData`
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._Data = None
        self._RequestId = None

    @property
    def Data(self):
        r"""返回结果
        :rtype: :class:`tencentcloud.iss.v20230517.models.AddRecordRetrieveTaskData`
        """
        return self._Data

    @Data.setter
    def Data(self, Data):
        self._Data = Data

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
        if params.get("Data") is not None:
            self._Data = AddRecordRetrieveTaskData()
            self._Data._deserialize(params.get("Data"))
        self._RequestId = params.get("RequestId")


class AddRecordTemplateRequest(AbstractModel):
    r"""AddRecordTemplate请求参数结构体

    """

    def __init__(self):
        r"""
        :param _TemplateName: 模板名称， 仅支持中文、英文、数字、_、-，长度不超过32个字符，模板名称全局唯一，不能为空，不能重复
        :type TemplateName: str
        :param _TimeSections: 上云时间段，按周进行设置，支持一天设置多个时间段，每个时间段不小于10分钟
        :type TimeSections: list of RecordTemplateTimeSections
        """
        self._TemplateName = None
        self._TimeSections = None

    @property
    def TemplateName(self):
        r"""模板名称， 仅支持中文、英文、数字、_、-，长度不超过32个字符，模板名称全局唯一，不能为空，不能重复
        :rtype: str
        """
        return self._TemplateName

    @TemplateName.setter
    def TemplateName(self, TemplateName):
        self._TemplateName = TemplateName

    @property
    def TimeSections(self):
        r"""上云时间段，按周进行设置，支持一天设置多个时间段，每个时间段不小于10分钟
        :rtype: list of RecordTemplateTimeSections
        """
        return self._TimeSections

    @TimeSections.setter
    def TimeSections(self, TimeSections):
        self._TimeSections = TimeSections


    def _deserialize(self, params):
        self._TemplateName = params.get("TemplateName")
        if params.get("TimeSections") is not None:
            self._TimeSections = []
            for item in params.get("TimeSections"):
                obj = RecordTemplateTimeSections()
                obj._deserialize(item)
                self._TimeSections.append(obj)
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class AddRecordTemplateResponse(AbstractModel):
    r"""AddRecordTemplate返回参数结构体

    """

    def __init__(self):
        r"""
        :param _Data: 返回结果
        :type Data: :class:`tencentcloud.iss.v20230517.models.RecordTemplateInfo`
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._Data = None
        self._RequestId = None

    @property
    def Data(self):
        r"""返回结果
        :rtype: :class:`tencentcloud.iss.v20230517.models.RecordTemplateInfo`
        """
        return self._Data

    @Data.setter
    def Data(self, Data):
        self._Data = Data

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
        if params.get("Data") is not None:
            self._Data = RecordTemplateInfo()
            self._Data._deserialize(params.get("Data"))
        self._RequestId = params.get("RequestId")


class AddStreamAuthData(AbstractModel):
    r"""设置推拉流鉴权返回数据结构

    """

    def __init__(self):
        r"""
        :param _Id: <p>鉴权配置ID（uuid）</p>
        :type Id: str
        :param _PullState: <p>是否开播放鉴权（1:开启,0:关闭）</p>
        :type PullState: int
        :param _PullSecret: <p>播放密钥（仅支持字母数字，长度0-10位）</p>
        :type PullSecret: str
        :param _PullExpired: <p>播放过期时间（单位：分钟）</p>
        :type PullExpired: int
        :param _PushState: <p>是否开启推流鉴权（1:开启,0:关闭）</p>
        :type PushState: int
        :param _PushSecret: <p>推流密钥（仅支持字母数字，长度0-10位）</p>
        :type PushSecret: str
        :param _PushExpired: <p>推流过期时间（单位：分钟）</p>
        :type PushExpired: int
        :param _AppId: <p>用户ID</p>
        :type AppId: int
        :param _ExcludePushDomainIds: <p>不生效推流鉴权的域名 ID 列表</p>
        :type ExcludePushDomainIds: list of str
        """
        self._Id = None
        self._PullState = None
        self._PullSecret = None
        self._PullExpired = None
        self._PushState = None
        self._PushSecret = None
        self._PushExpired = None
        self._AppId = None
        self._ExcludePushDomainIds = None

    @property
    def Id(self):
        r"""<p>鉴权配置ID（uuid）</p>
        :rtype: str
        """
        return self._Id

    @Id.setter
    def Id(self, Id):
        self._Id = Id

    @property
    def PullState(self):
        r"""<p>是否开播放鉴权（1:开启,0:关闭）</p>
        :rtype: int
        """
        return self._PullState

    @PullState.setter
    def PullState(self, PullState):
        self._PullState = PullState

    @property
    def PullSecret(self):
        r"""<p>播放密钥（仅支持字母数字，长度0-10位）</p>
        :rtype: str
        """
        return self._PullSecret

    @PullSecret.setter
    def PullSecret(self, PullSecret):
        self._PullSecret = PullSecret

    @property
    def PullExpired(self):
        r"""<p>播放过期时间（单位：分钟）</p>
        :rtype: int
        """
        return self._PullExpired

    @PullExpired.setter
    def PullExpired(self, PullExpired):
        self._PullExpired = PullExpired

    @property
    def PushState(self):
        r"""<p>是否开启推流鉴权（1:开启,0:关闭）</p>
        :rtype: int
        """
        return self._PushState

    @PushState.setter
    def PushState(self, PushState):
        self._PushState = PushState

    @property
    def PushSecret(self):
        r"""<p>推流密钥（仅支持字母数字，长度0-10位）</p>
        :rtype: str
        """
        return self._PushSecret

    @PushSecret.setter
    def PushSecret(self, PushSecret):
        self._PushSecret = PushSecret

    @property
    def PushExpired(self):
        r"""<p>推流过期时间（单位：分钟）</p>
        :rtype: int
        """
        return self._PushExpired

    @PushExpired.setter
    def PushExpired(self, PushExpired):
        self._PushExpired = PushExpired

    @property
    def AppId(self):
        r"""<p>用户ID</p>
        :rtype: int
        """
        return self._AppId

    @AppId.setter
    def AppId(self, AppId):
        self._AppId = AppId

    @property
    def ExcludePushDomainIds(self):
        r"""<p>不生效推流鉴权的域名 ID 列表</p>
        :rtype: list of str
        """
        return self._ExcludePushDomainIds

    @ExcludePushDomainIds.setter
    def ExcludePushDomainIds(self, ExcludePushDomainIds):
        self._ExcludePushDomainIds = ExcludePushDomainIds


    def _deserialize(self, params):
        self._Id = params.get("Id")
        self._PullState = params.get("PullState")
        self._PullSecret = params.get("PullSecret")
        self._PullExpired = params.get("PullExpired")
        self._PushState = params.get("PushState")
        self._PushSecret = params.get("PushSecret")
        self._PushExpired = params.get("PushExpired")
        self._AppId = params.get("AppId")
        self._ExcludePushDomainIds = params.get("ExcludePushDomainIds")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class AddStreamAuthRequest(AbstractModel):
    r"""AddStreamAuth请求参数结构体

    """

    def __init__(self):
        r"""
        :param _Id: <p>鉴权配置ID（uuid）</p>
        :type Id: str
        :param _PullState: <p>是否开播放鉴权（1:开启,0:关闭）</p>
        :type PullState: int
        :param _PullSecret: <p>播放密钥（仅支持字母数字，长度0-10位）</p>
        :type PullSecret: str
        :param _PullExpired: <p>播放过期时间（单位：分钟）</p>
        :type PullExpired: int
        :param _PushState: <p>是否开启推流鉴权（1:开启,0:关闭）</p>
        :type PushState: int
        :param _PushSecret: <p>推流密钥（仅支持字母数字，长度0-10位）</p>
        :type PushSecret: str
        :param _PushExpired: <p>推流过期时间（单位：分钟）</p>
        :type PushExpired: int
        :param _ExcludePushDomainIds: <p>不生效推流鉴权的域名 ID 列表</p>
        :type ExcludePushDomainIds: list of str
        """
        self._Id = None
        self._PullState = None
        self._PullSecret = None
        self._PullExpired = None
        self._PushState = None
        self._PushSecret = None
        self._PushExpired = None
        self._ExcludePushDomainIds = None

    @property
    def Id(self):
        r"""<p>鉴权配置ID（uuid）</p>
        :rtype: str
        """
        return self._Id

    @Id.setter
    def Id(self, Id):
        self._Id = Id

    @property
    def PullState(self):
        r"""<p>是否开播放鉴权（1:开启,0:关闭）</p>
        :rtype: int
        """
        return self._PullState

    @PullState.setter
    def PullState(self, PullState):
        self._PullState = PullState

    @property
    def PullSecret(self):
        r"""<p>播放密钥（仅支持字母数字，长度0-10位）</p>
        :rtype: str
        """
        return self._PullSecret

    @PullSecret.setter
    def PullSecret(self, PullSecret):
        self._PullSecret = PullSecret

    @property
    def PullExpired(self):
        r"""<p>播放过期时间（单位：分钟）</p>
        :rtype: int
        """
        return self._PullExpired

    @PullExpired.setter
    def PullExpired(self, PullExpired):
        self._PullExpired = PullExpired

    @property
    def PushState(self):
        r"""<p>是否开启推流鉴权（1:开启,0:关闭）</p>
        :rtype: int
        """
        return self._PushState

    @PushState.setter
    def PushState(self, PushState):
        self._PushState = PushState

    @property
    def PushSecret(self):
        r"""<p>推流密钥（仅支持字母数字，长度0-10位）</p>
        :rtype: str
        """
        return self._PushSecret

    @PushSecret.setter
    def PushSecret(self, PushSecret):
        self._PushSecret = PushSecret

    @property
    def PushExpired(self):
        r"""<p>推流过期时间（单位：分钟）</p>
        :rtype: int
        """
        return self._PushExpired

    @PushExpired.setter
    def PushExpired(self, PushExpired):
        self._PushExpired = PushExpired

    @property
    def ExcludePushDomainIds(self):
        r"""<p>不生效推流鉴权的域名 ID 列表</p>
        :rtype: list of str
        """
        return self._ExcludePushDomainIds

    @ExcludePushDomainIds.setter
    def ExcludePushDomainIds(self, ExcludePushDomainIds):
        self._ExcludePushDomainIds = ExcludePushDomainIds


    def _deserialize(self, params):
        self._Id = params.get("Id")
        self._PullState = params.get("PullState")
        self._PullSecret = params.get("PullSecret")
        self._PullExpired = params.get("PullExpired")
        self._PushState = params.get("PushState")
        self._PushSecret = params.get("PushSecret")
        self._PushExpired = params.get("PushExpired")
        self._ExcludePushDomainIds = params.get("ExcludePushDomainIds")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class AddStreamAuthResponse(AbstractModel):
    r"""AddStreamAuth返回参数结构体

    """

    def __init__(self):
        r"""
        :param _Data: <p>设置推拉流鉴权返回数据</p>
        :type Data: :class:`tencentcloud.iss.v20230517.models.AddStreamAuthData`
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._Data = None
        self._RequestId = None

    @property
    def Data(self):
        r"""<p>设置推拉流鉴权返回数据</p>
        :rtype: :class:`tencentcloud.iss.v20230517.models.AddStreamAuthData`
        """
        return self._Data

    @Data.setter
    def Data(self, Data):
        self._Data = Data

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
        if params.get("Data") is not None:
            self._Data = AddStreamAuthData()
            self._Data._deserialize(params.get("Data"))
        self._RequestId = params.get("RequestId")


class AddUserDeviceRequest(AbstractModel):
    r"""AddUserDevice请求参数结构体

    """

    def __init__(self):
        r"""
        :param _Name: <p>设备名称，仅支持中文、英文、数字、空格、中英文括号、_、-, 长度不超过128位；（设备名称无需全局唯一，可以重复）</p>
        :type Name: str
        :param _AccessProtocol: <p>设备接入协议（1:RTMP,2:GB,6:ISUP）</p><p>枚举值：</p><ul><li>1： RTMP</li><li>2： GB</li><li>6： ISUP</li></ul><p>默认值：2</p>
        :type AccessProtocol: int
        :param _Type: <p>设备类型，1:IPC,2:NVR；（若设备接入协议选择RTMP，则设备类型只能选择IPC）</p><p>枚举值：</p><ul><li>1： IPC</li><li>2： NVR</li></ul>
        :type Type: int
        :param _OrganizationId: <p>设备所属组织ID，从查询组织接口DescribeOrganization中获取</p>
        :type OrganizationId: str
        :param _ClusterId: <p>设备接入服务节点ID（从查询设备可用服务节点接口DescribeRegionDomain中获取的Value字段）</p>
        :type ClusterId: str
        :param _TransportProtocol: <p>设备流传输协议，1:UDP,2:TCP；(国标设备有效，不填写则默认UDP协议)</p>
        :type TransportProtocol: int
        :param _Password: <p>设备密码（国标设备必填，长度为1-64个字符）</p>
        :type Password: str
        :param _Description: <p>设备描述，长度不超过128个字符</p>
        :type Description: str
        :param _GatewayId: <p>设备接入网关ID（已不再使用，保留用于兼容，可忽略）</p>
        :type GatewayId: str
        :param _ProtocolType: <p>网关接入协议类型（已不再使用，保留用于兼容，可忽略）</p>
        :type ProtocolType: int
        :param _Ip: <p>设备接入IP（已不再使用，保留用于兼容，可忽略）</p>
        :type Ip: str
        :param _Port: <p>设备端口（已不再使用，保留用于兼容，可忽略）</p><p>取值范围：[1, 65535]</p><p>单位： 端口</p>
        :type Port: int
        :param _Username: <p>设备用户名（已不再使用，保留用于兼容，可忽略）</p>
        :type Username: str
        :param _SNCode: <p>设备 SN（已不再使用，保留用于兼容，可忽略）</p>
        :type SNCode: str
        :param _AppName: <p>RTMP推流地址自定义AppName（仅RTMP需要，支持英文、数字、_、-、.、长度不超过64位）</p>
        :type AppName: str
        :param _StreamName: <p>RTMP推流地址自定义StreamName（仅RTMP需要，支持英文、数字、_、-、.、长度不超过64位）</p>
        :type StreamName: str
        """
        self._Name = None
        self._AccessProtocol = None
        self._Type = None
        self._OrganizationId = None
        self._ClusterId = None
        self._TransportProtocol = None
        self._Password = None
        self._Description = None
        self._GatewayId = None
        self._ProtocolType = None
        self._Ip = None
        self._Port = None
        self._Username = None
        self._SNCode = None
        self._AppName = None
        self._StreamName = None

    @property
    def Name(self):
        r"""<p>设备名称，仅支持中文、英文、数字、空格、中英文括号、_、-, 长度不超过128位；（设备名称无需全局唯一，可以重复）</p>
        :rtype: str
        """
        return self._Name

    @Name.setter
    def Name(self, Name):
        self._Name = Name

    @property
    def AccessProtocol(self):
        r"""<p>设备接入协议（1:RTMP,2:GB,6:ISUP）</p><p>枚举值：</p><ul><li>1： RTMP</li><li>2： GB</li><li>6： ISUP</li></ul><p>默认值：2</p>
        :rtype: int
        """
        return self._AccessProtocol

    @AccessProtocol.setter
    def AccessProtocol(self, AccessProtocol):
        self._AccessProtocol = AccessProtocol

    @property
    def Type(self):
        r"""<p>设备类型，1:IPC,2:NVR；（若设备接入协议选择RTMP，则设备类型只能选择IPC）</p><p>枚举值：</p><ul><li>1： IPC</li><li>2： NVR</li></ul>
        :rtype: int
        """
        return self._Type

    @Type.setter
    def Type(self, Type):
        self._Type = Type

    @property
    def OrganizationId(self):
        r"""<p>设备所属组织ID，从查询组织接口DescribeOrganization中获取</p>
        :rtype: str
        """
        return self._OrganizationId

    @OrganizationId.setter
    def OrganizationId(self, OrganizationId):
        self._OrganizationId = OrganizationId

    @property
    def ClusterId(self):
        r"""<p>设备接入服务节点ID（从查询设备可用服务节点接口DescribeRegionDomain中获取的Value字段）</p>
        :rtype: str
        """
        return self._ClusterId

    @ClusterId.setter
    def ClusterId(self, ClusterId):
        self._ClusterId = ClusterId

    @property
    def TransportProtocol(self):
        r"""<p>设备流传输协议，1:UDP,2:TCP；(国标设备有效，不填写则默认UDP协议)</p>
        :rtype: int
        """
        return self._TransportProtocol

    @TransportProtocol.setter
    def TransportProtocol(self, TransportProtocol):
        self._TransportProtocol = TransportProtocol

    @property
    def Password(self):
        r"""<p>设备密码（国标设备必填，长度为1-64个字符）</p>
        :rtype: str
        """
        return self._Password

    @Password.setter
    def Password(self, Password):
        self._Password = Password

    @property
    def Description(self):
        r"""<p>设备描述，长度不超过128个字符</p>
        :rtype: str
        """
        return self._Description

    @Description.setter
    def Description(self, Description):
        self._Description = Description

    @property
    def GatewayId(self):
        r"""<p>设备接入网关ID（已不再使用，保留用于兼容，可忽略）</p>
        :rtype: str
        """
        return self._GatewayId

    @GatewayId.setter
    def GatewayId(self, GatewayId):
        self._GatewayId = GatewayId

    @property
    def ProtocolType(self):
        r"""<p>网关接入协议类型（已不再使用，保留用于兼容，可忽略）</p>
        :rtype: int
        """
        return self._ProtocolType

    @ProtocolType.setter
    def ProtocolType(self, ProtocolType):
        self._ProtocolType = ProtocolType

    @property
    def Ip(self):
        r"""<p>设备接入IP（已不再使用，保留用于兼容，可忽略）</p>
        :rtype: str
        """
        return self._Ip

    @Ip.setter
    def Ip(self, Ip):
        self._Ip = Ip

    @property
    def Port(self):
        r"""<p>设备端口（已不再使用，保留用于兼容，可忽略）</p><p>取值范围：[1, 65535]</p><p>单位： 端口</p>
        :rtype: int
        """
        return self._Port

    @Port.setter
    def Port(self, Port):
        self._Port = Port

    @property
    def Username(self):
        r"""<p>设备用户名（已不再使用，保留用于兼容，可忽略）</p>
        :rtype: str
        """
        return self._Username

    @Username.setter
    def Username(self, Username):
        self._Username = Username

    @property
    def SNCode(self):
        r"""<p>设备 SN（已不再使用，保留用于兼容，可忽略）</p>
        :rtype: str
        """
        return self._SNCode

    @SNCode.setter
    def SNCode(self, SNCode):
        self._SNCode = SNCode

    @property
    def AppName(self):
        r"""<p>RTMP推流地址自定义AppName（仅RTMP需要，支持英文、数字、_、-、.、长度不超过64位）</p>
        :rtype: str
        """
        return self._AppName

    @AppName.setter
    def AppName(self, AppName):
        self._AppName = AppName

    @property
    def StreamName(self):
        r"""<p>RTMP推流地址自定义StreamName（仅RTMP需要，支持英文、数字、_、-、.、长度不超过64位）</p>
        :rtype: str
        """
        return self._StreamName

    @StreamName.setter
    def StreamName(self, StreamName):
        self._StreamName = StreamName


    def _deserialize(self, params):
        self._Name = params.get("Name")
        self._AccessProtocol = params.get("AccessProtocol")
        self._Type = params.get("Type")
        self._OrganizationId = params.get("OrganizationId")
        self._ClusterId = params.get("ClusterId")
        self._TransportProtocol = params.get("TransportProtocol")
        self._Password = params.get("Password")
        self._Description = params.get("Description")
        self._GatewayId = params.get("GatewayId")
        self._ProtocolType = params.get("ProtocolType")
        self._Ip = params.get("Ip")
        self._Port = params.get("Port")
        self._Username = params.get("Username")
        self._SNCode = params.get("SNCode")
        self._AppName = params.get("AppName")
        self._StreamName = params.get("StreamName")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class AddUserDeviceResponse(AbstractModel):
    r"""AddUserDevice返回参数结构体

    """

    def __init__(self):
        r"""
        :param _Data: <p>增加设备返回数据</p>
        :type Data: :class:`tencentcloud.iss.v20230517.models.AddDeviceData`
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._Data = None
        self._RequestId = None

    @property
    def Data(self):
        r"""<p>增加设备返回数据</p>
        :rtype: :class:`tencentcloud.iss.v20230517.models.AddDeviceData`
        """
        return self._Data

    @Data.setter
    def Data(self, Data):
        self._Data = Data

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
        if params.get("Data") is not None:
            self._Data = AddDeviceData()
            self._Data._deserialize(params.get("Data"))
        self._RequestId = params.get("RequestId")


class BatchAddVideoSnapshotConfigChannelRequest(AbstractModel):
    r"""BatchAddVideoSnapshotConfigChannel请求参数结构体

    """

    def __init__(self):
        r"""
        :param _ConfigId: <p>截图配置Id</p>
        :type ConfigId: str
        :param _Channels: <p>通道Id列表</p>
        :type Channels: list of str
        """
        self._ConfigId = None
        self._Channels = None

    @property
    def ConfigId(self):
        r"""<p>截图配置Id</p>
        :rtype: str
        """
        return self._ConfigId

    @ConfigId.setter
    def ConfigId(self, ConfigId):
        self._ConfigId = ConfigId

    @property
    def Channels(self):
        r"""<p>通道Id列表</p>
        :rtype: list of str
        """
        return self._Channels

    @Channels.setter
    def Channels(self, Channels):
        self._Channels = Channels


    def _deserialize(self, params):
        self._ConfigId = params.get("ConfigId")
        self._Channels = params.get("Channels")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class BatchAddVideoSnapshotConfigChannelResponse(AbstractModel):
    r"""BatchAddVideoSnapshotConfigChannel返回参数结构体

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


class BatchAssignVLPlanChannelsRequest(AbstractModel):
    r"""BatchAssignVLPlanChannels请求参数结构体

    """

    def __init__(self):
        r"""
        :param _VLPlanId: <p>计划 ID</p>
        :type VLPlanId: str
        :param _Cmd: <p>操作命令：1=关联，2=解绑</p>
        :type Cmd: int
        :param _ChannelIds: <p>通道 ID 列表，最多 500 个；与 OrganizationIds 至少传一个（Cmd=1 时）</p>
        :type ChannelIds: list of str
        :param _OrganizationIds: <p>组织 ID 列表（仅 Cmd=1 时有效，Cmd=2 时不允许传入）；展开该组织下所有通道参与关联，与 ChannelIds 取并集去重</p>
        :type OrganizationIds: list of str
        """
        self._VLPlanId = None
        self._Cmd = None
        self._ChannelIds = None
        self._OrganizationIds = None

    @property
    def VLPlanId(self):
        r"""<p>计划 ID</p>
        :rtype: str
        """
        return self._VLPlanId

    @VLPlanId.setter
    def VLPlanId(self, VLPlanId):
        self._VLPlanId = VLPlanId

    @property
    def Cmd(self):
        r"""<p>操作命令：1=关联，2=解绑</p>
        :rtype: int
        """
        return self._Cmd

    @Cmd.setter
    def Cmd(self, Cmd):
        self._Cmd = Cmd

    @property
    def ChannelIds(self):
        r"""<p>通道 ID 列表，最多 500 个；与 OrganizationIds 至少传一个（Cmd=1 时）</p>
        :rtype: list of str
        """
        return self._ChannelIds

    @ChannelIds.setter
    def ChannelIds(self, ChannelIds):
        self._ChannelIds = ChannelIds

    @property
    def OrganizationIds(self):
        r"""<p>组织 ID 列表（仅 Cmd=1 时有效，Cmd=2 时不允许传入）；展开该组织下所有通道参与关联，与 ChannelIds 取并集去重</p>
        :rtype: list of str
        """
        return self._OrganizationIds

    @OrganizationIds.setter
    def OrganizationIds(self, OrganizationIds):
        self._OrganizationIds = OrganizationIds


    def _deserialize(self, params):
        self._VLPlanId = params.get("VLPlanId")
        self._Cmd = params.get("Cmd")
        self._ChannelIds = params.get("ChannelIds")
        self._OrganizationIds = params.get("OrganizationIds")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class BatchAssignVLPlanChannelsResponse(AbstractModel):
    r"""BatchAssignVLPlanChannels返回参数结构体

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


class BatchDeleteVideoDownloadTaskRequest(AbstractModel):
    r"""BatchDeleteVideoDownloadTask请求参数结构体

    """

    def __init__(self):
        r"""
        :param _DownloadTaskIds: 本地录像下载任务 ID 列表
        :type DownloadTaskIds: list of str
        """
        self._DownloadTaskIds = None

    @property
    def DownloadTaskIds(self):
        r"""本地录像下载任务 ID 列表
        :rtype: list of str
        """
        return self._DownloadTaskIds

    @DownloadTaskIds.setter
    def DownloadTaskIds(self, DownloadTaskIds):
        self._DownloadTaskIds = DownloadTaskIds


    def _deserialize(self, params):
        self._DownloadTaskIds = params.get("DownloadTaskIds")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class BatchDeleteVideoDownloadTaskResponse(AbstractModel):
    r"""BatchDeleteVideoDownloadTask返回参数结构体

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


class BatchGetVLPlanSourceFileURLRequest(AbstractModel):
    r"""BatchGetVLPlanSourceFileURL请求参数结构体

    """

    def __init__(self):
        r"""
        :param _VLPlanResultIds: <p>分析结果 ID 列表，最多 200 个</p>
        :type VLPlanResultIds: list of str
        :param _Expire: <p>URL 有效期（秒），范围 [60, 86400]，默认 600</p>
        :type Expire: int
        """
        self._VLPlanResultIds = None
        self._Expire = None

    @property
    def VLPlanResultIds(self):
        r"""<p>分析结果 ID 列表，最多 200 个</p>
        :rtype: list of str
        """
        return self._VLPlanResultIds

    @VLPlanResultIds.setter
    def VLPlanResultIds(self, VLPlanResultIds):
        self._VLPlanResultIds = VLPlanResultIds

    @property
    def Expire(self):
        r"""<p>URL 有效期（秒），范围 [60, 86400]，默认 600</p>
        :rtype: int
        """
        return self._Expire

    @Expire.setter
    def Expire(self, Expire):
        self._Expire = Expire


    def _deserialize(self, params):
        self._VLPlanResultIds = params.get("VLPlanResultIds")
        self._Expire = params.get("Expire")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class BatchGetVLPlanSourceFileURLResponse(AbstractModel):
    r"""BatchGetVLPlanSourceFileURL返回参数结构体

    """

    def __init__(self):
        r"""
        :param _Data: <p>URL 列表</p>
        :type Data: list of VLPlanResultSnapshotImageUrlInfo
        :param _TotalCount: <p>总数量</p>
        :type TotalCount: int
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._Data = None
        self._TotalCount = None
        self._RequestId = None

    @property
    def Data(self):
        r"""<p>URL 列表</p>
        :rtype: list of VLPlanResultSnapshotImageUrlInfo
        """
        return self._Data

    @Data.setter
    def Data(self, Data):
        self._Data = Data

    @property
    def TotalCount(self):
        r"""<p>总数量</p>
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
        if params.get("Data") is not None:
            self._Data = []
            for item in params.get("Data"):
                obj = VLPlanResultSnapshotImageUrlInfo()
                obj._deserialize(item)
                self._Data.append(obj)
        self._TotalCount = params.get("TotalCount")
        self._RequestId = params.get("RequestId")


class BatchGetVideoSnapshotImageUrlData(AbstractModel):
    r"""批量获取截图图片URL列表信息

    """

    def __init__(self):
        r"""
        :param _Images: <p>图片Url信息</p>
        :type Images: list of ImageUrlInfo
        :param _ImageUrlExpires: <p>图片Url有效期</p><p>单位：秒</p><p>默认值：600</p>
        :type ImageUrlExpires: int
        """
        self._Images = None
        self._ImageUrlExpires = None

    @property
    def Images(self):
        r"""<p>图片Url信息</p>
        :rtype: list of ImageUrlInfo
        """
        return self._Images

    @Images.setter
    def Images(self, Images):
        self._Images = Images

    @property
    def ImageUrlExpires(self):
        r"""<p>图片Url有效期</p><p>单位：秒</p><p>默认值：600</p>
        :rtype: int
        """
        return self._ImageUrlExpires

    @ImageUrlExpires.setter
    def ImageUrlExpires(self, ImageUrlExpires):
        self._ImageUrlExpires = ImageUrlExpires


    def _deserialize(self, params):
        if params.get("Images") is not None:
            self._Images = []
            for item in params.get("Images"):
                obj = ImageUrlInfo()
                obj._deserialize(item)
                self._Images.append(obj)
        self._ImageUrlExpires = params.get("ImageUrlExpires")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class BatchGetVideoSnapshotImageUrlRequest(AbstractModel):
    r"""BatchGetVideoSnapshotImageUrl请求参数结构体

    """

    def __init__(self):
        r"""
        :param _ImageIds: <p>图片Id</p>
        :type ImageIds: list of str
        :param _ImageUrlExpires: <p>图片URL有效期，单位：秒</p><p>取值范围：[60, 86400]</p><p>默认值：600</p>
        :type ImageUrlExpires: int
        """
        self._ImageIds = None
        self._ImageUrlExpires = None

    @property
    def ImageIds(self):
        r"""<p>图片Id</p>
        :rtype: list of str
        """
        return self._ImageIds

    @ImageIds.setter
    def ImageIds(self, ImageIds):
        self._ImageIds = ImageIds

    @property
    def ImageUrlExpires(self):
        r"""<p>图片URL有效期，单位：秒</p><p>取值范围：[60, 86400]</p><p>默认值：600</p>
        :rtype: int
        """
        return self._ImageUrlExpires

    @ImageUrlExpires.setter
    def ImageUrlExpires(self, ImageUrlExpires):
        self._ImageUrlExpires = ImageUrlExpires


    def _deserialize(self, params):
        self._ImageIds = params.get("ImageIds")
        self._ImageUrlExpires = params.get("ImageUrlExpires")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class BatchGetVideoSnapshotImageUrlResponse(AbstractModel):
    r"""BatchGetVideoSnapshotImageUrl返回参数结构体

    """

    def __init__(self):
        r"""
        :param _Data: <p>截图图片URL结果列表</p>
        :type Data: :class:`tencentcloud.iss.v20230517.models.BatchGetVideoSnapshotImageUrlData`
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._Data = None
        self._RequestId = None

    @property
    def Data(self):
        r"""<p>截图图片URL结果列表</p>
        :rtype: :class:`tencentcloud.iss.v20230517.models.BatchGetVideoSnapshotImageUrlData`
        """
        return self._Data

    @Data.setter
    def Data(self, Data):
        self._Data = Data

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
        if params.get("Data") is not None:
            self._Data = BatchGetVideoSnapshotImageUrlData()
            self._Data._deserialize(params.get("Data"))
        self._RequestId = params.get("RequestId")


class BatchOperateDeviceData(AbstractModel):
    r"""批量操作设备返回结果

    """

    def __init__(self):
        r"""
        :param _TaskId: 任务 ID（用于在查询任务的子任务列表接口ListSubTasks中查询任务进度）
        :type TaskId: str
        """
        self._TaskId = None

    @property
    def TaskId(self):
        r"""任务 ID（用于在查询任务的子任务列表接口ListSubTasks中查询任务进度）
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
        


class BatchOperateDeviceRequest(AbstractModel):
    r"""BatchOperateDevice请求参数结构体

    """

    def __init__(self):
        r"""
        :param _DeviceIds: <p>设备 ID 数组（从获取设备列表接口ListDevices中获取）</p><p>取值参考：<a href="https://cloud.tencent.com/document/api/1344/95871">ListDevices</a></p>
        :type DeviceIds: list of str
        :param _Cmd: <p>操作命令</p><p>枚举值：</p><ul><li>enable： 启用</li><li>disable： 禁用</li><li>delete： 删除</li><li>sync： 同步设备通道</li></ul>
        :type Cmd: str
        """
        self._DeviceIds = None
        self._Cmd = None

    @property
    def DeviceIds(self):
        r"""<p>设备 ID 数组（从获取设备列表接口ListDevices中获取）</p><p>取值参考：<a href="https://cloud.tencent.com/document/api/1344/95871">ListDevices</a></p>
        :rtype: list of str
        """
        return self._DeviceIds

    @DeviceIds.setter
    def DeviceIds(self, DeviceIds):
        self._DeviceIds = DeviceIds

    @property
    def Cmd(self):
        r"""<p>操作命令</p><p>枚举值：</p><ul><li>enable： 启用</li><li>disable： 禁用</li><li>delete： 删除</li><li>sync： 同步设备通道</li></ul>
        :rtype: str
        """
        return self._Cmd

    @Cmd.setter
    def Cmd(self, Cmd):
        self._Cmd = Cmd


    def _deserialize(self, params):
        self._DeviceIds = params.get("DeviceIds")
        self._Cmd = params.get("Cmd")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class BatchOperateDeviceResponse(AbstractModel):
    r"""BatchOperateDevice返回参数结构体

    """

    def __init__(self):
        r"""
        :param _Data: <p>返回结果</p>
        :type Data: :class:`tencentcloud.iss.v20230517.models.BatchOperateDeviceData`
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._Data = None
        self._RequestId = None

    @property
    def Data(self):
        r"""<p>返回结果</p>
        :rtype: :class:`tencentcloud.iss.v20230517.models.BatchOperateDeviceData`
        """
        return self._Data

    @Data.setter
    def Data(self, Data):
        self._Data = Data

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
        if params.get("Data") is not None:
            self._Data = BatchOperateDeviceData()
            self._Data._deserialize(params.get("Data"))
        self._RequestId = params.get("RequestId")


class BitRateInfo(AbstractModel):
    r"""视频通道码率返回结果

    """

    def __init__(self):
        r"""
        :param _ChannelId: 通道Id
        :type ChannelId: str
        :param _Bitrate: 码率,单位:kbps
        :type Bitrate: float
        """
        self._ChannelId = None
        self._Bitrate = None

    @property
    def ChannelId(self):
        r"""通道Id
        :rtype: str
        """
        return self._ChannelId

    @ChannelId.setter
    def ChannelId(self, ChannelId):
        self._ChannelId = ChannelId

    @property
    def Bitrate(self):
        r"""码率,单位:kbps
        :rtype: float
        """
        return self._Bitrate

    @Bitrate.setter
    def Bitrate(self, Bitrate):
        self._Bitrate = Bitrate


    def _deserialize(self, params):
        self._ChannelId = params.get("ChannelId")
        self._Bitrate = params.get("Bitrate")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class CallISAPIRequest(AbstractModel):
    r"""CallISAPI请求参数结构体

    """

    def __init__(self):
        r"""
        :param _DeviceId: 设备ID
        :type DeviceId: str
        :param _Url: url 资源
        :type Url: str
        :param _InputData: 输入参数
        :type InputData: str
        """
        self._DeviceId = None
        self._Url = None
        self._InputData = None

    @property
    def DeviceId(self):
        r"""设备ID
        :rtype: str
        """
        return self._DeviceId

    @DeviceId.setter
    def DeviceId(self, DeviceId):
        self._DeviceId = DeviceId

    @property
    def Url(self):
        r"""url 资源
        :rtype: str
        """
        return self._Url

    @Url.setter
    def Url(self, Url):
        self._Url = Url

    @property
    def InputData(self):
        r"""输入参数
        :rtype: str
        """
        return self._InputData

    @InputData.setter
    def InputData(self, InputData):
        self._InputData = InputData


    def _deserialize(self, params):
        self._DeviceId = params.get("DeviceId")
        self._Url = params.get("Url")
        self._InputData = params.get("InputData")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class CallISAPIResponse(AbstractModel):
    r"""CallISAPI返回参数结构体

    """

    def __init__(self):
        r"""
        :param _Data: 返回数据
        :type Data: :class:`tencentcloud.iss.v20230517.models.ISAPIOutputData`
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._Data = None
        self._RequestId = None

    @property
    def Data(self):
        r"""返回数据
        :rtype: :class:`tencentcloud.iss.v20230517.models.ISAPIOutputData`
        """
        return self._Data

    @Data.setter
    def Data(self, Data):
        self._Data = Data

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
        if params.get("Data") is not None:
            self._Data = ISAPIOutputData()
            self._Data._deserialize(params.get("Data"))
        self._RequestId = params.get("RequestId")


class CallbackURL(AbstractModel):
    r"""截图结果的回调地址配置

    """

    def __init__(self):
        r"""
        :param _Url: <p>图片回调地址</p>
        :type Url: str
        :param _Token: <p>Token</p>
        :type Token: str
        :param _Enable: <p>是否开启</p>
        :type Enable: bool
        """
        self._Url = None
        self._Token = None
        self._Enable = None

    @property
    def Url(self):
        r"""<p>图片回调地址</p>
        :rtype: str
        """
        return self._Url

    @Url.setter
    def Url(self, Url):
        self._Url = Url

    @property
    def Token(self):
        r"""<p>Token</p>
        :rtype: str
        """
        return self._Token

    @Token.setter
    def Token(self, Token):
        self._Token = Token

    @property
    def Enable(self):
        r"""<p>是否开启</p>
        :rtype: bool
        """
        return self._Enable

    @Enable.setter
    def Enable(self, Enable):
        self._Enable = Enable


    def _deserialize(self, params):
        self._Url = params.get("Url")
        self._Token = params.get("Token")
        self._Enable = params.get("Enable")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ChannelAttrInfo(AbstractModel):
    r"""通道属性信息

    """

    def __init__(self):
        r"""
        :param _DeviceId: 设备通道所属的设备ID
        :type DeviceId: str
        :param _DeviceName: 设备通道所属的设备名称
        :type DeviceName: str
        :param _ChannelId: 设备通道ID
        :type ChannelId: str
        :param _ChannelName: 设备通道名称
        :type ChannelName: str
        """
        self._DeviceId = None
        self._DeviceName = None
        self._ChannelId = None
        self._ChannelName = None

    @property
    def DeviceId(self):
        r"""设备通道所属的设备ID
        :rtype: str
        """
        return self._DeviceId

    @DeviceId.setter
    def DeviceId(self, DeviceId):
        self._DeviceId = DeviceId

    @property
    def DeviceName(self):
        r"""设备通道所属的设备名称
        :rtype: str
        """
        return self._DeviceName

    @DeviceName.setter
    def DeviceName(self, DeviceName):
        self._DeviceName = DeviceName

    @property
    def ChannelId(self):
        r"""设备通道ID
        :rtype: str
        """
        return self._ChannelId

    @ChannelId.setter
    def ChannelId(self, ChannelId):
        self._ChannelId = ChannelId

    @property
    def ChannelName(self):
        r"""设备通道名称
        :rtype: str
        """
        return self._ChannelName

    @ChannelName.setter
    def ChannelName(self, ChannelName):
        self._ChannelName = ChannelName


    def _deserialize(self, params):
        self._DeviceId = params.get("DeviceId")
        self._DeviceName = params.get("DeviceName")
        self._ChannelId = params.get("ChannelId")
        self._ChannelName = params.get("ChannelName")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ChannelInfo(AbstractModel):
    r"""通道及通道所属设备信息

    """

    def __init__(self):
        r"""
        :param _DeviceId: 通道所属的设备ID
        :type DeviceId: str
        :param _ChannelId: 设备通道ID，一个设备通道只允许被一个上云计划添加
        :type ChannelId: str
        """
        self._DeviceId = None
        self._ChannelId = None

    @property
    def DeviceId(self):
        r"""通道所属的设备ID
        :rtype: str
        """
        return self._DeviceId

    @DeviceId.setter
    def DeviceId(self, DeviceId):
        self._DeviceId = DeviceId

    @property
    def ChannelId(self):
        r"""设备通道ID，一个设备通道只允许被一个上云计划添加
        :rtype: str
        """
        return self._ChannelId

    @ChannelId.setter
    def ChannelId(self, ChannelId):
        self._ChannelId = ChannelId


    def _deserialize(self, params):
        self._DeviceId = params.get("DeviceId")
        self._ChannelId = params.get("ChannelId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ControlCloudRecordRequest(AbstractModel):
    r"""ControlCloudRecord请求参数结构体

    """

    def __init__(self):
        r"""
        :param _ChannelId: <p>通道 ID。</p>
        :type ChannelId: str
        :param _Session: <p>录像会话 ID，取自 Flv 回放地址中的 session 查询参数。</p><p>参数格式：https://domain/playback/{ChannelId}/record.flv?starttime=1727164597&amp;endtime=1727164770&amp;session={SessionId}&amp;token=<strong>****</strong></p>
        :type Session: str
        :param _ControlAction: <p>录像控制操作。取值：play（播放）、pause（暂停）、stop（关闭）。</p>
        :type ControlAction: str
        :param _Position: <p>跳转位置，单位为秒，表示相对录像开始时间的偏移量。取值范围：≥ 0；0 表示从录像开始时间播放。仅当 ControlAction 为 play 时生效，且不可与 Scale 同时传入。</p>
        :type Position: int
        :param _Scale: <p>播放倍速。可选值：0.25、0.5、1、2、4、8。仅当 ControlAction 为 play 时生效，且不可与 Position 同时传入。</p>
        :type Scale: float
        """
        self._ChannelId = None
        self._Session = None
        self._ControlAction = None
        self._Position = None
        self._Scale = None

    @property
    def ChannelId(self):
        r"""<p>通道 ID。</p>
        :rtype: str
        """
        return self._ChannelId

    @ChannelId.setter
    def ChannelId(self, ChannelId):
        self._ChannelId = ChannelId

    @property
    def Session(self):
        r"""<p>录像会话 ID，取自 Flv 回放地址中的 session 查询参数。</p><p>参数格式：https://domain/playback/{ChannelId}/record.flv?starttime=1727164597&amp;endtime=1727164770&amp;session={SessionId}&amp;token=<strong>****</strong></p>
        :rtype: str
        """
        return self._Session

    @Session.setter
    def Session(self, Session):
        self._Session = Session

    @property
    def ControlAction(self):
        r"""<p>录像控制操作。取值：play（播放）、pause（暂停）、stop（关闭）。</p>
        :rtype: str
        """
        return self._ControlAction

    @ControlAction.setter
    def ControlAction(self, ControlAction):
        self._ControlAction = ControlAction

    @property
    def Position(self):
        r"""<p>跳转位置，单位为秒，表示相对录像开始时间的偏移量。取值范围：≥ 0；0 表示从录像开始时间播放。仅当 ControlAction 为 play 时生效，且不可与 Scale 同时传入。</p>
        :rtype: int
        """
        return self._Position

    @Position.setter
    def Position(self, Position):
        self._Position = Position

    @property
    def Scale(self):
        r"""<p>播放倍速。可选值：0.25、0.5、1、2、4、8。仅当 ControlAction 为 play 时生效，且不可与 Position 同时传入。</p>
        :rtype: float
        """
        return self._Scale

    @Scale.setter
    def Scale(self, Scale):
        self._Scale = Scale


    def _deserialize(self, params):
        self._ChannelId = params.get("ChannelId")
        self._Session = params.get("Session")
        self._ControlAction = params.get("ControlAction")
        self._Position = params.get("Position")
        self._Scale = params.get("Scale")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ControlCloudRecordResponse(AbstractModel):
    r"""ControlCloudRecord返回参数结构体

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


class ControlDevicePTZRequest(AbstractModel):
    r"""ControlDevicePTZ请求参数结构体

    """

    def __init__(self):
        r"""
        :param _ChannelId: 通道 ID（从通道查询接口DescribeDeviceChannel中获取）
        :type ChannelId: str
        :param _Type: 命令类型（上:up,下:down,左:left,右:right
上左:leftup,上右:rightup,下左:leftdown,下右:rightdown
放大:zoomin,缩小:zoomout
聚焦远:focusfar,聚焦近:focusnear
光圈放大:irisin,光圈缩小:irisout）
        :type Type: str
        :param _Speed: 命令描述（速度值范围1-8）
        :type Speed: int
        """
        self._ChannelId = None
        self._Type = None
        self._Speed = None

    @property
    def ChannelId(self):
        r"""通道 ID（从通道查询接口DescribeDeviceChannel中获取）
        :rtype: str
        """
        return self._ChannelId

    @ChannelId.setter
    def ChannelId(self, ChannelId):
        self._ChannelId = ChannelId

    @property
    def Type(self):
        r"""命令类型（上:up,下:down,左:left,右:right
上左:leftup,上右:rightup,下左:leftdown,下右:rightdown
放大:zoomin,缩小:zoomout
聚焦远:focusfar,聚焦近:focusnear
光圈放大:irisin,光圈缩小:irisout）
        :rtype: str
        """
        return self._Type

    @Type.setter
    def Type(self, Type):
        self._Type = Type

    @property
    def Speed(self):
        r"""命令描述（速度值范围1-8）
        :rtype: int
        """
        return self._Speed

    @Speed.setter
    def Speed(self, Speed):
        self._Speed = Speed


    def _deserialize(self, params):
        self._ChannelId = params.get("ChannelId")
        self._Type = params.get("Type")
        self._Speed = params.get("Speed")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ControlDevicePTZResponse(AbstractModel):
    r"""ControlDevicePTZ返回参数结构体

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


class ControlDevicePresetRequest(AbstractModel):
    r"""ControlDevicePreset请求参数结构体

    """

    def __init__(self):
        r"""
        :param _ChannelId: 通道 ID（从通道查询接口DescribeDeviceChannel中获取）
        :type ChannelId: str
        :param _Cmd: 命令（goto:预置位调用；
set:预置位设置；
del:预置位删除）
        :type Cmd: str
        :param _Index: 预置位索引（只支持1-10的索引位置，超出报错）
        :type Index: int
        """
        self._ChannelId = None
        self._Cmd = None
        self._Index = None

    @property
    def ChannelId(self):
        r"""通道 ID（从通道查询接口DescribeDeviceChannel中获取）
        :rtype: str
        """
        return self._ChannelId

    @ChannelId.setter
    def ChannelId(self, ChannelId):
        self._ChannelId = ChannelId

    @property
    def Cmd(self):
        r"""命令（goto:预置位调用；
set:预置位设置；
del:预置位删除）
        :rtype: str
        """
        return self._Cmd

    @Cmd.setter
    def Cmd(self, Cmd):
        self._Cmd = Cmd

    @property
    def Index(self):
        r"""预置位索引（只支持1-10的索引位置，超出报错）
        :rtype: int
        """
        return self._Index

    @Index.setter
    def Index(self, Index):
        self._Index = Index


    def _deserialize(self, params):
        self._ChannelId = params.get("ChannelId")
        self._Cmd = params.get("Cmd")
        self._Index = params.get("Index")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ControlDevicePresetResponse(AbstractModel):
    r"""ControlDevicePreset返回参数结构体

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


class ControlDeviceSnapshotRequest(AbstractModel):
    r"""ControlDeviceSnapshot请求参数结构体

    """

    def __init__(self):
        r"""
        :param _ChannelId: 通道ID
        :type ChannelId: str
        :param _SnapNum: 连拍张数，可选值范围1～10
        :type SnapNum: int
        :param _Interval: 抓拍间隔时间，可选值范围1～1800
        :type Interval: int
        :param _Expire: 图片存储时间，默认 7 天，仅支持（7, 15, 30, 60, 90, 180, 365）天
        :type Expire: int
        """
        self._ChannelId = None
        self._SnapNum = None
        self._Interval = None
        self._Expire = None

    @property
    def ChannelId(self):
        r"""通道ID
        :rtype: str
        """
        return self._ChannelId

    @ChannelId.setter
    def ChannelId(self, ChannelId):
        self._ChannelId = ChannelId

    @property
    def SnapNum(self):
        r"""连拍张数，可选值范围1～10
        :rtype: int
        """
        return self._SnapNum

    @SnapNum.setter
    def SnapNum(self, SnapNum):
        self._SnapNum = SnapNum

    @property
    def Interval(self):
        r"""抓拍间隔时间，可选值范围1～1800
        :rtype: int
        """
        return self._Interval

    @Interval.setter
    def Interval(self, Interval):
        self._Interval = Interval

    @property
    def Expire(self):
        r"""图片存储时间，默认 7 天，仅支持（7, 15, 30, 60, 90, 180, 365）天
        :rtype: int
        """
        return self._Expire

    @Expire.setter
    def Expire(self, Expire):
        self._Expire = Expire


    def _deserialize(self, params):
        self._ChannelId = params.get("ChannelId")
        self._SnapNum = params.get("SnapNum")
        self._Interval = params.get("Interval")
        self._Expire = params.get("Expire")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ControlDeviceSnapshotResponse(AbstractModel):
    r"""ControlDeviceSnapshot返回参数结构体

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


class ControlDeviceStreamData(AbstractModel):
    r"""获取开流地址返回数据

    """

    def __init__(self):
        r"""
        :param _Flv: <p>flv 流地址</p>
        :type Flv: str
        :param _Hls: <p>hls 流地址</p>
        :type Hls: str
        :param _Rtmp: <p>rtmp 流地址</p>
        :type Rtmp: str
        :param _FMp4: <p>fmp4地址</p>
        :type FMp4: str
        """
        self._Flv = None
        self._Hls = None
        self._Rtmp = None
        self._FMp4 = None

    @property
    def Flv(self):
        r"""<p>flv 流地址</p>
        :rtype: str
        """
        return self._Flv

    @Flv.setter
    def Flv(self, Flv):
        self._Flv = Flv

    @property
    def Hls(self):
        r"""<p>hls 流地址</p>
        :rtype: str
        """
        return self._Hls

    @Hls.setter
    def Hls(self, Hls):
        self._Hls = Hls

    @property
    def Rtmp(self):
        r"""<p>rtmp 流地址</p>
        :rtype: str
        """
        return self._Rtmp

    @Rtmp.setter
    def Rtmp(self, Rtmp):
        self._Rtmp = Rtmp

    @property
    def FMp4(self):
        r"""<p>fmp4地址</p>
        :rtype: str
        """
        return self._FMp4

    @FMp4.setter
    def FMp4(self, FMp4):
        self._FMp4 = FMp4


    def _deserialize(self, params):
        self._Flv = params.get("Flv")
        self._Hls = params.get("Hls")
        self._Rtmp = params.get("Rtmp")
        self._FMp4 = params.get("FMp4")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ControlDeviceStreamRequest(AbstractModel):
    r"""ControlDeviceStream请求参数结构体

    """

    def __init__(self):
        r"""
        :param _ChannelId: <p>通道 ID（从通道查询接口DescribeDeviceChannel中获取）</p>
        :type ChannelId: str
        :param _StreamType: <p>流类型（1:主码流；<br>2:子码流（不可以和 Resolution 同时下发））</p>
        :type StreamType: str
        :param _Resolution: <p>分辨率（1:QCIF；<br>2:CIF；<br>3:4CIF；<br>4:D1；<br>5:720P；<br>6:1080P/I；<br>自定义的19201080等等（需设备支持）（不可以和 StreamType 同时下发））</p>
        :type Resolution: str
        :param _IsInternal: <p>是否内网</p>
        :type IsInternal: bool
        """
        self._ChannelId = None
        self._StreamType = None
        self._Resolution = None
        self._IsInternal = None

    @property
    def ChannelId(self):
        r"""<p>通道 ID（从通道查询接口DescribeDeviceChannel中获取）</p>
        :rtype: str
        """
        return self._ChannelId

    @ChannelId.setter
    def ChannelId(self, ChannelId):
        self._ChannelId = ChannelId

    @property
    def StreamType(self):
        r"""<p>流类型（1:主码流；<br>2:子码流（不可以和 Resolution 同时下发））</p>
        :rtype: str
        """
        return self._StreamType

    @StreamType.setter
    def StreamType(self, StreamType):
        self._StreamType = StreamType

    @property
    def Resolution(self):
        r"""<p>分辨率（1:QCIF；<br>2:CIF；<br>3:4CIF；<br>4:D1；<br>5:720P；<br>6:1080P/I；<br>自定义的19201080等等（需设备支持）（不可以和 StreamType 同时下发））</p>
        :rtype: str
        """
        return self._Resolution

    @Resolution.setter
    def Resolution(self, Resolution):
        self._Resolution = Resolution

    @property
    def IsInternal(self):
        r"""<p>是否内网</p>
        :rtype: bool
        """
        return self._IsInternal

    @IsInternal.setter
    def IsInternal(self, IsInternal):
        self._IsInternal = IsInternal


    def _deserialize(self, params):
        self._ChannelId = params.get("ChannelId")
        self._StreamType = params.get("StreamType")
        self._Resolution = params.get("Resolution")
        self._IsInternal = params.get("IsInternal")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ControlDeviceStreamResponse(AbstractModel):
    r"""ControlDeviceStream返回参数结构体

    """

    def __init__(self):
        r"""
        :param _Data: <p>返回数据</p>
        :type Data: :class:`tencentcloud.iss.v20230517.models.ControlDeviceStreamData`
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._Data = None
        self._RequestId = None

    @property
    def Data(self):
        r"""<p>返回数据</p>
        :rtype: :class:`tencentcloud.iss.v20230517.models.ControlDeviceStreamData`
        """
        return self._Data

    @Data.setter
    def Data(self, Data):
        self._Data = Data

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
        if params.get("Data") is not None:
            self._Data = ControlDeviceStreamData()
            self._Data._deserialize(params.get("Data"))
        self._RequestId = params.get("RequestId")


class ControlRecordRequest(AbstractModel):
    r"""ControlRecord请求参数结构体

    """

    def __init__(self):
        r"""
        :param _ChannelId: 通道ID（录像播放地址格式 https://${domain}/live/${ChannelId}@${Session}）
        :type ChannelId: str
        :param _Session: 录像会话 ID （ 录像播放地址格式 https://${domain}/live/${ChannelId}@${Session}）
        :type Session: str
        :param _ControlAction: 录像操作类型 （play:播放；pause:暂停 ；stop:关闭）
        :type ControlAction: str
        :param _Position: 跳转进度 （ 参数应大于等于0，跳转到录像开始时间的相对时间（单位秒），例如0就是跳转到录像开始的时间,不可以和 Scale 参数同时出现）
        :type Position: int
        :param _Scale: 速度 （ 范围（0.25,0.5,1,2,4,8），不可以和 Pos 参数同时出现）
        :type Scale: float
        """
        self._ChannelId = None
        self._Session = None
        self._ControlAction = None
        self._Position = None
        self._Scale = None

    @property
    def ChannelId(self):
        r"""通道ID（录像播放地址格式 https://${domain}/live/${ChannelId}@${Session}）
        :rtype: str
        """
        return self._ChannelId

    @ChannelId.setter
    def ChannelId(self, ChannelId):
        self._ChannelId = ChannelId

    @property
    def Session(self):
        r"""录像会话 ID （ 录像播放地址格式 https://${domain}/live/${ChannelId}@${Session}）
        :rtype: str
        """
        return self._Session

    @Session.setter
    def Session(self, Session):
        self._Session = Session

    @property
    def ControlAction(self):
        r"""录像操作类型 （play:播放；pause:暂停 ；stop:关闭）
        :rtype: str
        """
        return self._ControlAction

    @ControlAction.setter
    def ControlAction(self, ControlAction):
        self._ControlAction = ControlAction

    @property
    def Position(self):
        r"""跳转进度 （ 参数应大于等于0，跳转到录像开始时间的相对时间（单位秒），例如0就是跳转到录像开始的时间,不可以和 Scale 参数同时出现）
        :rtype: int
        """
        return self._Position

    @Position.setter
    def Position(self, Position):
        self._Position = Position

    @property
    def Scale(self):
        r"""速度 （ 范围（0.25,0.5,1,2,4,8），不可以和 Pos 参数同时出现）
        :rtype: float
        """
        return self._Scale

    @Scale.setter
    def Scale(self, Scale):
        self._Scale = Scale


    def _deserialize(self, params):
        self._ChannelId = params.get("ChannelId")
        self._Session = params.get("Session")
        self._ControlAction = params.get("ControlAction")
        self._Position = params.get("Position")
        self._Scale = params.get("Scale")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ControlRecordResponse(AbstractModel):
    r"""ControlRecord返回参数结构体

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


class ControlRecordTimelineRequest(AbstractModel):
    r"""ControlRecordTimeline请求参数结构体

    """

    def __init__(self):
        r"""
        :param _ChannelId: 通道 ID（从通道查询接口DescribeDeviceChannel中获取）
        :type ChannelId: str
        :param _Start: 起始时间
        :type Start: int
        :param _End: 结束时间
        :type End: int
        """
        self._ChannelId = None
        self._Start = None
        self._End = None

    @property
    def ChannelId(self):
        r"""通道 ID（从通道查询接口DescribeDeviceChannel中获取）
        :rtype: str
        """
        return self._ChannelId

    @ChannelId.setter
    def ChannelId(self, ChannelId):
        self._ChannelId = ChannelId

    @property
    def Start(self):
        r"""起始时间
        :rtype: int
        """
        return self._Start

    @Start.setter
    def Start(self, Start):
        self._Start = Start

    @property
    def End(self):
        r"""结束时间
        :rtype: int
        """
        return self._End

    @End.setter
    def End(self, End):
        self._End = End


    def _deserialize(self, params):
        self._ChannelId = params.get("ChannelId")
        self._Start = params.get("Start")
        self._End = params.get("End")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ControlRecordTimelineResponse(AbstractModel):
    r"""ControlRecordTimeline返回参数结构体

    """

    def __init__(self):
        r"""
        :param _Data: 返回数据
注意：此字段可能返回 null，表示取不到有效值。
        :type Data: list of Timeline
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._Data = None
        self._RequestId = None

    @property
    def Data(self):
        r"""返回数据
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of Timeline
        """
        return self._Data

    @Data.setter
    def Data(self, Data):
        self._Data = Data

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
        if params.get("Data") is not None:
            self._Data = []
            for item in params.get("Data"):
                obj = Timeline()
                obj._deserialize(item)
                self._Data.append(obj)
        self._RequestId = params.get("RequestId")


class CreateVLPlanRequest(AbstractModel):
    r"""CreateVLPlan请求参数结构体

    """

    def __init__(self):
        r"""
        :param _Name: <p>计划名称，仅支持中文/英文/数字/_/-，最长 32 个字符</p>
        :type Name: str
        :param _VLTemplateId: <p>关联的视觉理解模板 ID</p>
        :type VLTemplateId: str
        :param _Describe: <p>计划描述，最长 256 个字符</p>
        :type Describe: str
        :param _FileExpires: <p>截图文件存储天数，范围 [7, 1080]；图片模式必填，视频模式不传</p>
        :type FileExpires: int
        :param _Callback: <p>回调通知配置</p>
        :type Callback: :class:`tencentcloud.iss.v20230517.models.CallbackURL`
        """
        self._Name = None
        self._VLTemplateId = None
        self._Describe = None
        self._FileExpires = None
        self._Callback = None

    @property
    def Name(self):
        r"""<p>计划名称，仅支持中文/英文/数字/_/-，最长 32 个字符</p>
        :rtype: str
        """
        return self._Name

    @Name.setter
    def Name(self, Name):
        self._Name = Name

    @property
    def VLTemplateId(self):
        r"""<p>关联的视觉理解模板 ID</p>
        :rtype: str
        """
        return self._VLTemplateId

    @VLTemplateId.setter
    def VLTemplateId(self, VLTemplateId):
        self._VLTemplateId = VLTemplateId

    @property
    def Describe(self):
        r"""<p>计划描述，最长 256 个字符</p>
        :rtype: str
        """
        return self._Describe

    @Describe.setter
    def Describe(self, Describe):
        self._Describe = Describe

    @property
    def FileExpires(self):
        r"""<p>截图文件存储天数，范围 [7, 1080]；图片模式必填，视频模式不传</p>
        :rtype: int
        """
        return self._FileExpires

    @FileExpires.setter
    def FileExpires(self, FileExpires):
        self._FileExpires = FileExpires

    @property
    def Callback(self):
        r"""<p>回调通知配置</p>
        :rtype: :class:`tencentcloud.iss.v20230517.models.CallbackURL`
        """
        return self._Callback

    @Callback.setter
    def Callback(self, Callback):
        self._Callback = Callback


    def _deserialize(self, params):
        self._Name = params.get("Name")
        self._VLTemplateId = params.get("VLTemplateId")
        self._Describe = params.get("Describe")
        self._FileExpires = params.get("FileExpires")
        if params.get("Callback") is not None:
            self._Callback = CallbackURL()
            self._Callback._deserialize(params.get("Callback"))
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class CreateVLPlanResponse(AbstractModel):
    r"""CreateVLPlan返回参数结构体

    """

    def __init__(self):
        r"""
        :param _Data: <p>视觉理解计划信息</p>
        :type Data: :class:`tencentcloud.iss.v20230517.models.VLPlanInfo`
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._Data = None
        self._RequestId = None

    @property
    def Data(self):
        r"""<p>视觉理解计划信息</p>
        :rtype: :class:`tencentcloud.iss.v20230517.models.VLPlanInfo`
        """
        return self._Data

    @Data.setter
    def Data(self, Data):
        self._Data = Data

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
        if params.get("Data") is not None:
            self._Data = VLPlanInfo()
            self._Data._deserialize(params.get("Data"))
        self._RequestId = params.get("RequestId")


class CreateVLTemplateRequest(AbstractModel):
    r"""CreateVLTemplate请求参数结构体

    """

    def __init__(self):
        r"""
        :param _AIModel: <p>AI 模型</p><p>枚举值：</p><ul><li>ivc-vl-1.0： 视图大模型</li></ul>
        :type AIModel: str
        :param _Name: <p>模板名称，仅支持中文/英文/数字/_/-，最长 32 个字符</p>
        :type Name: str
        :param _Prompt: <p>提示词，最大 2MB</p>
        :type Prompt: str
        :param _AnalysisMode: <p>分析模式</p><p>枚举值：</p><ul><li>image： 图片模式</li><li>video： 视频模式</li></ul>
        :type AnalysisMode: str
        :param _Times: <p>生效时段列表，最多 100 条</p>
        :type Times: list of EffectiveTime
        :param _Describe: <p>模板描述，最长 256 个字符</p>
        :type Describe: str
        :param _ImageConfig: <p>图片场景配置（AnalysisMode=image 时必填）</p>
        :type ImageConfig: :class:`tencentcloud.iss.v20230517.models.ImageSceneInfo`
        """
        self._AIModel = None
        self._Name = None
        self._Prompt = None
        self._AnalysisMode = None
        self._Times = None
        self._Describe = None
        self._ImageConfig = None

    @property
    def AIModel(self):
        r"""<p>AI 模型</p><p>枚举值：</p><ul><li>ivc-vl-1.0： 视图大模型</li></ul>
        :rtype: str
        """
        return self._AIModel

    @AIModel.setter
    def AIModel(self, AIModel):
        self._AIModel = AIModel

    @property
    def Name(self):
        r"""<p>模板名称，仅支持中文/英文/数字/_/-，最长 32 个字符</p>
        :rtype: str
        """
        return self._Name

    @Name.setter
    def Name(self, Name):
        self._Name = Name

    @property
    def Prompt(self):
        r"""<p>提示词，最大 2MB</p>
        :rtype: str
        """
        return self._Prompt

    @Prompt.setter
    def Prompt(self, Prompt):
        self._Prompt = Prompt

    @property
    def AnalysisMode(self):
        r"""<p>分析模式</p><p>枚举值：</p><ul><li>image： 图片模式</li><li>video： 视频模式</li></ul>
        :rtype: str
        """
        return self._AnalysisMode

    @AnalysisMode.setter
    def AnalysisMode(self, AnalysisMode):
        self._AnalysisMode = AnalysisMode

    @property
    def Times(self):
        r"""<p>生效时段列表，最多 100 条</p>
        :rtype: list of EffectiveTime
        """
        return self._Times

    @Times.setter
    def Times(self, Times):
        self._Times = Times

    @property
    def Describe(self):
        r"""<p>模板描述，最长 256 个字符</p>
        :rtype: str
        """
        return self._Describe

    @Describe.setter
    def Describe(self, Describe):
        self._Describe = Describe

    @property
    def ImageConfig(self):
        r"""<p>图片场景配置（AnalysisMode=image 时必填）</p>
        :rtype: :class:`tencentcloud.iss.v20230517.models.ImageSceneInfo`
        """
        return self._ImageConfig

    @ImageConfig.setter
    def ImageConfig(self, ImageConfig):
        self._ImageConfig = ImageConfig


    def _deserialize(self, params):
        self._AIModel = params.get("AIModel")
        self._Name = params.get("Name")
        self._Prompt = params.get("Prompt")
        self._AnalysisMode = params.get("AnalysisMode")
        if params.get("Times") is not None:
            self._Times = []
            for item in params.get("Times"):
                obj = EffectiveTime()
                obj._deserialize(item)
                self._Times.append(obj)
        self._Describe = params.get("Describe")
        if params.get("ImageConfig") is not None:
            self._ImageConfig = ImageSceneInfo()
            self._ImageConfig._deserialize(params.get("ImageConfig"))
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class CreateVLTemplateResponse(AbstractModel):
    r"""CreateVLTemplate返回参数结构体

    """

    def __init__(self):
        r"""
        :param _Data: <p>视觉理解模板信息</p>
        :type Data: :class:`tencentcloud.iss.v20230517.models.VLTemplateInfo`
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._Data = None
        self._RequestId = None

    @property
    def Data(self):
        r"""<p>视觉理解模板信息</p>
        :rtype: :class:`tencentcloud.iss.v20230517.models.VLTemplateInfo`
        """
        return self._Data

    @Data.setter
    def Data(self, Data):
        self._Data = Data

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
        if params.get("Data") is not None:
            self._Data = VLTemplateInfo()
            self._Data._deserialize(params.get("Data"))
        self._RequestId = params.get("RequestId")


class CreateVideoDownloadTaskRequest(AbstractModel):
    r"""CreateVideoDownloadTask请求参数结构体

    """

    def __init__(self):
        r"""
        :param _ChannelId: 通道ID
        :type ChannelId: str
        :param _BeginTime: 开始时间
        :type BeginTime: int
        :param _EndTime: 结束时间
        :type EndTime: int
        :param _Scale: 默认1倍速，支持（1,2,4,8）倍速
        :type Scale: int
        :param _Expire: 转码后的mp4文件过期时间（支持7,15,30,60,90,180,365）
        :type Expire: int
        :param _FileType: 下载文件格式，当前仅支持（1：mp4）
        :type FileType: int
        :param _CompletionPolicy: 完成策略（0：拉流失败但是录像不完整则认为任务失败，不生成 MP4；1：拉流失败但是录像不完整则认为任务成功，生成 mp4）
        :type CompletionPolicy: int
        """
        self._ChannelId = None
        self._BeginTime = None
        self._EndTime = None
        self._Scale = None
        self._Expire = None
        self._FileType = None
        self._CompletionPolicy = None

    @property
    def ChannelId(self):
        r"""通道ID
        :rtype: str
        """
        return self._ChannelId

    @ChannelId.setter
    def ChannelId(self, ChannelId):
        self._ChannelId = ChannelId

    @property
    def BeginTime(self):
        r"""开始时间
        :rtype: int
        """
        return self._BeginTime

    @BeginTime.setter
    def BeginTime(self, BeginTime):
        self._BeginTime = BeginTime

    @property
    def EndTime(self):
        r"""结束时间
        :rtype: int
        """
        return self._EndTime

    @EndTime.setter
    def EndTime(self, EndTime):
        self._EndTime = EndTime

    @property
    def Scale(self):
        r"""默认1倍速，支持（1,2,4,8）倍速
        :rtype: int
        """
        return self._Scale

    @Scale.setter
    def Scale(self, Scale):
        self._Scale = Scale

    @property
    def Expire(self):
        r"""转码后的mp4文件过期时间（支持7,15,30,60,90,180,365）
        :rtype: int
        """
        return self._Expire

    @Expire.setter
    def Expire(self, Expire):
        self._Expire = Expire

    @property
    def FileType(self):
        r"""下载文件格式，当前仅支持（1：mp4）
        :rtype: int
        """
        return self._FileType

    @FileType.setter
    def FileType(self, FileType):
        self._FileType = FileType

    @property
    def CompletionPolicy(self):
        r"""完成策略（0：拉流失败但是录像不完整则认为任务失败，不生成 MP4；1：拉流失败但是录像不完整则认为任务成功，生成 mp4）
        :rtype: int
        """
        return self._CompletionPolicy

    @CompletionPolicy.setter
    def CompletionPolicy(self, CompletionPolicy):
        self._CompletionPolicy = CompletionPolicy


    def _deserialize(self, params):
        self._ChannelId = params.get("ChannelId")
        self._BeginTime = params.get("BeginTime")
        self._EndTime = params.get("EndTime")
        self._Scale = params.get("Scale")
        self._Expire = params.get("Expire")
        self._FileType = params.get("FileType")
        self._CompletionPolicy = params.get("CompletionPolicy")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class CreateVideoDownloadTaskResponse(AbstractModel):
    r"""CreateVideoDownloadTask返回参数结构体

    """

    def __init__(self):
        r"""
        :param _Data: 下载任务返回结果
        :type Data: :class:`tencentcloud.iss.v20230517.models.VideoDownloadTaskData`
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._Data = None
        self._RequestId = None

    @property
    def Data(self):
        r"""下载任务返回结果
        :rtype: :class:`tencentcloud.iss.v20230517.models.VideoDownloadTaskData`
        """
        return self._Data

    @Data.setter
    def Data(self, Data):
        self._Data = Data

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
        if params.get("Data") is not None:
            self._Data = VideoDownloadTaskData()
            self._Data._deserialize(params.get("Data"))
        self._RequestId = params.get("RequestId")


class CreateVideoSnapshotConfigRequest(AbstractModel):
    r"""CreateVideoSnapshotConfig请求参数结构体

    """

    def __init__(self):
        r"""
        :param _Name: <p>截图配置名称</p><p>入参限制：中文、英文、数字、“-”、“_” 长度不超过128个字符</p>
        :type Name: str
        :param _TemplateId: <p>截图模板Id</p>
        :type TemplateId: str
        :param _FileExpires: <p>图片文件的热存储天数</p><p>枚举值：</p><ul><li>7： 7天</li><li>15： 15天</li><li>30： 30天</li><li>60： 60天</li><li>90： 90天</li><li>180： 180天</li><li>270： 270天</li><li>360： 360天</li><li>540： 540天</li><li>720： 720天</li><li>900： 900天</li><li>1080： 1080天</li></ul>
        :type FileExpires: int
        :param _Callback: <p>截图结果回调地址</p>
        :type Callback: :class:`tencentcloud.iss.v20230517.models.CallbackURL`
        """
        self._Name = None
        self._TemplateId = None
        self._FileExpires = None
        self._Callback = None

    @property
    def Name(self):
        r"""<p>截图配置名称</p><p>入参限制：中文、英文、数字、“-”、“_” 长度不超过128个字符</p>
        :rtype: str
        """
        return self._Name

    @Name.setter
    def Name(self, Name):
        self._Name = Name

    @property
    def TemplateId(self):
        r"""<p>截图模板Id</p>
        :rtype: str
        """
        return self._TemplateId

    @TemplateId.setter
    def TemplateId(self, TemplateId):
        self._TemplateId = TemplateId

    @property
    def FileExpires(self):
        r"""<p>图片文件的热存储天数</p><p>枚举值：</p><ul><li>7： 7天</li><li>15： 15天</li><li>30： 30天</li><li>60： 60天</li><li>90： 90天</li><li>180： 180天</li><li>270： 270天</li><li>360： 360天</li><li>540： 540天</li><li>720： 720天</li><li>900： 900天</li><li>1080： 1080天</li></ul>
        :rtype: int
        """
        return self._FileExpires

    @FileExpires.setter
    def FileExpires(self, FileExpires):
        self._FileExpires = FileExpires

    @property
    def Callback(self):
        r"""<p>截图结果回调地址</p>
        :rtype: :class:`tencentcloud.iss.v20230517.models.CallbackURL`
        """
        return self._Callback

    @Callback.setter
    def Callback(self, Callback):
        self._Callback = Callback


    def _deserialize(self, params):
        self._Name = params.get("Name")
        self._TemplateId = params.get("TemplateId")
        self._FileExpires = params.get("FileExpires")
        if params.get("Callback") is not None:
            self._Callback = CallbackURL()
            self._Callback._deserialize(params.get("Callback"))
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class CreateVideoSnapshotConfigResponse(AbstractModel):
    r"""CreateVideoSnapshotConfig返回参数结构体

    """

    def __init__(self):
        r"""
        :param _Data: <p>截图配置信息</p>
        :type Data: :class:`tencentcloud.iss.v20230517.models.VideoSnapshotConfigInfo`
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._Data = None
        self._RequestId = None

    @property
    def Data(self):
        r"""<p>截图配置信息</p>
        :rtype: :class:`tencentcloud.iss.v20230517.models.VideoSnapshotConfigInfo`
        """
        return self._Data

    @Data.setter
    def Data(self, Data):
        self._Data = Data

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
        if params.get("Data") is not None:
            self._Data = VideoSnapshotConfigInfo()
            self._Data._deserialize(params.get("Data"))
        self._RequestId = params.get("RequestId")


class CreateVideoSnapshotTemplateRequest(AbstractModel):
    r"""CreateVideoSnapshotTemplate请求参数结构体

    """

    def __init__(self):
        r"""
        :param _Name: <p>模板名称： 中文、英文、数字、“-”、“_” 长度不超过128个字符</p>
        :type Name: str
        :param _Type: <p>截图类型： 1-实时截帧 2-低频截帧<br>注意：实时截帧在生效时段期间一直拉取实时流， 低频截帧在生效时段期间按需拉取实时流，每次拉流的最短持续时间不低于1分钟</p><p>枚举值：</p><ul><li>1： 实时截帧</li><li>2： 低频截帧</li></ul>
        :type Type: int
        :param _Interval: <p>截帧频率： Type = 1时，取值[5, 180]秒 Type = 2时 取值[30, 36000]秒</p>
        :type Interval: int
        :param _Times: <p>生效时段，注：数组大小不超过100个且每个时间段不低于1分钟</p>
        :type Times: list of EffectiveTime
        :param _MultiMode: <p>多张模式</p>
        :type MultiMode: :class:`tencentcloud.iss.v20230517.models.MultiVideoSnapshotMode`
        """
        self._Name = None
        self._Type = None
        self._Interval = None
        self._Times = None
        self._MultiMode = None

    @property
    def Name(self):
        r"""<p>模板名称： 中文、英文、数字、“-”、“_” 长度不超过128个字符</p>
        :rtype: str
        """
        return self._Name

    @Name.setter
    def Name(self, Name):
        self._Name = Name

    @property
    def Type(self):
        r"""<p>截图类型： 1-实时截帧 2-低频截帧<br>注意：实时截帧在生效时段期间一直拉取实时流， 低频截帧在生效时段期间按需拉取实时流，每次拉流的最短持续时间不低于1分钟</p><p>枚举值：</p><ul><li>1： 实时截帧</li><li>2： 低频截帧</li></ul>
        :rtype: int
        """
        return self._Type

    @Type.setter
    def Type(self, Type):
        self._Type = Type

    @property
    def Interval(self):
        r"""<p>截帧频率： Type = 1时，取值[5, 180]秒 Type = 2时 取值[30, 36000]秒</p>
        :rtype: int
        """
        return self._Interval

    @Interval.setter
    def Interval(self, Interval):
        self._Interval = Interval

    @property
    def Times(self):
        r"""<p>生效时段，注：数组大小不超过100个且每个时间段不低于1分钟</p>
        :rtype: list of EffectiveTime
        """
        return self._Times

    @Times.setter
    def Times(self, Times):
        self._Times = Times

    @property
    def MultiMode(self):
        r"""<p>多张模式</p>
        :rtype: :class:`tencentcloud.iss.v20230517.models.MultiVideoSnapshotMode`
        """
        return self._MultiMode

    @MultiMode.setter
    def MultiMode(self, MultiMode):
        self._MultiMode = MultiMode


    def _deserialize(self, params):
        self._Name = params.get("Name")
        self._Type = params.get("Type")
        self._Interval = params.get("Interval")
        if params.get("Times") is not None:
            self._Times = []
            for item in params.get("Times"):
                obj = EffectiveTime()
                obj._deserialize(item)
                self._Times.append(obj)
        if params.get("MultiMode") is not None:
            self._MultiMode = MultiVideoSnapshotMode()
            self._MultiMode._deserialize(params.get("MultiMode"))
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class CreateVideoSnapshotTemplateResponse(AbstractModel):
    r"""CreateVideoSnapshotTemplate返回参数结构体

    """

    def __init__(self):
        r"""
        :param _Data: <p>截图模板信息</p>
        :type Data: :class:`tencentcloud.iss.v20230517.models.VideoSnapshotTemplateInfo`
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._Data = None
        self._RequestId = None

    @property
    def Data(self):
        r"""<p>截图模板信息</p>
        :rtype: :class:`tencentcloud.iss.v20230517.models.VideoSnapshotTemplateInfo`
        """
        return self._Data

    @Data.setter
    def Data(self, Data):
        self._Data = Data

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
        if params.get("Data") is not None:
            self._Data = VideoSnapshotTemplateInfo()
            self._Data._deserialize(params.get("Data"))
        self._RequestId = params.get("RequestId")


class DeleteDomainRequest(AbstractModel):
    r"""DeleteDomain请求参数结构体

    """

    def __init__(self):
        r"""
        :param _Id: 域名 ID
        :type Id: str
        """
        self._Id = None

    @property
    def Id(self):
        r"""域名 ID
        :rtype: str
        """
        return self._Id

    @Id.setter
    def Id(self, Id):
        self._Id = Id


    def _deserialize(self, params):
        self._Id = params.get("Id")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DeleteDomainResponse(AbstractModel):
    r"""DeleteDomain返回参数结构体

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


class DeleteOrganizationRequest(AbstractModel):
    r"""DeleteOrganization请求参数结构体

    """

    def __init__(self):
        r"""
        :param _OrganizationId: 组织ID（从查询组织接口DescribeOrganization中获取）
        :type OrganizationId: str
        """
        self._OrganizationId = None

    @property
    def OrganizationId(self):
        r"""组织ID（从查询组织接口DescribeOrganization中获取）
        :rtype: str
        """
        return self._OrganizationId

    @OrganizationId.setter
    def OrganizationId(self, OrganizationId):
        self._OrganizationId = OrganizationId


    def _deserialize(self, params):
        self._OrganizationId = params.get("OrganizationId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DeleteOrganizationResponse(AbstractModel):
    r"""DeleteOrganization返回参数结构体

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


class DeleteRecordBackupPlanRequest(AbstractModel):
    r"""DeleteRecordBackupPlan请求参数结构体

    """

    def __init__(self):
        r"""
        :param _PlanId: 录像上云计划ID（从查询录像上云计划列表接口ListRecordBackupPlans中获取）
        :type PlanId: str
        """
        self._PlanId = None

    @property
    def PlanId(self):
        r"""录像上云计划ID（从查询录像上云计划列表接口ListRecordBackupPlans中获取）
        :rtype: str
        """
        return self._PlanId

    @PlanId.setter
    def PlanId(self, PlanId):
        self._PlanId = PlanId


    def _deserialize(self, params):
        self._PlanId = params.get("PlanId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DeleteRecordBackupPlanResponse(AbstractModel):
    r"""DeleteRecordBackupPlan返回参数结构体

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


class DeleteRecordBackupTemplateRequest(AbstractModel):
    r"""DeleteRecordBackupTemplate请求参数结构体

    """

    def __init__(self):
        r"""
        :param _TemplateId: 模板ID（从查询录像上云模板列表接口ListRecordBackupTemplates中获取）
        :type TemplateId: str
        """
        self._TemplateId = None

    @property
    def TemplateId(self):
        r"""模板ID（从查询录像上云模板列表接口ListRecordBackupTemplates中获取）
        :rtype: str
        """
        return self._TemplateId

    @TemplateId.setter
    def TemplateId(self, TemplateId):
        self._TemplateId = TemplateId


    def _deserialize(self, params):
        self._TemplateId = params.get("TemplateId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DeleteRecordBackupTemplateResponse(AbstractModel):
    r"""DeleteRecordBackupTemplate返回参数结构体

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


class DeleteRecordPlanRequest(AbstractModel):
    r"""DeleteRecordPlan请求参数结构体

    """

    def __init__(self):
        r"""
        :param _PlanId: 上云计划ID
        :type PlanId: str
        """
        self._PlanId = None

    @property
    def PlanId(self):
        r"""上云计划ID
        :rtype: str
        """
        return self._PlanId

    @PlanId.setter
    def PlanId(self, PlanId):
        self._PlanId = PlanId


    def _deserialize(self, params):
        self._PlanId = params.get("PlanId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DeleteRecordPlanResponse(AbstractModel):
    r"""DeleteRecordPlan返回参数结构体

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


class DeleteRecordRetrieveTaskRequest(AbstractModel):
    r"""DeleteRecordRetrieveTask请求参数结构体

    """

    def __init__(self):
        r"""
        :param _TaskId: 取回任务ID
        :type TaskId: str
        """
        self._TaskId = None

    @property
    def TaskId(self):
        r"""取回任务ID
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
        


class DeleteRecordRetrieveTaskResponse(AbstractModel):
    r"""DeleteRecordRetrieveTask返回参数结构体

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


class DeleteRecordTemplateRequest(AbstractModel):
    r"""DeleteRecordTemplate请求参数结构体

    """

    def __init__(self):
        r"""
        :param _TemplateId: 模板ID
        :type TemplateId: str
        """
        self._TemplateId = None

    @property
    def TemplateId(self):
        r"""模板ID
        :rtype: str
        """
        return self._TemplateId

    @TemplateId.setter
    def TemplateId(self, TemplateId):
        self._TemplateId = TemplateId


    def _deserialize(self, params):
        self._TemplateId = params.get("TemplateId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DeleteRecordTemplateResponse(AbstractModel):
    r"""DeleteRecordTemplate返回参数结构体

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


class DeleteTaskRequest(AbstractModel):
    r"""DeleteTask请求参数结构体

    """

    def __init__(self):
        r"""
        :param _TaskId: 任务ID
        :type TaskId: str
        """
        self._TaskId = None

    @property
    def TaskId(self):
        r"""任务ID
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
        


class DeleteTaskResponse(AbstractModel):
    r"""DeleteTask返回参数结构体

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


class DeleteUserDeviceRequest(AbstractModel):
    r"""DeleteUserDevice请求参数结构体

    """

    def __init__(self):
        r"""
        :param _DeviceId: 设备ID（从获取设备列表ListDevices接口中获取）
        :type DeviceId: str
        """
        self._DeviceId = None

    @property
    def DeviceId(self):
        r"""设备ID（从获取设备列表ListDevices接口中获取）
        :rtype: str
        """
        return self._DeviceId

    @DeviceId.setter
    def DeviceId(self, DeviceId):
        self._DeviceId = DeviceId


    def _deserialize(self, params):
        self._DeviceId = params.get("DeviceId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DeleteUserDeviceResponse(AbstractModel):
    r"""DeleteUserDevice返回参数结构体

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


class DeleteVLPlanRequest(AbstractModel):
    r"""DeleteVLPlan请求参数结构体

    """

    def __init__(self):
        r"""
        :param _VLPlanId: <p>计划 ID</p>
        :type VLPlanId: str
        """
        self._VLPlanId = None

    @property
    def VLPlanId(self):
        r"""<p>计划 ID</p>
        :rtype: str
        """
        return self._VLPlanId

    @VLPlanId.setter
    def VLPlanId(self, VLPlanId):
        self._VLPlanId = VLPlanId


    def _deserialize(self, params):
        self._VLPlanId = params.get("VLPlanId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DeleteVLPlanResponse(AbstractModel):
    r"""DeleteVLPlan返回参数结构体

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


class DeleteVLTemplateRequest(AbstractModel):
    r"""DeleteVLTemplate请求参数结构体

    """

    def __init__(self):
        r"""
        :param _VLTemplateId: <p>模板 ID</p>
        :type VLTemplateId: str
        """
        self._VLTemplateId = None

    @property
    def VLTemplateId(self):
        r"""<p>模板 ID</p>
        :rtype: str
        """
        return self._VLTemplateId

    @VLTemplateId.setter
    def VLTemplateId(self, VLTemplateId):
        self._VLTemplateId = VLTemplateId


    def _deserialize(self, params):
        self._VLTemplateId = params.get("VLTemplateId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DeleteVLTemplateResponse(AbstractModel):
    r"""DeleteVLTemplate返回参数结构体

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


class DeleteVideoSnapshotConfigRequest(AbstractModel):
    r"""DeleteVideoSnapshotConfig请求参数结构体

    """

    def __init__(self):
        r"""
        :param _ConfigId: <p>截图配置Id</p>
        :type ConfigId: str
        """
        self._ConfigId = None

    @property
    def ConfigId(self):
        r"""<p>截图配置Id</p>
        :rtype: str
        """
        return self._ConfigId

    @ConfigId.setter
    def ConfigId(self, ConfigId):
        self._ConfigId = ConfigId


    def _deserialize(self, params):
        self._ConfigId = params.get("ConfigId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DeleteVideoSnapshotConfigResponse(AbstractModel):
    r"""DeleteVideoSnapshotConfig返回参数结构体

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


class DeleteVideoSnapshotTemplateRequest(AbstractModel):
    r"""DeleteVideoSnapshotTemplate请求参数结构体

    """

    def __init__(self):
        r"""
        :param _TemplateId: <p>截图模板Id</p>
        :type TemplateId: str
        """
        self._TemplateId = None

    @property
    def TemplateId(self):
        r"""<p>截图模板Id</p>
        :rtype: str
        """
        return self._TemplateId

    @TemplateId.setter
    def TemplateId(self, TemplateId):
        self._TemplateId = TemplateId


    def _deserialize(self, params):
        self._TemplateId = params.get("TemplateId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DeleteVideoSnapshotTemplateResponse(AbstractModel):
    r"""DeleteVideoSnapshotTemplate返回参数结构体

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


class DescribeCNAMERequest(AbstractModel):
    r"""DescribeCNAME请求参数结构体

    """

    def __init__(self):
        r"""
        :param _ClusterId: 服务节点 ID（从查询域名可绑定服务节点接口DescribeDomainRegion中获取）
        :type ClusterId: str
        :param _DomainType: 域名类型，0:拉流域名 1:推流域名
        :type DomainType: int
        """
        self._ClusterId = None
        self._DomainType = None

    @property
    def ClusterId(self):
        r"""服务节点 ID（从查询域名可绑定服务节点接口DescribeDomainRegion中获取）
        :rtype: str
        """
        return self._ClusterId

    @ClusterId.setter
    def ClusterId(self, ClusterId):
        self._ClusterId = ClusterId

    @property
    def DomainType(self):
        r"""域名类型，0:拉流域名 1:推流域名
        :rtype: int
        """
        return self._DomainType

    @DomainType.setter
    def DomainType(self, DomainType):
        self._DomainType = DomainType


    def _deserialize(self, params):
        self._ClusterId = params.get("ClusterId")
        self._DomainType = params.get("DomainType")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeCNAMEResponse(AbstractModel):
    r"""DescribeCNAME返回参数结构体

    """

    def __init__(self):
        r"""
        :param _Data: CNAME 记录值
        :type Data: str
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._Data = None
        self._RequestId = None

    @property
    def Data(self):
        r"""CNAME 记录值
        :rtype: str
        """
        return self._Data

    @Data.setter
    def Data(self, Data):
        self._Data = Data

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
        self._Data = params.get("Data")
        self._RequestId = params.get("RequestId")


class DescribeDeviceAddrList(AbstractModel):
    r"""查询国标设备地址列表

    """

    def __init__(self):
        r"""
        :param _RemoteAddrs: 设备地址列表
        :type RemoteAddrs: list of RemoteAddrInfo
        """
        self._RemoteAddrs = None

    @property
    def RemoteAddrs(self):
        r"""设备地址列表
        :rtype: list of RemoteAddrInfo
        """
        return self._RemoteAddrs

    @RemoteAddrs.setter
    def RemoteAddrs(self, RemoteAddrs):
        self._RemoteAddrs = RemoteAddrs


    def _deserialize(self, params):
        if params.get("RemoteAddrs") is not None:
            self._RemoteAddrs = []
            for item in params.get("RemoteAddrs"):
                obj = RemoteAddrInfo()
                obj._deserialize(item)
                self._RemoteAddrs.append(obj)
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeDeviceChannelData(AbstractModel):
    r"""查询设备通道信息返回结果

    """

    def __init__(self):
        r"""
        :param _DeviceId: 设备 ID
        :type DeviceId: str
        :param _ChannelId: 通道 ID
        :type ChannelId: str
        :param _ChannelCode: 通道编码
        :type ChannelCode: str
        :param _Name: 通道名称
        :type Name: str
        :param _Status: 流状态（0:未传输,1:传输中）
        :type Status: int
        :param _PTZType: 是否可控 Ptz（0:不可控,1:可控）
        :type PTZType: int
        :param _Manufacturer: 通道厂商
        :type Manufacturer: str
        :param _Resolution: 通道支持分辨率（分辨率列表由‘/’隔开，国标协议样例（6/3），自定义样例（12800960/640480））
        :type Resolution: str
        :param _State: 通道在离线状态（0:离线,1:在线）
        :type State: int
        :param _Region: 所在地域
        :type Region: str
        """
        self._DeviceId = None
        self._ChannelId = None
        self._ChannelCode = None
        self._Name = None
        self._Status = None
        self._PTZType = None
        self._Manufacturer = None
        self._Resolution = None
        self._State = None
        self._Region = None

    @property
    def DeviceId(self):
        r"""设备 ID
        :rtype: str
        """
        return self._DeviceId

    @DeviceId.setter
    def DeviceId(self, DeviceId):
        self._DeviceId = DeviceId

    @property
    def ChannelId(self):
        r"""通道 ID
        :rtype: str
        """
        return self._ChannelId

    @ChannelId.setter
    def ChannelId(self, ChannelId):
        self._ChannelId = ChannelId

    @property
    def ChannelCode(self):
        r"""通道编码
        :rtype: str
        """
        return self._ChannelCode

    @ChannelCode.setter
    def ChannelCode(self, ChannelCode):
        self._ChannelCode = ChannelCode

    @property
    def Name(self):
        r"""通道名称
        :rtype: str
        """
        return self._Name

    @Name.setter
    def Name(self, Name):
        self._Name = Name

    @property
    def Status(self):
        r"""流状态（0:未传输,1:传输中）
        :rtype: int
        """
        return self._Status

    @Status.setter
    def Status(self, Status):
        self._Status = Status

    @property
    def PTZType(self):
        r"""是否可控 Ptz（0:不可控,1:可控）
        :rtype: int
        """
        return self._PTZType

    @PTZType.setter
    def PTZType(self, PTZType):
        self._PTZType = PTZType

    @property
    def Manufacturer(self):
        r"""通道厂商
        :rtype: str
        """
        return self._Manufacturer

    @Manufacturer.setter
    def Manufacturer(self, Manufacturer):
        self._Manufacturer = Manufacturer

    @property
    def Resolution(self):
        r"""通道支持分辨率（分辨率列表由‘/’隔开，国标协议样例（6/3），自定义样例（12800960/640480））
        :rtype: str
        """
        return self._Resolution

    @Resolution.setter
    def Resolution(self, Resolution):
        self._Resolution = Resolution

    @property
    def State(self):
        r"""通道在离线状态（0:离线,1:在线）
        :rtype: int
        """
        return self._State

    @State.setter
    def State(self, State):
        self._State = State

    @property
    def Region(self):
        r"""所在地域
        :rtype: str
        """
        return self._Region

    @Region.setter
    def Region(self, Region):
        self._Region = Region


    def _deserialize(self, params):
        self._DeviceId = params.get("DeviceId")
        self._ChannelId = params.get("ChannelId")
        self._ChannelCode = params.get("ChannelCode")
        self._Name = params.get("Name")
        self._Status = params.get("Status")
        self._PTZType = params.get("PTZType")
        self._Manufacturer = params.get("Manufacturer")
        self._Resolution = params.get("Resolution")
        self._State = params.get("State")
        self._Region = params.get("Region")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeDeviceChannelRequest(AbstractModel):
    r"""DescribeDeviceChannel请求参数结构体

    """

    def __init__(self):
        r"""
        :param _DeviceId: 设备ID（从获取设备列表接口ListDevices中获取）
        :type DeviceId: str
        """
        self._DeviceId = None

    @property
    def DeviceId(self):
        r"""设备ID（从获取设备列表接口ListDevices中获取）
        :rtype: str
        """
        return self._DeviceId

    @DeviceId.setter
    def DeviceId(self, DeviceId):
        self._DeviceId = DeviceId


    def _deserialize(self, params):
        self._DeviceId = params.get("DeviceId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeDeviceChannelResponse(AbstractModel):
    r"""DescribeDeviceChannel返回参数结构体

    """

    def __init__(self):
        r"""
        :param _Data: 返回结果
        :type Data: list of DescribeDeviceChannelData
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._Data = None
        self._RequestId = None

    @property
    def Data(self):
        r"""返回结果
        :rtype: list of DescribeDeviceChannelData
        """
        return self._Data

    @Data.setter
    def Data(self, Data):
        self._Data = Data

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
        if params.get("Data") is not None:
            self._Data = []
            for item in params.get("Data"):
                obj = DescribeDeviceChannelData()
                obj._deserialize(item)
                self._Data.append(obj)
        self._RequestId = params.get("RequestId")


class DescribeDeviceData(AbstractModel):
    r"""查询设备接口返回数据

    """

    def __init__(self):
        r"""
        :param _DeviceId: <p>设备ID</p>
        :type DeviceId: str
        :param _Code: <p>设备编码（国标设备即我们为设备生成的20位国标编码，rtmp 设备为10 位设备编码）</p>
        :type Code: str
        :param _Name: <p>设备名称</p>
        :type Name: str
        :param _AccessProtocol: <p>设备接入协议，1:RTMP,2:GB</p><p>枚举值：</p><ul><li>1： RTMP</li><li>2： GB</li></ul>
        :type AccessProtocol: int
        :param _Type: <p>设备类型，1:IPC,2:NVR</p>
        :type Type: int
        :param _ClusterId: <p>设备接入服务节点id</p>
        :type ClusterId: str
        :param _ClusterName: <p>设备接入服务节点名称</p>
        :type ClusterName: str
        :param _TransportProtocol: <p>设备流传输协议，1:UDP,2:TCP</p>
        :type TransportProtocol: int
        :param _Password: <p>设备密码</p>
        :type Password: str
        :param _Description: <p>设备描述</p>
        :type Description: str
        :param _SipId: <p>sip服务ID</p>
        :type SipId: str
        :param _SipDomain: <p>sip服务域</p>
        :type SipDomain: str
        :param _SipIp: <p>sip服务IP地址</p>
        :type SipIp: str
        :param _SipPort: <p>sip服务端口</p>
        :type SipPort: int
        :param _PushStreamUrl: <p>Rtmp设备推流地址(仅rtmp设备有效)</p>
        :type PushStreamUrl: str
        :param _Status: <p>设备状态，0:未注册,1:在线,2:离线,3:禁用</p>
        :type Status: int
        :param _OrganizationId: <p>设备所属组织ID</p>
        :type OrganizationId: str
        :param _GatewayId: <p>设备接入网关ID（已不再使用，保留用于兼容，可忽略）</p>
        :type GatewayId: str
        :param _GatewayName: <p>设备所属网关名称（已不再使用，保留用于兼容，可忽略）</p>
        :type GatewayName: str
        :param _ProtocolTypeName: <p>设备网关协议名称（已不再使用，保留用于兼容，可忽略）</p>
        :type ProtocolTypeName: str
        :param _ProtocolType: <p>网关接入协议类型（已不再使用，保留用于兼容，可忽略）</p>
        :type ProtocolType: int
        :param _Ip: <p>设备接入IP（已不再使用，保留用于兼容，可忽略）</p>
        :type Ip: str
        :param _Port: <p>设备Port（已不再使用，保留用于兼容，可忽略）</p>
        :type Port: int
        :param _Username: <p>设备用户名（已不再使用，保留用于兼容，可忽略）</p>
        :type Username: str
        :param _Region: <p>设备地域</p>
        :type Region: str
        :param _Manufacturer: <p>设备厂商</p>
        :type Manufacturer: str
        :param _AudioSwitch: <p>音频关开（0：关闭；1：开启）关闭时丢弃音频</p>
        :type AudioSwitch: int
        :param _SubscribeSwitch: <p>订阅开关（0：关闭；1：开启）默认开启，开启状态下会订阅设备通道变化，仅国标NVR设备有效</p>
        :type SubscribeSwitch: int
        :param _AppName: <p>RTMP推流地址自定义appName</p>
        :type AppName: str
        :param _StreamName: <p>RTMP推流地址自定义streamName</p>
        :type StreamName: str
        :param _SilentFrameSwitch: <p>是否开启静音帧（0：关闭；1 开启）</p>
        :type SilentFrameSwitch: int
        :param _PushStreamSecureUrl: <p>Rtmp设备安全认证推流地址(仅rtmp设备有效)</p>
        :type PushStreamSecureUrl: str
        :param _SipFQDN: <p>国标SIP域名</p>
        :type SipFQDN: str
        :param _SipCarrierEndpoints: <p>国标SIP三网IP地址</p>
        :type SipCarrierEndpoints: :class:`tencentcloud.iss.v20230517.models.SipCarrierEndpoints`
        :param _TimeSyncSwitch: <p>国标校时开关</p><p>枚举值：</p><ul><li>0： 关闭</li><li>1： 开启</li></ul><p>默认值： 1</p>
        :type TimeSyncSwitch: int
        """
        self._DeviceId = None
        self._Code = None
        self._Name = None
        self._AccessProtocol = None
        self._Type = None
        self._ClusterId = None
        self._ClusterName = None
        self._TransportProtocol = None
        self._Password = None
        self._Description = None
        self._SipId = None
        self._SipDomain = None
        self._SipIp = None
        self._SipPort = None
        self._PushStreamUrl = None
        self._Status = None
        self._OrganizationId = None
        self._GatewayId = None
        self._GatewayName = None
        self._ProtocolTypeName = None
        self._ProtocolType = None
        self._Ip = None
        self._Port = None
        self._Username = None
        self._Region = None
        self._Manufacturer = None
        self._AudioSwitch = None
        self._SubscribeSwitch = None
        self._AppName = None
        self._StreamName = None
        self._SilentFrameSwitch = None
        self._PushStreamSecureUrl = None
        self._SipFQDN = None
        self._SipCarrierEndpoints = None
        self._TimeSyncSwitch = None

    @property
    def DeviceId(self):
        r"""<p>设备ID</p>
        :rtype: str
        """
        return self._DeviceId

    @DeviceId.setter
    def DeviceId(self, DeviceId):
        self._DeviceId = DeviceId

    @property
    def Code(self):
        r"""<p>设备编码（国标设备即我们为设备生成的20位国标编码，rtmp 设备为10 位设备编码）</p>
        :rtype: str
        """
        return self._Code

    @Code.setter
    def Code(self, Code):
        self._Code = Code

    @property
    def Name(self):
        r"""<p>设备名称</p>
        :rtype: str
        """
        return self._Name

    @Name.setter
    def Name(self, Name):
        self._Name = Name

    @property
    def AccessProtocol(self):
        r"""<p>设备接入协议，1:RTMP,2:GB</p><p>枚举值：</p><ul><li>1： RTMP</li><li>2： GB</li></ul>
        :rtype: int
        """
        return self._AccessProtocol

    @AccessProtocol.setter
    def AccessProtocol(self, AccessProtocol):
        self._AccessProtocol = AccessProtocol

    @property
    def Type(self):
        r"""<p>设备类型，1:IPC,2:NVR</p>
        :rtype: int
        """
        return self._Type

    @Type.setter
    def Type(self, Type):
        self._Type = Type

    @property
    def ClusterId(self):
        r"""<p>设备接入服务节点id</p>
        :rtype: str
        """
        return self._ClusterId

    @ClusterId.setter
    def ClusterId(self, ClusterId):
        self._ClusterId = ClusterId

    @property
    def ClusterName(self):
        r"""<p>设备接入服务节点名称</p>
        :rtype: str
        """
        return self._ClusterName

    @ClusterName.setter
    def ClusterName(self, ClusterName):
        self._ClusterName = ClusterName

    @property
    def TransportProtocol(self):
        r"""<p>设备流传输协议，1:UDP,2:TCP</p>
        :rtype: int
        """
        return self._TransportProtocol

    @TransportProtocol.setter
    def TransportProtocol(self, TransportProtocol):
        self._TransportProtocol = TransportProtocol

    @property
    def Password(self):
        r"""<p>设备密码</p>
        :rtype: str
        """
        return self._Password

    @Password.setter
    def Password(self, Password):
        self._Password = Password

    @property
    def Description(self):
        r"""<p>设备描述</p>
        :rtype: str
        """
        return self._Description

    @Description.setter
    def Description(self, Description):
        self._Description = Description

    @property
    def SipId(self):
        r"""<p>sip服务ID</p>
        :rtype: str
        """
        return self._SipId

    @SipId.setter
    def SipId(self, SipId):
        self._SipId = SipId

    @property
    def SipDomain(self):
        r"""<p>sip服务域</p>
        :rtype: str
        """
        return self._SipDomain

    @SipDomain.setter
    def SipDomain(self, SipDomain):
        self._SipDomain = SipDomain

    @property
    def SipIp(self):
        r"""<p>sip服务IP地址</p>
        :rtype: str
        """
        return self._SipIp

    @SipIp.setter
    def SipIp(self, SipIp):
        self._SipIp = SipIp

    @property
    def SipPort(self):
        r"""<p>sip服务端口</p>
        :rtype: int
        """
        return self._SipPort

    @SipPort.setter
    def SipPort(self, SipPort):
        self._SipPort = SipPort

    @property
    def PushStreamUrl(self):
        r"""<p>Rtmp设备推流地址(仅rtmp设备有效)</p>
        :rtype: str
        """
        return self._PushStreamUrl

    @PushStreamUrl.setter
    def PushStreamUrl(self, PushStreamUrl):
        self._PushStreamUrl = PushStreamUrl

    @property
    def Status(self):
        r"""<p>设备状态，0:未注册,1:在线,2:离线,3:禁用</p>
        :rtype: int
        """
        return self._Status

    @Status.setter
    def Status(self, Status):
        self._Status = Status

    @property
    def OrganizationId(self):
        r"""<p>设备所属组织ID</p>
        :rtype: str
        """
        return self._OrganizationId

    @OrganizationId.setter
    def OrganizationId(self, OrganizationId):
        self._OrganizationId = OrganizationId

    @property
    def GatewayId(self):
        r"""<p>设备接入网关ID（已不再使用，保留用于兼容，可忽略）</p>
        :rtype: str
        """
        return self._GatewayId

    @GatewayId.setter
    def GatewayId(self, GatewayId):
        self._GatewayId = GatewayId

    @property
    def GatewayName(self):
        r"""<p>设备所属网关名称（已不再使用，保留用于兼容，可忽略）</p>
        :rtype: str
        """
        return self._GatewayName

    @GatewayName.setter
    def GatewayName(self, GatewayName):
        self._GatewayName = GatewayName

    @property
    def ProtocolTypeName(self):
        r"""<p>设备网关协议名称（已不再使用，保留用于兼容，可忽略）</p>
        :rtype: str
        """
        return self._ProtocolTypeName

    @ProtocolTypeName.setter
    def ProtocolTypeName(self, ProtocolTypeName):
        self._ProtocolTypeName = ProtocolTypeName

    @property
    def ProtocolType(self):
        r"""<p>网关接入协议类型（已不再使用，保留用于兼容，可忽略）</p>
        :rtype: int
        """
        return self._ProtocolType

    @ProtocolType.setter
    def ProtocolType(self, ProtocolType):
        self._ProtocolType = ProtocolType

    @property
    def Ip(self):
        r"""<p>设备接入IP（已不再使用，保留用于兼容，可忽略）</p>
        :rtype: str
        """
        return self._Ip

    @Ip.setter
    def Ip(self, Ip):
        self._Ip = Ip

    @property
    def Port(self):
        r"""<p>设备Port（已不再使用，保留用于兼容，可忽略）</p>
        :rtype: int
        """
        return self._Port

    @Port.setter
    def Port(self, Port):
        self._Port = Port

    @property
    def Username(self):
        r"""<p>设备用户名（已不再使用，保留用于兼容，可忽略）</p>
        :rtype: str
        """
        return self._Username

    @Username.setter
    def Username(self, Username):
        self._Username = Username

    @property
    def Region(self):
        r"""<p>设备地域</p>
        :rtype: str
        """
        return self._Region

    @Region.setter
    def Region(self, Region):
        self._Region = Region

    @property
    def Manufacturer(self):
        r"""<p>设备厂商</p>
        :rtype: str
        """
        return self._Manufacturer

    @Manufacturer.setter
    def Manufacturer(self, Manufacturer):
        self._Manufacturer = Manufacturer

    @property
    def AudioSwitch(self):
        r"""<p>音频关开（0：关闭；1：开启）关闭时丢弃音频</p>
        :rtype: int
        """
        return self._AudioSwitch

    @AudioSwitch.setter
    def AudioSwitch(self, AudioSwitch):
        self._AudioSwitch = AudioSwitch

    @property
    def SubscribeSwitch(self):
        r"""<p>订阅开关（0：关闭；1：开启）默认开启，开启状态下会订阅设备通道变化，仅国标NVR设备有效</p>
        :rtype: int
        """
        return self._SubscribeSwitch

    @SubscribeSwitch.setter
    def SubscribeSwitch(self, SubscribeSwitch):
        self._SubscribeSwitch = SubscribeSwitch

    @property
    def AppName(self):
        r"""<p>RTMP推流地址自定义appName</p>
        :rtype: str
        """
        return self._AppName

    @AppName.setter
    def AppName(self, AppName):
        self._AppName = AppName

    @property
    def StreamName(self):
        r"""<p>RTMP推流地址自定义streamName</p>
        :rtype: str
        """
        return self._StreamName

    @StreamName.setter
    def StreamName(self, StreamName):
        self._StreamName = StreamName

    @property
    def SilentFrameSwitch(self):
        r"""<p>是否开启静音帧（0：关闭；1 开启）</p>
        :rtype: int
        """
        return self._SilentFrameSwitch

    @SilentFrameSwitch.setter
    def SilentFrameSwitch(self, SilentFrameSwitch):
        self._SilentFrameSwitch = SilentFrameSwitch

    @property
    def PushStreamSecureUrl(self):
        r"""<p>Rtmp设备安全认证推流地址(仅rtmp设备有效)</p>
        :rtype: str
        """
        return self._PushStreamSecureUrl

    @PushStreamSecureUrl.setter
    def PushStreamSecureUrl(self, PushStreamSecureUrl):
        self._PushStreamSecureUrl = PushStreamSecureUrl

    @property
    def SipFQDN(self):
        r"""<p>国标SIP域名</p>
        :rtype: str
        """
        return self._SipFQDN

    @SipFQDN.setter
    def SipFQDN(self, SipFQDN):
        self._SipFQDN = SipFQDN

    @property
    def SipCarrierEndpoints(self):
        r"""<p>国标SIP三网IP地址</p>
        :rtype: :class:`tencentcloud.iss.v20230517.models.SipCarrierEndpoints`
        """
        return self._SipCarrierEndpoints

    @SipCarrierEndpoints.setter
    def SipCarrierEndpoints(self, SipCarrierEndpoints):
        self._SipCarrierEndpoints = SipCarrierEndpoints

    @property
    def TimeSyncSwitch(self):
        r"""<p>国标校时开关</p><p>枚举值：</p><ul><li>0： 关闭</li><li>1： 开启</li></ul><p>默认值： 1</p>
        :rtype: int
        """
        return self._TimeSyncSwitch

    @TimeSyncSwitch.setter
    def TimeSyncSwitch(self, TimeSyncSwitch):
        self._TimeSyncSwitch = TimeSyncSwitch


    def _deserialize(self, params):
        self._DeviceId = params.get("DeviceId")
        self._Code = params.get("Code")
        self._Name = params.get("Name")
        self._AccessProtocol = params.get("AccessProtocol")
        self._Type = params.get("Type")
        self._ClusterId = params.get("ClusterId")
        self._ClusterName = params.get("ClusterName")
        self._TransportProtocol = params.get("TransportProtocol")
        self._Password = params.get("Password")
        self._Description = params.get("Description")
        self._SipId = params.get("SipId")
        self._SipDomain = params.get("SipDomain")
        self._SipIp = params.get("SipIp")
        self._SipPort = params.get("SipPort")
        self._PushStreamUrl = params.get("PushStreamUrl")
        self._Status = params.get("Status")
        self._OrganizationId = params.get("OrganizationId")
        self._GatewayId = params.get("GatewayId")
        self._GatewayName = params.get("GatewayName")
        self._ProtocolTypeName = params.get("ProtocolTypeName")
        self._ProtocolType = params.get("ProtocolType")
        self._Ip = params.get("Ip")
        self._Port = params.get("Port")
        self._Username = params.get("Username")
        self._Region = params.get("Region")
        self._Manufacturer = params.get("Manufacturer")
        self._AudioSwitch = params.get("AudioSwitch")
        self._SubscribeSwitch = params.get("SubscribeSwitch")
        self._AppName = params.get("AppName")
        self._StreamName = params.get("StreamName")
        self._SilentFrameSwitch = params.get("SilentFrameSwitch")
        self._PushStreamSecureUrl = params.get("PushStreamSecureUrl")
        self._SipFQDN = params.get("SipFQDN")
        if params.get("SipCarrierEndpoints") is not None:
            self._SipCarrierEndpoints = SipCarrierEndpoints()
            self._SipCarrierEndpoints._deserialize(params.get("SipCarrierEndpoints"))
        self._TimeSyncSwitch = params.get("TimeSyncSwitch")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeDeviceListData(AbstractModel):
    r"""批量查询设备接口返回数据

    """

    def __init__(self):
        r"""
        :param _List: 设备详情列表
        :type List: list of DescribeDeviceData
        """
        self._List = None

    @property
    def List(self):
        r"""设备详情列表
        :rtype: list of DescribeDeviceData
        """
        return self._List

    @List.setter
    def List(self, List):
        self._List = List


    def _deserialize(self, params):
        if params.get("List") is not None:
            self._List = []
            for item in params.get("List"):
                obj = DescribeDeviceData()
                obj._deserialize(item)
                self._List.append(obj)
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeDevicePresetData(AbstractModel):
    r"""查询设备预置位返回数据

    """

    def __init__(self):
        r"""
        :param _Index: 预置位索引    只支持1-10的索引
        :type Index: int
        :param _Name: 预置位名称
        :type Name: str
        """
        self._Index = None
        self._Name = None

    @property
    def Index(self):
        r"""预置位索引    只支持1-10的索引
        :rtype: int
        """
        return self._Index

    @Index.setter
    def Index(self, Index):
        self._Index = Index

    @property
    def Name(self):
        r"""预置位名称
        :rtype: str
        """
        return self._Name

    @Name.setter
    def Name(self, Name):
        self._Name = Name


    def _deserialize(self, params):
        self._Index = params.get("Index")
        self._Name = params.get("Name")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeDevicePresetRequest(AbstractModel):
    r"""DescribeDevicePreset请求参数结构体

    """

    def __init__(self):
        r"""
        :param _ChannelId: 通道ID（从通道查询接口DescribeDeviceChannel中获取）
        :type ChannelId: str
        """
        self._ChannelId = None

    @property
    def ChannelId(self):
        r"""通道ID（从通道查询接口DescribeDeviceChannel中获取）
        :rtype: str
        """
        return self._ChannelId

    @ChannelId.setter
    def ChannelId(self, ChannelId):
        self._ChannelId = ChannelId


    def _deserialize(self, params):
        self._ChannelId = params.get("ChannelId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeDevicePresetResponse(AbstractModel):
    r"""DescribeDevicePreset返回参数结构体

    """

    def __init__(self):
        r"""
        :param _Data: 返回数据
        :type Data: list of DescribeDevicePresetData
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._Data = None
        self._RequestId = None

    @property
    def Data(self):
        r"""返回数据
        :rtype: list of DescribeDevicePresetData
        """
        return self._Data

    @Data.setter
    def Data(self, Data):
        self._Data = Data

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
        if params.get("Data") is not None:
            self._Data = []
            for item in params.get("Data"):
                obj = DescribeDevicePresetData()
                obj._deserialize(item)
                self._Data.append(obj)
        self._RequestId = params.get("RequestId")


class DescribeDeviceRegion(AbstractModel):
    r"""查询设备可接入集群信息

    """

    def __init__(self):
        r"""
        :param _Label: 服务节点描述
        :type Label: str
        :param _Value: 服务节点 ID（对应为其他接口中所需的 ClusterId）
        :type Value: str
        :param _Region: 地域信息
        :type Region: str
        """
        self._Label = None
        self._Value = None
        self._Region = None

    @property
    def Label(self):
        r"""服务节点描述
        :rtype: str
        """
        return self._Label

    @Label.setter
    def Label(self, Label):
        self._Label = Label

    @property
    def Value(self):
        r"""服务节点 ID（对应为其他接口中所需的 ClusterId）
        :rtype: str
        """
        return self._Value

    @Value.setter
    def Value(self, Value):
        self._Value = Value

    @property
    def Region(self):
        r"""地域信息
        :rtype: str
        """
        return self._Region

    @Region.setter
    def Region(self, Region):
        self._Region = Region


    def _deserialize(self, params):
        self._Label = params.get("Label")
        self._Value = params.get("Value")
        self._Region = params.get("Region")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeDeviceRegionRequest(AbstractModel):
    r"""DescribeDeviceRegion请求参数结构体

    """


class DescribeDeviceRegionResponse(AbstractModel):
    r"""DescribeDeviceRegion返回参数结构体

    """

    def __init__(self):
        r"""
        :param _Data: 返回数据
        :type Data: list of DescribeDeviceRegion
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._Data = None
        self._RequestId = None

    @property
    def Data(self):
        r"""返回数据
        :rtype: list of DescribeDeviceRegion
        """
        return self._Data

    @Data.setter
    def Data(self, Data):
        self._Data = Data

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
        if params.get("Data") is not None:
            self._Data = []
            for item in params.get("Data"):
                obj = DescribeDeviceRegion()
                obj._deserialize(item)
                self._Data.append(obj)
        self._RequestId = params.get("RequestId")


class DescribeDomainData(AbstractModel):
    r"""查询域名详情数据

    """

    def __init__(self):
        r"""
        :param _Id: 域名ID
        :type Id: str
        :param _PlayDomain: 播放域名
        :type PlayDomain: str
        :param _InternalDomain: CNAME 记录值
        :type InternalDomain: str
        :param _HaveCert: 是否上传证书（0：否，1：是）
        :type HaveCert: int
        :param _ClusterId: 服务节点 ID
        :type ClusterId: str
        :param _ClusterName: 服务节点名称
        :type ClusterName: str
        :param _AppId: 用户ID
        :type AppId: int
        :param _CertId: 证书ID
        :type CertId: str
        :param _DomainType: 域名类型 0:拉流域名 1:推流域名
        :type DomainType: int
        """
        self._Id = None
        self._PlayDomain = None
        self._InternalDomain = None
        self._HaveCert = None
        self._ClusterId = None
        self._ClusterName = None
        self._AppId = None
        self._CertId = None
        self._DomainType = None

    @property
    def Id(self):
        r"""域名ID
        :rtype: str
        """
        return self._Id

    @Id.setter
    def Id(self, Id):
        self._Id = Id

    @property
    def PlayDomain(self):
        r"""播放域名
        :rtype: str
        """
        return self._PlayDomain

    @PlayDomain.setter
    def PlayDomain(self, PlayDomain):
        self._PlayDomain = PlayDomain

    @property
    def InternalDomain(self):
        r"""CNAME 记录值
        :rtype: str
        """
        return self._InternalDomain

    @InternalDomain.setter
    def InternalDomain(self, InternalDomain):
        self._InternalDomain = InternalDomain

    @property
    def HaveCert(self):
        r"""是否上传证书（0：否，1：是）
        :rtype: int
        """
        return self._HaveCert

    @HaveCert.setter
    def HaveCert(self, HaveCert):
        self._HaveCert = HaveCert

    @property
    def ClusterId(self):
        r"""服务节点 ID
        :rtype: str
        """
        return self._ClusterId

    @ClusterId.setter
    def ClusterId(self, ClusterId):
        self._ClusterId = ClusterId

    @property
    def ClusterName(self):
        r"""服务节点名称
        :rtype: str
        """
        return self._ClusterName

    @ClusterName.setter
    def ClusterName(self, ClusterName):
        self._ClusterName = ClusterName

    @property
    def AppId(self):
        r"""用户ID
        :rtype: int
        """
        return self._AppId

    @AppId.setter
    def AppId(self, AppId):
        self._AppId = AppId

    @property
    def CertId(self):
        r"""证书ID
        :rtype: str
        """
        return self._CertId

    @CertId.setter
    def CertId(self, CertId):
        self._CertId = CertId

    @property
    def DomainType(self):
        r"""域名类型 0:拉流域名 1:推流域名
        :rtype: int
        """
        return self._DomainType

    @DomainType.setter
    def DomainType(self, DomainType):
        self._DomainType = DomainType


    def _deserialize(self, params):
        self._Id = params.get("Id")
        self._PlayDomain = params.get("PlayDomain")
        self._InternalDomain = params.get("InternalDomain")
        self._HaveCert = params.get("HaveCert")
        self._ClusterId = params.get("ClusterId")
        self._ClusterName = params.get("ClusterName")
        self._AppId = params.get("AppId")
        self._CertId = params.get("CertId")
        self._DomainType = params.get("DomainType")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeDomainRegionData(AbstractModel):
    r"""查询域名可绑定集群数据

    """

    def __init__(self):
        r"""
        :param _Label: 服务节点描述
        :type Label: str
        :param _Value: 服务节点 ID（对应为其他接口中所需的 ClusterId）
        :type Value: str
        :param _Region: 地域信息
        :type Region: str
        """
        self._Label = None
        self._Value = None
        self._Region = None

    @property
    def Label(self):
        r"""服务节点描述
        :rtype: str
        """
        return self._Label

    @Label.setter
    def Label(self, Label):
        self._Label = Label

    @property
    def Value(self):
        r"""服务节点 ID（对应为其他接口中所需的 ClusterId）
        :rtype: str
        """
        return self._Value

    @Value.setter
    def Value(self, Value):
        self._Value = Value

    @property
    def Region(self):
        r"""地域信息
        :rtype: str
        """
        return self._Region

    @Region.setter
    def Region(self, Region):
        self._Region = Region


    def _deserialize(self, params):
        self._Label = params.get("Label")
        self._Value = params.get("Value")
        self._Region = params.get("Region")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeDomainRegionRequest(AbstractModel):
    r"""DescribeDomainRegion请求参数结构体

    """


class DescribeDomainRegionResponse(AbstractModel):
    r"""DescribeDomainRegion返回参数结构体

    """

    def __init__(self):
        r"""
        :param _Data: 返回数据
        :type Data: list of DescribeDomainRegionData
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._Data = None
        self._RequestId = None

    @property
    def Data(self):
        r"""返回数据
        :rtype: list of DescribeDomainRegionData
        """
        return self._Data

    @Data.setter
    def Data(self, Data):
        self._Data = Data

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
        if params.get("Data") is not None:
            self._Data = []
            for item in params.get("Data"):
                obj = DescribeDomainRegionData()
                obj._deserialize(item)
                self._Data.append(obj)
        self._RequestId = params.get("RequestId")


class DescribeDomainRequest(AbstractModel):
    r"""DescribeDomain请求参数结构体

    """


class DescribeDomainResponse(AbstractModel):
    r"""DescribeDomain返回参数结构体

    """

    def __init__(self):
        r"""
        :param _Data: 返回数据
        :type Data: list of DescribeDomainData
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._Data = None
        self._RequestId = None

    @property
    def Data(self):
        r"""返回数据
        :rtype: list of DescribeDomainData
        """
        return self._Data

    @Data.setter
    def Data(self, Data):
        self._Data = Data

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
        if params.get("Data") is not None:
            self._Data = []
            for item in params.get("Data"):
                obj = DescribeDomainData()
                obj._deserialize(item)
                self._Data.append(obj)
        self._RequestId = params.get("RequestId")


class DescribeGBDeviceAddrRequest(AbstractModel):
    r"""DescribeGBDeviceAddr请求参数结构体

    """

    def __init__(self):
        r"""
        :param _DeviceIds: 设备ID列表
        :type DeviceIds: list of str
        """
        self._DeviceIds = None

    @property
    def DeviceIds(self):
        r"""设备ID列表
        :rtype: list of str
        """
        return self._DeviceIds

    @DeviceIds.setter
    def DeviceIds(self, DeviceIds):
        self._DeviceIds = DeviceIds


    def _deserialize(self, params):
        self._DeviceIds = params.get("DeviceIds")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeGBDeviceAddrResponse(AbstractModel):
    r"""DescribeGBDeviceAddr返回参数结构体

    """

    def __init__(self):
        r"""
        :param _Data: 无
        :type Data: :class:`tencentcloud.iss.v20230517.models.DescribeDeviceAddrList`
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._Data = None
        self._RequestId = None

    @property
    def Data(self):
        r"""无
        :rtype: :class:`tencentcloud.iss.v20230517.models.DescribeDeviceAddrList`
        """
        return self._Data

    @Data.setter
    def Data(self, Data):
        self._Data = Data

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
        if params.get("Data") is not None:
            self._Data = DescribeDeviceAddrList()
            self._Data._deserialize(params.get("Data"))
        self._RequestId = params.get("RequestId")


class DescribeOrganizationData(AbstractModel):
    r"""查询组织数据返回结果

    """

    def __init__(self):
        r"""
        :param _OrganizationId: 组织 ID
        :type OrganizationId: str
        :param _Name: 组织名称
        :type Name: str
        :param _ParentId: 组织父节点 ID
        :type ParentId: str
        :param _Level: 组织层级
        :type Level: int
        :param _AppId: 用户id
        :type AppId: int
        :param _ParentIds: 组织结构
        :type ParentIds: str
        :param _Total: 设备总数
        :type Total: int
        :param _Online: 设备在线数量
        :type Online: int
        """
        self._OrganizationId = None
        self._Name = None
        self._ParentId = None
        self._Level = None
        self._AppId = None
        self._ParentIds = None
        self._Total = None
        self._Online = None

    @property
    def OrganizationId(self):
        r"""组织 ID
        :rtype: str
        """
        return self._OrganizationId

    @OrganizationId.setter
    def OrganizationId(self, OrganizationId):
        self._OrganizationId = OrganizationId

    @property
    def Name(self):
        r"""组织名称
        :rtype: str
        """
        return self._Name

    @Name.setter
    def Name(self, Name):
        self._Name = Name

    @property
    def ParentId(self):
        r"""组织父节点 ID
        :rtype: str
        """
        return self._ParentId

    @ParentId.setter
    def ParentId(self, ParentId):
        self._ParentId = ParentId

    @property
    def Level(self):
        r"""组织层级
        :rtype: int
        """
        return self._Level

    @Level.setter
    def Level(self, Level):
        self._Level = Level

    @property
    def AppId(self):
        r"""用户id
        :rtype: int
        """
        return self._AppId

    @AppId.setter
    def AppId(self, AppId):
        self._AppId = AppId

    @property
    def ParentIds(self):
        r"""组织结构
        :rtype: str
        """
        return self._ParentIds

    @ParentIds.setter
    def ParentIds(self, ParentIds):
        self._ParentIds = ParentIds

    @property
    def Total(self):
        r"""设备总数
        :rtype: int
        """
        return self._Total

    @Total.setter
    def Total(self, Total):
        self._Total = Total

    @property
    def Online(self):
        r"""设备在线数量
        :rtype: int
        """
        return self._Online

    @Online.setter
    def Online(self, Online):
        self._Online = Online


    def _deserialize(self, params):
        self._OrganizationId = params.get("OrganizationId")
        self._Name = params.get("Name")
        self._ParentId = params.get("ParentId")
        self._Level = params.get("Level")
        self._AppId = params.get("AppId")
        self._ParentIds = params.get("ParentIds")
        self._Total = params.get("Total")
        self._Online = params.get("Online")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeOrganizationRequest(AbstractModel):
    r"""DescribeOrganization请求参数结构体

    """


class DescribeOrganizationResponse(AbstractModel):
    r"""DescribeOrganization返回参数结构体

    """

    def __init__(self):
        r"""
        :param _Data: 返回数据
        :type Data: list of DescribeOrganizationData
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._Data = None
        self._RequestId = None

    @property
    def Data(self):
        r"""返回数据
        :rtype: list of DescribeOrganizationData
        """
        return self._Data

    @Data.setter
    def Data(self, Data):
        self._Data = Data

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
        if params.get("Data") is not None:
            self._Data = []
            for item in params.get("Data"):
                obj = DescribeOrganizationData()
                obj._deserialize(item)
                self._Data.append(obj)
        self._RequestId = params.get("RequestId")


class DescribeRecordBackupPlanData(AbstractModel):
    r"""查询录像上云计划返回数据

    """

    def __init__(self):
        r"""
        :param _PlanId: 录像上云计划ID
        :type PlanId: str
        :param _PlanName: 录像上云计划名称
        :type PlanName: str
        :param _TemplateId: 录像上云模板ID
        :type TemplateId: str
        :param _Describe: 录像上云计划描述
        :type Describe: str
        :param _LifeCycle: 云文件生命周期
        :type LifeCycle: :class:`tencentcloud.iss.v20230517.models.LifeCycleData`
        :param _Status: 录像上云计划状态，1:正常使用中，0:删除中，无法使用
        :type Status: int
        :param _ChannelCount: 通道数量
        :type ChannelCount: int
        :param _CreateAt: 创建时间
        :type CreateAt: str
        :param _UpdateAt: 修改时间
        :type UpdateAt: str
        """
        self._PlanId = None
        self._PlanName = None
        self._TemplateId = None
        self._Describe = None
        self._LifeCycle = None
        self._Status = None
        self._ChannelCount = None
        self._CreateAt = None
        self._UpdateAt = None

    @property
    def PlanId(self):
        r"""录像上云计划ID
        :rtype: str
        """
        return self._PlanId

    @PlanId.setter
    def PlanId(self, PlanId):
        self._PlanId = PlanId

    @property
    def PlanName(self):
        r"""录像上云计划名称
        :rtype: str
        """
        return self._PlanName

    @PlanName.setter
    def PlanName(self, PlanName):
        self._PlanName = PlanName

    @property
    def TemplateId(self):
        r"""录像上云模板ID
        :rtype: str
        """
        return self._TemplateId

    @TemplateId.setter
    def TemplateId(self, TemplateId):
        self._TemplateId = TemplateId

    @property
    def Describe(self):
        r"""录像上云计划描述
        :rtype: str
        """
        return self._Describe

    @Describe.setter
    def Describe(self, Describe):
        self._Describe = Describe

    @property
    def LifeCycle(self):
        r"""云文件生命周期
        :rtype: :class:`tencentcloud.iss.v20230517.models.LifeCycleData`
        """
        return self._LifeCycle

    @LifeCycle.setter
    def LifeCycle(self, LifeCycle):
        self._LifeCycle = LifeCycle

    @property
    def Status(self):
        r"""录像上云计划状态，1:正常使用中，0:删除中，无法使用
        :rtype: int
        """
        return self._Status

    @Status.setter
    def Status(self, Status):
        self._Status = Status

    @property
    def ChannelCount(self):
        r"""通道数量
        :rtype: int
        """
        return self._ChannelCount

    @ChannelCount.setter
    def ChannelCount(self, ChannelCount):
        self._ChannelCount = ChannelCount

    @property
    def CreateAt(self):
        r"""创建时间
        :rtype: str
        """
        return self._CreateAt

    @CreateAt.setter
    def CreateAt(self, CreateAt):
        self._CreateAt = CreateAt

    @property
    def UpdateAt(self):
        r"""修改时间
        :rtype: str
        """
        return self._UpdateAt

    @UpdateAt.setter
    def UpdateAt(self, UpdateAt):
        self._UpdateAt = UpdateAt


    def _deserialize(self, params):
        self._PlanId = params.get("PlanId")
        self._PlanName = params.get("PlanName")
        self._TemplateId = params.get("TemplateId")
        self._Describe = params.get("Describe")
        if params.get("LifeCycle") is not None:
            self._LifeCycle = LifeCycleData()
            self._LifeCycle._deserialize(params.get("LifeCycle"))
        self._Status = params.get("Status")
        self._ChannelCount = params.get("ChannelCount")
        self._CreateAt = params.get("CreateAt")
        self._UpdateAt = params.get("UpdateAt")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeRecordBackupPlanRequest(AbstractModel):
    r"""DescribeRecordBackupPlan请求参数结构体

    """

    def __init__(self):
        r"""
        :param _PlanId: 录像上云计划ID（从查询录像上云计划列表接口ListRecordBackupPlans中获取）
        :type PlanId: str
        """
        self._PlanId = None

    @property
    def PlanId(self):
        r"""录像上云计划ID（从查询录像上云计划列表接口ListRecordBackupPlans中获取）
        :rtype: str
        """
        return self._PlanId

    @PlanId.setter
    def PlanId(self, PlanId):
        self._PlanId = PlanId


    def _deserialize(self, params):
        self._PlanId = params.get("PlanId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeRecordBackupPlanResponse(AbstractModel):
    r"""DescribeRecordBackupPlan返回参数结构体

    """

    def __init__(self):
        r"""
        :param _Data: 返回数据
        :type Data: :class:`tencentcloud.iss.v20230517.models.DescribeRecordBackupPlanData`
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._Data = None
        self._RequestId = None

    @property
    def Data(self):
        r"""返回数据
        :rtype: :class:`tencentcloud.iss.v20230517.models.DescribeRecordBackupPlanData`
        """
        return self._Data

    @Data.setter
    def Data(self, Data):
        self._Data = Data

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
        if params.get("Data") is not None:
            self._Data = DescribeRecordBackupPlanData()
            self._Data._deserialize(params.get("Data"))
        self._RequestId = params.get("RequestId")


class DescribeRecordBackupTemplateData(AbstractModel):
    r"""查询录像上云模板返回数据

    """

    def __init__(self):
        r"""
        :param _TemplateId: <p>模板ID</p>
        :type TemplateId: str
        :param _TemplateName: <p>模板名称</p>
        :type TemplateName: str
        :param _TimeSections: <p>上云时间段（按周进行设置，支持一天设置多个时间段，每个时间段不小于10分钟）</p>
        :type TimeSections: list of RecordTemplateTimeSections
        :param _DevTimeSections: <p>录像时间段（按周进行设置，支持一天设置多个时间段，每个时间段不小于10分钟）</p>
        :type DevTimeSections: list of RecordTemplateTimeSections
        :param _Scale: <p>上云倍速（支持1，2，4倍速）</p>
        :type Scale: int
        :param _CreateAt: <p>创建时间</p>
        :type CreateAt: str
        :param _UpdateAt: <p>更新时间</p>
        :type UpdateAt: str
        :param _DayOffset: <p>周期偏移量，默认1，表示拉取昨天的设备录像，0表示取去今天的设备录像，3表示拉取前天的设备录像</p>
        :type DayOffset: int
        """
        self._TemplateId = None
        self._TemplateName = None
        self._TimeSections = None
        self._DevTimeSections = None
        self._Scale = None
        self._CreateAt = None
        self._UpdateAt = None
        self._DayOffset = None

    @property
    def TemplateId(self):
        r"""<p>模板ID</p>
        :rtype: str
        """
        return self._TemplateId

    @TemplateId.setter
    def TemplateId(self, TemplateId):
        self._TemplateId = TemplateId

    @property
    def TemplateName(self):
        r"""<p>模板名称</p>
        :rtype: str
        """
        return self._TemplateName

    @TemplateName.setter
    def TemplateName(self, TemplateName):
        self._TemplateName = TemplateName

    @property
    def TimeSections(self):
        r"""<p>上云时间段（按周进行设置，支持一天设置多个时间段，每个时间段不小于10分钟）</p>
        :rtype: list of RecordTemplateTimeSections
        """
        return self._TimeSections

    @TimeSections.setter
    def TimeSections(self, TimeSections):
        self._TimeSections = TimeSections

    @property
    def DevTimeSections(self):
        r"""<p>录像时间段（按周进行设置，支持一天设置多个时间段，每个时间段不小于10分钟）</p>
        :rtype: list of RecordTemplateTimeSections
        """
        return self._DevTimeSections

    @DevTimeSections.setter
    def DevTimeSections(self, DevTimeSections):
        self._DevTimeSections = DevTimeSections

    @property
    def Scale(self):
        r"""<p>上云倍速（支持1，2，4倍速）</p>
        :rtype: int
        """
        return self._Scale

    @Scale.setter
    def Scale(self, Scale):
        self._Scale = Scale

    @property
    def CreateAt(self):
        r"""<p>创建时间</p>
        :rtype: str
        """
        return self._CreateAt

    @CreateAt.setter
    def CreateAt(self, CreateAt):
        self._CreateAt = CreateAt

    @property
    def UpdateAt(self):
        r"""<p>更新时间</p>
        :rtype: str
        """
        return self._UpdateAt

    @UpdateAt.setter
    def UpdateAt(self, UpdateAt):
        self._UpdateAt = UpdateAt

    @property
    def DayOffset(self):
        r"""<p>周期偏移量，默认1，表示拉取昨天的设备录像，0表示取去今天的设备录像，3表示拉取前天的设备录像</p>
        :rtype: int
        """
        return self._DayOffset

    @DayOffset.setter
    def DayOffset(self, DayOffset):
        self._DayOffset = DayOffset


    def _deserialize(self, params):
        self._TemplateId = params.get("TemplateId")
        self._TemplateName = params.get("TemplateName")
        if params.get("TimeSections") is not None:
            self._TimeSections = []
            for item in params.get("TimeSections"):
                obj = RecordTemplateTimeSections()
                obj._deserialize(item)
                self._TimeSections.append(obj)
        if params.get("DevTimeSections") is not None:
            self._DevTimeSections = []
            for item in params.get("DevTimeSections"):
                obj = RecordTemplateTimeSections()
                obj._deserialize(item)
                self._DevTimeSections.append(obj)
        self._Scale = params.get("Scale")
        self._CreateAt = params.get("CreateAt")
        self._UpdateAt = params.get("UpdateAt")
        self._DayOffset = params.get("DayOffset")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeRecordBackupTemplateRequest(AbstractModel):
    r"""DescribeRecordBackupTemplate请求参数结构体

    """

    def __init__(self):
        r"""
        :param _TemplateId: 模板ID（从查询录像上云模板列表接口ListRecordBackupTemplates中获取）
        :type TemplateId: str
        """
        self._TemplateId = None

    @property
    def TemplateId(self):
        r"""模板ID（从查询录像上云模板列表接口ListRecordBackupTemplates中获取）
        :rtype: str
        """
        return self._TemplateId

    @TemplateId.setter
    def TemplateId(self, TemplateId):
        self._TemplateId = TemplateId


    def _deserialize(self, params):
        self._TemplateId = params.get("TemplateId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeRecordBackupTemplateResponse(AbstractModel):
    r"""DescribeRecordBackupTemplate返回参数结构体

    """

    def __init__(self):
        r"""
        :param _Data: 返回数据
        :type Data: :class:`tencentcloud.iss.v20230517.models.DescribeRecordBackupTemplateData`
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._Data = None
        self._RequestId = None

    @property
    def Data(self):
        r"""返回数据
        :rtype: :class:`tencentcloud.iss.v20230517.models.DescribeRecordBackupTemplateData`
        """
        return self._Data

    @Data.setter
    def Data(self, Data):
        self._Data = Data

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
        if params.get("Data") is not None:
            self._Data = DescribeRecordBackupTemplateData()
            self._Data._deserialize(params.get("Data"))
        self._RequestId = params.get("RequestId")


class DescribeRecordFileData(AbstractModel):
    r"""用于查询设备云端录像时间轴信息返回数据

    """

    def __init__(self):
        r"""
        :param _Tips: 提示类型，0:时间段内无归档录像，1:时间段内有归档录像
        :type Tips: int
        :param _List: 存在为数组格式，不存在字段内容为空
注意：此字段可能返回 null，表示取不到有效值。
        :type List: list of RecordTimeLine
        """
        self._Tips = None
        self._List = None

    @property
    def Tips(self):
        r"""提示类型，0:时间段内无归档录像，1:时间段内有归档录像
        :rtype: int
        """
        return self._Tips

    @Tips.setter
    def Tips(self, Tips):
        self._Tips = Tips

    @property
    def List(self):
        r"""存在为数组格式，不存在字段内容为空
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of RecordTimeLine
        """
        return self._List

    @List.setter
    def List(self, List):
        self._List = List


    def _deserialize(self, params):
        self._Tips = params.get("Tips")
        if params.get("List") is not None:
            self._List = []
            for item in params.get("List"):
                obj = RecordTimeLine()
                obj._deserialize(item)
                self._List.append(obj)
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeRecordFileRequest(AbstractModel):
    r"""DescribeRecordFile请求参数结构体

    """

    def __init__(self):
        r"""
        :param _DeviceId: 通道所属设备ID
        :type DeviceId: str
        :param _ChannelId: 通道ID
        :type ChannelId: str
        :param _StartTime: 检索开始时间，UTC秒数，例如：1662114146，开始和结束时间段最长为一天，且不能跨天
        :type StartTime: int
        :param _EndTime: 检索结束时间，UTC秒数，例如：1662114246，开始和结束时间段最长为一天，且不能跨天
        :type EndTime: int
        :param _WithUrl: 是否携带每个时间段的播放url
        :type WithUrl: bool
        """
        self._DeviceId = None
        self._ChannelId = None
        self._StartTime = None
        self._EndTime = None
        self._WithUrl = None

    @property
    def DeviceId(self):
        r"""通道所属设备ID
        :rtype: str
        """
        return self._DeviceId

    @DeviceId.setter
    def DeviceId(self, DeviceId):
        self._DeviceId = DeviceId

    @property
    def ChannelId(self):
        r"""通道ID
        :rtype: str
        """
        return self._ChannelId

    @ChannelId.setter
    def ChannelId(self, ChannelId):
        self._ChannelId = ChannelId

    @property
    def StartTime(self):
        r"""检索开始时间，UTC秒数，例如：1662114146，开始和结束时间段最长为一天，且不能跨天
        :rtype: int
        """
        return self._StartTime

    @StartTime.setter
    def StartTime(self, StartTime):
        self._StartTime = StartTime

    @property
    def EndTime(self):
        r"""检索结束时间，UTC秒数，例如：1662114246，开始和结束时间段最长为一天，且不能跨天
        :rtype: int
        """
        return self._EndTime

    @EndTime.setter
    def EndTime(self, EndTime):
        self._EndTime = EndTime

    @property
    def WithUrl(self):
        r"""是否携带每个时间段的播放url
        :rtype: bool
        """
        return self._WithUrl

    @WithUrl.setter
    def WithUrl(self, WithUrl):
        self._WithUrl = WithUrl


    def _deserialize(self, params):
        self._DeviceId = params.get("DeviceId")
        self._ChannelId = params.get("ChannelId")
        self._StartTime = params.get("StartTime")
        self._EndTime = params.get("EndTime")
        self._WithUrl = params.get("WithUrl")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeRecordFileResponse(AbstractModel):
    r"""DescribeRecordFile返回参数结构体

    """

    def __init__(self):
        r"""
        :param _Data: 返回结果
        :type Data: :class:`tencentcloud.iss.v20230517.models.DescribeRecordFileData`
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._Data = None
        self._RequestId = None

    @property
    def Data(self):
        r"""返回结果
        :rtype: :class:`tencentcloud.iss.v20230517.models.DescribeRecordFileData`
        """
        return self._Data

    @Data.setter
    def Data(self, Data):
        self._Data = Data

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
        if params.get("Data") is not None:
            self._Data = DescribeRecordFileData()
            self._Data._deserialize(params.get("Data"))
        self._RequestId = params.get("RequestId")


class DescribeRecordPlanRequest(AbstractModel):
    r"""DescribeRecordPlan请求参数结构体

    """

    def __init__(self):
        r"""
        :param _PlanId: 实时上云计划ID
        :type PlanId: str
        """
        self._PlanId = None

    @property
    def PlanId(self):
        r"""实时上云计划ID
        :rtype: str
        """
        return self._PlanId

    @PlanId.setter
    def PlanId(self, PlanId):
        self._PlanId = PlanId


    def _deserialize(self, params):
        self._PlanId = params.get("PlanId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeRecordPlanResponse(AbstractModel):
    r"""DescribeRecordPlan返回参数结构体

    """

    def __init__(self):
        r"""
        :param _Data: 返回结果
        :type Data: :class:`tencentcloud.iss.v20230517.models.RecordPlanBaseInfo`
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._Data = None
        self._RequestId = None

    @property
    def Data(self):
        r"""返回结果
        :rtype: :class:`tencentcloud.iss.v20230517.models.RecordPlanBaseInfo`
        """
        return self._Data

    @Data.setter
    def Data(self, Data):
        self._Data = Data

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
        if params.get("Data") is not None:
            self._Data = RecordPlanBaseInfo()
            self._Data._deserialize(params.get("Data"))
        self._RequestId = params.get("RequestId")


class DescribeRecordPlaybackUrlRequest(AbstractModel):
    r"""DescribeRecordPlaybackUrl请求参数结构体

    """

    def __init__(self):
        r"""
        :param _ChannelId: <p>设备通道ID</p>
        :type ChannelId: str
        :param _StartTime: <p>回放开始时间，UTC秒数，例如：1662114146，开始和结束时间段最长为一天，且不能跨天</p>
        :type StartTime: int
        :param _EndTime: <p>回放结束时间，UTC秒数，例如：1662114246，开始和结束时间段最长为一天，且不能跨天</p>
        :type EndTime: int
        :param _IsInternal: <p>是否获取内网地址</p>
        :type IsInternal: bool
        :param _CorrectTimestamp: <p>云录像回放时，是否需要开启时间戳矫正，主要解决时间戳反转、回退等问题导致无法播放</p>
        :type CorrectTimestamp: bool
        :param _Scale: <p>播放倍速，仅对 flv 地址生效。可选值：0.25、0.5、1、2、4、8。不带默认是 1 倍速</p><p>默认值：1</p>
        :type Scale: float
        """
        self._ChannelId = None
        self._StartTime = None
        self._EndTime = None
        self._IsInternal = None
        self._CorrectTimestamp = None
        self._Scale = None

    @property
    def ChannelId(self):
        r"""<p>设备通道ID</p>
        :rtype: str
        """
        return self._ChannelId

    @ChannelId.setter
    def ChannelId(self, ChannelId):
        self._ChannelId = ChannelId

    @property
    def StartTime(self):
        r"""<p>回放开始时间，UTC秒数，例如：1662114146，开始和结束时间段最长为一天，且不能跨天</p>
        :rtype: int
        """
        return self._StartTime

    @StartTime.setter
    def StartTime(self, StartTime):
        self._StartTime = StartTime

    @property
    def EndTime(self):
        r"""<p>回放结束时间，UTC秒数，例如：1662114246，开始和结束时间段最长为一天，且不能跨天</p>
        :rtype: int
        """
        return self._EndTime

    @EndTime.setter
    def EndTime(self, EndTime):
        self._EndTime = EndTime

    @property
    def IsInternal(self):
        r"""<p>是否获取内网地址</p>
        :rtype: bool
        """
        return self._IsInternal

    @IsInternal.setter
    def IsInternal(self, IsInternal):
        self._IsInternal = IsInternal

    @property
    def CorrectTimestamp(self):
        r"""<p>云录像回放时，是否需要开启时间戳矫正，主要解决时间戳反转、回退等问题导致无法播放</p>
        :rtype: bool
        """
        return self._CorrectTimestamp

    @CorrectTimestamp.setter
    def CorrectTimestamp(self, CorrectTimestamp):
        self._CorrectTimestamp = CorrectTimestamp

    @property
    def Scale(self):
        r"""<p>播放倍速，仅对 flv 地址生效。可选值：0.25、0.5、1、2、4、8。不带默认是 1 倍速</p><p>默认值：1</p>
        :rtype: float
        """
        return self._Scale

    @Scale.setter
    def Scale(self, Scale):
        self._Scale = Scale


    def _deserialize(self, params):
        self._ChannelId = params.get("ChannelId")
        self._StartTime = params.get("StartTime")
        self._EndTime = params.get("EndTime")
        self._IsInternal = params.get("IsInternal")
        self._CorrectTimestamp = params.get("CorrectTimestamp")
        self._Scale = params.get("Scale")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeRecordPlaybackUrlResponse(AbstractModel):
    r"""DescribeRecordPlaybackUrl返回参数结构体

    """

    def __init__(self):
        r"""
        :param _Data: <p>返回结果</p>
        :type Data: :class:`tencentcloud.iss.v20230517.models.RecordPlaybackUrl`
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._Data = None
        self._RequestId = None

    @property
    def Data(self):
        r"""<p>返回结果</p>
        :rtype: :class:`tencentcloud.iss.v20230517.models.RecordPlaybackUrl`
        """
        return self._Data

    @Data.setter
    def Data(self, Data):
        self._Data = Data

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
        if params.get("Data") is not None:
            self._Data = RecordPlaybackUrl()
            self._Data._deserialize(params.get("Data"))
        self._RequestId = params.get("RequestId")


class DescribeRecordRetrieveTaskData(AbstractModel):
    r"""查询云录像取回任务详情返回数据

    """

    def __init__(self):
        r"""
        :param _TaskId: 取回任务ID
        :type TaskId: str
        :param _TaskName: 取回任务名称
        :type TaskName: str
        :param _StartTime: 取回录像的开始时间
        :type StartTime: int
        :param _EndTime: 取回录像的结束时间
        :type EndTime: int
        :param _Mode: 取回模式，1:极速模式，其他暂不支持
        :type Mode: int
        :param _Expiration: 副本有效期
        :type Expiration: int
        :param _Status: 任务状态，0:已取回，1:取回中，2:待取回
        :type Status: int
        :param _Capacity: 取回容量，单位MB
        :type Capacity: float
        :param _Channels: 任务的设备通道id
        :type Channels: list of RecordRetrieveTaskChannelInfo
        :param _Describe: 任务描述
        :type Describe: str
        :param _ChannelCount: 任务通道数量
        :type ChannelCount: int
        """
        self._TaskId = None
        self._TaskName = None
        self._StartTime = None
        self._EndTime = None
        self._Mode = None
        self._Expiration = None
        self._Status = None
        self._Capacity = None
        self._Channels = None
        self._Describe = None
        self._ChannelCount = None

    @property
    def TaskId(self):
        r"""取回任务ID
        :rtype: str
        """
        return self._TaskId

    @TaskId.setter
    def TaskId(self, TaskId):
        self._TaskId = TaskId

    @property
    def TaskName(self):
        r"""取回任务名称
        :rtype: str
        """
        return self._TaskName

    @TaskName.setter
    def TaskName(self, TaskName):
        self._TaskName = TaskName

    @property
    def StartTime(self):
        r"""取回录像的开始时间
        :rtype: int
        """
        return self._StartTime

    @StartTime.setter
    def StartTime(self, StartTime):
        self._StartTime = StartTime

    @property
    def EndTime(self):
        r"""取回录像的结束时间
        :rtype: int
        """
        return self._EndTime

    @EndTime.setter
    def EndTime(self, EndTime):
        self._EndTime = EndTime

    @property
    def Mode(self):
        r"""取回模式，1:极速模式，其他暂不支持
        :rtype: int
        """
        return self._Mode

    @Mode.setter
    def Mode(self, Mode):
        self._Mode = Mode

    @property
    def Expiration(self):
        r"""副本有效期
        :rtype: int
        """
        return self._Expiration

    @Expiration.setter
    def Expiration(self, Expiration):
        self._Expiration = Expiration

    @property
    def Status(self):
        r"""任务状态，0:已取回，1:取回中，2:待取回
        :rtype: int
        """
        return self._Status

    @Status.setter
    def Status(self, Status):
        self._Status = Status

    @property
    def Capacity(self):
        r"""取回容量，单位MB
        :rtype: float
        """
        return self._Capacity

    @Capacity.setter
    def Capacity(self, Capacity):
        self._Capacity = Capacity

    @property
    def Channels(self):
        r"""任务的设备通道id
        :rtype: list of RecordRetrieveTaskChannelInfo
        """
        return self._Channels

    @Channels.setter
    def Channels(self, Channels):
        self._Channels = Channels

    @property
    def Describe(self):
        r"""任务描述
        :rtype: str
        """
        return self._Describe

    @Describe.setter
    def Describe(self, Describe):
        self._Describe = Describe

    @property
    def ChannelCount(self):
        r"""任务通道数量
        :rtype: int
        """
        return self._ChannelCount

    @ChannelCount.setter
    def ChannelCount(self, ChannelCount):
        self._ChannelCount = ChannelCount


    def _deserialize(self, params):
        self._TaskId = params.get("TaskId")
        self._TaskName = params.get("TaskName")
        self._StartTime = params.get("StartTime")
        self._EndTime = params.get("EndTime")
        self._Mode = params.get("Mode")
        self._Expiration = params.get("Expiration")
        self._Status = params.get("Status")
        self._Capacity = params.get("Capacity")
        if params.get("Channels") is not None:
            self._Channels = []
            for item in params.get("Channels"):
                obj = RecordRetrieveTaskChannelInfo()
                obj._deserialize(item)
                self._Channels.append(obj)
        self._Describe = params.get("Describe")
        self._ChannelCount = params.get("ChannelCount")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeRecordRetrieveTaskRequest(AbstractModel):
    r"""DescribeRecordRetrieveTask请求参数结构体

    """

    def __init__(self):
        r"""
        :param _TaskId: 云录像取回任务ID
        :type TaskId: str
        """
        self._TaskId = None

    @property
    def TaskId(self):
        r"""云录像取回任务ID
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
        


class DescribeRecordRetrieveTaskResponse(AbstractModel):
    r"""DescribeRecordRetrieveTask返回参数结构体

    """

    def __init__(self):
        r"""
        :param _Data: 返回结果
        :type Data: :class:`tencentcloud.iss.v20230517.models.DescribeRecordRetrieveTaskData`
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._Data = None
        self._RequestId = None

    @property
    def Data(self):
        r"""返回结果
        :rtype: :class:`tencentcloud.iss.v20230517.models.DescribeRecordRetrieveTaskData`
        """
        return self._Data

    @Data.setter
    def Data(self, Data):
        self._Data = Data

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
        if params.get("Data") is not None:
            self._Data = DescribeRecordRetrieveTaskData()
            self._Data._deserialize(params.get("Data"))
        self._RequestId = params.get("RequestId")


class DescribeRecordSliceRequest(AbstractModel):
    r"""DescribeRecordSlice请求参数结构体

    """

    def __init__(self):
        r"""
        :param _ChannelId: 通道ID
        :type ChannelId: str
        :param _StartTime: 检索开始时间，UTC秒数，例如：1662114146，开始和结束时间段最长为一天，且不能跨天
        :type StartTime: int
        :param _EndTime: 检索结束时间，UTC秒数，例如：1662114246，开始和结束时间段最长为一天，且不能跨天
        :type EndTime: int
        """
        self._ChannelId = None
        self._StartTime = None
        self._EndTime = None

    @property
    def ChannelId(self):
        r"""通道ID
        :rtype: str
        """
        return self._ChannelId

    @ChannelId.setter
    def ChannelId(self, ChannelId):
        self._ChannelId = ChannelId

    @property
    def StartTime(self):
        r"""检索开始时间，UTC秒数，例如：1662114146，开始和结束时间段最长为一天，且不能跨天
        :rtype: int
        """
        return self._StartTime

    @StartTime.setter
    def StartTime(self, StartTime):
        self._StartTime = StartTime

    @property
    def EndTime(self):
        r"""检索结束时间，UTC秒数，例如：1662114246，开始和结束时间段最长为一天，且不能跨天
        :rtype: int
        """
        return self._EndTime

    @EndTime.setter
    def EndTime(self, EndTime):
        self._EndTime = EndTime


    def _deserialize(self, params):
        self._ChannelId = params.get("ChannelId")
        self._StartTime = params.get("StartTime")
        self._EndTime = params.get("EndTime")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeRecordSliceResponse(AbstractModel):
    r"""DescribeRecordSlice返回参数结构体

    """

    def __init__(self):
        r"""
        :param _Data: 云录像切片信息列表
注意：此字段可能返回 null，表示取不到有效值。
        :type Data: list of RecordSliceInfo
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._Data = None
        self._RequestId = None

    @property
    def Data(self):
        r"""云录像切片信息列表
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of RecordSliceInfo
        """
        return self._Data

    @Data.setter
    def Data(self, Data):
        self._Data = Data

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
        if params.get("Data") is not None:
            self._Data = []
            for item in params.get("Data"):
                obj = RecordSliceInfo()
                obj._deserialize(item)
                self._Data.append(obj)
        self._RequestId = params.get("RequestId")


class DescribeRecordTemplateRequest(AbstractModel):
    r"""DescribeRecordTemplate请求参数结构体

    """

    def __init__(self):
        r"""
        :param _TemplateId: 模板ID
        :type TemplateId: str
        """
        self._TemplateId = None

    @property
    def TemplateId(self):
        r"""模板ID
        :rtype: str
        """
        return self._TemplateId

    @TemplateId.setter
    def TemplateId(self, TemplateId):
        self._TemplateId = TemplateId


    def _deserialize(self, params):
        self._TemplateId = params.get("TemplateId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeRecordTemplateResponse(AbstractModel):
    r"""DescribeRecordTemplate返回参数结构体

    """

    def __init__(self):
        r"""
        :param _Data: 返回结果
        :type Data: :class:`tencentcloud.iss.v20230517.models.RecordTemplateInfo`
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._Data = None
        self._RequestId = None

    @property
    def Data(self):
        r"""返回结果
        :rtype: :class:`tencentcloud.iss.v20230517.models.RecordTemplateInfo`
        """
        return self._Data

    @Data.setter
    def Data(self, Data):
        self._Data = Data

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
        if params.get("Data") is not None:
            self._Data = RecordTemplateInfo()
            self._Data._deserialize(params.get("Data"))
        self._RequestId = params.get("RequestId")


class DescribeStreamAuthData(AbstractModel):
    r"""查询推拉流鉴权返回数据结构

    """

    def __init__(self):
        r"""
        :param _Id: <p>鉴权配置ID（uuid）</p>
        :type Id: str
        :param _PullState: <p>是否开播放鉴权（1:开启,0:关闭）</p>
        :type PullState: int
        :param _PullSecret: <p>播放密钥（仅支持字母数字，长度0-10位）</p>
        :type PullSecret: str
        :param _PullExpired: <p>播放过期时间（单位：分钟）</p>
        :type PullExpired: int
        :param _PushState: <p>是否开启推流鉴权（1:开启,0:关闭）</p>
        :type PushState: int
        :param _PushSecret: <p>推流密钥（仅支持字母数字，长度0-10位）</p>
        :type PushSecret: str
        :param _PushExpired: <p>推流过期时间（单位：分钟）</p>
        :type PushExpired: int
        :param _AppId: <p>用户ID</p>
        :type AppId: int
        :param _ExcludePushDomainIds: <p>不生效推流鉴权的域名 ID 列表</p>
        :type ExcludePushDomainIds: list of str
        """
        self._Id = None
        self._PullState = None
        self._PullSecret = None
        self._PullExpired = None
        self._PushState = None
        self._PushSecret = None
        self._PushExpired = None
        self._AppId = None
        self._ExcludePushDomainIds = None

    @property
    def Id(self):
        r"""<p>鉴权配置ID（uuid）</p>
        :rtype: str
        """
        return self._Id

    @Id.setter
    def Id(self, Id):
        self._Id = Id

    @property
    def PullState(self):
        r"""<p>是否开播放鉴权（1:开启,0:关闭）</p>
        :rtype: int
        """
        return self._PullState

    @PullState.setter
    def PullState(self, PullState):
        self._PullState = PullState

    @property
    def PullSecret(self):
        r"""<p>播放密钥（仅支持字母数字，长度0-10位）</p>
        :rtype: str
        """
        return self._PullSecret

    @PullSecret.setter
    def PullSecret(self, PullSecret):
        self._PullSecret = PullSecret

    @property
    def PullExpired(self):
        r"""<p>播放过期时间（单位：分钟）</p>
        :rtype: int
        """
        return self._PullExpired

    @PullExpired.setter
    def PullExpired(self, PullExpired):
        self._PullExpired = PullExpired

    @property
    def PushState(self):
        r"""<p>是否开启推流鉴权（1:开启,0:关闭）</p>
        :rtype: int
        """
        return self._PushState

    @PushState.setter
    def PushState(self, PushState):
        self._PushState = PushState

    @property
    def PushSecret(self):
        r"""<p>推流密钥（仅支持字母数字，长度0-10位）</p>
        :rtype: str
        """
        return self._PushSecret

    @PushSecret.setter
    def PushSecret(self, PushSecret):
        self._PushSecret = PushSecret

    @property
    def PushExpired(self):
        r"""<p>推流过期时间（单位：分钟）</p>
        :rtype: int
        """
        return self._PushExpired

    @PushExpired.setter
    def PushExpired(self, PushExpired):
        self._PushExpired = PushExpired

    @property
    def AppId(self):
        r"""<p>用户ID</p>
        :rtype: int
        """
        return self._AppId

    @AppId.setter
    def AppId(self, AppId):
        self._AppId = AppId

    @property
    def ExcludePushDomainIds(self):
        r"""<p>不生效推流鉴权的域名 ID 列表</p>
        :rtype: list of str
        """
        return self._ExcludePushDomainIds

    @ExcludePushDomainIds.setter
    def ExcludePushDomainIds(self, ExcludePushDomainIds):
        self._ExcludePushDomainIds = ExcludePushDomainIds


    def _deserialize(self, params):
        self._Id = params.get("Id")
        self._PullState = params.get("PullState")
        self._PullSecret = params.get("PullSecret")
        self._PullExpired = params.get("PullExpired")
        self._PushState = params.get("PushState")
        self._PushSecret = params.get("PushSecret")
        self._PushExpired = params.get("PushExpired")
        self._AppId = params.get("AppId")
        self._ExcludePushDomainIds = params.get("ExcludePushDomainIds")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeStreamAuthRequest(AbstractModel):
    r"""DescribeStreamAuth请求参数结构体

    """


class DescribeStreamAuthResponse(AbstractModel):
    r"""DescribeStreamAuth返回参数结构体

    """

    def __init__(self):
        r"""
        :param _Data: 返回结果
        :type Data: :class:`tencentcloud.iss.v20230517.models.DescribeStreamAuthData`
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._Data = None
        self._RequestId = None

    @property
    def Data(self):
        r"""返回结果
        :rtype: :class:`tencentcloud.iss.v20230517.models.DescribeStreamAuthData`
        """
        return self._Data

    @Data.setter
    def Data(self, Data):
        self._Data = Data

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
        if params.get("Data") is not None:
            self._Data = DescribeStreamAuthData()
            self._Data._deserialize(params.get("Data"))
        self._RequestId = params.get("RequestId")


class DescribeTaskRequest(AbstractModel):
    r"""DescribeTask请求参数结构体

    """

    def __init__(self):
        r"""
        :param _TaskId: 简单任务或复杂任务ID
        :type TaskId: str
        """
        self._TaskId = None

    @property
    def TaskId(self):
        r"""简单任务或复杂任务ID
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
        


class DescribeTaskResponse(AbstractModel):
    r"""DescribeTask返回参数结构体

    """

    def __init__(self):
        r"""
        :param _Data: 任务详情
        :type Data: :class:`tencentcloud.iss.v20230517.models.TaskData`
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._Data = None
        self._RequestId = None

    @property
    def Data(self):
        r"""任务详情
        :rtype: :class:`tencentcloud.iss.v20230517.models.TaskData`
        """
        return self._Data

    @Data.setter
    def Data(self, Data):
        self._Data = Data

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
        if params.get("Data") is not None:
            self._Data = TaskData()
            self._Data._deserialize(params.get("Data"))
        self._RequestId = params.get("RequestId")


class DescribeUserDeviceListRequest(AbstractModel):
    r"""DescribeUserDeviceList请求参数结构体

    """

    def __init__(self):
        r"""
        :param _DeviceIds: 设备Id列表
        :type DeviceIds: list of str
        """
        self._DeviceIds = None

    @property
    def DeviceIds(self):
        r"""设备Id列表
        :rtype: list of str
        """
        return self._DeviceIds

    @DeviceIds.setter
    def DeviceIds(self, DeviceIds):
        self._DeviceIds = DeviceIds


    def _deserialize(self, params):
        self._DeviceIds = params.get("DeviceIds")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeUserDeviceListResponse(AbstractModel):
    r"""DescribeUserDeviceList返回参数结构体

    """

    def __init__(self):
        r"""
        :param _Data: 返回结果
        :type Data: :class:`tencentcloud.iss.v20230517.models.DescribeDeviceListData`
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._Data = None
        self._RequestId = None

    @property
    def Data(self):
        r"""返回结果
        :rtype: :class:`tencentcloud.iss.v20230517.models.DescribeDeviceListData`
        """
        return self._Data

    @Data.setter
    def Data(self, Data):
        self._Data = Data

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
        if params.get("Data") is not None:
            self._Data = DescribeDeviceListData()
            self._Data._deserialize(params.get("Data"))
        self._RequestId = params.get("RequestId")


class DescribeUserDeviceRequest(AbstractModel):
    r"""DescribeUserDevice请求参数结构体

    """

    def __init__(self):
        r"""
        :param _DeviceId: 设备ID（从获取设备列表接口ListDevices中获取）
        :type DeviceId: str
        """
        self._DeviceId = None

    @property
    def DeviceId(self):
        r"""设备ID（从获取设备列表接口ListDevices中获取）
        :rtype: str
        """
        return self._DeviceId

    @DeviceId.setter
    def DeviceId(self, DeviceId):
        self._DeviceId = DeviceId


    def _deserialize(self, params):
        self._DeviceId = params.get("DeviceId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeUserDeviceResponse(AbstractModel):
    r"""DescribeUserDevice返回参数结构体

    """

    def __init__(self):
        r"""
        :param _Data: 返回结果
        :type Data: :class:`tencentcloud.iss.v20230517.models.DescribeDeviceData`
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._Data = None
        self._RequestId = None

    @property
    def Data(self):
        r"""返回结果
        :rtype: :class:`tencentcloud.iss.v20230517.models.DescribeDeviceData`
        """
        return self._Data

    @Data.setter
    def Data(self, Data):
        self._Data = Data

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
        if params.get("Data") is not None:
            self._Data = DescribeDeviceData()
            self._Data._deserialize(params.get("Data"))
        self._RequestId = params.get("RequestId")


class DescribeVLPlanRequest(AbstractModel):
    r"""DescribeVLPlan请求参数结构体

    """

    def __init__(self):
        r"""
        :param _VLPlanId: <p>计划 ID</p>
        :type VLPlanId: str
        """
        self._VLPlanId = None

    @property
    def VLPlanId(self):
        r"""<p>计划 ID</p>
        :rtype: str
        """
        return self._VLPlanId

    @VLPlanId.setter
    def VLPlanId(self, VLPlanId):
        self._VLPlanId = VLPlanId


    def _deserialize(self, params):
        self._VLPlanId = params.get("VLPlanId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeVLPlanResponse(AbstractModel):
    r"""DescribeVLPlan返回参数结构体

    """

    def __init__(self):
        r"""
        :param _Data: <p>视觉理解计划信息</p>
        :type Data: :class:`tencentcloud.iss.v20230517.models.VLPlanInfo`
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._Data = None
        self._RequestId = None

    @property
    def Data(self):
        r"""<p>视觉理解计划信息</p>
        :rtype: :class:`tencentcloud.iss.v20230517.models.VLPlanInfo`
        """
        return self._Data

    @Data.setter
    def Data(self, Data):
        self._Data = Data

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
        if params.get("Data") is not None:
            self._Data = VLPlanInfo()
            self._Data._deserialize(params.get("Data"))
        self._RequestId = params.get("RequestId")


class DescribeVLPlanResultRequest(AbstractModel):
    r"""DescribeVLPlanResult请求参数结构体

    """

    def __init__(self):
        r"""
        :param _VLPlanResultId: <p>分析结果 ID</p>
        :type VLPlanResultId: str
        """
        self._VLPlanResultId = None

    @property
    def VLPlanResultId(self):
        r"""<p>分析结果 ID</p>
        :rtype: str
        """
        return self._VLPlanResultId

    @VLPlanResultId.setter
    def VLPlanResultId(self, VLPlanResultId):
        self._VLPlanResultId = VLPlanResultId


    def _deserialize(self, params):
        self._VLPlanResultId = params.get("VLPlanResultId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeVLPlanResultResponse(AbstractModel):
    r"""DescribeVLPlanResult返回参数结构体

    """

    def __init__(self):
        r"""
        :param _Data: <p>分析结果详情</p>
        :type Data: :class:`tencentcloud.iss.v20230517.models.VLPlanResultDetailInfo`
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._Data = None
        self._RequestId = None

    @property
    def Data(self):
        r"""<p>分析结果详情</p>
        :rtype: :class:`tencentcloud.iss.v20230517.models.VLPlanResultDetailInfo`
        """
        return self._Data

    @Data.setter
    def Data(self, Data):
        self._Data = Data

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
        if params.get("Data") is not None:
            self._Data = VLPlanResultDetailInfo()
            self._Data._deserialize(params.get("Data"))
        self._RequestId = params.get("RequestId")


class DescribeVLTemplateRequest(AbstractModel):
    r"""DescribeVLTemplate请求参数结构体

    """

    def __init__(self):
        r"""
        :param _VLTemplateId: <p>模板 ID</p>
        :type VLTemplateId: str
        """
        self._VLTemplateId = None

    @property
    def VLTemplateId(self):
        r"""<p>模板 ID</p>
        :rtype: str
        """
        return self._VLTemplateId

    @VLTemplateId.setter
    def VLTemplateId(self, VLTemplateId):
        self._VLTemplateId = VLTemplateId


    def _deserialize(self, params):
        self._VLTemplateId = params.get("VLTemplateId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeVLTemplateResponse(AbstractModel):
    r"""DescribeVLTemplate返回参数结构体

    """

    def __init__(self):
        r"""
        :param _Data: <p>视觉理解模板信息</p>
        :type Data: :class:`tencentcloud.iss.v20230517.models.VLTemplateInfo`
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._Data = None
        self._RequestId = None

    @property
    def Data(self):
        r"""<p>视觉理解模板信息</p>
        :rtype: :class:`tencentcloud.iss.v20230517.models.VLTemplateInfo`
        """
        return self._Data

    @Data.setter
    def Data(self, Data):
        self._Data = Data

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
        if params.get("Data") is not None:
            self._Data = VLTemplateInfo()
            self._Data._deserialize(params.get("Data"))
        self._RequestId = params.get("RequestId")


class DescribeVideoBitRateList(AbstractModel):
    r"""查询视频通道码率的返回结果列表

    """

    def __init__(self):
        r"""
        :param _BitRates: 通道码率列表
        :type BitRates: list of BitRateInfo
        """
        self._BitRates = None

    @property
    def BitRates(self):
        r"""通道码率列表
        :rtype: list of BitRateInfo
        """
        return self._BitRates

    @BitRates.setter
    def BitRates(self, BitRates):
        self._BitRates = BitRates


    def _deserialize(self, params):
        if params.get("BitRates") is not None:
            self._BitRates = []
            for item in params.get("BitRates"):
                obj = BitRateInfo()
                obj._deserialize(item)
                self._BitRates.append(obj)
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeVideoBitRateRequest(AbstractModel):
    r"""DescribeVideoBitRate请求参数结构体

    """

    def __init__(self):
        r"""
        :param _ChannelIds: 通道ID列表
        :type ChannelIds: list of str
        """
        self._ChannelIds = None

    @property
    def ChannelIds(self):
        r"""通道ID列表
        :rtype: list of str
        """
        return self._ChannelIds

    @ChannelIds.setter
    def ChannelIds(self, ChannelIds):
        self._ChannelIds = ChannelIds


    def _deserialize(self, params):
        self._ChannelIds = params.get("ChannelIds")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeVideoBitRateResponse(AbstractModel):
    r"""DescribeVideoBitRate返回参数结构体

    """

    def __init__(self):
        r"""
        :param _Data: 无
        :type Data: :class:`tencentcloud.iss.v20230517.models.DescribeVideoBitRateList`
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._Data = None
        self._RequestId = None

    @property
    def Data(self):
        r"""无
        :rtype: :class:`tencentcloud.iss.v20230517.models.DescribeVideoBitRateList`
        """
        return self._Data

    @Data.setter
    def Data(self, Data):
        self._Data = Data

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
        if params.get("Data") is not None:
            self._Data = DescribeVideoBitRateList()
            self._Data._deserialize(params.get("Data"))
        self._RequestId = params.get("RequestId")


class DescribeVideoDownloadUrlData(AbstractModel):
    r"""获取云录像下载URL返回的数据

    """

    def __init__(self):
        r"""
        :param _Url: 录像文件下载 URL
注意：
URL 有效期是10分钟，过期后将拒绝访问，若需再用请重新获取 
录像文件下载采用分块传输编码，响应头Transfer-Encoding:chunked 
下载文件命名格式为{ChannelId}-{BeginTime}-{EndTime}.{FileType} 
        :type Url: str
        :param _ActualBeginTime: 实际下载录像的开始时间
注意：当请求中指定IsRespActualTime参数为true时，才有该字段
        :type ActualBeginTime: str
        :param _ActualEndTime: 实际下载录像的结束时间
注意：当请求中指定IsRespActualTime参数为true时，才有该字段
        :type ActualEndTime: str
        """
        self._Url = None
        self._ActualBeginTime = None
        self._ActualEndTime = None

    @property
    def Url(self):
        r"""录像文件下载 URL
注意：
URL 有效期是10分钟，过期后将拒绝访问，若需再用请重新获取 
录像文件下载采用分块传输编码，响应头Transfer-Encoding:chunked 
下载文件命名格式为{ChannelId}-{BeginTime}-{EndTime}.{FileType} 
        :rtype: str
        """
        return self._Url

    @Url.setter
    def Url(self, Url):
        self._Url = Url

    @property
    def ActualBeginTime(self):
        r"""实际下载录像的开始时间
注意：当请求中指定IsRespActualTime参数为true时，才有该字段
        :rtype: str
        """
        return self._ActualBeginTime

    @ActualBeginTime.setter
    def ActualBeginTime(self, ActualBeginTime):
        self._ActualBeginTime = ActualBeginTime

    @property
    def ActualEndTime(self):
        r"""实际下载录像的结束时间
注意：当请求中指定IsRespActualTime参数为true时，才有该字段
        :rtype: str
        """
        return self._ActualEndTime

    @ActualEndTime.setter
    def ActualEndTime(self, ActualEndTime):
        self._ActualEndTime = ActualEndTime


    def _deserialize(self, params):
        self._Url = params.get("Url")
        self._ActualBeginTime = params.get("ActualBeginTime")
        self._ActualEndTime = params.get("ActualEndTime")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeVideoDownloadUrlRequest(AbstractModel):
    r"""DescribeVideoDownloadUrl请求参数结构体

    """

    def __init__(self):
        r"""
        :param _ChannelId: 通道 ID
        :type ChannelId: str
        :param _BeginTime: 下载的开始时间，UTC 秒数，开始和结束时间段最长为60分钟，且不能跨天。
注意：实际下载的文件时长可能会大于该时段时长，通过指定IsRespActualTime参数可以获取实际下载的开始时间和结束时间。 原因是下载是TS切片对齐的，其目的也是为了保证用户下载数据的完整性，完全包含其指定的时间段。
        :type BeginTime: str
        :param _EndTime: 下载的结束时间，UTC 秒数，开始和结束时间段最长为60分钟，且不能跨天。
注意：实际下载的文件时长可能会大于该时段时长，通过指定IsRespActualTime参数可以获取实际下载的开始时间和结束时间。 原因是下载是TS切片对齐的，其目的也是为了保证用户下载数据的完整性，完全包含其指定的时间段。
        :type EndTime: str
        :param _FileType: 文件格式，"mp4"：mp4格式，"ts"：ts文件格式
        :type FileType: str
        :param _IsRespActualTime: 响应data中是否携带实际下载录像的开始时间与结束时间
        :type IsRespActualTime: bool
        :param _IsInternal: 是否返回内网下载URL，默认是false，返回公网下载URL，true则返回内网下载URL
        :type IsInternal: bool
        :param _Expires: 设置URL的有效期, 最小值是1秒, 最大值是86400秒, 不设置的话, 默认是600秒
        :type Expires: int
        :param _IsSupportG711: 下载的MP4文件是否支持G711音频编码. 
注意: 如果云端录像中的音频编码为AAC, 那么下载的MP4默认是支持AAC编码的
如果云端录像中的音频编码为G711且 IsSupportG711设置为true时, 下载的MP4是支持G711音频编码
如果云端录像中的音频编码为G711且 IsSupportG711设置为false时, 下载的MP4是不支持G711音频编码
该参数只对FileType为mp4才有效, 不设置的话, 默认是false
        :type IsSupportG711: bool
        """
        self._ChannelId = None
        self._BeginTime = None
        self._EndTime = None
        self._FileType = None
        self._IsRespActualTime = None
        self._IsInternal = None
        self._Expires = None
        self._IsSupportG711 = None

    @property
    def ChannelId(self):
        r"""通道 ID
        :rtype: str
        """
        return self._ChannelId

    @ChannelId.setter
    def ChannelId(self, ChannelId):
        self._ChannelId = ChannelId

    @property
    def BeginTime(self):
        r"""下载的开始时间，UTC 秒数，开始和结束时间段最长为60分钟，且不能跨天。
注意：实际下载的文件时长可能会大于该时段时长，通过指定IsRespActualTime参数可以获取实际下载的开始时间和结束时间。 原因是下载是TS切片对齐的，其目的也是为了保证用户下载数据的完整性，完全包含其指定的时间段。
        :rtype: str
        """
        return self._BeginTime

    @BeginTime.setter
    def BeginTime(self, BeginTime):
        self._BeginTime = BeginTime

    @property
    def EndTime(self):
        r"""下载的结束时间，UTC 秒数，开始和结束时间段最长为60分钟，且不能跨天。
注意：实际下载的文件时长可能会大于该时段时长，通过指定IsRespActualTime参数可以获取实际下载的开始时间和结束时间。 原因是下载是TS切片对齐的，其目的也是为了保证用户下载数据的完整性，完全包含其指定的时间段。
        :rtype: str
        """
        return self._EndTime

    @EndTime.setter
    def EndTime(self, EndTime):
        self._EndTime = EndTime

    @property
    def FileType(self):
        r"""文件格式，"mp4"：mp4格式，"ts"：ts文件格式
        :rtype: str
        """
        return self._FileType

    @FileType.setter
    def FileType(self, FileType):
        self._FileType = FileType

    @property
    def IsRespActualTime(self):
        r"""响应data中是否携带实际下载录像的开始时间与结束时间
        :rtype: bool
        """
        return self._IsRespActualTime

    @IsRespActualTime.setter
    def IsRespActualTime(self, IsRespActualTime):
        self._IsRespActualTime = IsRespActualTime

    @property
    def IsInternal(self):
        r"""是否返回内网下载URL，默认是false，返回公网下载URL，true则返回内网下载URL
        :rtype: bool
        """
        return self._IsInternal

    @IsInternal.setter
    def IsInternal(self, IsInternal):
        self._IsInternal = IsInternal

    @property
    def Expires(self):
        r"""设置URL的有效期, 最小值是1秒, 最大值是86400秒, 不设置的话, 默认是600秒
        :rtype: int
        """
        return self._Expires

    @Expires.setter
    def Expires(self, Expires):
        self._Expires = Expires

    @property
    def IsSupportG711(self):
        r"""下载的MP4文件是否支持G711音频编码. 
注意: 如果云端录像中的音频编码为AAC, 那么下载的MP4默认是支持AAC编码的
如果云端录像中的音频编码为G711且 IsSupportG711设置为true时, 下载的MP4是支持G711音频编码
如果云端录像中的音频编码为G711且 IsSupportG711设置为false时, 下载的MP4是不支持G711音频编码
该参数只对FileType为mp4才有效, 不设置的话, 默认是false
        :rtype: bool
        """
        return self._IsSupportG711

    @IsSupportG711.setter
    def IsSupportG711(self, IsSupportG711):
        self._IsSupportG711 = IsSupportG711


    def _deserialize(self, params):
        self._ChannelId = params.get("ChannelId")
        self._BeginTime = params.get("BeginTime")
        self._EndTime = params.get("EndTime")
        self._FileType = params.get("FileType")
        self._IsRespActualTime = params.get("IsRespActualTime")
        self._IsInternal = params.get("IsInternal")
        self._Expires = params.get("Expires")
        self._IsSupportG711 = params.get("IsSupportG711")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeVideoDownloadUrlResponse(AbstractModel):
    r"""DescribeVideoDownloadUrl返回参数结构体

    """

    def __init__(self):
        r"""
        :param _Data: 返回的数据结构
        :type Data: :class:`tencentcloud.iss.v20230517.models.DescribeVideoDownloadUrlData`
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._Data = None
        self._RequestId = None

    @property
    def Data(self):
        r"""返回的数据结构
        :rtype: :class:`tencentcloud.iss.v20230517.models.DescribeVideoDownloadUrlData`
        """
        return self._Data

    @Data.setter
    def Data(self, Data):
        self._Data = Data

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
        if params.get("Data") is not None:
            self._Data = DescribeVideoDownloadUrlData()
            self._Data._deserialize(params.get("Data"))
        self._RequestId = params.get("RequestId")


class DescribeVideoSnapshotConfigRequest(AbstractModel):
    r"""DescribeVideoSnapshotConfig请求参数结构体

    """

    def __init__(self):
        r"""
        :param _ConfigId: <p>截图配置Id</p>
        :type ConfigId: str
        """
        self._ConfigId = None

    @property
    def ConfigId(self):
        r"""<p>截图配置Id</p>
        :rtype: str
        """
        return self._ConfigId

    @ConfigId.setter
    def ConfigId(self, ConfigId):
        self._ConfigId = ConfigId


    def _deserialize(self, params):
        self._ConfigId = params.get("ConfigId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeVideoSnapshotConfigResponse(AbstractModel):
    r"""DescribeVideoSnapshotConfig返回参数结构体

    """

    def __init__(self):
        r"""
        :param _Data: <p>截图配置详情结果</p>
        :type Data: :class:`tencentcloud.iss.v20230517.models.VideoSnapshotConfigInfo`
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._Data = None
        self._RequestId = None

    @property
    def Data(self):
        r"""<p>截图配置详情结果</p>
        :rtype: :class:`tencentcloud.iss.v20230517.models.VideoSnapshotConfigInfo`
        """
        return self._Data

    @Data.setter
    def Data(self, Data):
        self._Data = Data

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
        if params.get("Data") is not None:
            self._Data = VideoSnapshotConfigInfo()
            self._Data._deserialize(params.get("Data"))
        self._RequestId = params.get("RequestId")


class DescribeVideoSnapshotTemplateRequest(AbstractModel):
    r"""DescribeVideoSnapshotTemplate请求参数结构体

    """

    def __init__(self):
        r"""
        :param _TemplateId: <p>截图模板Id</p>
        :type TemplateId: str
        """
        self._TemplateId = None

    @property
    def TemplateId(self):
        r"""<p>截图模板Id</p>
        :rtype: str
        """
        return self._TemplateId

    @TemplateId.setter
    def TemplateId(self, TemplateId):
        self._TemplateId = TemplateId


    def _deserialize(self, params):
        self._TemplateId = params.get("TemplateId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeVideoSnapshotTemplateResponse(AbstractModel):
    r"""DescribeVideoSnapshotTemplate返回参数结构体

    """

    def __init__(self):
        r"""
        :param _Data: <p>截图模板详情</p>
        :type Data: :class:`tencentcloud.iss.v20230517.models.VideoSnapshotTemplateInfo`
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._Data = None
        self._RequestId = None

    @property
    def Data(self):
        r"""<p>截图模板详情</p>
        :rtype: :class:`tencentcloud.iss.v20230517.models.VideoSnapshotTemplateInfo`
        """
        return self._Data

    @Data.setter
    def Data(self, Data):
        self._Data = Data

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
        if params.get("Data") is not None:
            self._Data = VideoSnapshotTemplateInfo()
            self._Data._deserialize(params.get("Data"))
        self._RequestId = params.get("RequestId")


class EffectiveTime(AbstractModel):
    r"""生效时段

    """

    def __init__(self):
        r"""
        :param _BeginTime: <p>开始时间</p><p>参数格式：hh:mm:ss</p>
        :type BeginTime: str
        :param _EndTime: <p>结束时间</p><p>参数格式：hh:mm:ss</p>
        :type EndTime: str
        :param _WeekDay: <p>重复周期： 1-周一 2-周二 3-周三 4-周四 5-周五 6-周六 7-周日</p><p>取值范围：[1, 7]</p>
        :type WeekDay: int
        """
        self._BeginTime = None
        self._EndTime = None
        self._WeekDay = None

    @property
    def BeginTime(self):
        r"""<p>开始时间</p><p>参数格式：hh:mm:ss</p>
        :rtype: str
        """
        return self._BeginTime

    @BeginTime.setter
    def BeginTime(self, BeginTime):
        self._BeginTime = BeginTime

    @property
    def EndTime(self):
        r"""<p>结束时间</p><p>参数格式：hh:mm:ss</p>
        :rtype: str
        """
        return self._EndTime

    @EndTime.setter
    def EndTime(self, EndTime):
        self._EndTime = EndTime

    @property
    def WeekDay(self):
        r"""<p>重复周期： 1-周一 2-周二 3-周三 4-周四 5-周五 6-周六 7-周日</p><p>取值范围：[1, 7]</p>
        :rtype: int
        """
        return self._WeekDay

    @WeekDay.setter
    def WeekDay(self, WeekDay):
        self._WeekDay = WeekDay


    def _deserialize(self, params):
        self._BeginTime = params.get("BeginTime")
        self._EndTime = params.get("EndTime")
        self._WeekDay = params.get("WeekDay")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class GBDeviceSnapInfo(AbstractModel):
    r"""抓拍结果信息

    """

    def __init__(self):
        r"""
        :param _FileName: 文件名称
        :type FileName: str
        :param _DownloadUrl: 下载地址，空值表示存储图片过期
        :type DownloadUrl: str
        :param _ImageSize: 图片大小，单位B
        :type ImageSize: int
        :param _CreatedTime: 文件的创建时间
        :type CreatedTime: str
        :param _ReceivedTime: 图片的接收时间
        :type ReceivedTime: str
        :param _PreviewUrl: 预览地址，空值表示存储图片过期
        :type PreviewUrl: str
        :param _SessionId: 国标信令会话ID，同时对应控制设备抓拍 ( ControlDeviceSnapshot )接口返回的request_id
        :type SessionId: str
        """
        self._FileName = None
        self._DownloadUrl = None
        self._ImageSize = None
        self._CreatedTime = None
        self._ReceivedTime = None
        self._PreviewUrl = None
        self._SessionId = None

    @property
    def FileName(self):
        r"""文件名称
        :rtype: str
        """
        return self._FileName

    @FileName.setter
    def FileName(self, FileName):
        self._FileName = FileName

    @property
    def DownloadUrl(self):
        r"""下载地址，空值表示存储图片过期
        :rtype: str
        """
        return self._DownloadUrl

    @DownloadUrl.setter
    def DownloadUrl(self, DownloadUrl):
        self._DownloadUrl = DownloadUrl

    @property
    def ImageSize(self):
        r"""图片大小，单位B
        :rtype: int
        """
        return self._ImageSize

    @ImageSize.setter
    def ImageSize(self, ImageSize):
        self._ImageSize = ImageSize

    @property
    def CreatedTime(self):
        r"""文件的创建时间
        :rtype: str
        """
        return self._CreatedTime

    @CreatedTime.setter
    def CreatedTime(self, CreatedTime):
        self._CreatedTime = CreatedTime

    @property
    def ReceivedTime(self):
        r"""图片的接收时间
        :rtype: str
        """
        return self._ReceivedTime

    @ReceivedTime.setter
    def ReceivedTime(self, ReceivedTime):
        self._ReceivedTime = ReceivedTime

    @property
    def PreviewUrl(self):
        r"""预览地址，空值表示存储图片过期
        :rtype: str
        """
        return self._PreviewUrl

    @PreviewUrl.setter
    def PreviewUrl(self, PreviewUrl):
        self._PreviewUrl = PreviewUrl

    @property
    def SessionId(self):
        r"""国标信令会话ID，同时对应控制设备抓拍 ( ControlDeviceSnapshot )接口返回的request_id
        :rtype: str
        """
        return self._SessionId

    @SessionId.setter
    def SessionId(self, SessionId):
        self._SessionId = SessionId


    def _deserialize(self, params):
        self._FileName = params.get("FileName")
        self._DownloadUrl = params.get("DownloadUrl")
        self._ImageSize = params.get("ImageSize")
        self._CreatedTime = params.get("CreatedTime")
        self._ReceivedTime = params.get("ReceivedTime")
        self._PreviewUrl = params.get("PreviewUrl")
        self._SessionId = params.get("SessionId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ISAPIOutputData(AbstractModel):
    r"""ISUP智能安全接入 API返回数据

    """

    def __init__(self):
        r"""
        :param _OutputData: 输出参数
        :type OutputData: str
        """
        self._OutputData = None

    @property
    def OutputData(self):
        r"""输出参数
        :rtype: str
        """
        return self._OutputData

    @OutputData.setter
    def OutputData(self, OutputData):
        self._OutputData = OutputData


    def _deserialize(self, params):
        self._OutputData = params.get("OutputData")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ImageSceneInfo(AbstractModel):
    r"""图片场景配置

    """

    def __init__(self):
        r"""
        :param _Type: <p>截图类型</p><p>枚举值：</p><ul><li>1：实时截帧</li><li>2：低频截帧</li></ul>
        :type Type: int
        :param _Interval: <p>截帧频率</p><p>Type=1时取值[5, 180]秒，Type=2时取值[30, 36000]秒</p>
        :type Interval: int
        :param _MultiMode: <p>多张截图模式</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type MultiMode: :class:`tencentcloud.iss.v20230517.models.MultiSnapshotMode`
        """
        self._Type = None
        self._Interval = None
        self._MultiMode = None

    @property
    def Type(self):
        r"""<p>截图类型</p><p>枚举值：</p><ul><li>1：实时截帧</li><li>2：低频截帧</li></ul>
        :rtype: int
        """
        return self._Type

    @Type.setter
    def Type(self, Type):
        self._Type = Type

    @property
    def Interval(self):
        r"""<p>截帧频率</p><p>Type=1时取值[5, 180]秒，Type=2时取值[30, 36000]秒</p>
        :rtype: int
        """
        return self._Interval

    @Interval.setter
    def Interval(self, Interval):
        self._Interval = Interval

    @property
    def MultiMode(self):
        r"""<p>多张截图模式</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: :class:`tencentcloud.iss.v20230517.models.MultiSnapshotMode`
        """
        return self._MultiMode

    @MultiMode.setter
    def MultiMode(self, MultiMode):
        self._MultiMode = MultiMode


    def _deserialize(self, params):
        self._Type = params.get("Type")
        self._Interval = params.get("Interval")
        if params.get("MultiMode") is not None:
            self._MultiMode = MultiSnapshotMode()
            self._MultiMode._deserialize(params.get("MultiMode"))
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ImageUrlInfo(AbstractModel):
    r"""图片下载URL信息

    """

    def __init__(self):
        r"""
        :param _ImageId: <p>图片Id</p>
        :type ImageId: str
        :param _ImageUrl: <p>图片Url</p>
        :type ImageUrl: str
        :param _ErrorMessage: <p>错误信息</p><p>说明获取图片url失败的原因</p>
        :type ErrorMessage: str
        """
        self._ImageId = None
        self._ImageUrl = None
        self._ErrorMessage = None

    @property
    def ImageId(self):
        r"""<p>图片Id</p>
        :rtype: str
        """
        return self._ImageId

    @ImageId.setter
    def ImageId(self, ImageId):
        self._ImageId = ImageId

    @property
    def ImageUrl(self):
        r"""<p>图片Url</p>
        :rtype: str
        """
        return self._ImageUrl

    @ImageUrl.setter
    def ImageUrl(self, ImageUrl):
        self._ImageUrl = ImageUrl

    @property
    def ErrorMessage(self):
        r"""<p>错误信息</p><p>说明获取图片url失败的原因</p>
        :rtype: str
        """
        return self._ErrorMessage

    @ErrorMessage.setter
    def ErrorMessage(self, ErrorMessage):
        self._ErrorMessage = ErrorMessage


    def _deserialize(self, params):
        self._ImageId = params.get("ImageId")
        self._ImageUrl = params.get("ImageUrl")
        self._ErrorMessage = params.get("ErrorMessage")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class LifeCycleData(AbstractModel):
    r"""生命周期，云文件生命周期设置，管理文件冷、热存储的时间

    """

    def __init__(self):
        r"""
        :param _Transition: 云文件热存储时长，单位天，最小1天，最大3650天
        :type Transition: int
        :param _Expiration: 云文件冷存储时长， 单位天，0表示不设置，设置时最小60天，Expiration字段加Transition字段不超过3650天
        :type Expiration: int
        """
        self._Transition = None
        self._Expiration = None

    @property
    def Transition(self):
        r"""云文件热存储时长，单位天，最小1天，最大3650天
        :rtype: int
        """
        return self._Transition

    @Transition.setter
    def Transition(self, Transition):
        self._Transition = Transition

    @property
    def Expiration(self):
        r"""云文件冷存储时长， 单位天，0表示不设置，设置时最小60天，Expiration字段加Transition字段不超过3650天
        :rtype: int
        """
        return self._Expiration

    @Expiration.setter
    def Expiration(self, Expiration):
        self._Expiration = Expiration


    def _deserialize(self, params):
        self._Transition = params.get("Transition")
        self._Expiration = params.get("Expiration")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ListDeviceInfo(AbstractModel):
    r"""获取设备列表的响应

    """

    def __init__(self):
        r"""
        :param _DeviceId: 设备 ID
        :type DeviceId: str
        :param _Code: 设备编码
        :type Code: str
        :param _Status: 设备状态。0:未注册，1:在线，2:离线，3:禁用
        :type Status: int
        :param _TransportProtocol: 设备流传输协议。1:UDP,2:TCP
        :type TransportProtocol: int
        :param _Name: 设备名称
        :type Name: str
        :param _Type: 设备类型。1:IPC,2:NVR
        :type Type: int
        :param _Password: 设备密码
        :type Password: str
        :param _Description: 描述
        :type Description: str
        :param _ClusterId: 设备接入服务节点 ID
        :type ClusterId: str
        :param _ClusterName: 服务节点名称
        :type ClusterName: str
        :param _AccessProtocol: 接入协议。1:RTMP,2:GB,3:GW
        :type AccessProtocol: int
        :param _OrganizationId: 设备所属组织 ID
        :type OrganizationId: str
        :param _ChannelNum: 通道数量
        :type ChannelNum: int
        """
        self._DeviceId = None
        self._Code = None
        self._Status = None
        self._TransportProtocol = None
        self._Name = None
        self._Type = None
        self._Password = None
        self._Description = None
        self._ClusterId = None
        self._ClusterName = None
        self._AccessProtocol = None
        self._OrganizationId = None
        self._ChannelNum = None

    @property
    def DeviceId(self):
        r"""设备 ID
        :rtype: str
        """
        return self._DeviceId

    @DeviceId.setter
    def DeviceId(self, DeviceId):
        self._DeviceId = DeviceId

    @property
    def Code(self):
        r"""设备编码
        :rtype: str
        """
        return self._Code

    @Code.setter
    def Code(self, Code):
        self._Code = Code

    @property
    def Status(self):
        r"""设备状态。0:未注册，1:在线，2:离线，3:禁用
        :rtype: int
        """
        return self._Status

    @Status.setter
    def Status(self, Status):
        self._Status = Status

    @property
    def TransportProtocol(self):
        r"""设备流传输协议。1:UDP,2:TCP
        :rtype: int
        """
        return self._TransportProtocol

    @TransportProtocol.setter
    def TransportProtocol(self, TransportProtocol):
        self._TransportProtocol = TransportProtocol

    @property
    def Name(self):
        r"""设备名称
        :rtype: str
        """
        return self._Name

    @Name.setter
    def Name(self, Name):
        self._Name = Name

    @property
    def Type(self):
        r"""设备类型。1:IPC,2:NVR
        :rtype: int
        """
        return self._Type

    @Type.setter
    def Type(self, Type):
        self._Type = Type

    @property
    def Password(self):
        r"""设备密码
        :rtype: str
        """
        return self._Password

    @Password.setter
    def Password(self, Password):
        self._Password = Password

    @property
    def Description(self):
        r"""描述
        :rtype: str
        """
        return self._Description

    @Description.setter
    def Description(self, Description):
        self._Description = Description

    @property
    def ClusterId(self):
        r"""设备接入服务节点 ID
        :rtype: str
        """
        return self._ClusterId

    @ClusterId.setter
    def ClusterId(self, ClusterId):
        self._ClusterId = ClusterId

    @property
    def ClusterName(self):
        r"""服务节点名称
        :rtype: str
        """
        return self._ClusterName

    @ClusterName.setter
    def ClusterName(self, ClusterName):
        self._ClusterName = ClusterName

    @property
    def AccessProtocol(self):
        r"""接入协议。1:RTMP,2:GB,3:GW
        :rtype: int
        """
        return self._AccessProtocol

    @AccessProtocol.setter
    def AccessProtocol(self, AccessProtocol):
        self._AccessProtocol = AccessProtocol

    @property
    def OrganizationId(self):
        r"""设备所属组织 ID
        :rtype: str
        """
        return self._OrganizationId

    @OrganizationId.setter
    def OrganizationId(self, OrganizationId):
        self._OrganizationId = OrganizationId

    @property
    def ChannelNum(self):
        r"""通道数量
        :rtype: int
        """
        return self._ChannelNum

    @ChannelNum.setter
    def ChannelNum(self, ChannelNum):
        self._ChannelNum = ChannelNum


    def _deserialize(self, params):
        self._DeviceId = params.get("DeviceId")
        self._Code = params.get("Code")
        self._Status = params.get("Status")
        self._TransportProtocol = params.get("TransportProtocol")
        self._Name = params.get("Name")
        self._Type = params.get("Type")
        self._Password = params.get("Password")
        self._Description = params.get("Description")
        self._ClusterId = params.get("ClusterId")
        self._ClusterName = params.get("ClusterName")
        self._AccessProtocol = params.get("AccessProtocol")
        self._OrganizationId = params.get("OrganizationId")
        self._ChannelNum = params.get("ChannelNum")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ListDeviceSnapshotsRequest(AbstractModel):
    r"""ListDeviceSnapshots请求参数结构体

    """

    def __init__(self):
        r"""
        :param _ChannelId: 通道ID
        :type ChannelId: str
        :param _DeviceId: 设备ID（该字段暂不生效）
        :type DeviceId: str
        :param _Start: 查询开始时间，默认查询当天
        :type Start: int
        :param _End: 查询结束时间，默认查询当天
        :type End: int
        :param _PageNumber: 分页页码，默认1
        :type PageNumber: int
        :param _PageSize: 分页大小，默认200，最大2000
        :type PageSize: int
        """
        self._ChannelId = None
        self._DeviceId = None
        self._Start = None
        self._End = None
        self._PageNumber = None
        self._PageSize = None

    @property
    def ChannelId(self):
        r"""通道ID
        :rtype: str
        """
        return self._ChannelId

    @ChannelId.setter
    def ChannelId(self, ChannelId):
        self._ChannelId = ChannelId

    @property
    def DeviceId(self):
        r"""设备ID（该字段暂不生效）
        :rtype: str
        """
        return self._DeviceId

    @DeviceId.setter
    def DeviceId(self, DeviceId):
        self._DeviceId = DeviceId

    @property
    def Start(self):
        r"""查询开始时间，默认查询当天
        :rtype: int
        """
        return self._Start

    @Start.setter
    def Start(self, Start):
        self._Start = Start

    @property
    def End(self):
        r"""查询结束时间，默认查询当天
        :rtype: int
        """
        return self._End

    @End.setter
    def End(self, End):
        self._End = End

    @property
    def PageNumber(self):
        r"""分页页码，默认1
        :rtype: int
        """
        return self._PageNumber

    @PageNumber.setter
    def PageNumber(self, PageNumber):
        self._PageNumber = PageNumber

    @property
    def PageSize(self):
        r"""分页大小，默认200，最大2000
        :rtype: int
        """
        return self._PageSize

    @PageSize.setter
    def PageSize(self, PageSize):
        self._PageSize = PageSize


    def _deserialize(self, params):
        self._ChannelId = params.get("ChannelId")
        self._DeviceId = params.get("DeviceId")
        self._Start = params.get("Start")
        self._End = params.get("End")
        self._PageNumber = params.get("PageNumber")
        self._PageSize = params.get("PageSize")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ListDeviceSnapshotsResponse(AbstractModel):
    r"""ListDeviceSnapshots返回参数结构体

    """

    def __init__(self):
        r"""
        :param _Data: 抓拍结果信息列表
        :type Data: list of GBDeviceSnapInfo
        :param _TotalCount: 抓拍结果总数
        :type TotalCount: int
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._Data = None
        self._TotalCount = None
        self._RequestId = None

    @property
    def Data(self):
        r"""抓拍结果信息列表
        :rtype: list of GBDeviceSnapInfo
        """
        return self._Data

    @Data.setter
    def Data(self, Data):
        self._Data = Data

    @property
    def TotalCount(self):
        r"""抓拍结果总数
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
        if params.get("Data") is not None:
            self._Data = []
            for item in params.get("Data"):
                obj = GBDeviceSnapInfo()
                obj._deserialize(item)
                self._Data.append(obj)
        self._TotalCount = params.get("TotalCount")
        self._RequestId = params.get("RequestId")


class ListDevicesRequest(AbstractModel):
    r"""ListDevices请求参数结构体

    """

    def __init__(self):
        r"""
        :param _OrganizationId: 组织ID
        :type OrganizationId: str
        :param _IsContainSubLevel: 是否获取当前层级及子层级的设备列表，默认false
        :type IsContainSubLevel: bool
        :param _IsContainUser: 是否包含当前用户已关联的设备，默认false
        :type IsContainUser: bool
        :param _AccessProtocol: 设备接入协议。1:RTMP，2:GB，3:GW，4:IVCP(私有协议)
        :type AccessProtocol: int
        :param _Type: 设备类型。1:IPC，2:NVR
        :type Type: int
        :param _Status: 设备状态。0:未注册，1:在线，2:离线，3:禁用	
        :type Status: int
        :param _ClusterId: 服务节点ID
        :type ClusterId: str
        :param _Keyword: 模糊搜索设备的关键字
        :type Keyword: str
        :param _CurrentUin: 当前用户Uin
        :type CurrentUin: int
        :param _PageNumber: 页码，默认为1。
        :type PageNumber: int
        :param _PageSize: 每页数量，默认为20，单页最大10000条
        :type PageSize: int
        """
        self._OrganizationId = None
        self._IsContainSubLevel = None
        self._IsContainUser = None
        self._AccessProtocol = None
        self._Type = None
        self._Status = None
        self._ClusterId = None
        self._Keyword = None
        self._CurrentUin = None
        self._PageNumber = None
        self._PageSize = None

    @property
    def OrganizationId(self):
        r"""组织ID
        :rtype: str
        """
        return self._OrganizationId

    @OrganizationId.setter
    def OrganizationId(self, OrganizationId):
        self._OrganizationId = OrganizationId

    @property
    def IsContainSubLevel(self):
        r"""是否获取当前层级及子层级的设备列表，默认false
        :rtype: bool
        """
        return self._IsContainSubLevel

    @IsContainSubLevel.setter
    def IsContainSubLevel(self, IsContainSubLevel):
        self._IsContainSubLevel = IsContainSubLevel

    @property
    def IsContainUser(self):
        r"""是否包含当前用户已关联的设备，默认false
        :rtype: bool
        """
        return self._IsContainUser

    @IsContainUser.setter
    def IsContainUser(self, IsContainUser):
        self._IsContainUser = IsContainUser

    @property
    def AccessProtocol(self):
        r"""设备接入协议。1:RTMP，2:GB，3:GW，4:IVCP(私有协议)
        :rtype: int
        """
        return self._AccessProtocol

    @AccessProtocol.setter
    def AccessProtocol(self, AccessProtocol):
        self._AccessProtocol = AccessProtocol

    @property
    def Type(self):
        r"""设备类型。1:IPC，2:NVR
        :rtype: int
        """
        return self._Type

    @Type.setter
    def Type(self, Type):
        self._Type = Type

    @property
    def Status(self):
        r"""设备状态。0:未注册，1:在线，2:离线，3:禁用	
        :rtype: int
        """
        return self._Status

    @Status.setter
    def Status(self, Status):
        self._Status = Status

    @property
    def ClusterId(self):
        r"""服务节点ID
        :rtype: str
        """
        return self._ClusterId

    @ClusterId.setter
    def ClusterId(self, ClusterId):
        self._ClusterId = ClusterId

    @property
    def Keyword(self):
        r"""模糊搜索设备的关键字
        :rtype: str
        """
        return self._Keyword

    @Keyword.setter
    def Keyword(self, Keyword):
        self._Keyword = Keyword

    @property
    def CurrentUin(self):
        r"""当前用户Uin
        :rtype: int
        """
        return self._CurrentUin

    @CurrentUin.setter
    def CurrentUin(self, CurrentUin):
        self._CurrentUin = CurrentUin

    @property
    def PageNumber(self):
        r"""页码，默认为1。
        :rtype: int
        """
        return self._PageNumber

    @PageNumber.setter
    def PageNumber(self, PageNumber):
        self._PageNumber = PageNumber

    @property
    def PageSize(self):
        r"""每页数量，默认为20，单页最大10000条
        :rtype: int
        """
        return self._PageSize

    @PageSize.setter
    def PageSize(self, PageSize):
        self._PageSize = PageSize


    def _deserialize(self, params):
        self._OrganizationId = params.get("OrganizationId")
        self._IsContainSubLevel = params.get("IsContainSubLevel")
        self._IsContainUser = params.get("IsContainUser")
        self._AccessProtocol = params.get("AccessProtocol")
        self._Type = params.get("Type")
        self._Status = params.get("Status")
        self._ClusterId = params.get("ClusterId")
        self._Keyword = params.get("Keyword")
        self._CurrentUin = params.get("CurrentUin")
        self._PageNumber = params.get("PageNumber")
        self._PageSize = params.get("PageSize")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ListDevicesResponse(AbstractModel):
    r"""ListDevices返回参数结构体

    """

    def __init__(self):
        r"""
        :param _Data: 设备列表详情
注意：此字段可能返回 null，表示取不到有效值。
        :type Data: list of ListDeviceInfo
        :param _TotalCount: 设备总数
        :type TotalCount: int
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._Data = None
        self._TotalCount = None
        self._RequestId = None

    @property
    def Data(self):
        r"""设备列表详情
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of ListDeviceInfo
        """
        return self._Data

    @Data.setter
    def Data(self, Data):
        self._Data = Data

    @property
    def TotalCount(self):
        r"""设备总数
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
        if params.get("Data") is not None:
            self._Data = []
            for item in params.get("Data"):
                obj = ListDeviceInfo()
                obj._deserialize(item)
                self._Data.append(obj)
        self._TotalCount = params.get("TotalCount")
        self._RequestId = params.get("RequestId")


class ListForbidplayChannelsData(AbstractModel):
    r"""用户禁止播流的通道列表返回数据

    """

    def __init__(self):
        r"""
        :param _PageNumber: 第几页
        :type PageNumber: int
        :param _PageSize: 当前页的设备数量
        :type PageSize: int
        :param _TotalCount: 本次查询的设备通道总数
        :type TotalCount: int
        :param _List: 设备通道信息列表
注意：此字段可能返回 null，表示取不到有效值。
        :type List: list of ChannelAttrInfo
        """
        self._PageNumber = None
        self._PageSize = None
        self._TotalCount = None
        self._List = None

    @property
    def PageNumber(self):
        r"""第几页
        :rtype: int
        """
        return self._PageNumber

    @PageNumber.setter
    def PageNumber(self, PageNumber):
        self._PageNumber = PageNumber

    @property
    def PageSize(self):
        r"""当前页的设备数量
        :rtype: int
        """
        return self._PageSize

    @PageSize.setter
    def PageSize(self, PageSize):
        self._PageSize = PageSize

    @property
    def TotalCount(self):
        r"""本次查询的设备通道总数
        :rtype: int
        """
        return self._TotalCount

    @TotalCount.setter
    def TotalCount(self, TotalCount):
        self._TotalCount = TotalCount

    @property
    def List(self):
        r"""设备通道信息列表
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of ChannelAttrInfo
        """
        return self._List

    @List.setter
    def List(self, List):
        self._List = List


    def _deserialize(self, params):
        self._PageNumber = params.get("PageNumber")
        self._PageSize = params.get("PageSize")
        self._TotalCount = params.get("TotalCount")
        if params.get("List") is not None:
            self._List = []
            for item in params.get("List"):
                obj = ChannelAttrInfo()
                obj._deserialize(item)
                self._List.append(obj)
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ListOrganizationChannelNumbersData(AbstractModel):
    r"""组织目录下的未添加到实时上云计划中的通道数量返回数据

    """

    def __init__(self):
        r"""
        :param _TotalCount: 组织下通道总数
        :type TotalCount: int
        :param _NotInPlanCount: 组织下未添加到计划的通道总数
        :type NotInPlanCount: int
        """
        self._TotalCount = None
        self._NotInPlanCount = None

    @property
    def TotalCount(self):
        r"""组织下通道总数
        :rtype: int
        """
        return self._TotalCount

    @TotalCount.setter
    def TotalCount(self, TotalCount):
        self._TotalCount = TotalCount

    @property
    def NotInPlanCount(self):
        r"""组织下未添加到计划的通道总数
        :rtype: int
        """
        return self._NotInPlanCount

    @NotInPlanCount.setter
    def NotInPlanCount(self, NotInPlanCount):
        self._NotInPlanCount = NotInPlanCount


    def _deserialize(self, params):
        self._TotalCount = params.get("TotalCount")
        self._NotInPlanCount = params.get("NotInPlanCount")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ListOrganizationChannelNumbersRequest(AbstractModel):
    r"""ListOrganizationChannelNumbers请求参数结构体

    """

    def __init__(self):
        r"""
        :param _OrganizationId: 组织ID，json数组格式，最多一次支持10个组织
        :type OrganizationId: list of str
        """
        self._OrganizationId = None

    @property
    def OrganizationId(self):
        r"""组织ID，json数组格式，最多一次支持10个组织
        :rtype: list of str
        """
        return self._OrganizationId

    @OrganizationId.setter
    def OrganizationId(self, OrganizationId):
        self._OrganizationId = OrganizationId


    def _deserialize(self, params):
        self._OrganizationId = params.get("OrganizationId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ListOrganizationChannelNumbersResponse(AbstractModel):
    r"""ListOrganizationChannelNumbers返回参数结构体

    """

    def __init__(self):
        r"""
        :param _Data: 返回结果
        :type Data: :class:`tencentcloud.iss.v20230517.models.ListOrganizationChannelNumbersData`
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._Data = None
        self._RequestId = None

    @property
    def Data(self):
        r"""返回结果
        :rtype: :class:`tencentcloud.iss.v20230517.models.ListOrganizationChannelNumbersData`
        """
        return self._Data

    @Data.setter
    def Data(self, Data):
        self._Data = Data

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
        if params.get("Data") is not None:
            self._Data = ListOrganizationChannelNumbersData()
            self._Data._deserialize(params.get("Data"))
        self._RequestId = params.get("RequestId")


class ListOrganizationChannelsData(AbstractModel):
    r"""查询组织目录下的通道列表返回数据

    """

    def __init__(self):
        r"""
        :param _PageNumber: 第几页
        :type PageNumber: int
        :param _PageSize: 当前页的设备数量
        :type PageSize: int
        :param _TotalCount: 本次查询的设备通道总数
        :type TotalCount: int
        :param _List: 设备通道信息列表
注意：此字段可能返回 null，表示取不到有效值。
        :type List: list of OrganizationChannelInfo
        """
        self._PageNumber = None
        self._PageSize = None
        self._TotalCount = None
        self._List = None

    @property
    def PageNumber(self):
        r"""第几页
        :rtype: int
        """
        return self._PageNumber

    @PageNumber.setter
    def PageNumber(self, PageNumber):
        self._PageNumber = PageNumber

    @property
    def PageSize(self):
        r"""当前页的设备数量
        :rtype: int
        """
        return self._PageSize

    @PageSize.setter
    def PageSize(self, PageSize):
        self._PageSize = PageSize

    @property
    def TotalCount(self):
        r"""本次查询的设备通道总数
        :rtype: int
        """
        return self._TotalCount

    @TotalCount.setter
    def TotalCount(self, TotalCount):
        self._TotalCount = TotalCount

    @property
    def List(self):
        r"""设备通道信息列表
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of OrganizationChannelInfo
        """
        return self._List

    @List.setter
    def List(self, List):
        self._List = List


    def _deserialize(self, params):
        self._PageNumber = params.get("PageNumber")
        self._PageSize = params.get("PageSize")
        self._TotalCount = params.get("TotalCount")
        if params.get("List") is not None:
            self._List = []
            for item in params.get("List"):
                obj = OrganizationChannelInfo()
                obj._deserialize(item)
                self._List.append(obj)
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ListOrganizationChannelsRequest(AbstractModel):
    r"""ListOrganizationChannels请求参数结构体

    """

    def __init__(self):
        r"""
        :param _OrganizationId: 组织ID
        :type OrganizationId: str
        :param _PageSize: 每页最大数量
        :type PageSize: int
        :param _PageNumber: 第几页 
        :type PageNumber: int
        :param _DeviceName: 查询条件，则按照设备名称查询
查询条件同时只有一个生效。长度不超过32字节
        :type DeviceName: str
        :param _ChannelName: 查询条件，则按照通道名称查询
查询条件同时只有一个生效。长度不超过32字节
        :type ChannelName: str
        """
        self._OrganizationId = None
        self._PageSize = None
        self._PageNumber = None
        self._DeviceName = None
        self._ChannelName = None

    @property
    def OrganizationId(self):
        r"""组织ID
        :rtype: str
        """
        return self._OrganizationId

    @OrganizationId.setter
    def OrganizationId(self, OrganizationId):
        self._OrganizationId = OrganizationId

    @property
    def PageSize(self):
        r"""每页最大数量
        :rtype: int
        """
        return self._PageSize

    @PageSize.setter
    def PageSize(self, PageSize):
        self._PageSize = PageSize

    @property
    def PageNumber(self):
        r"""第几页 
        :rtype: int
        """
        return self._PageNumber

    @PageNumber.setter
    def PageNumber(self, PageNumber):
        self._PageNumber = PageNumber

    @property
    def DeviceName(self):
        r"""查询条件，则按照设备名称查询
查询条件同时只有一个生效。长度不超过32字节
        :rtype: str
        """
        return self._DeviceName

    @DeviceName.setter
    def DeviceName(self, DeviceName):
        self._DeviceName = DeviceName

    @property
    def ChannelName(self):
        r"""查询条件，则按照通道名称查询
查询条件同时只有一个生效。长度不超过32字节
        :rtype: str
        """
        return self._ChannelName

    @ChannelName.setter
    def ChannelName(self, ChannelName):
        self._ChannelName = ChannelName


    def _deserialize(self, params):
        self._OrganizationId = params.get("OrganizationId")
        self._PageSize = params.get("PageSize")
        self._PageNumber = params.get("PageNumber")
        self._DeviceName = params.get("DeviceName")
        self._ChannelName = params.get("ChannelName")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ListOrganizationChannelsResponse(AbstractModel):
    r"""ListOrganizationChannels返回参数结构体

    """

    def __init__(self):
        r"""
        :param _Data: 返回结果
        :type Data: :class:`tencentcloud.iss.v20230517.models.ListOrganizationChannelsData`
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._Data = None
        self._RequestId = None

    @property
    def Data(self):
        r"""返回结果
        :rtype: :class:`tencentcloud.iss.v20230517.models.ListOrganizationChannelsData`
        """
        return self._Data

    @Data.setter
    def Data(self, Data):
        self._Data = Data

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
        if params.get("Data") is not None:
            self._Data = ListOrganizationChannelsData()
            self._Data._deserialize(params.get("Data"))
        self._RequestId = params.get("RequestId")


class ListRecordBackupPlanData(AbstractModel):
    r"""查询录像上云计划列表返回数据

    """

    def __init__(self):
        r"""
        :param _PlanId: 录像上云计划ID
        :type PlanId: str
        :param _PlanName: 录像上云计划名称
        :type PlanName: str
        :param _TemplateId: 录像上云模板ID
        :type TemplateId: str
        :param _Describe: 录像上云计划描述
        :type Describe: str
        :param _LifeCycle: 云文件生命周期
        :type LifeCycle: :class:`tencentcloud.iss.v20230517.models.LifeCycleData`
        :param _Status: 录像上云计划状态，1:正常使用中，0:删除中，无法使用
        :type Status: int
        :param _ChannelCount: 通道数量
        :type ChannelCount: int
        :param _CreateAt: 创建时间
        :type CreateAt: str
        :param _UpdateAt: 修改时间
        :type UpdateAt: str
        """
        self._PlanId = None
        self._PlanName = None
        self._TemplateId = None
        self._Describe = None
        self._LifeCycle = None
        self._Status = None
        self._ChannelCount = None
        self._CreateAt = None
        self._UpdateAt = None

    @property
    def PlanId(self):
        r"""录像上云计划ID
        :rtype: str
        """
        return self._PlanId

    @PlanId.setter
    def PlanId(self, PlanId):
        self._PlanId = PlanId

    @property
    def PlanName(self):
        r"""录像上云计划名称
        :rtype: str
        """
        return self._PlanName

    @PlanName.setter
    def PlanName(self, PlanName):
        self._PlanName = PlanName

    @property
    def TemplateId(self):
        r"""录像上云模板ID
        :rtype: str
        """
        return self._TemplateId

    @TemplateId.setter
    def TemplateId(self, TemplateId):
        self._TemplateId = TemplateId

    @property
    def Describe(self):
        r"""录像上云计划描述
        :rtype: str
        """
        return self._Describe

    @Describe.setter
    def Describe(self, Describe):
        self._Describe = Describe

    @property
    def LifeCycle(self):
        r"""云文件生命周期
        :rtype: :class:`tencentcloud.iss.v20230517.models.LifeCycleData`
        """
        return self._LifeCycle

    @LifeCycle.setter
    def LifeCycle(self, LifeCycle):
        self._LifeCycle = LifeCycle

    @property
    def Status(self):
        r"""录像上云计划状态，1:正常使用中，0:删除中，无法使用
        :rtype: int
        """
        return self._Status

    @Status.setter
    def Status(self, Status):
        self._Status = Status

    @property
    def ChannelCount(self):
        r"""通道数量
        :rtype: int
        """
        return self._ChannelCount

    @ChannelCount.setter
    def ChannelCount(self, ChannelCount):
        self._ChannelCount = ChannelCount

    @property
    def CreateAt(self):
        r"""创建时间
        :rtype: str
        """
        return self._CreateAt

    @CreateAt.setter
    def CreateAt(self, CreateAt):
        self._CreateAt = CreateAt

    @property
    def UpdateAt(self):
        r"""修改时间
        :rtype: str
        """
        return self._UpdateAt

    @UpdateAt.setter
    def UpdateAt(self, UpdateAt):
        self._UpdateAt = UpdateAt


    def _deserialize(self, params):
        self._PlanId = params.get("PlanId")
        self._PlanName = params.get("PlanName")
        self._TemplateId = params.get("TemplateId")
        self._Describe = params.get("Describe")
        if params.get("LifeCycle") is not None:
            self._LifeCycle = LifeCycleData()
            self._LifeCycle._deserialize(params.get("LifeCycle"))
        self._Status = params.get("Status")
        self._ChannelCount = params.get("ChannelCount")
        self._CreateAt = params.get("CreateAt")
        self._UpdateAt = params.get("UpdateAt")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ListRecordBackupPlanDevicesData(AbstractModel):
    r"""查询录像上云计划关联通道的返回数据

    """

    def __init__(self):
        r"""
        :param _PageNumber: 第几页
        :type PageNumber: int
        :param _PageSize: 当前页的设备数量
        :type PageSize: int
        :param _TotalCount: 本次查询的设备通道总数
        :type TotalCount: int
        :param _List: 设备通道信息列表
注意：此字段可能返回 null，表示取不到有效值。
        :type List: list of RecordPlanChannelInfo
        """
        self._PageNumber = None
        self._PageSize = None
        self._TotalCount = None
        self._List = None

    @property
    def PageNumber(self):
        r"""第几页
        :rtype: int
        """
        return self._PageNumber

    @PageNumber.setter
    def PageNumber(self, PageNumber):
        self._PageNumber = PageNumber

    @property
    def PageSize(self):
        r"""当前页的设备数量
        :rtype: int
        """
        return self._PageSize

    @PageSize.setter
    def PageSize(self, PageSize):
        self._PageSize = PageSize

    @property
    def TotalCount(self):
        r"""本次查询的设备通道总数
        :rtype: int
        """
        return self._TotalCount

    @TotalCount.setter
    def TotalCount(self, TotalCount):
        self._TotalCount = TotalCount

    @property
    def List(self):
        r"""设备通道信息列表
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of RecordPlanChannelInfo
        """
        return self._List

    @List.setter
    def List(self, List):
        self._List = List


    def _deserialize(self, params):
        self._PageNumber = params.get("PageNumber")
        self._PageSize = params.get("PageSize")
        self._TotalCount = params.get("TotalCount")
        if params.get("List") is not None:
            self._List = []
            for item in params.get("List"):
                obj = RecordPlanChannelInfo()
                obj._deserialize(item)
                self._List.append(obj)
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ListRecordBackupPlanDevicesRequest(AbstractModel):
    r"""ListRecordBackupPlanDevices请求参数结构体

    """

    def __init__(self):
        r"""
        :param _PlanId: 录像计划ID（从查询录像上云计划列表接口ListRecordBackupPlans中获取）
        :type PlanId: str
        :param _DeviceName: 按照设备名称查询（为空时，不参考该参数）
        :type DeviceName: str
        :param _ChannelName: 按照通道名称查询（为空时，不参考该参数）
        :type ChannelName: str
        :param _OrganizationName: 按照组织名称查询（为空时，不参考该参数）
        :type OrganizationName: str
        :param _PageSize: 每页最大数量
        :type PageSize: int
        :param _PageNumber: 分页页数
        :type PageNumber: int
        """
        self._PlanId = None
        self._DeviceName = None
        self._ChannelName = None
        self._OrganizationName = None
        self._PageSize = None
        self._PageNumber = None

    @property
    def PlanId(self):
        r"""录像计划ID（从查询录像上云计划列表接口ListRecordBackupPlans中获取）
        :rtype: str
        """
        return self._PlanId

    @PlanId.setter
    def PlanId(self, PlanId):
        self._PlanId = PlanId

    @property
    def DeviceName(self):
        r"""按照设备名称查询（为空时，不参考该参数）
        :rtype: str
        """
        return self._DeviceName

    @DeviceName.setter
    def DeviceName(self, DeviceName):
        self._DeviceName = DeviceName

    @property
    def ChannelName(self):
        r"""按照通道名称查询（为空时，不参考该参数）
        :rtype: str
        """
        return self._ChannelName

    @ChannelName.setter
    def ChannelName(self, ChannelName):
        self._ChannelName = ChannelName

    @property
    def OrganizationName(self):
        r"""按照组织名称查询（为空时，不参考该参数）
        :rtype: str
        """
        return self._OrganizationName

    @OrganizationName.setter
    def OrganizationName(self, OrganizationName):
        self._OrganizationName = OrganizationName

    @property
    def PageSize(self):
        r"""每页最大数量
        :rtype: int
        """
        return self._PageSize

    @PageSize.setter
    def PageSize(self, PageSize):
        self._PageSize = PageSize

    @property
    def PageNumber(self):
        r"""分页页数
        :rtype: int
        """
        return self._PageNumber

    @PageNumber.setter
    def PageNumber(self, PageNumber):
        self._PageNumber = PageNumber


    def _deserialize(self, params):
        self._PlanId = params.get("PlanId")
        self._DeviceName = params.get("DeviceName")
        self._ChannelName = params.get("ChannelName")
        self._OrganizationName = params.get("OrganizationName")
        self._PageSize = params.get("PageSize")
        self._PageNumber = params.get("PageNumber")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ListRecordBackupPlanDevicesResponse(AbstractModel):
    r"""ListRecordBackupPlanDevices返回参数结构体

    """

    def __init__(self):
        r"""
        :param _Data: 返回数据
        :type Data: :class:`tencentcloud.iss.v20230517.models.ListRecordBackupPlanDevicesData`
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._Data = None
        self._RequestId = None

    @property
    def Data(self):
        r"""返回数据
        :rtype: :class:`tencentcloud.iss.v20230517.models.ListRecordBackupPlanDevicesData`
        """
        return self._Data

    @Data.setter
    def Data(self, Data):
        self._Data = Data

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
        if params.get("Data") is not None:
            self._Data = ListRecordBackupPlanDevicesData()
            self._Data._deserialize(params.get("Data"))
        self._RequestId = params.get("RequestId")


class ListRecordBackupPlansRequest(AbstractModel):
    r"""ListRecordBackupPlans请求参数结构体

    """


class ListRecordBackupPlansResponse(AbstractModel):
    r"""ListRecordBackupPlans返回参数结构体

    """

    def __init__(self):
        r"""
        :param _Data: 返回数据
        :type Data: list of ListRecordBackupPlanData
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._Data = None
        self._RequestId = None

    @property
    def Data(self):
        r"""返回数据
        :rtype: list of ListRecordBackupPlanData
        """
        return self._Data

    @Data.setter
    def Data(self, Data):
        self._Data = Data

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
        if params.get("Data") is not None:
            self._Data = []
            for item in params.get("Data"):
                obj = ListRecordBackupPlanData()
                obj._deserialize(item)
                self._Data.append(obj)
        self._RequestId = params.get("RequestId")


class ListRecordBackupTemplatesData(AbstractModel):
    r"""查询录像上云模板列表返回数据

    """

    def __init__(self):
        r"""
        :param _TemplateId: <p>模板ID</p>
        :type TemplateId: str
        :param _TemplateName: <p>模板名称</p>
        :type TemplateName: str
        :param _TimeSections: <p>上云时间段（按周进行设置，支持一天设置多个时间段，每个时间段不小于10分钟）</p>
        :type TimeSections: list of RecordTemplateTimeSections
        :param _DevTimeSections: <p>录像时间段（按周进行设置，支持一天设置多个时间段，每个时间段不小于10分钟）</p>
        :type DevTimeSections: list of RecordTemplateTimeSections
        :param _Scale: <p>上云倍速（支持1，2，4倍速）</p>
        :type Scale: int
        :param _CreateAt: <p>创建时间</p>
        :type CreateAt: str
        :param _UpdateAt: <p>更新时间</p>
        :type UpdateAt: str
        :param _DayOffset: <p>周期偏移量，默认1，表示拉去昨天的，0表示拉去今天的，3表示拉去前天的</p>
        :type DayOffset: int
        """
        self._TemplateId = None
        self._TemplateName = None
        self._TimeSections = None
        self._DevTimeSections = None
        self._Scale = None
        self._CreateAt = None
        self._UpdateAt = None
        self._DayOffset = None

    @property
    def TemplateId(self):
        r"""<p>模板ID</p>
        :rtype: str
        """
        return self._TemplateId

    @TemplateId.setter
    def TemplateId(self, TemplateId):
        self._TemplateId = TemplateId

    @property
    def TemplateName(self):
        r"""<p>模板名称</p>
        :rtype: str
        """
        return self._TemplateName

    @TemplateName.setter
    def TemplateName(self, TemplateName):
        self._TemplateName = TemplateName

    @property
    def TimeSections(self):
        r"""<p>上云时间段（按周进行设置，支持一天设置多个时间段，每个时间段不小于10分钟）</p>
        :rtype: list of RecordTemplateTimeSections
        """
        return self._TimeSections

    @TimeSections.setter
    def TimeSections(self, TimeSections):
        self._TimeSections = TimeSections

    @property
    def DevTimeSections(self):
        r"""<p>录像时间段（按周进行设置，支持一天设置多个时间段，每个时间段不小于10分钟）</p>
        :rtype: list of RecordTemplateTimeSections
        """
        return self._DevTimeSections

    @DevTimeSections.setter
    def DevTimeSections(self, DevTimeSections):
        self._DevTimeSections = DevTimeSections

    @property
    def Scale(self):
        r"""<p>上云倍速（支持1，2，4倍速）</p>
        :rtype: int
        """
        return self._Scale

    @Scale.setter
    def Scale(self, Scale):
        self._Scale = Scale

    @property
    def CreateAt(self):
        r"""<p>创建时间</p>
        :rtype: str
        """
        return self._CreateAt

    @CreateAt.setter
    def CreateAt(self, CreateAt):
        self._CreateAt = CreateAt

    @property
    def UpdateAt(self):
        r"""<p>更新时间</p>
        :rtype: str
        """
        return self._UpdateAt

    @UpdateAt.setter
    def UpdateAt(self, UpdateAt):
        self._UpdateAt = UpdateAt

    @property
    def DayOffset(self):
        r"""<p>周期偏移量，默认1，表示拉去昨天的，0表示拉去今天的，3表示拉去前天的</p>
        :rtype: int
        """
        return self._DayOffset

    @DayOffset.setter
    def DayOffset(self, DayOffset):
        self._DayOffset = DayOffset


    def _deserialize(self, params):
        self._TemplateId = params.get("TemplateId")
        self._TemplateName = params.get("TemplateName")
        if params.get("TimeSections") is not None:
            self._TimeSections = []
            for item in params.get("TimeSections"):
                obj = RecordTemplateTimeSections()
                obj._deserialize(item)
                self._TimeSections.append(obj)
        if params.get("DevTimeSections") is not None:
            self._DevTimeSections = []
            for item in params.get("DevTimeSections"):
                obj = RecordTemplateTimeSections()
                obj._deserialize(item)
                self._DevTimeSections.append(obj)
        self._Scale = params.get("Scale")
        self._CreateAt = params.get("CreateAt")
        self._UpdateAt = params.get("UpdateAt")
        self._DayOffset = params.get("DayOffset")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ListRecordBackupTemplatesRequest(AbstractModel):
    r"""ListRecordBackupTemplates请求参数结构体

    """


class ListRecordBackupTemplatesResponse(AbstractModel):
    r"""ListRecordBackupTemplates返回参数结构体

    """

    def __init__(self):
        r"""
        :param _Data: 返回数据
        :type Data: list of ListRecordBackupTemplatesData
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._Data = None
        self._RequestId = None

    @property
    def Data(self):
        r"""返回数据
        :rtype: list of ListRecordBackupTemplatesData
        """
        return self._Data

    @Data.setter
    def Data(self, Data):
        self._Data = Data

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
        if params.get("Data") is not None:
            self._Data = []
            for item in params.get("Data"):
                obj = ListRecordBackupTemplatesData()
                obj._deserialize(item)
                self._Data.append(obj)
        self._RequestId = params.get("RequestId")


class ListRecordPlanChannelsData(AbstractModel):
    r"""用户下所有实时上云计划中的通道id列表返回数据

    """

    def __init__(self):
        r"""
        :param _List: 用户所有计划下通道id，存在通道是为数组格式，不存在时，字段数据为空 
注意：此字段可能返回 null，表示取不到有效值。
        :type List: list of str
        """
        self._List = None

    @property
    def List(self):
        r"""用户所有计划下通道id，存在通道是为数组格式，不存在时，字段数据为空 
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of str
        """
        return self._List

    @List.setter
    def List(self, List):
        self._List = List


    def _deserialize(self, params):
        self._List = params.get("List")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ListRecordPlanChannelsRequest(AbstractModel):
    r"""ListRecordPlanChannels请求参数结构体

    """


class ListRecordPlanChannelsResponse(AbstractModel):
    r"""ListRecordPlanChannels返回参数结构体

    """

    def __init__(self):
        r"""
        :param _Data: 返回结果
        :type Data: :class:`tencentcloud.iss.v20230517.models.ListRecordPlanChannelsData`
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._Data = None
        self._RequestId = None

    @property
    def Data(self):
        r"""返回结果
        :rtype: :class:`tencentcloud.iss.v20230517.models.ListRecordPlanChannelsData`
        """
        return self._Data

    @Data.setter
    def Data(self, Data):
        self._Data = Data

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
        if params.get("Data") is not None:
            self._Data = ListRecordPlanChannelsData()
            self._Data._deserialize(params.get("Data"))
        self._RequestId = params.get("RequestId")


class ListRecordPlanDevicesData(AbstractModel):
    r"""云计划下的设备通道列表返回数据

    """

    def __init__(self):
        r"""
        :param _PageNumber: 第几页
        :type PageNumber: int
        :param _PageSize: 当前页的设备数量
        :type PageSize: int
        :param _TotalCount: 本次查询的设备通道总数
        :type TotalCount: int
        :param _List: 设备通道信息列表
注意：此字段可能返回 null，表示取不到有效值。
        :type List: list of RecordPlanChannelInfo
        """
        self._PageNumber = None
        self._PageSize = None
        self._TotalCount = None
        self._List = None

    @property
    def PageNumber(self):
        r"""第几页
        :rtype: int
        """
        return self._PageNumber

    @PageNumber.setter
    def PageNumber(self, PageNumber):
        self._PageNumber = PageNumber

    @property
    def PageSize(self):
        r"""当前页的设备数量
        :rtype: int
        """
        return self._PageSize

    @PageSize.setter
    def PageSize(self, PageSize):
        self._PageSize = PageSize

    @property
    def TotalCount(self):
        r"""本次查询的设备通道总数
        :rtype: int
        """
        return self._TotalCount

    @TotalCount.setter
    def TotalCount(self, TotalCount):
        self._TotalCount = TotalCount

    @property
    def List(self):
        r"""设备通道信息列表
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of RecordPlanChannelInfo
        """
        return self._List

    @List.setter
    def List(self, List):
        self._List = List


    def _deserialize(self, params):
        self._PageNumber = params.get("PageNumber")
        self._PageSize = params.get("PageSize")
        self._TotalCount = params.get("TotalCount")
        if params.get("List") is not None:
            self._List = []
            for item in params.get("List"):
                obj = RecordPlanChannelInfo()
                obj._deserialize(item)
                self._List.append(obj)
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ListRecordPlanDevicesRequest(AbstractModel):
    r"""ListRecordPlanDevices请求参数结构体

    """

    def __init__(self):
        r"""
        :param _PlanId: 上云计划ID
        :type PlanId: str
        :param _PageSize: 每页最大数量
        :type PageSize: int
        :param _PageNumber: 第几页
        :type PageNumber: int
        :param _DeviceName: 按照设备名称查询，为空时，不参考该参数
通道名称、设备名称、组织名称同时只有一个有效，如果同时多个字段有值，按照通道名称、设备名称、组织名称的优先级顺序查询，如果都为空，则全量查询。长度不超过32字节
        :type DeviceName: str
        :param _ChannelName: 按照通道名称查询，为空时，不参考该参数
通道名称、设备名称、组织名称同时只有一个有效，如果同时多个字段有值，按照通道名称、设备名称、组织名称的优先级顺序查询，如果都为空，则全量查询。长度不超过32字节
        :type ChannelName: str
        :param _OrganizationName: 按照组织名称查询|，为空时，不参考该参数
通道名称、设备名称、组织名称同时只有一个有效，如果同时多个字段有值，按照通道名称、设备名称、组织名称的优先级顺序查询，如果都为空，则全量查询。长度不超过32字节
        :type OrganizationName: str
        """
        self._PlanId = None
        self._PageSize = None
        self._PageNumber = None
        self._DeviceName = None
        self._ChannelName = None
        self._OrganizationName = None

    @property
    def PlanId(self):
        r"""上云计划ID
        :rtype: str
        """
        return self._PlanId

    @PlanId.setter
    def PlanId(self, PlanId):
        self._PlanId = PlanId

    @property
    def PageSize(self):
        r"""每页最大数量
        :rtype: int
        """
        return self._PageSize

    @PageSize.setter
    def PageSize(self, PageSize):
        self._PageSize = PageSize

    @property
    def PageNumber(self):
        r"""第几页
        :rtype: int
        """
        return self._PageNumber

    @PageNumber.setter
    def PageNumber(self, PageNumber):
        self._PageNumber = PageNumber

    @property
    def DeviceName(self):
        r"""按照设备名称查询，为空时，不参考该参数
通道名称、设备名称、组织名称同时只有一个有效，如果同时多个字段有值，按照通道名称、设备名称、组织名称的优先级顺序查询，如果都为空，则全量查询。长度不超过32字节
        :rtype: str
        """
        return self._DeviceName

    @DeviceName.setter
    def DeviceName(self, DeviceName):
        self._DeviceName = DeviceName

    @property
    def ChannelName(self):
        r"""按照通道名称查询，为空时，不参考该参数
通道名称、设备名称、组织名称同时只有一个有效，如果同时多个字段有值，按照通道名称、设备名称、组织名称的优先级顺序查询，如果都为空，则全量查询。长度不超过32字节
        :rtype: str
        """
        return self._ChannelName

    @ChannelName.setter
    def ChannelName(self, ChannelName):
        self._ChannelName = ChannelName

    @property
    def OrganizationName(self):
        r"""按照组织名称查询|，为空时，不参考该参数
通道名称、设备名称、组织名称同时只有一个有效，如果同时多个字段有值，按照通道名称、设备名称、组织名称的优先级顺序查询，如果都为空，则全量查询。长度不超过32字节
        :rtype: str
        """
        return self._OrganizationName

    @OrganizationName.setter
    def OrganizationName(self, OrganizationName):
        self._OrganizationName = OrganizationName


    def _deserialize(self, params):
        self._PlanId = params.get("PlanId")
        self._PageSize = params.get("PageSize")
        self._PageNumber = params.get("PageNumber")
        self._DeviceName = params.get("DeviceName")
        self._ChannelName = params.get("ChannelName")
        self._OrganizationName = params.get("OrganizationName")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ListRecordPlanDevicesResponse(AbstractModel):
    r"""ListRecordPlanDevices返回参数结构体

    """

    def __init__(self):
        r"""
        :param _Data: 返回结果
        :type Data: :class:`tencentcloud.iss.v20230517.models.ListRecordPlanDevicesData`
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._Data = None
        self._RequestId = None

    @property
    def Data(self):
        r"""返回结果
        :rtype: :class:`tencentcloud.iss.v20230517.models.ListRecordPlanDevicesData`
        """
        return self._Data

    @Data.setter
    def Data(self, Data):
        self._Data = Data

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
        if params.get("Data") is not None:
            self._Data = ListRecordPlanDevicesData()
            self._Data._deserialize(params.get("Data"))
        self._RequestId = params.get("RequestId")


class ListRecordPlansRequest(AbstractModel):
    r"""ListRecordPlans请求参数结构体

    """


class ListRecordPlansResponse(AbstractModel):
    r"""ListRecordPlans返回参数结构体

    """

    def __init__(self):
        r"""
        :param _Data: 返回结果，存在计划时，为Json数组格式，不存在计划时，字段数据为空
注意：此字段可能返回 null，表示取不到有效值。
        :type Data: list of RecordPlanBaseInfo
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._Data = None
        self._RequestId = None

    @property
    def Data(self):
        r"""返回结果，存在计划时，为Json数组格式，不存在计划时，字段数据为空
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of RecordPlanBaseInfo
        """
        return self._Data

    @Data.setter
    def Data(self, Data):
        self._Data = Data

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
        if params.get("Data") is not None:
            self._Data = []
            for item in params.get("Data"):
                obj = RecordPlanBaseInfo()
                obj._deserialize(item)
                self._Data.append(obj)
        self._RequestId = params.get("RequestId")


class ListRecordRetrieveTasksRequest(AbstractModel):
    r"""ListRecordRetrieveTasks请求参数结构体

    """


class ListRecordRetrieveTasksResponse(AbstractModel):
    r"""ListRecordRetrieveTasks返回参数结构体

    """

    def __init__(self):
        r"""
        :param _Data: 返回结果
注意：此字段可能返回 null，表示取不到有效值。
        :type Data: list of RecordRetrieveTaskDetailsInfo
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._Data = None
        self._RequestId = None

    @property
    def Data(self):
        r"""返回结果
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of RecordRetrieveTaskDetailsInfo
        """
        return self._Data

    @Data.setter
    def Data(self, Data):
        self._Data = Data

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
        if params.get("Data") is not None:
            self._Data = []
            for item in params.get("Data"):
                obj = RecordRetrieveTaskDetailsInfo()
                obj._deserialize(item)
                self._Data.append(obj)
        self._RequestId = params.get("RequestId")


class ListRecordTemplatesRequest(AbstractModel):
    r"""ListRecordTemplates请求参数结构体

    """


class ListRecordTemplatesResponse(AbstractModel):
    r"""ListRecordTemplates返回参数结构体

    """

    def __init__(self):
        r"""
        :param _Data: 返回结果，存在模板时，为Json数组格式，不存在模板时，字段数据为空
注意：此字段可能返回 null，表示取不到有效值。
        :type Data: list of RecordTemplateInfo
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._Data = None
        self._RequestId = None

    @property
    def Data(self):
        r"""返回结果，存在模板时，为Json数组格式，不存在模板时，字段数据为空
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of RecordTemplateInfo
        """
        return self._Data

    @Data.setter
    def Data(self, Data):
        self._Data = Data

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
        if params.get("Data") is not None:
            self._Data = []
            for item in params.get("Data"):
                obj = RecordTemplateInfo()
                obj._deserialize(item)
                self._Data.append(obj)
        self._RequestId = params.get("RequestId")


class ListSubTasksData(AbstractModel):
    r"""列举子任务列表

    """

    def __init__(self):
        r"""
        :param _List: 子任务列表
        :type List: list of SubTaskData
        :param _TotalCount: 子任务数量
        :type TotalCount: int
        """
        self._List = None
        self._TotalCount = None

    @property
    def List(self):
        r"""子任务列表
        :rtype: list of SubTaskData
        """
        return self._List

    @List.setter
    def List(self, List):
        self._List = List

    @property
    def TotalCount(self):
        r"""子任务数量
        :rtype: int
        """
        return self._TotalCount

    @TotalCount.setter
    def TotalCount(self, TotalCount):
        self._TotalCount = TotalCount


    def _deserialize(self, params):
        if params.get("List") is not None:
            self._List = []
            for item in params.get("List"):
                obj = SubTaskData()
                obj._deserialize(item)
                self._List.append(obj)
        self._TotalCount = params.get("TotalCount")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ListSubTasksRequest(AbstractModel):
    r"""ListSubTasks请求参数结构体

    """

    def __init__(self):
        r"""
        :param _TaskId: 复杂任务ID
        :type TaskId: str
        :param _PageNumber: 页码，默认为1
        :type PageNumber: int
        :param _PageSize: 每页数量，默认为10
        :type PageSize: int
        :param _Status: 默认不对该字段进行筛选，否则根据任务状态进行筛选。状态码：1-NEW，2-RUNNING，3-COMPLETED，4-FAILED
        :type Status: int
        """
        self._TaskId = None
        self._PageNumber = None
        self._PageSize = None
        self._Status = None

    @property
    def TaskId(self):
        r"""复杂任务ID
        :rtype: str
        """
        return self._TaskId

    @TaskId.setter
    def TaskId(self, TaskId):
        self._TaskId = TaskId

    @property
    def PageNumber(self):
        r"""页码，默认为1
        :rtype: int
        """
        return self._PageNumber

    @PageNumber.setter
    def PageNumber(self, PageNumber):
        self._PageNumber = PageNumber

    @property
    def PageSize(self):
        r"""每页数量，默认为10
        :rtype: int
        """
        return self._PageSize

    @PageSize.setter
    def PageSize(self, PageSize):
        self._PageSize = PageSize

    @property
    def Status(self):
        r"""默认不对该字段进行筛选，否则根据任务状态进行筛选。状态码：1-NEW，2-RUNNING，3-COMPLETED，4-FAILED
        :rtype: int
        """
        return self._Status

    @Status.setter
    def Status(self, Status):
        self._Status = Status


    def _deserialize(self, params):
        self._TaskId = params.get("TaskId")
        self._PageNumber = params.get("PageNumber")
        self._PageSize = params.get("PageSize")
        self._Status = params.get("Status")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ListSubTasksResponse(AbstractModel):
    r"""ListSubTasks返回参数结构体

    """

    def __init__(self):
        r"""
        :param _Data: 返回数据
        :type Data: :class:`tencentcloud.iss.v20230517.models.ListSubTasksData`
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._Data = None
        self._RequestId = None

    @property
    def Data(self):
        r"""返回数据
        :rtype: :class:`tencentcloud.iss.v20230517.models.ListSubTasksData`
        """
        return self._Data

    @Data.setter
    def Data(self, Data):
        self._Data = Data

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
        if params.get("Data") is not None:
            self._Data = ListSubTasksData()
            self._Data._deserialize(params.get("Data"))
        self._RequestId = params.get("RequestId")


class ListTasksData(AbstractModel):
    r"""查询任务列表

    """

    def __init__(self):
        r"""
        :param _List: 任务列表
        :type List: list of TaskData
        :param _TotalCount: 任务数量
        :type TotalCount: int
        """
        self._List = None
        self._TotalCount = None

    @property
    def List(self):
        r"""任务列表
        :rtype: list of TaskData
        """
        return self._List

    @List.setter
    def List(self, List):
        self._List = List

    @property
    def TotalCount(self):
        r"""任务数量
        :rtype: int
        """
        return self._TotalCount

    @TotalCount.setter
    def TotalCount(self, TotalCount):
        self._TotalCount = TotalCount


    def _deserialize(self, params):
        if params.get("List") is not None:
            self._List = []
            for item in params.get("List"):
                obj = TaskData()
                obj._deserialize(item)
                self._List.append(obj)
        self._TotalCount = params.get("TotalCount")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ListTasksRequest(AbstractModel):
    r"""ListTasks请求参数结构体

    """

    def __init__(self):
        r"""
        :param _PageNumber: 页码，默认为1
        :type PageNumber: int
        :param _PageSize: 每页数量，默认为20
        :type PageSize: int
        :param _Operation: 默认不根据该字段进行筛选，否则根据设备操作类型进行筛选，目前值有：BatchDeleteUserDevice，BatchDisableDevice，BatchEnableDevice，
BatchUpgradeDevice，
BatchResetDevice,
BatchRebootDevice,
BatchRefreshDeviceChannel
        :type Operation: str
        :param _Status: 默认不根据该字段进行筛选，否则根据任务状态进行筛选。状态码：1-未执行，2-执行中，3-完成，4-取消
        :type Status: int
        :param _BeginTime: 开始时间
        :type BeginTime: int
        :param _EndTime: 结束时间
        :type EndTime: int
        """
        self._PageNumber = None
        self._PageSize = None
        self._Operation = None
        self._Status = None
        self._BeginTime = None
        self._EndTime = None

    @property
    def PageNumber(self):
        r"""页码，默认为1
        :rtype: int
        """
        return self._PageNumber

    @PageNumber.setter
    def PageNumber(self, PageNumber):
        self._PageNumber = PageNumber

    @property
    def PageSize(self):
        r"""每页数量，默认为20
        :rtype: int
        """
        return self._PageSize

    @PageSize.setter
    def PageSize(self, PageSize):
        self._PageSize = PageSize

    @property
    def Operation(self):
        r"""默认不根据该字段进行筛选，否则根据设备操作类型进行筛选，目前值有：BatchDeleteUserDevice，BatchDisableDevice，BatchEnableDevice，
BatchUpgradeDevice，
BatchResetDevice,
BatchRebootDevice,
BatchRefreshDeviceChannel
        :rtype: str
        """
        return self._Operation

    @Operation.setter
    def Operation(self, Operation):
        self._Operation = Operation

    @property
    def Status(self):
        r"""默认不根据该字段进行筛选，否则根据任务状态进行筛选。状态码：1-未执行，2-执行中，3-完成，4-取消
        :rtype: int
        """
        return self._Status

    @Status.setter
    def Status(self, Status):
        self._Status = Status

    @property
    def BeginTime(self):
        r"""开始时间
        :rtype: int
        """
        return self._BeginTime

    @BeginTime.setter
    def BeginTime(self, BeginTime):
        self._BeginTime = BeginTime

    @property
    def EndTime(self):
        r"""结束时间
        :rtype: int
        """
        return self._EndTime

    @EndTime.setter
    def EndTime(self, EndTime):
        self._EndTime = EndTime


    def _deserialize(self, params):
        self._PageNumber = params.get("PageNumber")
        self._PageSize = params.get("PageSize")
        self._Operation = params.get("Operation")
        self._Status = params.get("Status")
        self._BeginTime = params.get("BeginTime")
        self._EndTime = params.get("EndTime")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ListTasksResponse(AbstractModel):
    r"""ListTasks返回参数结构体

    """

    def __init__(self):
        r"""
        :param _Data: 返回数据
        :type Data: :class:`tencentcloud.iss.v20230517.models.ListTasksData`
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._Data = None
        self._RequestId = None

    @property
    def Data(self):
        r"""返回数据
        :rtype: :class:`tencentcloud.iss.v20230517.models.ListTasksData`
        """
        return self._Data

    @Data.setter
    def Data(self, Data):
        self._Data = Data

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
        if params.get("Data") is not None:
            self._Data = ListTasksData()
            self._Data._deserialize(params.get("Data"))
        self._RequestId = params.get("RequestId")


class ListVLPlanResultsRequest(AbstractModel):
    r"""ListVLPlanResults请求参数结构体

    """

    def __init__(self):
        r"""
        :param _Start: <p>开始时间戳（秒），不早于 30 天前</p>
        :type Start: int
        :param _End: <p>结束时间戳（秒），不超过当前时间，时间范围不超过 30 天</p>
        :type End: int
        :param _VLPlanId: <p>分析计划 ID，不传则查询所有计划的结果</p>
        :type VLPlanId: str
        :param _ChannelIds: <p>通道 ID 列表，支持多值（英文逗号分隔），不传则查询所有通道的结果</p>
        :type ChannelIds: list of str
        :param _PageNumber: <p>页码，默认 1</p>
        :type PageNumber: int
        :param _PageSize: <p>每页数量，默认 20，最大 200</p>
        :type PageSize: int
        :param _AnalysisMode: <p>分析模式</p><p>枚举值：</p><ul><li>image： 图片模式</li><li>video： 视频模式</li></ul>
        :type AnalysisMode: str
        """
        self._Start = None
        self._End = None
        self._VLPlanId = None
        self._ChannelIds = None
        self._PageNumber = None
        self._PageSize = None
        self._AnalysisMode = None

    @property
    def Start(self):
        r"""<p>开始时间戳（秒），不早于 30 天前</p>
        :rtype: int
        """
        return self._Start

    @Start.setter
    def Start(self, Start):
        self._Start = Start

    @property
    def End(self):
        r"""<p>结束时间戳（秒），不超过当前时间，时间范围不超过 30 天</p>
        :rtype: int
        """
        return self._End

    @End.setter
    def End(self, End):
        self._End = End

    @property
    def VLPlanId(self):
        r"""<p>分析计划 ID，不传则查询所有计划的结果</p>
        :rtype: str
        """
        return self._VLPlanId

    @VLPlanId.setter
    def VLPlanId(self, VLPlanId):
        self._VLPlanId = VLPlanId

    @property
    def ChannelIds(self):
        r"""<p>通道 ID 列表，支持多值（英文逗号分隔），不传则查询所有通道的结果</p>
        :rtype: list of str
        """
        return self._ChannelIds

    @ChannelIds.setter
    def ChannelIds(self, ChannelIds):
        self._ChannelIds = ChannelIds

    @property
    def PageNumber(self):
        r"""<p>页码，默认 1</p>
        :rtype: int
        """
        return self._PageNumber

    @PageNumber.setter
    def PageNumber(self, PageNumber):
        self._PageNumber = PageNumber

    @property
    def PageSize(self):
        r"""<p>每页数量，默认 20，最大 200</p>
        :rtype: int
        """
        return self._PageSize

    @PageSize.setter
    def PageSize(self, PageSize):
        self._PageSize = PageSize

    @property
    def AnalysisMode(self):
        r"""<p>分析模式</p><p>枚举值：</p><ul><li>image： 图片模式</li><li>video： 视频模式</li></ul>
        :rtype: str
        """
        return self._AnalysisMode

    @AnalysisMode.setter
    def AnalysisMode(self, AnalysisMode):
        self._AnalysisMode = AnalysisMode


    def _deserialize(self, params):
        self._Start = params.get("Start")
        self._End = params.get("End")
        self._VLPlanId = params.get("VLPlanId")
        self._ChannelIds = params.get("ChannelIds")
        self._PageNumber = params.get("PageNumber")
        self._PageSize = params.get("PageSize")
        self._AnalysisMode = params.get("AnalysisMode")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ListVLPlanResultsResponse(AbstractModel):
    r"""ListVLPlanResults返回参数结构体

    """

    def __init__(self):
        r"""
        :param _Data: <p>结果列表</p>
        :type Data: list of VLPlanResultInfo
        :param _TotalCount: <p>总数量</p>
        :type TotalCount: int
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._Data = None
        self._TotalCount = None
        self._RequestId = None

    @property
    def Data(self):
        r"""<p>结果列表</p>
        :rtype: list of VLPlanResultInfo
        """
        return self._Data

    @Data.setter
    def Data(self, Data):
        self._Data = Data

    @property
    def TotalCount(self):
        r"""<p>总数量</p>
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
        if params.get("Data") is not None:
            self._Data = []
            for item in params.get("Data"):
                obj = VLPlanResultInfo()
                obj._deserialize(item)
                self._Data.append(obj)
        self._TotalCount = params.get("TotalCount")
        self._RequestId = params.get("RequestId")


class ListVLPlansRequest(AbstractModel):
    r"""ListVLPlans请求参数结构体

    """

    def __init__(self):
        r"""
        :param _Name: <p>计划名称，精确匹配</p>
        :type Name: str
        :param _PageNumber: <p>页码，默认 1</p>
        :type PageNumber: int
        :param _PageSize: <p>每页数量，默认 20，最大 200</p>
        :type PageSize: int
        """
        self._Name = None
        self._PageNumber = None
        self._PageSize = None

    @property
    def Name(self):
        r"""<p>计划名称，精确匹配</p>
        :rtype: str
        """
        return self._Name

    @Name.setter
    def Name(self, Name):
        self._Name = Name

    @property
    def PageNumber(self):
        r"""<p>页码，默认 1</p>
        :rtype: int
        """
        return self._PageNumber

    @PageNumber.setter
    def PageNumber(self, PageNumber):
        self._PageNumber = PageNumber

    @property
    def PageSize(self):
        r"""<p>每页数量，默认 20，最大 200</p>
        :rtype: int
        """
        return self._PageSize

    @PageSize.setter
    def PageSize(self, PageSize):
        self._PageSize = PageSize


    def _deserialize(self, params):
        self._Name = params.get("Name")
        self._PageNumber = params.get("PageNumber")
        self._PageSize = params.get("PageSize")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ListVLPlansResponse(AbstractModel):
    r"""ListVLPlans返回参数结构体

    """

    def __init__(self):
        r"""
        :param _Data: <p>计划列表</p>
        :type Data: list of VLPlanInfo
        :param _TotalCount: <p>总数量</p>
        :type TotalCount: int
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._Data = None
        self._TotalCount = None
        self._RequestId = None

    @property
    def Data(self):
        r"""<p>计划列表</p>
        :rtype: list of VLPlanInfo
        """
        return self._Data

    @Data.setter
    def Data(self, Data):
        self._Data = Data

    @property
    def TotalCount(self):
        r"""<p>总数量</p>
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
        if params.get("Data") is not None:
            self._Data = []
            for item in params.get("Data"):
                obj = VLPlanInfo()
                obj._deserialize(item)
                self._Data.append(obj)
        self._TotalCount = params.get("TotalCount")
        self._RequestId = params.get("RequestId")


class ListVLTemplatesRequest(AbstractModel):
    r"""ListVLTemplates请求参数结构体

    """

    def __init__(self):
        r"""
        :param _Name: <p>模板名称，精确匹配</p>
        :type Name: str
        :param _AnalysisMode: <p>分析模式过滤，image / video</p>
        :type AnalysisMode: str
        :param _CaptureType: <p>截图类型过滤（仅 AnalysisMode=image 时生效）：realtime / low</p>
        :type CaptureType: str
        :param _PageNumber: <p>页码，默认 1</p>
        :type PageNumber: int
        :param _PageSize: <p>每页数量，默认 20，最大 200</p>
        :type PageSize: int
        """
        self._Name = None
        self._AnalysisMode = None
        self._CaptureType = None
        self._PageNumber = None
        self._PageSize = None

    @property
    def Name(self):
        r"""<p>模板名称，精确匹配</p>
        :rtype: str
        """
        return self._Name

    @Name.setter
    def Name(self, Name):
        self._Name = Name

    @property
    def AnalysisMode(self):
        r"""<p>分析模式过滤，image / video</p>
        :rtype: str
        """
        return self._AnalysisMode

    @AnalysisMode.setter
    def AnalysisMode(self, AnalysisMode):
        self._AnalysisMode = AnalysisMode

    @property
    def CaptureType(self):
        r"""<p>截图类型过滤（仅 AnalysisMode=image 时生效）：realtime / low</p>
        :rtype: str
        """
        return self._CaptureType

    @CaptureType.setter
    def CaptureType(self, CaptureType):
        self._CaptureType = CaptureType

    @property
    def PageNumber(self):
        r"""<p>页码，默认 1</p>
        :rtype: int
        """
        return self._PageNumber

    @PageNumber.setter
    def PageNumber(self, PageNumber):
        self._PageNumber = PageNumber

    @property
    def PageSize(self):
        r"""<p>每页数量，默认 20，最大 200</p>
        :rtype: int
        """
        return self._PageSize

    @PageSize.setter
    def PageSize(self, PageSize):
        self._PageSize = PageSize


    def _deserialize(self, params):
        self._Name = params.get("Name")
        self._AnalysisMode = params.get("AnalysisMode")
        self._CaptureType = params.get("CaptureType")
        self._PageNumber = params.get("PageNumber")
        self._PageSize = params.get("PageSize")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ListVLTemplatesResponse(AbstractModel):
    r"""ListVLTemplates返回参数结构体

    """

    def __init__(self):
        r"""
        :param _Data: <p>模板列表</p>
        :type Data: list of VLTemplateInfo
        :param _TotalCount: <p>总数量</p>
        :type TotalCount: int
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._Data = None
        self._TotalCount = None
        self._RequestId = None

    @property
    def Data(self):
        r"""<p>模板列表</p>
        :rtype: list of VLTemplateInfo
        """
        return self._Data

    @Data.setter
    def Data(self, Data):
        self._Data = Data

    @property
    def TotalCount(self):
        r"""<p>总数量</p>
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
        if params.get("Data") is not None:
            self._Data = []
            for item in params.get("Data"):
                obj = VLTemplateInfo()
                obj._deserialize(item)
                self._Data.append(obj)
        self._TotalCount = params.get("TotalCount")
        self._RequestId = params.get("RequestId")


class ListVideoDownloadTaskData(AbstractModel):
    r"""本地录像下载任务列表

    """

    def __init__(self):
        r"""
        :param _List: 任务列表
        :type List: list of VideoDownloadTask
        :param _TotalCount: 任务总数
        :type TotalCount: int
        """
        self._List = None
        self._TotalCount = None

    @property
    def List(self):
        r"""任务列表
        :rtype: list of VideoDownloadTask
        """
        return self._List

    @List.setter
    def List(self, List):
        self._List = List

    @property
    def TotalCount(self):
        r"""任务总数
        :rtype: int
        """
        return self._TotalCount

    @TotalCount.setter
    def TotalCount(self, TotalCount):
        self._TotalCount = TotalCount


    def _deserialize(self, params):
        if params.get("List") is not None:
            self._List = []
            for item in params.get("List"):
                obj = VideoDownloadTask()
                obj._deserialize(item)
                self._List.append(obj)
        self._TotalCount = params.get("TotalCount")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ListVideoDownloadTaskRequest(AbstractModel):
    r"""ListVideoDownloadTask请求参数结构体

    """

    def __init__(self):
        r"""
        :param _DeviceName: 设备名称，用于模糊搜索
        :type DeviceName: str
        :param _ChannelName: 通道名称，用于模糊搜索
        :type ChannelName: str
        :param _Status: 任务状态（0：准备中，1：执行中，2：已完成，3：失败）
        :type Status: int
        :param _SortRule: 排序规则（仅支持 StartTime，倒序为-StartTime）
        :type SortRule: str
        :param _WithPreviewUrl: 响应是否携带预览地址(0:不携带；1:携带)
        :type WithPreviewUrl: int
        :param _PageNumber: 分页页数
        :type PageNumber: int
        :param _PageSize: 分页大小
        :type PageSize: int
        :param _DownloadTaskId: 下载任务 ID
        :type DownloadTaskId: str
        :param _UrlExpires: 下载地址过期时间，单位秒，最大为 1 天， 86400秒
        :type UrlExpires: int
        :param _Date: 任务日期，默认当天
        :type Date: str
        """
        self._DeviceName = None
        self._ChannelName = None
        self._Status = None
        self._SortRule = None
        self._WithPreviewUrl = None
        self._PageNumber = None
        self._PageSize = None
        self._DownloadTaskId = None
        self._UrlExpires = None
        self._Date = None

    @property
    def DeviceName(self):
        r"""设备名称，用于模糊搜索
        :rtype: str
        """
        return self._DeviceName

    @DeviceName.setter
    def DeviceName(self, DeviceName):
        self._DeviceName = DeviceName

    @property
    def ChannelName(self):
        r"""通道名称，用于模糊搜索
        :rtype: str
        """
        return self._ChannelName

    @ChannelName.setter
    def ChannelName(self, ChannelName):
        self._ChannelName = ChannelName

    @property
    def Status(self):
        r"""任务状态（0：准备中，1：执行中，2：已完成，3：失败）
        :rtype: int
        """
        return self._Status

    @Status.setter
    def Status(self, Status):
        self._Status = Status

    @property
    def SortRule(self):
        r"""排序规则（仅支持 StartTime，倒序为-StartTime）
        :rtype: str
        """
        return self._SortRule

    @SortRule.setter
    def SortRule(self, SortRule):
        self._SortRule = SortRule

    @property
    def WithPreviewUrl(self):
        r"""响应是否携带预览地址(0:不携带；1:携带)
        :rtype: int
        """
        return self._WithPreviewUrl

    @WithPreviewUrl.setter
    def WithPreviewUrl(self, WithPreviewUrl):
        self._WithPreviewUrl = WithPreviewUrl

    @property
    def PageNumber(self):
        r"""分页页数
        :rtype: int
        """
        return self._PageNumber

    @PageNumber.setter
    def PageNumber(self, PageNumber):
        self._PageNumber = PageNumber

    @property
    def PageSize(self):
        r"""分页大小
        :rtype: int
        """
        return self._PageSize

    @PageSize.setter
    def PageSize(self, PageSize):
        self._PageSize = PageSize

    @property
    def DownloadTaskId(self):
        r"""下载任务 ID
        :rtype: str
        """
        return self._DownloadTaskId

    @DownloadTaskId.setter
    def DownloadTaskId(self, DownloadTaskId):
        self._DownloadTaskId = DownloadTaskId

    @property
    def UrlExpires(self):
        r"""下载地址过期时间，单位秒，最大为 1 天， 86400秒
        :rtype: int
        """
        return self._UrlExpires

    @UrlExpires.setter
    def UrlExpires(self, UrlExpires):
        self._UrlExpires = UrlExpires

    @property
    def Date(self):
        r"""任务日期，默认当天
        :rtype: str
        """
        return self._Date

    @Date.setter
    def Date(self, Date):
        self._Date = Date


    def _deserialize(self, params):
        self._DeviceName = params.get("DeviceName")
        self._ChannelName = params.get("ChannelName")
        self._Status = params.get("Status")
        self._SortRule = params.get("SortRule")
        self._WithPreviewUrl = params.get("WithPreviewUrl")
        self._PageNumber = params.get("PageNumber")
        self._PageSize = params.get("PageSize")
        self._DownloadTaskId = params.get("DownloadTaskId")
        self._UrlExpires = params.get("UrlExpires")
        self._Date = params.get("Date")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ListVideoDownloadTaskResponse(AbstractModel):
    r"""ListVideoDownloadTask返回参数结构体

    """

    def __init__(self):
        r"""
        :param _Data: 本地录像下载任务列表
        :type Data: :class:`tencentcloud.iss.v20230517.models.ListVideoDownloadTaskData`
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._Data = None
        self._RequestId = None

    @property
    def Data(self):
        r"""本地录像下载任务列表
        :rtype: :class:`tencentcloud.iss.v20230517.models.ListVideoDownloadTaskData`
        """
        return self._Data

    @Data.setter
    def Data(self, Data):
        self._Data = Data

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
        if params.get("Data") is not None:
            self._Data = ListVideoDownloadTaskData()
            self._Data._deserialize(params.get("Data"))
        self._RequestId = params.get("RequestId")


class ListVideoSnapshotResultData(AbstractModel):
    r"""截图结果列表信息

    """

    def __init__(self):
        r"""
        :param _List: <p>截图信息列表</p>
        :type List: list of VideoSnapshotInfo
        :param _TotalCount: <p>总数</p>
        :type TotalCount: int
        :param _PageNumber: <p>页码</p>
        :type PageNumber: int
        :param _PageSize: <p>每页数目</p>
        :type PageSize: int
        """
        self._List = None
        self._TotalCount = None
        self._PageNumber = None
        self._PageSize = None

    @property
    def List(self):
        r"""<p>截图信息列表</p>
        :rtype: list of VideoSnapshotInfo
        """
        return self._List

    @List.setter
    def List(self, List):
        self._List = List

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
    def PageNumber(self):
        r"""<p>页码</p>
        :rtype: int
        """
        return self._PageNumber

    @PageNumber.setter
    def PageNumber(self, PageNumber):
        self._PageNumber = PageNumber

    @property
    def PageSize(self):
        r"""<p>每页数目</p>
        :rtype: int
        """
        return self._PageSize

    @PageSize.setter
    def PageSize(self, PageSize):
        self._PageSize = PageSize


    def _deserialize(self, params):
        if params.get("List") is not None:
            self._List = []
            for item in params.get("List"):
                obj = VideoSnapshotInfo()
                obj._deserialize(item)
                self._List.append(obj)
        self._TotalCount = params.get("TotalCount")
        self._PageNumber = params.get("PageNumber")
        self._PageSize = params.get("PageSize")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ListVideoSnapshotResultRequest(AbstractModel):
    r"""ListVideoSnapshotResult请求参数结构体

    """

    def __init__(self):
        r"""
        :param _BeginTime: <p>开始时间</p><p>单位：秒</p>
        :type BeginTime: int
        :param _EndTime: <p>结束时间</p><p>单位：秒</p>
        :type EndTime: int
        :param _ConfigId: <p>截图配置Id</p>
        :type ConfigId: str
        :param _ChannelId: <p>通道Id</p>
        :type ChannelId: str
        :param _Type: <p>截图类型</p><p>枚举值：</p><ul><li>1： 实时截帧</li><li>2： 低频截帧</li></ul>
        :type Type: int
        :param _ImageUrlExpires: <p>图片URL有效期，单位：秒</p><p>取值范围：[60, 86400]</p><p>默认值：600</p>
        :type ImageUrlExpires: int
        :param _PageNumber: <p>页码</p><p>默认值：1</p>
        :type PageNumber: int
        :param _PageSize: <p>每页数目</p><p>取值范围：[1, 200]</p><p>默认值：20</p>
        :type PageSize: int
        """
        self._BeginTime = None
        self._EndTime = None
        self._ConfigId = None
        self._ChannelId = None
        self._Type = None
        self._ImageUrlExpires = None
        self._PageNumber = None
        self._PageSize = None

    @property
    def BeginTime(self):
        r"""<p>开始时间</p><p>单位：秒</p>
        :rtype: int
        """
        return self._BeginTime

    @BeginTime.setter
    def BeginTime(self, BeginTime):
        self._BeginTime = BeginTime

    @property
    def EndTime(self):
        r"""<p>结束时间</p><p>单位：秒</p>
        :rtype: int
        """
        return self._EndTime

    @EndTime.setter
    def EndTime(self, EndTime):
        self._EndTime = EndTime

    @property
    def ConfigId(self):
        r"""<p>截图配置Id</p>
        :rtype: str
        """
        return self._ConfigId

    @ConfigId.setter
    def ConfigId(self, ConfigId):
        self._ConfigId = ConfigId

    @property
    def ChannelId(self):
        r"""<p>通道Id</p>
        :rtype: str
        """
        return self._ChannelId

    @ChannelId.setter
    def ChannelId(self, ChannelId):
        self._ChannelId = ChannelId

    @property
    def Type(self):
        r"""<p>截图类型</p><p>枚举值：</p><ul><li>1： 实时截帧</li><li>2： 低频截帧</li></ul>
        :rtype: int
        """
        return self._Type

    @Type.setter
    def Type(self, Type):
        self._Type = Type

    @property
    def ImageUrlExpires(self):
        r"""<p>图片URL有效期，单位：秒</p><p>取值范围：[60, 86400]</p><p>默认值：600</p>
        :rtype: int
        """
        return self._ImageUrlExpires

    @ImageUrlExpires.setter
    def ImageUrlExpires(self, ImageUrlExpires):
        self._ImageUrlExpires = ImageUrlExpires

    @property
    def PageNumber(self):
        r"""<p>页码</p><p>默认值：1</p>
        :rtype: int
        """
        return self._PageNumber

    @PageNumber.setter
    def PageNumber(self, PageNumber):
        self._PageNumber = PageNumber

    @property
    def PageSize(self):
        r"""<p>每页数目</p><p>取值范围：[1, 200]</p><p>默认值：20</p>
        :rtype: int
        """
        return self._PageSize

    @PageSize.setter
    def PageSize(self, PageSize):
        self._PageSize = PageSize


    def _deserialize(self, params):
        self._BeginTime = params.get("BeginTime")
        self._EndTime = params.get("EndTime")
        self._ConfigId = params.get("ConfigId")
        self._ChannelId = params.get("ChannelId")
        self._Type = params.get("Type")
        self._ImageUrlExpires = params.get("ImageUrlExpires")
        self._PageNumber = params.get("PageNumber")
        self._PageSize = params.get("PageSize")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ListVideoSnapshotResultResponse(AbstractModel):
    r"""ListVideoSnapshotResult返回参数结构体

    """

    def __init__(self):
        r"""
        :param _Data: <p>截图结果列表</p>
        :type Data: :class:`tencentcloud.iss.v20230517.models.ListVideoSnapshotResultData`
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._Data = None
        self._RequestId = None

    @property
    def Data(self):
        r"""<p>截图结果列表</p>
        :rtype: :class:`tencentcloud.iss.v20230517.models.ListVideoSnapshotResultData`
        """
        return self._Data

    @Data.setter
    def Data(self, Data):
        self._Data = Data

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
        if params.get("Data") is not None:
            self._Data = ListVideoSnapshotResultData()
            self._Data._deserialize(params.get("Data"))
        self._RequestId = params.get("RequestId")


class ListVideoSnapshotTemplateData(AbstractModel):
    r"""获取截图模板详情列表

    """

    def __init__(self):
        r"""
        :param _TotalCount: <p>总数</p>
        :type TotalCount: int
        :param _Sort: <p>排序参数</p>
        :type Sort: str
        :param _Order: <p>排序顺序</p>
        :type Order: str
        :param _PageNumber: <p>页码</p>
        :type PageNumber: int
        :param _PageSize: <p>每页数目</p>
        :type PageSize: int
        :param _List: <p>截图模板列表</p>
        :type List: list of VideoSnapshotTemplateInfo
        """
        self._TotalCount = None
        self._Sort = None
        self._Order = None
        self._PageNumber = None
        self._PageSize = None
        self._List = None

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
    def Sort(self):
        r"""<p>排序参数</p>
        :rtype: str
        """
        return self._Sort

    @Sort.setter
    def Sort(self, Sort):
        self._Sort = Sort

    @property
    def Order(self):
        r"""<p>排序顺序</p>
        :rtype: str
        """
        return self._Order

    @Order.setter
    def Order(self, Order):
        self._Order = Order

    @property
    def PageNumber(self):
        r"""<p>页码</p>
        :rtype: int
        """
        return self._PageNumber

    @PageNumber.setter
    def PageNumber(self, PageNumber):
        self._PageNumber = PageNumber

    @property
    def PageSize(self):
        r"""<p>每页数目</p>
        :rtype: int
        """
        return self._PageSize

    @PageSize.setter
    def PageSize(self, PageSize):
        self._PageSize = PageSize

    @property
    def List(self):
        r"""<p>截图模板列表</p>
        :rtype: list of VideoSnapshotTemplateInfo
        """
        return self._List

    @List.setter
    def List(self, List):
        self._List = List


    def _deserialize(self, params):
        self._TotalCount = params.get("TotalCount")
        self._Sort = params.get("Sort")
        self._Order = params.get("Order")
        self._PageNumber = params.get("PageNumber")
        self._PageSize = params.get("PageSize")
        if params.get("List") is not None:
            self._List = []
            for item in params.get("List"):
                obj = VideoSnapshotTemplateInfo()
                obj._deserialize(item)
                self._List.append(obj)
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ListVideoSnapshotTemplateRequest(AbstractModel):
    r"""ListVideoSnapshotTemplate请求参数结构体

    """

    def __init__(self):
        r"""
        :param _Name: <p>模板名称</p>
        :type Name: str
        :param _Type: <p>截图类型</p><p>枚举值：</p><ul><li>1： 实时截帧</li><li>2： 低频截帧</li></ul>
        :type Type: int
        :param _Sort: <p>排序参数</p><p>默认值：update_time</p>
        :type Sort: str
        :param _Order: <p>排序顺序</p><p>枚举值：</p><ul><li>desc： 降序</li><li>asc： 生序</li></ul><p>默认值：desc</p>
        :type Order: str
        :param _PageNumber: <p>页码</p><p>默认值：1</p>
        :type PageNumber: int
        :param _PageSize: <p>每页数目</p><p>默认值：20</p>
        :type PageSize: int
        """
        self._Name = None
        self._Type = None
        self._Sort = None
        self._Order = None
        self._PageNumber = None
        self._PageSize = None

    @property
    def Name(self):
        r"""<p>模板名称</p>
        :rtype: str
        """
        return self._Name

    @Name.setter
    def Name(self, Name):
        self._Name = Name

    @property
    def Type(self):
        r"""<p>截图类型</p><p>枚举值：</p><ul><li>1： 实时截帧</li><li>2： 低频截帧</li></ul>
        :rtype: int
        """
        return self._Type

    @Type.setter
    def Type(self, Type):
        self._Type = Type

    @property
    def Sort(self):
        r"""<p>排序参数</p><p>默认值：update_time</p>
        :rtype: str
        """
        return self._Sort

    @Sort.setter
    def Sort(self, Sort):
        self._Sort = Sort

    @property
    def Order(self):
        r"""<p>排序顺序</p><p>枚举值：</p><ul><li>desc： 降序</li><li>asc： 生序</li></ul><p>默认值：desc</p>
        :rtype: str
        """
        return self._Order

    @Order.setter
    def Order(self, Order):
        self._Order = Order

    @property
    def PageNumber(self):
        r"""<p>页码</p><p>默认值：1</p>
        :rtype: int
        """
        return self._PageNumber

    @PageNumber.setter
    def PageNumber(self, PageNumber):
        self._PageNumber = PageNumber

    @property
    def PageSize(self):
        r"""<p>每页数目</p><p>默认值：20</p>
        :rtype: int
        """
        return self._PageSize

    @PageSize.setter
    def PageSize(self, PageSize):
        self._PageSize = PageSize


    def _deserialize(self, params):
        self._Name = params.get("Name")
        self._Type = params.get("Type")
        self._Sort = params.get("Sort")
        self._Order = params.get("Order")
        self._PageNumber = params.get("PageNumber")
        self._PageSize = params.get("PageSize")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ListVideoSnapshotTemplateResponse(AbstractModel):
    r"""ListVideoSnapshotTemplate返回参数结构体

    """

    def __init__(self):
        r"""
        :param _Data: <p>截图模板结果列表</p>
        :type Data: :class:`tencentcloud.iss.v20230517.models.ListVideoSnapshotTemplateData`
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._Data = None
        self._RequestId = None

    @property
    def Data(self):
        r"""<p>截图模板结果列表</p>
        :rtype: :class:`tencentcloud.iss.v20230517.models.ListVideoSnapshotTemplateData`
        """
        return self._Data

    @Data.setter
    def Data(self, Data):
        self._Data = Data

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
        if params.get("Data") is not None:
            self._Data = ListVideoSnapshotTemplateData()
            self._Data._deserialize(params.get("Data"))
        self._RequestId = params.get("RequestId")


class ModifyVLPlanRequest(AbstractModel):
    r"""ModifyVLPlan请求参数结构体

    """

    def __init__(self):
        r"""
        :param _VLPlanId: <p>计划 ID</p>
        :type VLPlanId: str
        :param _Name: <p>新计划名称</p>
        :type Name: str
        :param _Describe: <p>新计划描述</p>
        :type Describe: str
        :param _VLTemplateId: <p>新关联视觉理解模板 ID</p>
        :type VLTemplateId: str
        :param _FileExpires: <p>新存储天数，范围 [7, 1080]，0 表示不修改</p>
        :type FileExpires: int
        :param _Callback: <p>新回调配置</p>
        :type Callback: :class:`tencentcloud.iss.v20230517.models.CallbackURL`
        """
        self._VLPlanId = None
        self._Name = None
        self._Describe = None
        self._VLTemplateId = None
        self._FileExpires = None
        self._Callback = None

    @property
    def VLPlanId(self):
        r"""<p>计划 ID</p>
        :rtype: str
        """
        return self._VLPlanId

    @VLPlanId.setter
    def VLPlanId(self, VLPlanId):
        self._VLPlanId = VLPlanId

    @property
    def Name(self):
        r"""<p>新计划名称</p>
        :rtype: str
        """
        return self._Name

    @Name.setter
    def Name(self, Name):
        self._Name = Name

    @property
    def Describe(self):
        r"""<p>新计划描述</p>
        :rtype: str
        """
        return self._Describe

    @Describe.setter
    def Describe(self, Describe):
        self._Describe = Describe

    @property
    def VLTemplateId(self):
        r"""<p>新关联视觉理解模板 ID</p>
        :rtype: str
        """
        return self._VLTemplateId

    @VLTemplateId.setter
    def VLTemplateId(self, VLTemplateId):
        self._VLTemplateId = VLTemplateId

    @property
    def FileExpires(self):
        r"""<p>新存储天数，范围 [7, 1080]，0 表示不修改</p>
        :rtype: int
        """
        return self._FileExpires

    @FileExpires.setter
    def FileExpires(self, FileExpires):
        self._FileExpires = FileExpires

    @property
    def Callback(self):
        r"""<p>新回调配置</p>
        :rtype: :class:`tencentcloud.iss.v20230517.models.CallbackURL`
        """
        return self._Callback

    @Callback.setter
    def Callback(self, Callback):
        self._Callback = Callback


    def _deserialize(self, params):
        self._VLPlanId = params.get("VLPlanId")
        self._Name = params.get("Name")
        self._Describe = params.get("Describe")
        self._VLTemplateId = params.get("VLTemplateId")
        self._FileExpires = params.get("FileExpires")
        if params.get("Callback") is not None:
            self._Callback = CallbackURL()
            self._Callback._deserialize(params.get("Callback"))
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ModifyVLPlanResponse(AbstractModel):
    r"""ModifyVLPlan返回参数结构体

    """

    def __init__(self):
        r"""
        :param _Data: <p>视觉理解计划信息</p>
        :type Data: :class:`tencentcloud.iss.v20230517.models.VLPlanInfo`
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._Data = None
        self._RequestId = None

    @property
    def Data(self):
        r"""<p>视觉理解计划信息</p>
        :rtype: :class:`tencentcloud.iss.v20230517.models.VLPlanInfo`
        """
        return self._Data

    @Data.setter
    def Data(self, Data):
        self._Data = Data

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
        if params.get("Data") is not None:
            self._Data = VLPlanInfo()
            self._Data._deserialize(params.get("Data"))
        self._RequestId = params.get("RequestId")


class ModifyVideoSnapshotConfigRequest(AbstractModel):
    r"""ModifyVideoSnapshotConfig请求参数结构体

    """

    def __init__(self):
        r"""
        :param _ConfigId: <p>截图配置Id</p>
        :type ConfigId: str
        :param _Name: <p>截图配置名称</p><p>入参限制：中文、英文、数字、“-”、“_” 长度不超过128个字符</p>
        :type Name: str
        :param _TemplateId: <p>截图模板Id</p>
        :type TemplateId: str
        :param _FileExpires: <p>图片文件的热存储天数</p><p>枚举值：</p><ul><li>7： 7天</li><li>15： 15天</li><li>30： 30天</li><li>60： 60天</li><li>90： 90天</li><li>180： 180天</li><li>270： 270天</li><li>360： 360天</li><li>540： 540天</li><li>720： 720天</li><li>900： 900天</li><li>1080： 1080天</li></ul>
        :type FileExpires: int
        :param _Callback: <p>回调配置</p>
        :type Callback: :class:`tencentcloud.iss.v20230517.models.CallbackURL`
        """
        self._ConfigId = None
        self._Name = None
        self._TemplateId = None
        self._FileExpires = None
        self._Callback = None

    @property
    def ConfigId(self):
        r"""<p>截图配置Id</p>
        :rtype: str
        """
        return self._ConfigId

    @ConfigId.setter
    def ConfigId(self, ConfigId):
        self._ConfigId = ConfigId

    @property
    def Name(self):
        r"""<p>截图配置名称</p><p>入参限制：中文、英文、数字、“-”、“_” 长度不超过128个字符</p>
        :rtype: str
        """
        return self._Name

    @Name.setter
    def Name(self, Name):
        self._Name = Name

    @property
    def TemplateId(self):
        r"""<p>截图模板Id</p>
        :rtype: str
        """
        return self._TemplateId

    @TemplateId.setter
    def TemplateId(self, TemplateId):
        self._TemplateId = TemplateId

    @property
    def FileExpires(self):
        r"""<p>图片文件的热存储天数</p><p>枚举值：</p><ul><li>7： 7天</li><li>15： 15天</li><li>30： 30天</li><li>60： 60天</li><li>90： 90天</li><li>180： 180天</li><li>270： 270天</li><li>360： 360天</li><li>540： 540天</li><li>720： 720天</li><li>900： 900天</li><li>1080： 1080天</li></ul>
        :rtype: int
        """
        return self._FileExpires

    @FileExpires.setter
    def FileExpires(self, FileExpires):
        self._FileExpires = FileExpires

    @property
    def Callback(self):
        r"""<p>回调配置</p>
        :rtype: :class:`tencentcloud.iss.v20230517.models.CallbackURL`
        """
        return self._Callback

    @Callback.setter
    def Callback(self, Callback):
        self._Callback = Callback


    def _deserialize(self, params):
        self._ConfigId = params.get("ConfigId")
        self._Name = params.get("Name")
        self._TemplateId = params.get("TemplateId")
        self._FileExpires = params.get("FileExpires")
        if params.get("Callback") is not None:
            self._Callback = CallbackURL()
            self._Callback._deserialize(params.get("Callback"))
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ModifyVideoSnapshotConfigResponse(AbstractModel):
    r"""ModifyVideoSnapshotConfig返回参数结构体

    """

    def __init__(self):
        r"""
        :param _Data: <p>截图配置信息</p>
        :type Data: :class:`tencentcloud.iss.v20230517.models.VideoSnapshotConfigInfo`
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._Data = None
        self._RequestId = None

    @property
    def Data(self):
        r"""<p>截图配置信息</p>
        :rtype: :class:`tencentcloud.iss.v20230517.models.VideoSnapshotConfigInfo`
        """
        return self._Data

    @Data.setter
    def Data(self, Data):
        self._Data = Data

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
        if params.get("Data") is not None:
            self._Data = VideoSnapshotConfigInfo()
            self._Data._deserialize(params.get("Data"))
        self._RequestId = params.get("RequestId")


class MultiSnapshotMode(AbstractModel):
    r"""多张截图模式

    """

    def __init__(self):
        r"""
        :param _Enable: <p>是否启用多张模式</p><p>false时为单张模式，忽略Interval、Total参数</p><p>默认值：false</p>
        :type Enable: bool
        :param _Interval: <p>截帧间隔</p><p>取值范围：[10, 600]</p><p>单位：秒</p>
        :type Interval: int
        :param _Total: <p>截帧张数</p><p>取值范围：[1, 10]</p>
        :type Total: int
        """
        self._Enable = None
        self._Interval = None
        self._Total = None

    @property
    def Enable(self):
        r"""<p>是否启用多张模式</p><p>false时为单张模式，忽略Interval、Total参数</p><p>默认值：false</p>
        :rtype: bool
        """
        return self._Enable

    @Enable.setter
    def Enable(self, Enable):
        self._Enable = Enable

    @property
    def Interval(self):
        r"""<p>截帧间隔</p><p>取值范围：[10, 600]</p><p>单位：秒</p>
        :rtype: int
        """
        return self._Interval

    @Interval.setter
    def Interval(self, Interval):
        self._Interval = Interval

    @property
    def Total(self):
        r"""<p>截帧张数</p><p>取值范围：[1, 10]</p>
        :rtype: int
        """
        return self._Total

    @Total.setter
    def Total(self, Total):
        self._Total = Total


    def _deserialize(self, params):
        self._Enable = params.get("Enable")
        self._Interval = params.get("Interval")
        self._Total = params.get("Total")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class MultiVideoSnapshotMode(AbstractModel):
    r"""多张模式参数

    """

    def __init__(self):
        r"""
        :param _Enable: <p>是否启用多张模式， false时，为单张模式，忽略Interval、Total参数</p><p>默认值：false</p>
        :type Enable: bool
        :param _Interval: <p>截帧间隔</p><p>取值范围：[10, 600]</p><p>单位：秒</p>
        :type Interval: int
        :param _Total: <p>截帧张数</p><p>取值范围：[1, 10]</p>
        :type Total: int
        """
        self._Enable = None
        self._Interval = None
        self._Total = None

    @property
    def Enable(self):
        r"""<p>是否启用多张模式， false时，为单张模式，忽略Interval、Total参数</p><p>默认值：false</p>
        :rtype: bool
        """
        return self._Enable

    @Enable.setter
    def Enable(self, Enable):
        self._Enable = Enable

    @property
    def Interval(self):
        r"""<p>截帧间隔</p><p>取值范围：[10, 600]</p><p>单位：秒</p>
        :rtype: int
        """
        return self._Interval

    @Interval.setter
    def Interval(self, Interval):
        self._Interval = Interval

    @property
    def Total(self):
        r"""<p>截帧张数</p><p>取值范围：[1, 10]</p>
        :rtype: int
        """
        return self._Total

    @Total.setter
    def Total(self, Total):
        self._Total = Total


    def _deserialize(self, params):
        self._Enable = params.get("Enable")
        self._Interval = params.get("Interval")
        self._Total = params.get("Total")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class OrganizationChannelInfo(AbstractModel):
    r"""组织目录下的通道信息

    """

    def __init__(self):
        r"""
        :param _DeviceId: 设备通道所属的设备ID
        :type DeviceId: str
        :param _DeviceName: 设备通道所属的设备名称
        :type DeviceName: str
        :param _ChannelId: 设备通道ID
        :type ChannelId: str
        :param _ChannelName: 设备通道名称
        :type ChannelName: str
        :param _InPlan: 该通道是否在上云计划中，如果是，则不能在添加到其他上云计划|true：在上云计划中，false：不在上云计划中
        :type InPlan: bool
        """
        self._DeviceId = None
        self._DeviceName = None
        self._ChannelId = None
        self._ChannelName = None
        self._InPlan = None

    @property
    def DeviceId(self):
        r"""设备通道所属的设备ID
        :rtype: str
        """
        return self._DeviceId

    @DeviceId.setter
    def DeviceId(self, DeviceId):
        self._DeviceId = DeviceId

    @property
    def DeviceName(self):
        r"""设备通道所属的设备名称
        :rtype: str
        """
        return self._DeviceName

    @DeviceName.setter
    def DeviceName(self, DeviceName):
        self._DeviceName = DeviceName

    @property
    def ChannelId(self):
        r"""设备通道ID
        :rtype: str
        """
        return self._ChannelId

    @ChannelId.setter
    def ChannelId(self, ChannelId):
        self._ChannelId = ChannelId

    @property
    def ChannelName(self):
        r"""设备通道名称
        :rtype: str
        """
        return self._ChannelName

    @ChannelName.setter
    def ChannelName(self, ChannelName):
        self._ChannelName = ChannelName

    @property
    def InPlan(self):
        r"""该通道是否在上云计划中，如果是，则不能在添加到其他上云计划|true：在上云计划中，false：不在上云计划中
        :rtype: bool
        """
        return self._InPlan

    @InPlan.setter
    def InPlan(self, InPlan):
        self._InPlan = InPlan


    def _deserialize(self, params):
        self._DeviceId = params.get("DeviceId")
        self._DeviceName = params.get("DeviceName")
        self._ChannelId = params.get("ChannelId")
        self._ChannelName = params.get("ChannelName")
        self._InPlan = params.get("InPlan")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class PlayRecordData(AbstractModel):
    r"""本地录像播放url数据结构

    """

    def __init__(self):
        r"""
        :param _Flv: <p>flv录像播放地址</p>
        :type Flv: str
        :param _FMp4: <p>fmp4录像播放地址</p>
        :type FMp4: str
        """
        self._Flv = None
        self._FMp4 = None

    @property
    def Flv(self):
        r"""<p>flv录像播放地址</p>
        :rtype: str
        """
        return self._Flv

    @Flv.setter
    def Flv(self, Flv):
        self._Flv = Flv

    @property
    def FMp4(self):
        r"""<p>fmp4录像播放地址</p>
        :rtype: str
        """
        return self._FMp4

    @FMp4.setter
    def FMp4(self, FMp4):
        self._FMp4 = FMp4


    def _deserialize(self, params):
        self._Flv = params.get("Flv")
        self._FMp4 = params.get("FMp4")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class PlayRecordRequest(AbstractModel):
    r"""PlayRecord请求参数结构体

    """

    def __init__(self):
        r"""
        :param _ChannelId: <p>通道 ID（从查询通道DescribeDeviceChannel接口中获取）</p>
        :type ChannelId: str
        :param _Start: <p>起始时间</p>
        :type Start: int
        :param _End: <p>结束时间</p>
        :type End: int
        :param _StreamType: <p>流类型（1:主码流；2:子码流（不可以和 Resolution 同时下发））</p>
        :type StreamType: int
        :param _Resolution: <p>分辨率（1:QCIF；2:CIF； 3:4CIF； 4:D1； 5:720P； 6:1080P/I； 自定义的19201080等等（需设备支持）（不可以和 StreamType 同时下发））</p>
        :type Resolution: str
        :param _IsInternal: <p>是否内网</p>
        :type IsInternal: bool
        """
        self._ChannelId = None
        self._Start = None
        self._End = None
        self._StreamType = None
        self._Resolution = None
        self._IsInternal = None

    @property
    def ChannelId(self):
        r"""<p>通道 ID（从查询通道DescribeDeviceChannel接口中获取）</p>
        :rtype: str
        """
        return self._ChannelId

    @ChannelId.setter
    def ChannelId(self, ChannelId):
        self._ChannelId = ChannelId

    @property
    def Start(self):
        r"""<p>起始时间</p>
        :rtype: int
        """
        return self._Start

    @Start.setter
    def Start(self, Start):
        self._Start = Start

    @property
    def End(self):
        r"""<p>结束时间</p>
        :rtype: int
        """
        return self._End

    @End.setter
    def End(self, End):
        self._End = End

    @property
    def StreamType(self):
        r"""<p>流类型（1:主码流；2:子码流（不可以和 Resolution 同时下发））</p>
        :rtype: int
        """
        return self._StreamType

    @StreamType.setter
    def StreamType(self, StreamType):
        self._StreamType = StreamType

    @property
    def Resolution(self):
        r"""<p>分辨率（1:QCIF；2:CIF； 3:4CIF； 4:D1； 5:720P； 6:1080P/I； 自定义的19201080等等（需设备支持）（不可以和 StreamType 同时下发））</p>
        :rtype: str
        """
        return self._Resolution

    @Resolution.setter
    def Resolution(self, Resolution):
        self._Resolution = Resolution

    @property
    def IsInternal(self):
        r"""<p>是否内网</p>
        :rtype: bool
        """
        return self._IsInternal

    @IsInternal.setter
    def IsInternal(self, IsInternal):
        self._IsInternal = IsInternal


    def _deserialize(self, params):
        self._ChannelId = params.get("ChannelId")
        self._Start = params.get("Start")
        self._End = params.get("End")
        self._StreamType = params.get("StreamType")
        self._Resolution = params.get("Resolution")
        self._IsInternal = params.get("IsInternal")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class PlayRecordResponse(AbstractModel):
    r"""PlayRecord返回参数结构体

    """

    def __init__(self):
        r"""
        :param _Data: <p>返回结果</p>
        :type Data: :class:`tencentcloud.iss.v20230517.models.PlayRecordData`
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._Data = None
        self._RequestId = None

    @property
    def Data(self):
        r"""<p>返回结果</p>
        :rtype: :class:`tencentcloud.iss.v20230517.models.PlayRecordData`
        """
        return self._Data

    @Data.setter
    def Data(self, Data):
        self._Data = Data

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
        if params.get("Data") is not None:
            self._Data = PlayRecordData()
            self._Data._deserialize(params.get("Data"))
        self._RequestId = params.get("RequestId")


class QueryForbidPlayChannelListRequest(AbstractModel):
    r"""QueryForbidPlayChannelList请求参数结构体

    """

    def __init__(self):
        r"""
        :param _UserId: 子用户uin，也可以是主用户的uin
        :type UserId: str
        :param _PageSize: 每页最大数量，最大为200，超过按照200返回
        :type PageSize: int
        :param _PageNumber: 第几页
        :type PageNumber: int
        """
        self._UserId = None
        self._PageSize = None
        self._PageNumber = None

    @property
    def UserId(self):
        r"""子用户uin，也可以是主用户的uin
        :rtype: str
        """
        return self._UserId

    @UserId.setter
    def UserId(self, UserId):
        self._UserId = UserId

    @property
    def PageSize(self):
        r"""每页最大数量，最大为200，超过按照200返回
        :rtype: int
        """
        return self._PageSize

    @PageSize.setter
    def PageSize(self, PageSize):
        self._PageSize = PageSize

    @property
    def PageNumber(self):
        r"""第几页
        :rtype: int
        """
        return self._PageNumber

    @PageNumber.setter
    def PageNumber(self, PageNumber):
        self._PageNumber = PageNumber


    def _deserialize(self, params):
        self._UserId = params.get("UserId")
        self._PageSize = params.get("PageSize")
        self._PageNumber = params.get("PageNumber")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class QueryForbidPlayChannelListResponse(AbstractModel):
    r"""QueryForbidPlayChannelList返回参数结构体

    """

    def __init__(self):
        r"""
        :param _Data: 返回结果
        :type Data: :class:`tencentcloud.iss.v20230517.models.ListForbidplayChannelsData`
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._Data = None
        self._RequestId = None

    @property
    def Data(self):
        r"""返回结果
        :rtype: :class:`tencentcloud.iss.v20230517.models.ListForbidplayChannelsData`
        """
        return self._Data

    @Data.setter
    def Data(self, Data):
        self._Data = Data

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
        if params.get("Data") is not None:
            self._Data = ListForbidplayChannelsData()
            self._Data._deserialize(params.get("Data"))
        self._RequestId = params.get("RequestId")


class RecordPlanBaseInfo(AbstractModel):
    r"""实时上云计划基础信息

    """

    def __init__(self):
        r"""
        :param _PlanId: 上云计划ID
        :type PlanId: str
        :param _PlanName: 上云计划名称
        :type PlanName: str
        :param _TemplateId: 上云模板ID
        :type TemplateId: str
        :param _Describe: 上云计划描述
        :type Describe: str
        :param _StreamType: 码流类型，default:设备默认码流类型，main:主码流，sub:子码流，其他根据设备能力集自定义
        :type StreamType: str
        :param _LifeCycle: 云文件生命周期
        :type LifeCycle: :class:`tencentcloud.iss.v20230517.models.LifeCycleData`
        :param _Status: 录像计划状态，1:正常使用中，0:删除中，无法使用
        :type Status: int
        :param _ChannelCount: 通道总数
        :type ChannelCount: int
        :param _RepairMode: 录像补录模式（0:不启用，1:启用）
        :type RepairMode: int
        """
        self._PlanId = None
        self._PlanName = None
        self._TemplateId = None
        self._Describe = None
        self._StreamType = None
        self._LifeCycle = None
        self._Status = None
        self._ChannelCount = None
        self._RepairMode = None

    @property
    def PlanId(self):
        r"""上云计划ID
        :rtype: str
        """
        return self._PlanId

    @PlanId.setter
    def PlanId(self, PlanId):
        self._PlanId = PlanId

    @property
    def PlanName(self):
        r"""上云计划名称
        :rtype: str
        """
        return self._PlanName

    @PlanName.setter
    def PlanName(self, PlanName):
        self._PlanName = PlanName

    @property
    def TemplateId(self):
        r"""上云模板ID
        :rtype: str
        """
        return self._TemplateId

    @TemplateId.setter
    def TemplateId(self, TemplateId):
        self._TemplateId = TemplateId

    @property
    def Describe(self):
        r"""上云计划描述
        :rtype: str
        """
        return self._Describe

    @Describe.setter
    def Describe(self, Describe):
        self._Describe = Describe

    @property
    def StreamType(self):
        r"""码流类型，default:设备默认码流类型，main:主码流，sub:子码流，其他根据设备能力集自定义
        :rtype: str
        """
        return self._StreamType

    @StreamType.setter
    def StreamType(self, StreamType):
        self._StreamType = StreamType

    @property
    def LifeCycle(self):
        r"""云文件生命周期
        :rtype: :class:`tencentcloud.iss.v20230517.models.LifeCycleData`
        """
        return self._LifeCycle

    @LifeCycle.setter
    def LifeCycle(self, LifeCycle):
        self._LifeCycle = LifeCycle

    @property
    def Status(self):
        r"""录像计划状态，1:正常使用中，0:删除中，无法使用
        :rtype: int
        """
        return self._Status

    @Status.setter
    def Status(self, Status):
        self._Status = Status

    @property
    def ChannelCount(self):
        r"""通道总数
        :rtype: int
        """
        return self._ChannelCount

    @ChannelCount.setter
    def ChannelCount(self, ChannelCount):
        self._ChannelCount = ChannelCount

    @property
    def RepairMode(self):
        r"""录像补录模式（0:不启用，1:启用）
        :rtype: int
        """
        return self._RepairMode

    @RepairMode.setter
    def RepairMode(self, RepairMode):
        self._RepairMode = RepairMode


    def _deserialize(self, params):
        self._PlanId = params.get("PlanId")
        self._PlanName = params.get("PlanName")
        self._TemplateId = params.get("TemplateId")
        self._Describe = params.get("Describe")
        self._StreamType = params.get("StreamType")
        if params.get("LifeCycle") is not None:
            self._LifeCycle = LifeCycleData()
            self._LifeCycle._deserialize(params.get("LifeCycle"))
        self._Status = params.get("Status")
        self._ChannelCount = params.get("ChannelCount")
        self._RepairMode = params.get("RepairMode")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class RecordPlanChannelInfo(AbstractModel):
    r"""计划下的设备通道信息

    """

    def __init__(self):
        r"""
        :param _DeviceId: 设备通道所属的设备ID
        :type DeviceId: str
        :param _DeviceName: 设备通道所属的设备名称
        :type DeviceName: str
        :param _ChannelId: 设备通道ID
        :type ChannelId: str
        :param _ChannelName: 设备通道名称
        :type ChannelName: str
        :param _OrganizationName: 所属组织名称
        :type OrganizationName: str
        :param _AccessProtocol: 通道所属设备的接入协议类型
        :type AccessProtocol: int
        """
        self._DeviceId = None
        self._DeviceName = None
        self._ChannelId = None
        self._ChannelName = None
        self._OrganizationName = None
        self._AccessProtocol = None

    @property
    def DeviceId(self):
        r"""设备通道所属的设备ID
        :rtype: str
        """
        return self._DeviceId

    @DeviceId.setter
    def DeviceId(self, DeviceId):
        self._DeviceId = DeviceId

    @property
    def DeviceName(self):
        r"""设备通道所属的设备名称
        :rtype: str
        """
        return self._DeviceName

    @DeviceName.setter
    def DeviceName(self, DeviceName):
        self._DeviceName = DeviceName

    @property
    def ChannelId(self):
        r"""设备通道ID
        :rtype: str
        """
        return self._ChannelId

    @ChannelId.setter
    def ChannelId(self, ChannelId):
        self._ChannelId = ChannelId

    @property
    def ChannelName(self):
        r"""设备通道名称
        :rtype: str
        """
        return self._ChannelName

    @ChannelName.setter
    def ChannelName(self, ChannelName):
        self._ChannelName = ChannelName

    @property
    def OrganizationName(self):
        r"""所属组织名称
        :rtype: str
        """
        return self._OrganizationName

    @OrganizationName.setter
    def OrganizationName(self, OrganizationName):
        self._OrganizationName = OrganizationName

    @property
    def AccessProtocol(self):
        r"""通道所属设备的接入协议类型
        :rtype: int
        """
        return self._AccessProtocol

    @AccessProtocol.setter
    def AccessProtocol(self, AccessProtocol):
        self._AccessProtocol = AccessProtocol


    def _deserialize(self, params):
        self._DeviceId = params.get("DeviceId")
        self._DeviceName = params.get("DeviceName")
        self._ChannelId = params.get("ChannelId")
        self._ChannelName = params.get("ChannelName")
        self._OrganizationName = params.get("OrganizationName")
        self._AccessProtocol = params.get("AccessProtocol")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class RecordPlanOptData(AbstractModel):
    r"""实时上云计划添加和修改的返回数据

    """

    def __init__(self):
        r"""
        :param _PlanId: 上云计划ID
        :type PlanId: str
        :param _PlanName: 上云计划名称
        :type PlanName: str
        :param _TemplateId: 上云模板ID
        :type TemplateId: str
        :param _Describe: 上云计划描述
        :type Describe: str
        :param _LifeCycle: 云文件生命周期
        :type LifeCycle: :class:`tencentcloud.iss.v20230517.models.LifeCycleData`
        :param _StreamType: 码流类型，default:设备默认码流类型，main:主码流，sub:子码流，其他根据设备能力集自定义
        :type StreamType: str
        :param _RepairMode: 录像补录模式（0:不启用，1:启用）
        :type RepairMode: int
        """
        self._PlanId = None
        self._PlanName = None
        self._TemplateId = None
        self._Describe = None
        self._LifeCycle = None
        self._StreamType = None
        self._RepairMode = None

    @property
    def PlanId(self):
        r"""上云计划ID
        :rtype: str
        """
        return self._PlanId

    @PlanId.setter
    def PlanId(self, PlanId):
        self._PlanId = PlanId

    @property
    def PlanName(self):
        r"""上云计划名称
        :rtype: str
        """
        return self._PlanName

    @PlanName.setter
    def PlanName(self, PlanName):
        self._PlanName = PlanName

    @property
    def TemplateId(self):
        r"""上云模板ID
        :rtype: str
        """
        return self._TemplateId

    @TemplateId.setter
    def TemplateId(self, TemplateId):
        self._TemplateId = TemplateId

    @property
    def Describe(self):
        r"""上云计划描述
        :rtype: str
        """
        return self._Describe

    @Describe.setter
    def Describe(self, Describe):
        self._Describe = Describe

    @property
    def LifeCycle(self):
        r"""云文件生命周期
        :rtype: :class:`tencentcloud.iss.v20230517.models.LifeCycleData`
        """
        return self._LifeCycle

    @LifeCycle.setter
    def LifeCycle(self, LifeCycle):
        self._LifeCycle = LifeCycle

    @property
    def StreamType(self):
        r"""码流类型，default:设备默认码流类型，main:主码流，sub:子码流，其他根据设备能力集自定义
        :rtype: str
        """
        return self._StreamType

    @StreamType.setter
    def StreamType(self, StreamType):
        self._StreamType = StreamType

    @property
    def RepairMode(self):
        r"""录像补录模式（0:不启用，1:启用）
        :rtype: int
        """
        return self._RepairMode

    @RepairMode.setter
    def RepairMode(self, RepairMode):
        self._RepairMode = RepairMode


    def _deserialize(self, params):
        self._PlanId = params.get("PlanId")
        self._PlanName = params.get("PlanName")
        self._TemplateId = params.get("TemplateId")
        self._Describe = params.get("Describe")
        if params.get("LifeCycle") is not None:
            self._LifeCycle = LifeCycleData()
            self._LifeCycle._deserialize(params.get("LifeCycle"))
        self._StreamType = params.get("StreamType")
        self._RepairMode = params.get("RepairMode")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class RecordPlaybackUrl(AbstractModel):
    r"""云录像回放url

    """

    def __init__(self):
        r"""
        :param _Hls: <p>hls回放url</p>
        :type Hls: str
        :param _Flv: <p>flv播放地址</p>
        :type Flv: str
        """
        self._Hls = None
        self._Flv = None

    @property
    def Hls(self):
        r"""<p>hls回放url</p>
        :rtype: str
        """
        return self._Hls

    @Hls.setter
    def Hls(self, Hls):
        self._Hls = Hls

    @property
    def Flv(self):
        r"""<p>flv播放地址</p>
        :rtype: str
        """
        return self._Flv

    @Flv.setter
    def Flv(self, Flv):
        self._Flv = Flv


    def _deserialize(self, params):
        self._Hls = params.get("Hls")
        self._Flv = params.get("Flv")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class RecordRetrieveTaskChannelInfo(AbstractModel):
    r"""取回任务通道信息

    """

    def __init__(self):
        r"""
        :param _DeviceId: 设备通道所属的设备ID
        :type DeviceId: str
        :param _DeviceName: 设备通道所属的设备名称
        :type DeviceName: str
        :param _ChannelId: 设备通道ID
        :type ChannelId: str
        :param _ChannelName: 设备通道名称 
        :type ChannelName: str
        :param _Status: 任务状态，0:已取回，1:取回中，2:待取回, 3:无归档录像
        :type Status: int
        """
        self._DeviceId = None
        self._DeviceName = None
        self._ChannelId = None
        self._ChannelName = None
        self._Status = None

    @property
    def DeviceId(self):
        r"""设备通道所属的设备ID
        :rtype: str
        """
        return self._DeviceId

    @DeviceId.setter
    def DeviceId(self, DeviceId):
        self._DeviceId = DeviceId

    @property
    def DeviceName(self):
        r"""设备通道所属的设备名称
        :rtype: str
        """
        return self._DeviceName

    @DeviceName.setter
    def DeviceName(self, DeviceName):
        self._DeviceName = DeviceName

    @property
    def ChannelId(self):
        r"""设备通道ID
        :rtype: str
        """
        return self._ChannelId

    @ChannelId.setter
    def ChannelId(self, ChannelId):
        self._ChannelId = ChannelId

    @property
    def ChannelName(self):
        r"""设备通道名称 
        :rtype: str
        """
        return self._ChannelName

    @ChannelName.setter
    def ChannelName(self, ChannelName):
        self._ChannelName = ChannelName

    @property
    def Status(self):
        r"""任务状态，0:已取回，1:取回中，2:待取回, 3:无归档录像
        :rtype: int
        """
        return self._Status

    @Status.setter
    def Status(self, Status):
        self._Status = Status


    def _deserialize(self, params):
        self._DeviceId = params.get("DeviceId")
        self._DeviceName = params.get("DeviceName")
        self._ChannelId = params.get("ChannelId")
        self._ChannelName = params.get("ChannelName")
        self._Status = params.get("Status")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class RecordRetrieveTaskDetailsInfo(AbstractModel):
    r"""录像取回任务详情基础信息

    """

    def __init__(self):
        r"""
        :param _TaskId: 任务ID
        :type TaskId: str
        :param _TaskName: 任务名称
        :type TaskName: str
        :param _StartTime: 取回录像的开始时间 
        :type StartTime: int
        :param _EndTime: 取回录像的结束时间
        :type EndTime: int
        :param _Mode: 取回模式，1:极速模式，其他暂不支持
        :type Mode: int
        :param _Expiration: 副本有效期
        :type Expiration: int
        :param _Status: 任务状态， 0:已取回，1:取回中，2:待取回
        :type Status: int
        :param _Capacity: 取回容量，单位MB
        :type Capacity: int
        :param _Describe: 任务描述
        :type Describe: str
        :param _ChannelCount: 任务通道数量
        :type ChannelCount: int
        """
        self._TaskId = None
        self._TaskName = None
        self._StartTime = None
        self._EndTime = None
        self._Mode = None
        self._Expiration = None
        self._Status = None
        self._Capacity = None
        self._Describe = None
        self._ChannelCount = None

    @property
    def TaskId(self):
        r"""任务ID
        :rtype: str
        """
        return self._TaskId

    @TaskId.setter
    def TaskId(self, TaskId):
        self._TaskId = TaskId

    @property
    def TaskName(self):
        r"""任务名称
        :rtype: str
        """
        return self._TaskName

    @TaskName.setter
    def TaskName(self, TaskName):
        self._TaskName = TaskName

    @property
    def StartTime(self):
        r"""取回录像的开始时间 
        :rtype: int
        """
        return self._StartTime

    @StartTime.setter
    def StartTime(self, StartTime):
        self._StartTime = StartTime

    @property
    def EndTime(self):
        r"""取回录像的结束时间
        :rtype: int
        """
        return self._EndTime

    @EndTime.setter
    def EndTime(self, EndTime):
        self._EndTime = EndTime

    @property
    def Mode(self):
        r"""取回模式，1:极速模式，其他暂不支持
        :rtype: int
        """
        return self._Mode

    @Mode.setter
    def Mode(self, Mode):
        self._Mode = Mode

    @property
    def Expiration(self):
        r"""副本有效期
        :rtype: int
        """
        return self._Expiration

    @Expiration.setter
    def Expiration(self, Expiration):
        self._Expiration = Expiration

    @property
    def Status(self):
        r"""任务状态， 0:已取回，1:取回中，2:待取回
        :rtype: int
        """
        return self._Status

    @Status.setter
    def Status(self, Status):
        self._Status = Status

    @property
    def Capacity(self):
        r"""取回容量，单位MB
        :rtype: int
        """
        return self._Capacity

    @Capacity.setter
    def Capacity(self, Capacity):
        self._Capacity = Capacity

    @property
    def Describe(self):
        r"""任务描述
        :rtype: str
        """
        return self._Describe

    @Describe.setter
    def Describe(self, Describe):
        self._Describe = Describe

    @property
    def ChannelCount(self):
        r"""任务通道数量
        :rtype: int
        """
        return self._ChannelCount

    @ChannelCount.setter
    def ChannelCount(self, ChannelCount):
        self._ChannelCount = ChannelCount


    def _deserialize(self, params):
        self._TaskId = params.get("TaskId")
        self._TaskName = params.get("TaskName")
        self._StartTime = params.get("StartTime")
        self._EndTime = params.get("EndTime")
        self._Mode = params.get("Mode")
        self._Expiration = params.get("Expiration")
        self._Status = params.get("Status")
        self._Capacity = params.get("Capacity")
        self._Describe = params.get("Describe")
        self._ChannelCount = params.get("ChannelCount")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class RecordSliceInfo(AbstractModel):
    r"""录像切片信息

    """

    def __init__(self):
        r"""
        :param _PlanId: 计划ID
        :type PlanId: str
        :param _List: 录像切片开始和结束时间列表
        :type List: list of RecordTimeLine
        """
        self._PlanId = None
        self._List = None

    @property
    def PlanId(self):
        r"""计划ID
        :rtype: str
        """
        return self._PlanId

    @PlanId.setter
    def PlanId(self, PlanId):
        self._PlanId = PlanId

    @property
    def List(self):
        r"""录像切片开始和结束时间列表
        :rtype: list of RecordTimeLine
        """
        return self._List

    @List.setter
    def List(self, List):
        self._List = List


    def _deserialize(self, params):
        self._PlanId = params.get("PlanId")
        if params.get("List") is not None:
            self._List = []
            for item in params.get("List"):
                obj = RecordTimeLine()
                obj._deserialize(item)
                self._List.append(obj)
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class RecordTemplateInfo(AbstractModel):
    r"""实时上云模板信息数据

    """

    def __init__(self):
        r"""
        :param _TemplateId: 模板ID
        :type TemplateId: str
        :param _TemplateName: 模板名称
        :type TemplateName: str
        :param _TimeSections: 上云时间段，按周进行设置，支持一天设置多个时间段，每个时间段不小于10分钟
        :type TimeSections: list of RecordTemplateTimeSections
        """
        self._TemplateId = None
        self._TemplateName = None
        self._TimeSections = None

    @property
    def TemplateId(self):
        r"""模板ID
        :rtype: str
        """
        return self._TemplateId

    @TemplateId.setter
    def TemplateId(self, TemplateId):
        self._TemplateId = TemplateId

    @property
    def TemplateName(self):
        r"""模板名称
        :rtype: str
        """
        return self._TemplateName

    @TemplateName.setter
    def TemplateName(self, TemplateName):
        self._TemplateName = TemplateName

    @property
    def TimeSections(self):
        r"""上云时间段，按周进行设置，支持一天设置多个时间段，每个时间段不小于10分钟
        :rtype: list of RecordTemplateTimeSections
        """
        return self._TimeSections

    @TimeSections.setter
    def TimeSections(self, TimeSections):
        self._TimeSections = TimeSections


    def _deserialize(self, params):
        self._TemplateId = params.get("TemplateId")
        self._TemplateName = params.get("TemplateName")
        if params.get("TimeSections") is not None:
            self._TimeSections = []
            for item in params.get("TimeSections"):
                obj = RecordTemplateTimeSections()
                obj._deserialize(item)
                self._TimeSections.append(obj)
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class RecordTemplateTimeSections(AbstractModel):
    r"""上云模板的时间片段数据格式

    """

    def __init__(self):
        r"""
        :param _DayOfWeek: 周日期，取值范围1～7（对应周一～周日
        :type DayOfWeek: int
        :param _StartTime: 开始时间，格式：HH:MM:SS，范围：[00:00:00～23:59:59]
        :type StartTime: str
        :param _EndTime: 结束时间，格式：HH:MM:SS，范围：[00:00:00～23:59:59] 
        :type EndTime: str
        """
        self._DayOfWeek = None
        self._StartTime = None
        self._EndTime = None

    @property
    def DayOfWeek(self):
        r"""周日期，取值范围1～7（对应周一～周日
        :rtype: int
        """
        return self._DayOfWeek

    @DayOfWeek.setter
    def DayOfWeek(self, DayOfWeek):
        self._DayOfWeek = DayOfWeek

    @property
    def StartTime(self):
        r"""开始时间，格式：HH:MM:SS，范围：[00:00:00～23:59:59]
        :rtype: str
        """
        return self._StartTime

    @StartTime.setter
    def StartTime(self, StartTime):
        self._StartTime = StartTime

    @property
    def EndTime(self):
        r"""结束时间，格式：HH:MM:SS，范围：[00:00:00～23:59:59] 
        :rtype: str
        """
        return self._EndTime

    @EndTime.setter
    def EndTime(self, EndTime):
        self._EndTime = EndTime


    def _deserialize(self, params):
        self._DayOfWeek = params.get("DayOfWeek")
        self._StartTime = params.get("StartTime")
        self._EndTime = params.get("EndTime")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class RecordTimeLine(AbstractModel):
    r"""云录像时间片段

    """

    def __init__(self):
        r"""
        :param _Begin: <p>时间片段开始时间，UTC秒数，例如：1662114146</p>
        :type Begin: int
        :param _End: <p>时间片段结束时间，UTC秒数，例如：1662114146</p>
        :type End: int
        :param _HlsUrl: <p>对应时间片段的hls播放url</p>
        :type HlsUrl: str
        :param _FlvUrl: <p>对应时间片段的flv播放url</p>
        :type FlvUrl: str
        """
        self._Begin = None
        self._End = None
        self._HlsUrl = None
        self._FlvUrl = None

    @property
    def Begin(self):
        r"""<p>时间片段开始时间，UTC秒数，例如：1662114146</p>
        :rtype: int
        """
        return self._Begin

    @Begin.setter
    def Begin(self, Begin):
        self._Begin = Begin

    @property
    def End(self):
        r"""<p>时间片段结束时间，UTC秒数，例如：1662114146</p>
        :rtype: int
        """
        return self._End

    @End.setter
    def End(self, End):
        self._End = End

    @property
    def HlsUrl(self):
        r"""<p>对应时间片段的hls播放url</p>
        :rtype: str
        """
        return self._HlsUrl

    @HlsUrl.setter
    def HlsUrl(self, HlsUrl):
        self._HlsUrl = HlsUrl

    @property
    def FlvUrl(self):
        r"""<p>对应时间片段的flv播放url</p>
        :rtype: str
        """
        return self._FlvUrl

    @FlvUrl.setter
    def FlvUrl(self, FlvUrl):
        self._FlvUrl = FlvUrl


    def _deserialize(self, params):
        self._Begin = params.get("Begin")
        self._End = params.get("End")
        self._HlsUrl = params.get("HlsUrl")
        self._FlvUrl = params.get("FlvUrl")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class RefreshDeviceChannelRequest(AbstractModel):
    r"""RefreshDeviceChannel请求参数结构体

    """

    def __init__(self):
        r"""
        :param _DeviceId: 设备 ID（从获取设备列表ListDevices接口中获取）
        :type DeviceId: str
        """
        self._DeviceId = None

    @property
    def DeviceId(self):
        r"""设备 ID（从获取设备列表ListDevices接口中获取）
        :rtype: str
        """
        return self._DeviceId

    @DeviceId.setter
    def DeviceId(self, DeviceId):
        self._DeviceId = DeviceId


    def _deserialize(self, params):
        self._DeviceId = params.get("DeviceId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class RefreshDeviceChannelResponse(AbstractModel):
    r"""RefreshDeviceChannel返回参数结构体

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


class RemoteAddrInfo(AbstractModel):
    r"""设备地址返回结果

    """

    def __init__(self):
        r"""
        :param _DeviceId: 设备Id
        :type DeviceId: str
        :param _Addr: IP地址
        :type Addr: str
        """
        self._DeviceId = None
        self._Addr = None

    @property
    def DeviceId(self):
        r"""设备Id
        :rtype: str
        """
        return self._DeviceId

    @DeviceId.setter
    def DeviceId(self, DeviceId):
        self._DeviceId = DeviceId

    @property
    def Addr(self):
        r"""IP地址
        :rtype: str
        """
        return self._Addr

    @Addr.setter
    def Addr(self, Addr):
        self._Addr = Addr


    def _deserialize(self, params):
        self._DeviceId = params.get("DeviceId")
        self._Addr = params.get("Addr")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class SetForbidPlayChannelsRequest(AbstractModel):
    r"""SetForbidPlayChannels请求参数结构体

    """

    def __init__(self):
        r"""
        :param _Channels: 要禁播的通道参数，一次最多可以设置200个通道
        :type Channels: list of SetForbidplayChannelParam
        :param _UserId: 用户uin，可以是子用户的也可以是主用户的uin
        :type UserId: str
        """
        self._Channels = None
        self._UserId = None

    @property
    def Channels(self):
        r"""要禁播的通道参数，一次最多可以设置200个通道
        :rtype: list of SetForbidplayChannelParam
        """
        return self._Channels

    @Channels.setter
    def Channels(self, Channels):
        self._Channels = Channels

    @property
    def UserId(self):
        r"""用户uin，可以是子用户的也可以是主用户的uin
        :rtype: str
        """
        return self._UserId

    @UserId.setter
    def UserId(self, UserId):
        self._UserId = UserId


    def _deserialize(self, params):
        if params.get("Channels") is not None:
            self._Channels = []
            for item in params.get("Channels"):
                obj = SetForbidplayChannelParam()
                obj._deserialize(item)
                self._Channels.append(obj)
        self._UserId = params.get("UserId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class SetForbidPlayChannelsResponse(AbstractModel):
    r"""SetForbidPlayChannels返回参数结构体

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


class SetForbidplayChannelParam(AbstractModel):
    r"""设置通道禁止播流，有通道Id和使能enable字段

    """

    def __init__(self):
        r"""
        :param _ChannelId: 通道Id
        :type ChannelId: str
        :param _Enable: 是否禁止通道播流
        :type Enable: bool
        """
        self._ChannelId = None
        self._Enable = None

    @property
    def ChannelId(self):
        r"""通道Id
        :rtype: str
        """
        return self._ChannelId

    @ChannelId.setter
    def ChannelId(self, ChannelId):
        self._ChannelId = ChannelId

    @property
    def Enable(self):
        r"""是否禁止通道播流
        :rtype: bool
        """
        return self._Enable

    @Enable.setter
    def Enable(self, Enable):
        self._Enable = Enable


    def _deserialize(self, params):
        self._ChannelId = params.get("ChannelId")
        self._Enable = params.get("Enable")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class SipCarrierEndpoints(AbstractModel):
    r"""多运营商的国标服务器IP地址

    """

    def __init__(self):
        r"""
        :param _CT: <p>电信IP</p>
        :type CT: str
        :param _CU: <p>联通IP</p>
        :type CU: str
        :param _CMCC: <p>移动IP</p>
        :type CMCC: str
        :param _BGP: <p>腾讯网络IP</p>
        :type BGP: str
        :param _CAP: <p>中小运营商IP</p>
        :type CAP: str
        """
        self._CT = None
        self._CU = None
        self._CMCC = None
        self._BGP = None
        self._CAP = None

    @property
    def CT(self):
        r"""<p>电信IP</p>
        :rtype: str
        """
        return self._CT

    @CT.setter
    def CT(self, CT):
        self._CT = CT

    @property
    def CU(self):
        r"""<p>联通IP</p>
        :rtype: str
        """
        return self._CU

    @CU.setter
    def CU(self, CU):
        self._CU = CU

    @property
    def CMCC(self):
        r"""<p>移动IP</p>
        :rtype: str
        """
        return self._CMCC

    @CMCC.setter
    def CMCC(self, CMCC):
        self._CMCC = CMCC

    @property
    def BGP(self):
        r"""<p>腾讯网络IP</p>
        :rtype: str
        """
        return self._BGP

    @BGP.setter
    def BGP(self, BGP):
        self._BGP = BGP

    @property
    def CAP(self):
        r"""<p>中小运营商IP</p>
        :rtype: str
        """
        return self._CAP

    @CAP.setter
    def CAP(self, CAP):
        self._CAP = CAP


    def _deserialize(self, params):
        self._CT = params.get("CT")
        self._CU = params.get("CU")
        self._CMCC = params.get("CMCC")
        self._BGP = params.get("BGP")
        self._CAP = params.get("CAP")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class SubTaskData(AbstractModel):
    r"""子任务详情

    """

    def __init__(self):
        r"""
        :param _SubTaskId: 子任务ID
        :type SubTaskId: str
        :param _Status: 任务状态1:NEW,2:RUNNING,3:COMPLETED ,4:FAILED
        :type Status: int
        :param _FailReason: 任务失败原因
        :type FailReason: str
        :param _Progress: 任务进度
        :type Progress: float
        :param _Action: 操作类型
        :type Action: str
        :param _ActionZhDesc: 操作类型中文描述
        :type ActionZhDesc: str
        :param _ResourceId: 资源ID
        :type ResourceId: str
        :param _StartedAt: 启动任务时间
        :type StartedAt: str
        :param _CreatedAt: 创建任务时间
        :type CreatedAt: str
        :param _UpdatedAt: 更新任务时间
        :type UpdatedAt: str
        :param _Runtime: 任务运行时间，单位ms
        :type Runtime: int
        :param _DeviceId: 设备ID
        :type DeviceId: str
        :param _DeviceName: 设备名称
        :type DeviceName: str
        :param _ChannelId: 通道ID
        :type ChannelId: str
        :param _ChannelName: 通道名称
        :type ChannelName: str
        """
        self._SubTaskId = None
        self._Status = None
        self._FailReason = None
        self._Progress = None
        self._Action = None
        self._ActionZhDesc = None
        self._ResourceId = None
        self._StartedAt = None
        self._CreatedAt = None
        self._UpdatedAt = None
        self._Runtime = None
        self._DeviceId = None
        self._DeviceName = None
        self._ChannelId = None
        self._ChannelName = None

    @property
    def SubTaskId(self):
        r"""子任务ID
        :rtype: str
        """
        return self._SubTaskId

    @SubTaskId.setter
    def SubTaskId(self, SubTaskId):
        self._SubTaskId = SubTaskId

    @property
    def Status(self):
        r"""任务状态1:NEW,2:RUNNING,3:COMPLETED ,4:FAILED
        :rtype: int
        """
        return self._Status

    @Status.setter
    def Status(self, Status):
        self._Status = Status

    @property
    def FailReason(self):
        r"""任务失败原因
        :rtype: str
        """
        return self._FailReason

    @FailReason.setter
    def FailReason(self, FailReason):
        self._FailReason = FailReason

    @property
    def Progress(self):
        r"""任务进度
        :rtype: float
        """
        return self._Progress

    @Progress.setter
    def Progress(self, Progress):
        self._Progress = Progress

    @property
    def Action(self):
        r"""操作类型
        :rtype: str
        """
        return self._Action

    @Action.setter
    def Action(self, Action):
        self._Action = Action

    @property
    def ActionZhDesc(self):
        r"""操作类型中文描述
        :rtype: str
        """
        return self._ActionZhDesc

    @ActionZhDesc.setter
    def ActionZhDesc(self, ActionZhDesc):
        self._ActionZhDesc = ActionZhDesc

    @property
    def ResourceId(self):
        r"""资源ID
        :rtype: str
        """
        return self._ResourceId

    @ResourceId.setter
    def ResourceId(self, ResourceId):
        self._ResourceId = ResourceId

    @property
    def StartedAt(self):
        r"""启动任务时间
        :rtype: str
        """
        return self._StartedAt

    @StartedAt.setter
    def StartedAt(self, StartedAt):
        self._StartedAt = StartedAt

    @property
    def CreatedAt(self):
        r"""创建任务时间
        :rtype: str
        """
        return self._CreatedAt

    @CreatedAt.setter
    def CreatedAt(self, CreatedAt):
        self._CreatedAt = CreatedAt

    @property
    def UpdatedAt(self):
        r"""更新任务时间
        :rtype: str
        """
        return self._UpdatedAt

    @UpdatedAt.setter
    def UpdatedAt(self, UpdatedAt):
        self._UpdatedAt = UpdatedAt

    @property
    def Runtime(self):
        r"""任务运行时间，单位ms
        :rtype: int
        """
        return self._Runtime

    @Runtime.setter
    def Runtime(self, Runtime):
        self._Runtime = Runtime

    @property
    def DeviceId(self):
        r"""设备ID
        :rtype: str
        """
        return self._DeviceId

    @DeviceId.setter
    def DeviceId(self, DeviceId):
        self._DeviceId = DeviceId

    @property
    def DeviceName(self):
        r"""设备名称
        :rtype: str
        """
        return self._DeviceName

    @DeviceName.setter
    def DeviceName(self, DeviceName):
        self._DeviceName = DeviceName

    @property
    def ChannelId(self):
        r"""通道ID
        :rtype: str
        """
        return self._ChannelId

    @ChannelId.setter
    def ChannelId(self, ChannelId):
        self._ChannelId = ChannelId

    @property
    def ChannelName(self):
        r"""通道名称
        :rtype: str
        """
        return self._ChannelName

    @ChannelName.setter
    def ChannelName(self, ChannelName):
        self._ChannelName = ChannelName


    def _deserialize(self, params):
        self._SubTaskId = params.get("SubTaskId")
        self._Status = params.get("Status")
        self._FailReason = params.get("FailReason")
        self._Progress = params.get("Progress")
        self._Action = params.get("Action")
        self._ActionZhDesc = params.get("ActionZhDesc")
        self._ResourceId = params.get("ResourceId")
        self._StartedAt = params.get("StartedAt")
        self._CreatedAt = params.get("CreatedAt")
        self._UpdatedAt = params.get("UpdatedAt")
        self._Runtime = params.get("Runtime")
        self._DeviceId = params.get("DeviceId")
        self._DeviceName = params.get("DeviceName")
        self._ChannelId = params.get("ChannelId")
        self._ChannelName = params.get("ChannelName")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class TaskData(AbstractModel):
    r"""查询复杂任务详情返回结果

    """

    def __init__(self):
        r"""
        :param _TaskId: 任务ID
        :type TaskId: str
        :param _Status: 任务状态1:NEW,2:RUNNING,3:COMPLETED ,4:FAILED
        :type Status: int
        :param _FailReason: 失败原因
        :type FailReason: str
        :param _Progress: 进度（0-1）
        :type Progress: float
        :param _Action: 任务操作类型，批量任务类型以Batch开头
        :type Action: str
        :param _ActionZhDesc: 操作类型中文描述
        :type ActionZhDesc: str
        :param _TaskType: 任务类型 1.简单 2.复杂 3.子任务
        :type TaskType: int
        :param _ResourceId: 任务资源id（复杂任务该字段无效）
        :type ResourceId: str
        :param _Total: 总任务数（仅复杂任务有效）
        :type Total: int
        :param _SuccessCount: 成功任务数（仅复杂任务有效）
        :type SuccessCount: int
        :param _FailCount: 失败任务数（仅复杂任务有效）
        :type FailCount: int
        :param _RunningCount: 运行任务数（仅复杂任务有效）
        :type RunningCount: int
        :param _StartedAt: 启动任务时间
        :type StartedAt: str
        :param _CreatedAt: 创建任务时间
        :type CreatedAt: str
        :param _UpdatedAt: 更新任务时间
        :type UpdatedAt: str
        :param _Runtime: 任务运行时间，单位ms
        :type Runtime: int
        :param _DeviceId: 设备ID
        :type DeviceId: str
        :param _DeviceName: 设备名称
        :type DeviceName: str
        :param _ChannelId: 通道ID
        :type ChannelId: str
        :param _ChannelName:  通道名称
        :type ChannelName: str
        """
        self._TaskId = None
        self._Status = None
        self._FailReason = None
        self._Progress = None
        self._Action = None
        self._ActionZhDesc = None
        self._TaskType = None
        self._ResourceId = None
        self._Total = None
        self._SuccessCount = None
        self._FailCount = None
        self._RunningCount = None
        self._StartedAt = None
        self._CreatedAt = None
        self._UpdatedAt = None
        self._Runtime = None
        self._DeviceId = None
        self._DeviceName = None
        self._ChannelId = None
        self._ChannelName = None

    @property
    def TaskId(self):
        r"""任务ID
        :rtype: str
        """
        return self._TaskId

    @TaskId.setter
    def TaskId(self, TaskId):
        self._TaskId = TaskId

    @property
    def Status(self):
        r"""任务状态1:NEW,2:RUNNING,3:COMPLETED ,4:FAILED
        :rtype: int
        """
        return self._Status

    @Status.setter
    def Status(self, Status):
        self._Status = Status

    @property
    def FailReason(self):
        r"""失败原因
        :rtype: str
        """
        return self._FailReason

    @FailReason.setter
    def FailReason(self, FailReason):
        self._FailReason = FailReason

    @property
    def Progress(self):
        r"""进度（0-1）
        :rtype: float
        """
        return self._Progress

    @Progress.setter
    def Progress(self, Progress):
        self._Progress = Progress

    @property
    def Action(self):
        r"""任务操作类型，批量任务类型以Batch开头
        :rtype: str
        """
        return self._Action

    @Action.setter
    def Action(self, Action):
        self._Action = Action

    @property
    def ActionZhDesc(self):
        r"""操作类型中文描述
        :rtype: str
        """
        return self._ActionZhDesc

    @ActionZhDesc.setter
    def ActionZhDesc(self, ActionZhDesc):
        self._ActionZhDesc = ActionZhDesc

    @property
    def TaskType(self):
        r"""任务类型 1.简单 2.复杂 3.子任务
        :rtype: int
        """
        return self._TaskType

    @TaskType.setter
    def TaskType(self, TaskType):
        self._TaskType = TaskType

    @property
    def ResourceId(self):
        r"""任务资源id（复杂任务该字段无效）
        :rtype: str
        """
        return self._ResourceId

    @ResourceId.setter
    def ResourceId(self, ResourceId):
        self._ResourceId = ResourceId

    @property
    def Total(self):
        r"""总任务数（仅复杂任务有效）
        :rtype: int
        """
        return self._Total

    @Total.setter
    def Total(self, Total):
        self._Total = Total

    @property
    def SuccessCount(self):
        r"""成功任务数（仅复杂任务有效）
        :rtype: int
        """
        return self._SuccessCount

    @SuccessCount.setter
    def SuccessCount(self, SuccessCount):
        self._SuccessCount = SuccessCount

    @property
    def FailCount(self):
        r"""失败任务数（仅复杂任务有效）
        :rtype: int
        """
        return self._FailCount

    @FailCount.setter
    def FailCount(self, FailCount):
        self._FailCount = FailCount

    @property
    def RunningCount(self):
        r"""运行任务数（仅复杂任务有效）
        :rtype: int
        """
        return self._RunningCount

    @RunningCount.setter
    def RunningCount(self, RunningCount):
        self._RunningCount = RunningCount

    @property
    def StartedAt(self):
        r"""启动任务时间
        :rtype: str
        """
        return self._StartedAt

    @StartedAt.setter
    def StartedAt(self, StartedAt):
        self._StartedAt = StartedAt

    @property
    def CreatedAt(self):
        r"""创建任务时间
        :rtype: str
        """
        return self._CreatedAt

    @CreatedAt.setter
    def CreatedAt(self, CreatedAt):
        self._CreatedAt = CreatedAt

    @property
    def UpdatedAt(self):
        r"""更新任务时间
        :rtype: str
        """
        return self._UpdatedAt

    @UpdatedAt.setter
    def UpdatedAt(self, UpdatedAt):
        self._UpdatedAt = UpdatedAt

    @property
    def Runtime(self):
        r"""任务运行时间，单位ms
        :rtype: int
        """
        return self._Runtime

    @Runtime.setter
    def Runtime(self, Runtime):
        self._Runtime = Runtime

    @property
    def DeviceId(self):
        r"""设备ID
        :rtype: str
        """
        return self._DeviceId

    @DeviceId.setter
    def DeviceId(self, DeviceId):
        self._DeviceId = DeviceId

    @property
    def DeviceName(self):
        r"""设备名称
        :rtype: str
        """
        return self._DeviceName

    @DeviceName.setter
    def DeviceName(self, DeviceName):
        self._DeviceName = DeviceName

    @property
    def ChannelId(self):
        r"""通道ID
        :rtype: str
        """
        return self._ChannelId

    @ChannelId.setter
    def ChannelId(self, ChannelId):
        self._ChannelId = ChannelId

    @property
    def ChannelName(self):
        r""" 通道名称
        :rtype: str
        """
        return self._ChannelName

    @ChannelName.setter
    def ChannelName(self, ChannelName):
        self._ChannelName = ChannelName


    def _deserialize(self, params):
        self._TaskId = params.get("TaskId")
        self._Status = params.get("Status")
        self._FailReason = params.get("FailReason")
        self._Progress = params.get("Progress")
        self._Action = params.get("Action")
        self._ActionZhDesc = params.get("ActionZhDesc")
        self._TaskType = params.get("TaskType")
        self._ResourceId = params.get("ResourceId")
        self._Total = params.get("Total")
        self._SuccessCount = params.get("SuccessCount")
        self._FailCount = params.get("FailCount")
        self._RunningCount = params.get("RunningCount")
        self._StartedAt = params.get("StartedAt")
        self._CreatedAt = params.get("CreatedAt")
        self._UpdatedAt = params.get("UpdatedAt")
        self._Runtime = params.get("Runtime")
        self._DeviceId = params.get("DeviceId")
        self._DeviceName = params.get("DeviceName")
        self._ChannelId = params.get("ChannelId")
        self._ChannelName = params.get("ChannelName")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class Timeline(AbstractModel):
    r"""时间片段结构体

    """

    def __init__(self):
        r"""
        :param _Begin: 分片起始时间
        :type Begin: int
        :param _End: 分片结束时间
        :type End: int
        """
        self._Begin = None
        self._End = None

    @property
    def Begin(self):
        r"""分片起始时间
        :rtype: int
        """
        return self._Begin

    @Begin.setter
    def Begin(self, Begin):
        self._Begin = Begin

    @property
    def End(self):
        r"""分片结束时间
        :rtype: int
        """
        return self._End

    @End.setter
    def End(self, End):
        self._End = End


    def _deserialize(self, params):
        self._Begin = params.get("Begin")
        self._End = params.get("End")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class UpdateDeviceData(AbstractModel):
    r"""修改设备接口返回数据

    """

    def __init__(self):
        r"""
        :param _DeviceId: <p>设备ID</p>
        :type DeviceId: str
        :param _Code: <p>设备编码（国标设备即我们为设备生成的20位国标编码，rtmp 设备为10 位设备编码）</p>
        :type Code: str
        :param _Name: <p>设备名称</p>
        :type Name: str
        :param _AccessProtocol: <p>设备接入协议，1:RTMP,2:GB</p><p>枚举值：</p><ul><li>1： RTMP</li><li>2： GB</li></ul>
        :type AccessProtocol: int
        :param _Type: <p>设备类型，1:IPC,2:NVR</p>
        :type Type: int
        :param _ClusterId: <p>设备接入服务节点ID</p>
        :type ClusterId: str
        :param _ClusterName: <p>设备接入服务节点名称</p>
        :type ClusterName: str
        :param _TransportProtocol: <p>设备流传输协议，1:UDP,2:TCP</p>
        :type TransportProtocol: int
        :param _Password: <p>设备密码</p>
        :type Password: str
        :param _Description: <p>设备描述</p>
        :type Description: str
        :param _Status: <p>设备状态，0:未注册,1:在线,2:离线,3:禁用</p>
        :type Status: int
        :param _OrganizationId: <p>设备所属组织ID</p>
        :type OrganizationId: int
        :param _GatewayId: <p>设备接入网关ID（已不再使用，保留用于兼容，可忽略）</p>
        :type GatewayId: str
        :param _ProtocolType: <p>网关接入协议类型（已不再使用，保留用于兼容，可忽略）</p>
        :type ProtocolType: int
        :param _Ip: <p>设备接入IP</p>
        :type Ip: str
        :param _Port: <p>设备Port</p>
        :type Port: int
        :param _Username: <p>设备用户名</p>
        :type Username: str
        :param _AppId: <p>用户Id</p>
        :type AppId: int
        """
        self._DeviceId = None
        self._Code = None
        self._Name = None
        self._AccessProtocol = None
        self._Type = None
        self._ClusterId = None
        self._ClusterName = None
        self._TransportProtocol = None
        self._Password = None
        self._Description = None
        self._Status = None
        self._OrganizationId = None
        self._GatewayId = None
        self._ProtocolType = None
        self._Ip = None
        self._Port = None
        self._Username = None
        self._AppId = None

    @property
    def DeviceId(self):
        r"""<p>设备ID</p>
        :rtype: str
        """
        return self._DeviceId

    @DeviceId.setter
    def DeviceId(self, DeviceId):
        self._DeviceId = DeviceId

    @property
    def Code(self):
        r"""<p>设备编码（国标设备即我们为设备生成的20位国标编码，rtmp 设备为10 位设备编码）</p>
        :rtype: str
        """
        return self._Code

    @Code.setter
    def Code(self, Code):
        self._Code = Code

    @property
    def Name(self):
        r"""<p>设备名称</p>
        :rtype: str
        """
        return self._Name

    @Name.setter
    def Name(self, Name):
        self._Name = Name

    @property
    def AccessProtocol(self):
        r"""<p>设备接入协议，1:RTMP,2:GB</p><p>枚举值：</p><ul><li>1： RTMP</li><li>2： GB</li></ul>
        :rtype: int
        """
        return self._AccessProtocol

    @AccessProtocol.setter
    def AccessProtocol(self, AccessProtocol):
        self._AccessProtocol = AccessProtocol

    @property
    def Type(self):
        r"""<p>设备类型，1:IPC,2:NVR</p>
        :rtype: int
        """
        return self._Type

    @Type.setter
    def Type(self, Type):
        self._Type = Type

    @property
    def ClusterId(self):
        r"""<p>设备接入服务节点ID</p>
        :rtype: str
        """
        return self._ClusterId

    @ClusterId.setter
    def ClusterId(self, ClusterId):
        self._ClusterId = ClusterId

    @property
    def ClusterName(self):
        r"""<p>设备接入服务节点名称</p>
        :rtype: str
        """
        return self._ClusterName

    @ClusterName.setter
    def ClusterName(self, ClusterName):
        self._ClusterName = ClusterName

    @property
    def TransportProtocol(self):
        r"""<p>设备流传输协议，1:UDP,2:TCP</p>
        :rtype: int
        """
        return self._TransportProtocol

    @TransportProtocol.setter
    def TransportProtocol(self, TransportProtocol):
        self._TransportProtocol = TransportProtocol

    @property
    def Password(self):
        r"""<p>设备密码</p>
        :rtype: str
        """
        return self._Password

    @Password.setter
    def Password(self, Password):
        self._Password = Password

    @property
    def Description(self):
        r"""<p>设备描述</p>
        :rtype: str
        """
        return self._Description

    @Description.setter
    def Description(self, Description):
        self._Description = Description

    @property
    def Status(self):
        r"""<p>设备状态，0:未注册,1:在线,2:离线,3:禁用</p>
        :rtype: int
        """
        return self._Status

    @Status.setter
    def Status(self, Status):
        self._Status = Status

    @property
    def OrganizationId(self):
        r"""<p>设备所属组织ID</p>
        :rtype: int
        """
        return self._OrganizationId

    @OrganizationId.setter
    def OrganizationId(self, OrganizationId):
        self._OrganizationId = OrganizationId

    @property
    def GatewayId(self):
        r"""<p>设备接入网关ID（已不再使用，保留用于兼容，可忽略）</p>
        :rtype: str
        """
        return self._GatewayId

    @GatewayId.setter
    def GatewayId(self, GatewayId):
        self._GatewayId = GatewayId

    @property
    def ProtocolType(self):
        r"""<p>网关接入协议类型（已不再使用，保留用于兼容，可忽略）</p>
        :rtype: int
        """
        return self._ProtocolType

    @ProtocolType.setter
    def ProtocolType(self, ProtocolType):
        self._ProtocolType = ProtocolType

    @property
    def Ip(self):
        r"""<p>设备接入IP</p>
        :rtype: str
        """
        return self._Ip

    @Ip.setter
    def Ip(self, Ip):
        self._Ip = Ip

    @property
    def Port(self):
        r"""<p>设备Port</p>
        :rtype: int
        """
        return self._Port

    @Port.setter
    def Port(self, Port):
        self._Port = Port

    @property
    def Username(self):
        r"""<p>设备用户名</p>
        :rtype: str
        """
        return self._Username

    @Username.setter
    def Username(self, Username):
        self._Username = Username

    @property
    def AppId(self):
        r"""<p>用户Id</p>
        :rtype: int
        """
        return self._AppId

    @AppId.setter
    def AppId(self, AppId):
        self._AppId = AppId


    def _deserialize(self, params):
        self._DeviceId = params.get("DeviceId")
        self._Code = params.get("Code")
        self._Name = params.get("Name")
        self._AccessProtocol = params.get("AccessProtocol")
        self._Type = params.get("Type")
        self._ClusterId = params.get("ClusterId")
        self._ClusterName = params.get("ClusterName")
        self._TransportProtocol = params.get("TransportProtocol")
        self._Password = params.get("Password")
        self._Description = params.get("Description")
        self._Status = params.get("Status")
        self._OrganizationId = params.get("OrganizationId")
        self._GatewayId = params.get("GatewayId")
        self._ProtocolType = params.get("ProtocolType")
        self._Ip = params.get("Ip")
        self._Port = params.get("Port")
        self._Username = params.get("Username")
        self._AppId = params.get("AppId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class UpdateDeviceOrganizationRequest(AbstractModel):
    r"""UpdateDeviceOrganization请求参数结构体

    """

    def __init__(self):
        r"""
        :param _DeviceIds: 设备 ID 数组（从获取设备列表接口ListDevices中获取）
        :type DeviceIds: list of str
        :param _OrganizationId: 组织 ID（从查询组织接口DescribeOrganization中获取）
        :type OrganizationId: str
        """
        self._DeviceIds = None
        self._OrganizationId = None

    @property
    def DeviceIds(self):
        r"""设备 ID 数组（从获取设备列表接口ListDevices中获取）
        :rtype: list of str
        """
        return self._DeviceIds

    @DeviceIds.setter
    def DeviceIds(self, DeviceIds):
        self._DeviceIds = DeviceIds

    @property
    def OrganizationId(self):
        r"""组织 ID（从查询组织接口DescribeOrganization中获取）
        :rtype: str
        """
        return self._OrganizationId

    @OrganizationId.setter
    def OrganizationId(self, OrganizationId):
        self._OrganizationId = OrganizationId


    def _deserialize(self, params):
        self._DeviceIds = params.get("DeviceIds")
        self._OrganizationId = params.get("OrganizationId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class UpdateDeviceOrganizationResponse(AbstractModel):
    r"""UpdateDeviceOrganization返回参数结构体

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


class UpdateDeviceStatusRequest(AbstractModel):
    r"""UpdateDeviceStatus请求参数结构体

    """

    def __init__(self):
        r"""
        :param _DeviceId: 设备 ID（从获取设备列表接口ListDevices中获取）
        :type DeviceId: str
        :param _Status: 禁用启用状态码（2：启用，3:禁用）
        :type Status: int
        """
        self._DeviceId = None
        self._Status = None

    @property
    def DeviceId(self):
        r"""设备 ID（从获取设备列表接口ListDevices中获取）
        :rtype: str
        """
        return self._DeviceId

    @DeviceId.setter
    def DeviceId(self, DeviceId):
        self._DeviceId = DeviceId

    @property
    def Status(self):
        r"""禁用启用状态码（2：启用，3:禁用）
        :rtype: int
        """
        return self._Status

    @Status.setter
    def Status(self, Status):
        self._Status = Status


    def _deserialize(self, params):
        self._DeviceId = params.get("DeviceId")
        self._Status = params.get("Status")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class UpdateDeviceStatusResponse(AbstractModel):
    r"""UpdateDeviceStatus返回参数结构体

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


class UpdateOrgData(AbstractModel):
    r"""修改组织接口返回数据

    """

    def __init__(self):
        r"""
        :param _OrganizationId: 组织 ID
        :type OrganizationId: str
        :param _Name: 组织名称
        :type Name: str
        :param _ParentId: 组织父节点 ID
        :type ParentId: str
        :param _Level: 组织层级
        :type Level: int
        :param _AppId: 用户ID
        :type AppId: int
        :param _ParentIds: 组织结构
        :type ParentIds: str
        :param _Total: 设备总数
        :type Total: int
        :param _Online: 设备在线数量
        :type Online: int
        """
        self._OrganizationId = None
        self._Name = None
        self._ParentId = None
        self._Level = None
        self._AppId = None
        self._ParentIds = None
        self._Total = None
        self._Online = None

    @property
    def OrganizationId(self):
        r"""组织 ID
        :rtype: str
        """
        return self._OrganizationId

    @OrganizationId.setter
    def OrganizationId(self, OrganizationId):
        self._OrganizationId = OrganizationId

    @property
    def Name(self):
        r"""组织名称
        :rtype: str
        """
        return self._Name

    @Name.setter
    def Name(self, Name):
        self._Name = Name

    @property
    def ParentId(self):
        r"""组织父节点 ID
        :rtype: str
        """
        return self._ParentId

    @ParentId.setter
    def ParentId(self, ParentId):
        self._ParentId = ParentId

    @property
    def Level(self):
        r"""组织层级
        :rtype: int
        """
        return self._Level

    @Level.setter
    def Level(self, Level):
        self._Level = Level

    @property
    def AppId(self):
        r"""用户ID
        :rtype: int
        """
        return self._AppId

    @AppId.setter
    def AppId(self, AppId):
        self._AppId = AppId

    @property
    def ParentIds(self):
        r"""组织结构
        :rtype: str
        """
        return self._ParentIds

    @ParentIds.setter
    def ParentIds(self, ParentIds):
        self._ParentIds = ParentIds

    @property
    def Total(self):
        r"""设备总数
        :rtype: int
        """
        return self._Total

    @Total.setter
    def Total(self, Total):
        self._Total = Total

    @property
    def Online(self):
        r"""设备在线数量
        :rtype: int
        """
        return self._Online

    @Online.setter
    def Online(self, Online):
        self._Online = Online


    def _deserialize(self, params):
        self._OrganizationId = params.get("OrganizationId")
        self._Name = params.get("Name")
        self._ParentId = params.get("ParentId")
        self._Level = params.get("Level")
        self._AppId = params.get("AppId")
        self._ParentIds = params.get("ParentIds")
        self._Total = params.get("Total")
        self._Online = params.get("Online")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class UpdateOrganizationRequest(AbstractModel):
    r"""UpdateOrganization请求参数结构体

    """

    def __init__(self):
        r"""
        :param _OrganizationId: 组织ID（从查询组织接口DescribeOrganization中获取）
        :type OrganizationId: str
        :param _Name: 组织名称，支持中文、英文、数字、空格、中英文括号、_、-, 长度不超过64位，且组织名称不能重复
        :type Name: str
        """
        self._OrganizationId = None
        self._Name = None

    @property
    def OrganizationId(self):
        r"""组织ID（从查询组织接口DescribeOrganization中获取）
        :rtype: str
        """
        return self._OrganizationId

    @OrganizationId.setter
    def OrganizationId(self, OrganizationId):
        self._OrganizationId = OrganizationId

    @property
    def Name(self):
        r"""组织名称，支持中文、英文、数字、空格、中英文括号、_、-, 长度不超过64位，且组织名称不能重复
        :rtype: str
        """
        return self._Name

    @Name.setter
    def Name(self, Name):
        self._Name = Name


    def _deserialize(self, params):
        self._OrganizationId = params.get("OrganizationId")
        self._Name = params.get("Name")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class UpdateOrganizationResponse(AbstractModel):
    r"""UpdateOrganization返回参数结构体

    """

    def __init__(self):
        r"""
        :param _Data: 返回结果
        :type Data: :class:`tencentcloud.iss.v20230517.models.UpdateOrgData`
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._Data = None
        self._RequestId = None

    @property
    def Data(self):
        r"""返回结果
        :rtype: :class:`tencentcloud.iss.v20230517.models.UpdateOrgData`
        """
        return self._Data

    @Data.setter
    def Data(self, Data):
        self._Data = Data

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
        if params.get("Data") is not None:
            self._Data = UpdateOrgData()
            self._Data._deserialize(params.get("Data"))
        self._RequestId = params.get("RequestId")


class UpdateRecordBackupPlanData(AbstractModel):
    r"""修改录像上云计划返回数据

    """

    def __init__(self):
        r"""
        :param _PlanId: 录像上云计划ID
        :type PlanId: str
        :param _PlanName: 录像上云计划名称
        :type PlanName: str
        :param _TemplateId: 录像上云模板ID
        :type TemplateId: str
        :param _Describe: 录像上云计划描述
        :type Describe: str
        :param _LifeCycle: 云文件生命周期
        :type LifeCycle: :class:`tencentcloud.iss.v20230517.models.LifeCycleData`
        :param _Status: 录像上云计划状态，1:正常使用中，0:删除中，无法使用
        :type Status: int
        :param _ChannelCount: 通道数量
        :type ChannelCount: int
        :param _CreateAt: 创建时间
        :type CreateAt: str
        :param _UpdateAt: 修改时间
        :type UpdateAt: str
        """
        self._PlanId = None
        self._PlanName = None
        self._TemplateId = None
        self._Describe = None
        self._LifeCycle = None
        self._Status = None
        self._ChannelCount = None
        self._CreateAt = None
        self._UpdateAt = None

    @property
    def PlanId(self):
        r"""录像上云计划ID
        :rtype: str
        """
        return self._PlanId

    @PlanId.setter
    def PlanId(self, PlanId):
        self._PlanId = PlanId

    @property
    def PlanName(self):
        r"""录像上云计划名称
        :rtype: str
        """
        return self._PlanName

    @PlanName.setter
    def PlanName(self, PlanName):
        self._PlanName = PlanName

    @property
    def TemplateId(self):
        r"""录像上云模板ID
        :rtype: str
        """
        return self._TemplateId

    @TemplateId.setter
    def TemplateId(self, TemplateId):
        self._TemplateId = TemplateId

    @property
    def Describe(self):
        r"""录像上云计划描述
        :rtype: str
        """
        return self._Describe

    @Describe.setter
    def Describe(self, Describe):
        self._Describe = Describe

    @property
    def LifeCycle(self):
        r"""云文件生命周期
        :rtype: :class:`tencentcloud.iss.v20230517.models.LifeCycleData`
        """
        return self._LifeCycle

    @LifeCycle.setter
    def LifeCycle(self, LifeCycle):
        self._LifeCycle = LifeCycle

    @property
    def Status(self):
        r"""录像上云计划状态，1:正常使用中，0:删除中，无法使用
        :rtype: int
        """
        return self._Status

    @Status.setter
    def Status(self, Status):
        self._Status = Status

    @property
    def ChannelCount(self):
        r"""通道数量
        :rtype: int
        """
        return self._ChannelCount

    @ChannelCount.setter
    def ChannelCount(self, ChannelCount):
        self._ChannelCount = ChannelCount

    @property
    def CreateAt(self):
        r"""创建时间
        :rtype: str
        """
        return self._CreateAt

    @CreateAt.setter
    def CreateAt(self, CreateAt):
        self._CreateAt = CreateAt

    @property
    def UpdateAt(self):
        r"""修改时间
        :rtype: str
        """
        return self._UpdateAt

    @UpdateAt.setter
    def UpdateAt(self, UpdateAt):
        self._UpdateAt = UpdateAt


    def _deserialize(self, params):
        self._PlanId = params.get("PlanId")
        self._PlanName = params.get("PlanName")
        self._TemplateId = params.get("TemplateId")
        self._Describe = params.get("Describe")
        if params.get("LifeCycle") is not None:
            self._LifeCycle = LifeCycleData()
            self._LifeCycle._deserialize(params.get("LifeCycle"))
        self._Status = params.get("Status")
        self._ChannelCount = params.get("ChannelCount")
        self._CreateAt = params.get("CreateAt")
        self._UpdateAt = params.get("UpdateAt")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class UpdateRecordBackupPlanModify(AbstractModel):
    r"""修改录像上云计划数据结构

    """

    def __init__(self):
        r"""
        :param _PlanName: 录像上云计划名称（仅支持中文、英文、数字、_、-，长度不超过32个字符，计划名称全局唯一，不能为空，不能重复，不修改名称时，不需要该字段）
        :type PlanName: str
        :param _TemplateId: 录制模板ID（从查询录像上云模板列表接口ListRecordBackupTemplates中获取，不修改模板ID时，不需要该字段）
        :type TemplateId: str
        :param _Describe: 录像上云计划描述（仅支持中文、英文、数字、_、-，长度不超过128个字符， 不修改描述时，不需要该字段）
        :type Describe: str
        :param _LifeCycle: 生命周期（录像文件生命周期设置，管理文件冷、热存储的时间，不修改生命周期时，不需要该字段）
        :type LifeCycle: :class:`tencentcloud.iss.v20230517.models.LifeCycleData`
        :param _Add: 要新增的设备通道（Json数组，没有新增时，不需要该字段，一次添加通道总数不超过5000个，包括组织目录下的通道数量）
        :type Add: list of ChannelInfo
        :param _Del: 要删除的设备通道（Json数组，内容为要删除的设备通道id，没有删除设备通道时，不需要该字段）
        :type Del: list of str
        :param _OrganizationId: 添加组织目录下所有设备通道（Json数组，可以为空，并且通道总数量不超过5000个（包括Add字段通道数量））
        :type OrganizationId: list of str
        """
        self._PlanName = None
        self._TemplateId = None
        self._Describe = None
        self._LifeCycle = None
        self._Add = None
        self._Del = None
        self._OrganizationId = None

    @property
    def PlanName(self):
        r"""录像上云计划名称（仅支持中文、英文、数字、_、-，长度不超过32个字符，计划名称全局唯一，不能为空，不能重复，不修改名称时，不需要该字段）
        :rtype: str
        """
        return self._PlanName

    @PlanName.setter
    def PlanName(self, PlanName):
        self._PlanName = PlanName

    @property
    def TemplateId(self):
        r"""录制模板ID（从查询录像上云模板列表接口ListRecordBackupTemplates中获取，不修改模板ID时，不需要该字段）
        :rtype: str
        """
        return self._TemplateId

    @TemplateId.setter
    def TemplateId(self, TemplateId):
        self._TemplateId = TemplateId

    @property
    def Describe(self):
        r"""录像上云计划描述（仅支持中文、英文、数字、_、-，长度不超过128个字符， 不修改描述时，不需要该字段）
        :rtype: str
        """
        return self._Describe

    @Describe.setter
    def Describe(self, Describe):
        self._Describe = Describe

    @property
    def LifeCycle(self):
        r"""生命周期（录像文件生命周期设置，管理文件冷、热存储的时间，不修改生命周期时，不需要该字段）
        :rtype: :class:`tencentcloud.iss.v20230517.models.LifeCycleData`
        """
        return self._LifeCycle

    @LifeCycle.setter
    def LifeCycle(self, LifeCycle):
        self._LifeCycle = LifeCycle

    @property
    def Add(self):
        r"""要新增的设备通道（Json数组，没有新增时，不需要该字段，一次添加通道总数不超过5000个，包括组织目录下的通道数量）
        :rtype: list of ChannelInfo
        """
        return self._Add

    @Add.setter
    def Add(self, Add):
        self._Add = Add

    @property
    def Del(self):
        r"""要删除的设备通道（Json数组，内容为要删除的设备通道id，没有删除设备通道时，不需要该字段）
        :rtype: list of str
        """
        return self._Del

    @Del.setter
    def Del(self, Del):
        self._Del = Del

    @property
    def OrganizationId(self):
        r"""添加组织目录下所有设备通道（Json数组，可以为空，并且通道总数量不超过5000个（包括Add字段通道数量））
        :rtype: list of str
        """
        return self._OrganizationId

    @OrganizationId.setter
    def OrganizationId(self, OrganizationId):
        self._OrganizationId = OrganizationId


    def _deserialize(self, params):
        self._PlanName = params.get("PlanName")
        self._TemplateId = params.get("TemplateId")
        self._Describe = params.get("Describe")
        if params.get("LifeCycle") is not None:
            self._LifeCycle = LifeCycleData()
            self._LifeCycle._deserialize(params.get("LifeCycle"))
        if params.get("Add") is not None:
            self._Add = []
            for item in params.get("Add"):
                obj = ChannelInfo()
                obj._deserialize(item)
                self._Add.append(obj)
        self._Del = params.get("Del")
        self._OrganizationId = params.get("OrganizationId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class UpdateRecordBackupPlanRequest(AbstractModel):
    r"""UpdateRecordBackupPlan请求参数结构体

    """

    def __init__(self):
        r"""
        :param _PlanId: 计划ID
        :type PlanId: str
        :param _Mod: 修改的内容
        :type Mod: :class:`tencentcloud.iss.v20230517.models.UpdateRecordBackupPlanModify`
        """
        self._PlanId = None
        self._Mod = None

    @property
    def PlanId(self):
        r"""计划ID
        :rtype: str
        """
        return self._PlanId

    @PlanId.setter
    def PlanId(self, PlanId):
        self._PlanId = PlanId

    @property
    def Mod(self):
        r"""修改的内容
        :rtype: :class:`tencentcloud.iss.v20230517.models.UpdateRecordBackupPlanModify`
        """
        return self._Mod

    @Mod.setter
    def Mod(self, Mod):
        self._Mod = Mod


    def _deserialize(self, params):
        self._PlanId = params.get("PlanId")
        if params.get("Mod") is not None:
            self._Mod = UpdateRecordBackupPlanModify()
            self._Mod._deserialize(params.get("Mod"))
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class UpdateRecordBackupPlanResponse(AbstractModel):
    r"""UpdateRecordBackupPlan返回参数结构体

    """

    def __init__(self):
        r"""
        :param _Data: 返回数据
        :type Data: :class:`tencentcloud.iss.v20230517.models.UpdateRecordBackupPlanData`
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._Data = None
        self._RequestId = None

    @property
    def Data(self):
        r"""返回数据
        :rtype: :class:`tencentcloud.iss.v20230517.models.UpdateRecordBackupPlanData`
        """
        return self._Data

    @Data.setter
    def Data(self, Data):
        self._Data = Data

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
        if params.get("Data") is not None:
            self._Data = UpdateRecordBackupPlanData()
            self._Data._deserialize(params.get("Data"))
        self._RequestId = params.get("RequestId")


class UpdateRecordBackupTemplateData(AbstractModel):
    r"""修改录像上云模板返回数据

    """

    def __init__(self):
        r"""
        :param _TemplateId: <p>模板ID</p>
        :type TemplateId: str
        :param _TemplateName: <p>模板名称</p>
        :type TemplateName: str
        :param _TimeSections: <p>上云时间段（按周进行设置，支持一天设置多个时间段，每个时间段不小于10分钟）</p>
        :type TimeSections: list of RecordTemplateTimeSections
        :param _DevTimeSections: <p>录像时间段（按周进行设置，支持一天设置多个时间段，每个时间段不小于10分钟）</p>
        :type DevTimeSections: list of RecordTemplateTimeSections
        :param _Scale: <p>上云倍速（支持1，2，4倍速）</p>
        :type Scale: int
        :param _CreateAt: <p>创建时间</p>
        :type CreateAt: str
        :param _UpdateAt: <p>更新时间</p>
        :type UpdateAt: str
        :param _DayOffset: <p>周期偏移量，默认1，表示拉取昨天的设备录像，0表示取去今天的设备录像，3表示拉取前天的设备录像</p>
        :type DayOffset: int
        """
        self._TemplateId = None
        self._TemplateName = None
        self._TimeSections = None
        self._DevTimeSections = None
        self._Scale = None
        self._CreateAt = None
        self._UpdateAt = None
        self._DayOffset = None

    @property
    def TemplateId(self):
        r"""<p>模板ID</p>
        :rtype: str
        """
        return self._TemplateId

    @TemplateId.setter
    def TemplateId(self, TemplateId):
        self._TemplateId = TemplateId

    @property
    def TemplateName(self):
        r"""<p>模板名称</p>
        :rtype: str
        """
        return self._TemplateName

    @TemplateName.setter
    def TemplateName(self, TemplateName):
        self._TemplateName = TemplateName

    @property
    def TimeSections(self):
        r"""<p>上云时间段（按周进行设置，支持一天设置多个时间段，每个时间段不小于10分钟）</p>
        :rtype: list of RecordTemplateTimeSections
        """
        return self._TimeSections

    @TimeSections.setter
    def TimeSections(self, TimeSections):
        self._TimeSections = TimeSections

    @property
    def DevTimeSections(self):
        r"""<p>录像时间段（按周进行设置，支持一天设置多个时间段，每个时间段不小于10分钟）</p>
        :rtype: list of RecordTemplateTimeSections
        """
        return self._DevTimeSections

    @DevTimeSections.setter
    def DevTimeSections(self, DevTimeSections):
        self._DevTimeSections = DevTimeSections

    @property
    def Scale(self):
        r"""<p>上云倍速（支持1，2，4倍速）</p>
        :rtype: int
        """
        return self._Scale

    @Scale.setter
    def Scale(self, Scale):
        self._Scale = Scale

    @property
    def CreateAt(self):
        r"""<p>创建时间</p>
        :rtype: str
        """
        return self._CreateAt

    @CreateAt.setter
    def CreateAt(self, CreateAt):
        self._CreateAt = CreateAt

    @property
    def UpdateAt(self):
        r"""<p>更新时间</p>
        :rtype: str
        """
        return self._UpdateAt

    @UpdateAt.setter
    def UpdateAt(self, UpdateAt):
        self._UpdateAt = UpdateAt

    @property
    def DayOffset(self):
        r"""<p>周期偏移量，默认1，表示拉取昨天的设备录像，0表示取去今天的设备录像，3表示拉取前天的设备录像</p>
        :rtype: int
        """
        return self._DayOffset

    @DayOffset.setter
    def DayOffset(self, DayOffset):
        self._DayOffset = DayOffset


    def _deserialize(self, params):
        self._TemplateId = params.get("TemplateId")
        self._TemplateName = params.get("TemplateName")
        if params.get("TimeSections") is not None:
            self._TimeSections = []
            for item in params.get("TimeSections"):
                obj = RecordTemplateTimeSections()
                obj._deserialize(item)
                self._TimeSections.append(obj)
        if params.get("DevTimeSections") is not None:
            self._DevTimeSections = []
            for item in params.get("DevTimeSections"):
                obj = RecordTemplateTimeSections()
                obj._deserialize(item)
                self._DevTimeSections.append(obj)
        self._Scale = params.get("Scale")
        self._CreateAt = params.get("CreateAt")
        self._UpdateAt = params.get("UpdateAt")
        self._DayOffset = params.get("DayOffset")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class UpdateRecordBackupTemplateModify(AbstractModel):
    r"""修改录像上云模板数据结构

    """

    def __init__(self):
        r"""
        :param _TemplateName: 模板名称（不修改名称时，不需要带该字段）
        :type TemplateName: str
        :param _TimeSections: 上云时间段（按周进行设置，支持一天设置多个时间段，每个时间段不小于10分钟）
        :type TimeSections: list of RecordTemplateTimeSections
        :param _DevTimeSections: 录像时间段（按周进行设置，支持一天设置多个时间段，每个时间段不小于10分钟）
        :type DevTimeSections: list of RecordTemplateTimeSections
        :param _Scale: 上云倍速（支持1，2，4倍速）
        :type Scale: int
        """
        self._TemplateName = None
        self._TimeSections = None
        self._DevTimeSections = None
        self._Scale = None

    @property
    def TemplateName(self):
        r"""模板名称（不修改名称时，不需要带该字段）
        :rtype: str
        """
        return self._TemplateName

    @TemplateName.setter
    def TemplateName(self, TemplateName):
        self._TemplateName = TemplateName

    @property
    def TimeSections(self):
        r"""上云时间段（按周进行设置，支持一天设置多个时间段，每个时间段不小于10分钟）
        :rtype: list of RecordTemplateTimeSections
        """
        return self._TimeSections

    @TimeSections.setter
    def TimeSections(self, TimeSections):
        self._TimeSections = TimeSections

    @property
    def DevTimeSections(self):
        r"""录像时间段（按周进行设置，支持一天设置多个时间段，每个时间段不小于10分钟）
        :rtype: list of RecordTemplateTimeSections
        """
        return self._DevTimeSections

    @DevTimeSections.setter
    def DevTimeSections(self, DevTimeSections):
        self._DevTimeSections = DevTimeSections

    @property
    def Scale(self):
        r"""上云倍速（支持1，2，4倍速）
        :rtype: int
        """
        return self._Scale

    @Scale.setter
    def Scale(self, Scale):
        self._Scale = Scale


    def _deserialize(self, params):
        self._TemplateName = params.get("TemplateName")
        if params.get("TimeSections") is not None:
            self._TimeSections = []
            for item in params.get("TimeSections"):
                obj = RecordTemplateTimeSections()
                obj._deserialize(item)
                self._TimeSections.append(obj)
        if params.get("DevTimeSections") is not None:
            self._DevTimeSections = []
            for item in params.get("DevTimeSections"):
                obj = RecordTemplateTimeSections()
                obj._deserialize(item)
                self._DevTimeSections.append(obj)
        self._Scale = params.get("Scale")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class UpdateRecordBackupTemplateRequest(AbstractModel):
    r"""UpdateRecordBackupTemplate请求参数结构体

    """

    def __init__(self):
        r"""
        :param _TemplateId: 模板ID（从查询录像上云模板列表接口ListRecordBackupTemplates中获取）
        :type TemplateId: str
        :param _Mod: 修改录像上云模板数据
        :type Mod: :class:`tencentcloud.iss.v20230517.models.UpdateRecordBackupTemplateModify`
        """
        self._TemplateId = None
        self._Mod = None

    @property
    def TemplateId(self):
        r"""模板ID（从查询录像上云模板列表接口ListRecordBackupTemplates中获取）
        :rtype: str
        """
        return self._TemplateId

    @TemplateId.setter
    def TemplateId(self, TemplateId):
        self._TemplateId = TemplateId

    @property
    def Mod(self):
        r"""修改录像上云模板数据
        :rtype: :class:`tencentcloud.iss.v20230517.models.UpdateRecordBackupTemplateModify`
        """
        return self._Mod

    @Mod.setter
    def Mod(self, Mod):
        self._Mod = Mod


    def _deserialize(self, params):
        self._TemplateId = params.get("TemplateId")
        if params.get("Mod") is not None:
            self._Mod = UpdateRecordBackupTemplateModify()
            self._Mod._deserialize(params.get("Mod"))
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class UpdateRecordBackupTemplateResponse(AbstractModel):
    r"""UpdateRecordBackupTemplate返回参数结构体

    """

    def __init__(self):
        r"""
        :param _Data: 返回数据
        :type Data: :class:`tencentcloud.iss.v20230517.models.UpdateRecordBackupTemplateData`
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._Data = None
        self._RequestId = None

    @property
    def Data(self):
        r"""返回数据
        :rtype: :class:`tencentcloud.iss.v20230517.models.UpdateRecordBackupTemplateData`
        """
        return self._Data

    @Data.setter
    def Data(self, Data):
        self._Data = Data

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
        if params.get("Data") is not None:
            self._Data = UpdateRecordBackupTemplateData()
            self._Data._deserialize(params.get("Data"))
        self._RequestId = params.get("RequestId")


class UpdateRecordPlanData(AbstractModel):
    r"""修改实时上云录像计划的数据

    """

    def __init__(self):
        r"""
        :param _PlanName: 上云计划名称，仅支持中文、英文、数字、_、-，长度不超过32个字符，计划名称全局唯一，不能为空，不能重复，不修改名称时，不需要该字段
        :type PlanName: str
        :param _TemplateId: 上云模板ID，不修改模板ID时，不需要该字段
        :type TemplateId: str
        :param _Describe: 上云计划描述，仅支持中文、英文、数字、_、-，长度不超过128个字符， 不修改描述时，不需要该字段
        :type Describe: str
        :param _StreamType: 码流类型，default:不指定码流类型，以设备默认推送类型为主， main:主码流，sub:子码流，其他根据设备能力集自定义，长度不能超过32个字节
        :type StreamType: str
        :param _LifeCycle: 生命周期，文件生命周期设置，管理文件冷、热存储的时间，不修改生命周期时，不需要该字段
        :type LifeCycle: :class:`tencentcloud.iss.v20230517.models.LifeCycleData`
        :param _Add: 要新增的设备通道,Json数组，没有新增时，不需要该字段，一次添加通道总数不超过5000个，包括组织目录下的通道数量
        :type Add: list of ChannelInfo
        :param _Del: 要删除的设备通道，Json数组，内容为要删除的设备通道id，没有删除设备通道时，不需要该字段
        :type Del: list of str
        :param _OrganizationId: 组织目录ID，添加组织目录下所有设备通道，Json数组，可以为空，并且通道总数量不超过5000个（包括Add字段通道数量）
        :type OrganizationId: list of str
        :param _RepairMode: 录像补录模式（0:不启用，1:启用）
        :type RepairMode: int
        """
        self._PlanName = None
        self._TemplateId = None
        self._Describe = None
        self._StreamType = None
        self._LifeCycle = None
        self._Add = None
        self._Del = None
        self._OrganizationId = None
        self._RepairMode = None

    @property
    def PlanName(self):
        r"""上云计划名称，仅支持中文、英文、数字、_、-，长度不超过32个字符，计划名称全局唯一，不能为空，不能重复，不修改名称时，不需要该字段
        :rtype: str
        """
        return self._PlanName

    @PlanName.setter
    def PlanName(self, PlanName):
        self._PlanName = PlanName

    @property
    def TemplateId(self):
        r"""上云模板ID，不修改模板ID时，不需要该字段
        :rtype: str
        """
        return self._TemplateId

    @TemplateId.setter
    def TemplateId(self, TemplateId):
        self._TemplateId = TemplateId

    @property
    def Describe(self):
        r"""上云计划描述，仅支持中文、英文、数字、_、-，长度不超过128个字符， 不修改描述时，不需要该字段
        :rtype: str
        """
        return self._Describe

    @Describe.setter
    def Describe(self, Describe):
        self._Describe = Describe

    @property
    def StreamType(self):
        r"""码流类型，default:不指定码流类型，以设备默认推送类型为主， main:主码流，sub:子码流，其他根据设备能力集自定义，长度不能超过32个字节
        :rtype: str
        """
        return self._StreamType

    @StreamType.setter
    def StreamType(self, StreamType):
        self._StreamType = StreamType

    @property
    def LifeCycle(self):
        r"""生命周期，文件生命周期设置，管理文件冷、热存储的时间，不修改生命周期时，不需要该字段
        :rtype: :class:`tencentcloud.iss.v20230517.models.LifeCycleData`
        """
        return self._LifeCycle

    @LifeCycle.setter
    def LifeCycle(self, LifeCycle):
        self._LifeCycle = LifeCycle

    @property
    def Add(self):
        r"""要新增的设备通道,Json数组，没有新增时，不需要该字段，一次添加通道总数不超过5000个，包括组织目录下的通道数量
        :rtype: list of ChannelInfo
        """
        return self._Add

    @Add.setter
    def Add(self, Add):
        self._Add = Add

    @property
    def Del(self):
        r"""要删除的设备通道，Json数组，内容为要删除的设备通道id，没有删除设备通道时，不需要该字段
        :rtype: list of str
        """
        return self._Del

    @Del.setter
    def Del(self, Del):
        self._Del = Del

    @property
    def OrganizationId(self):
        r"""组织目录ID，添加组织目录下所有设备通道，Json数组，可以为空，并且通道总数量不超过5000个（包括Add字段通道数量）
        :rtype: list of str
        """
        return self._OrganizationId

    @OrganizationId.setter
    def OrganizationId(self, OrganizationId):
        self._OrganizationId = OrganizationId

    @property
    def RepairMode(self):
        r"""录像补录模式（0:不启用，1:启用）
        :rtype: int
        """
        return self._RepairMode

    @RepairMode.setter
    def RepairMode(self, RepairMode):
        self._RepairMode = RepairMode


    def _deserialize(self, params):
        self._PlanName = params.get("PlanName")
        self._TemplateId = params.get("TemplateId")
        self._Describe = params.get("Describe")
        self._StreamType = params.get("StreamType")
        if params.get("LifeCycle") is not None:
            self._LifeCycle = LifeCycleData()
            self._LifeCycle._deserialize(params.get("LifeCycle"))
        if params.get("Add") is not None:
            self._Add = []
            for item in params.get("Add"):
                obj = ChannelInfo()
                obj._deserialize(item)
                self._Add.append(obj)
        self._Del = params.get("Del")
        self._OrganizationId = params.get("OrganizationId")
        self._RepairMode = params.get("RepairMode")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class UpdateRecordPlanRequest(AbstractModel):
    r"""UpdateRecordPlan请求参数结构体

    """

    def __init__(self):
        r"""
        :param _PlanId: 计划ID
        :type PlanId: str
        :param _Mod: 修改计划的内容
        :type Mod: :class:`tencentcloud.iss.v20230517.models.UpdateRecordPlanData`
        """
        self._PlanId = None
        self._Mod = None

    @property
    def PlanId(self):
        r"""计划ID
        :rtype: str
        """
        return self._PlanId

    @PlanId.setter
    def PlanId(self, PlanId):
        self._PlanId = PlanId

    @property
    def Mod(self):
        r"""修改计划的内容
        :rtype: :class:`tencentcloud.iss.v20230517.models.UpdateRecordPlanData`
        """
        return self._Mod

    @Mod.setter
    def Mod(self, Mod):
        self._Mod = Mod


    def _deserialize(self, params):
        self._PlanId = params.get("PlanId")
        if params.get("Mod") is not None:
            self._Mod = UpdateRecordPlanData()
            self._Mod._deserialize(params.get("Mod"))
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class UpdateRecordPlanResponse(AbstractModel):
    r"""UpdateRecordPlan返回参数结构体

    """

    def __init__(self):
        r"""
        :param _Data: 返回结果
        :type Data: :class:`tencentcloud.iss.v20230517.models.RecordPlanOptData`
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._Data = None
        self._RequestId = None

    @property
    def Data(self):
        r"""返回结果
        :rtype: :class:`tencentcloud.iss.v20230517.models.RecordPlanOptData`
        """
        return self._Data

    @Data.setter
    def Data(self, Data):
        self._Data = Data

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
        if params.get("Data") is not None:
            self._Data = RecordPlanOptData()
            self._Data._deserialize(params.get("Data"))
        self._RequestId = params.get("RequestId")


class UpdateRecordTemplateData(AbstractModel):
    r"""修改实时上云模板的请求数据结构

    """

    def __init__(self):
        r"""
        :param _TemplateName: 模板名称， 不修改名称时，不需要带该字段
        :type TemplateName: str
        :param _TimeSections: 上云时间段，不修改名称时，不需要带该字段
        :type TimeSections: list of RecordTemplateTimeSections
        """
        self._TemplateName = None
        self._TimeSections = None

    @property
    def TemplateName(self):
        r"""模板名称， 不修改名称时，不需要带该字段
        :rtype: str
        """
        return self._TemplateName

    @TemplateName.setter
    def TemplateName(self, TemplateName):
        self._TemplateName = TemplateName

    @property
    def TimeSections(self):
        r"""上云时间段，不修改名称时，不需要带该字段
        :rtype: list of RecordTemplateTimeSections
        """
        return self._TimeSections

    @TimeSections.setter
    def TimeSections(self, TimeSections):
        self._TimeSections = TimeSections


    def _deserialize(self, params):
        self._TemplateName = params.get("TemplateName")
        if params.get("TimeSections") is not None:
            self._TimeSections = []
            for item in params.get("TimeSections"):
                obj = RecordTemplateTimeSections()
                obj._deserialize(item)
                self._TimeSections.append(obj)
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class UpdateRecordTemplateRequest(AbstractModel):
    r"""UpdateRecordTemplate请求参数结构体

    """

    def __init__(self):
        r"""
        :param _TemplateId: 模板ID
        :type TemplateId: str
        :param _Mod: 修改内容
        :type Mod: :class:`tencentcloud.iss.v20230517.models.UpdateRecordTemplateData`
        """
        self._TemplateId = None
        self._Mod = None

    @property
    def TemplateId(self):
        r"""模板ID
        :rtype: str
        """
        return self._TemplateId

    @TemplateId.setter
    def TemplateId(self, TemplateId):
        self._TemplateId = TemplateId

    @property
    def Mod(self):
        r"""修改内容
        :rtype: :class:`tencentcloud.iss.v20230517.models.UpdateRecordTemplateData`
        """
        return self._Mod

    @Mod.setter
    def Mod(self, Mod):
        self._Mod = Mod


    def _deserialize(self, params):
        self._TemplateId = params.get("TemplateId")
        if params.get("Mod") is not None:
            self._Mod = UpdateRecordTemplateData()
            self._Mod._deserialize(params.get("Mod"))
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class UpdateRecordTemplateResponse(AbstractModel):
    r"""UpdateRecordTemplate返回参数结构体

    """

    def __init__(self):
        r"""
        :param _Data: 返回结果
        :type Data: :class:`tencentcloud.iss.v20230517.models.RecordTemplateInfo`
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._Data = None
        self._RequestId = None

    @property
    def Data(self):
        r"""返回结果
        :rtype: :class:`tencentcloud.iss.v20230517.models.RecordTemplateInfo`
        """
        return self._Data

    @Data.setter
    def Data(self, Data):
        self._Data = Data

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
        if params.get("Data") is not None:
            self._Data = RecordTemplateInfo()
            self._Data._deserialize(params.get("Data"))
        self._RequestId = params.get("RequestId")


class UpdateUserDeviceRequest(AbstractModel):
    r"""UpdateUserDevice请求参数结构体

    """

    def __init__(self):
        r"""
        :param _DeviceId: <p>设备ID（从获取设备列表接口ListDevices中获取）</p><p>取值参考：<a href="https://cloud.tencent.com/document/api/1344/95871">ListDevices</a></p>
        :type DeviceId: str
        :param _Name: <p>设备名称（仅支持中文、英文、数字、空格、中英文括号、_、-, 长度不超过128位）</p>
        :type Name: str
        :param _TransportProtocol: <p>设备流传输协议，仅国标设备有效，填0则不做更改（1:UDP,2:TCP）</p>
        :type TransportProtocol: int
        :param _Password: <p>设备密码（仅国标设备支持，长度不超过 64 位）</p>
        :type Password: str
        :param _Description: <p>设备描述（长度不超过128位）</p>
        :type Description: str
        :param _Ip: <p>设备接入IP（已不再使用，保留用于兼容，可忽略）</p>
        :type Ip: str
        :param _Port: <p>设备Port（已不再使用，保留用于兼容，可忽略）</p>
        :type Port: int
        :param _Username: <p>设备用户名（已不再使用，保留用于兼容，可忽略）</p>
        :type Username: str
        :param _ProtocolType: <p>网关设备接入协议（已不再使用，保留用于兼容，可忽略）</p>
        :type ProtocolType: int
        :param _AudioSwitch: <p>音频关开（0：关闭；1：开启）默认开启，关闭时丢弃音频</p>
        :type AudioSwitch: int
        :param _SubscribeSwitch: <p>订阅开关（0：关闭；1：开启）默认开启，开启状态下会订阅设备通道变化，仅国标NVR设备有效</p>
        :type SubscribeSwitch: int
        :param _SilentFrameSwitch: <p>是否开启静音帧（0：关闭；1 开启）</p>
        :type SilentFrameSwitch: int
        :param _TimeSyncSwitch: <p>时钟同步开关（仅国标设备生效）</p><p>枚举值：</p><ul><li>0： 关闭</li><li>1： 开启</li></ul><p>默认值： 1</p>
        :type TimeSyncSwitch: int
        """
        self._DeviceId = None
        self._Name = None
        self._TransportProtocol = None
        self._Password = None
        self._Description = None
        self._Ip = None
        self._Port = None
        self._Username = None
        self._ProtocolType = None
        self._AudioSwitch = None
        self._SubscribeSwitch = None
        self._SilentFrameSwitch = None
        self._TimeSyncSwitch = None

    @property
    def DeviceId(self):
        r"""<p>设备ID（从获取设备列表接口ListDevices中获取）</p><p>取值参考：<a href="https://cloud.tencent.com/document/api/1344/95871">ListDevices</a></p>
        :rtype: str
        """
        return self._DeviceId

    @DeviceId.setter
    def DeviceId(self, DeviceId):
        self._DeviceId = DeviceId

    @property
    def Name(self):
        r"""<p>设备名称（仅支持中文、英文、数字、空格、中英文括号、_、-, 长度不超过128位）</p>
        :rtype: str
        """
        return self._Name

    @Name.setter
    def Name(self, Name):
        self._Name = Name

    @property
    def TransportProtocol(self):
        r"""<p>设备流传输协议，仅国标设备有效，填0则不做更改（1:UDP,2:TCP）</p>
        :rtype: int
        """
        return self._TransportProtocol

    @TransportProtocol.setter
    def TransportProtocol(self, TransportProtocol):
        self._TransportProtocol = TransportProtocol

    @property
    def Password(self):
        r"""<p>设备密码（仅国标设备支持，长度不超过 64 位）</p>
        :rtype: str
        """
        return self._Password

    @Password.setter
    def Password(self, Password):
        self._Password = Password

    @property
    def Description(self):
        r"""<p>设备描述（长度不超过128位）</p>
        :rtype: str
        """
        return self._Description

    @Description.setter
    def Description(self, Description):
        self._Description = Description

    @property
    def Ip(self):
        r"""<p>设备接入IP（已不再使用，保留用于兼容，可忽略）</p>
        :rtype: str
        """
        return self._Ip

    @Ip.setter
    def Ip(self, Ip):
        self._Ip = Ip

    @property
    def Port(self):
        r"""<p>设备Port（已不再使用，保留用于兼容，可忽略）</p>
        :rtype: int
        """
        return self._Port

    @Port.setter
    def Port(self, Port):
        self._Port = Port

    @property
    def Username(self):
        r"""<p>设备用户名（已不再使用，保留用于兼容，可忽略）</p>
        :rtype: str
        """
        return self._Username

    @Username.setter
    def Username(self, Username):
        self._Username = Username

    @property
    def ProtocolType(self):
        r"""<p>网关设备接入协议（已不再使用，保留用于兼容，可忽略）</p>
        :rtype: int
        """
        return self._ProtocolType

    @ProtocolType.setter
    def ProtocolType(self, ProtocolType):
        self._ProtocolType = ProtocolType

    @property
    def AudioSwitch(self):
        r"""<p>音频关开（0：关闭；1：开启）默认开启，关闭时丢弃音频</p>
        :rtype: int
        """
        return self._AudioSwitch

    @AudioSwitch.setter
    def AudioSwitch(self, AudioSwitch):
        self._AudioSwitch = AudioSwitch

    @property
    def SubscribeSwitch(self):
        r"""<p>订阅开关（0：关闭；1：开启）默认开启，开启状态下会订阅设备通道变化，仅国标NVR设备有效</p>
        :rtype: int
        """
        return self._SubscribeSwitch

    @SubscribeSwitch.setter
    def SubscribeSwitch(self, SubscribeSwitch):
        self._SubscribeSwitch = SubscribeSwitch

    @property
    def SilentFrameSwitch(self):
        r"""<p>是否开启静音帧（0：关闭；1 开启）</p>
        :rtype: int
        """
        return self._SilentFrameSwitch

    @SilentFrameSwitch.setter
    def SilentFrameSwitch(self, SilentFrameSwitch):
        self._SilentFrameSwitch = SilentFrameSwitch

    @property
    def TimeSyncSwitch(self):
        r"""<p>时钟同步开关（仅国标设备生效）</p><p>枚举值：</p><ul><li>0： 关闭</li><li>1： 开启</li></ul><p>默认值： 1</p>
        :rtype: int
        """
        return self._TimeSyncSwitch

    @TimeSyncSwitch.setter
    def TimeSyncSwitch(self, TimeSyncSwitch):
        self._TimeSyncSwitch = TimeSyncSwitch


    def _deserialize(self, params):
        self._DeviceId = params.get("DeviceId")
        self._Name = params.get("Name")
        self._TransportProtocol = params.get("TransportProtocol")
        self._Password = params.get("Password")
        self._Description = params.get("Description")
        self._Ip = params.get("Ip")
        self._Port = params.get("Port")
        self._Username = params.get("Username")
        self._ProtocolType = params.get("ProtocolType")
        self._AudioSwitch = params.get("AudioSwitch")
        self._SubscribeSwitch = params.get("SubscribeSwitch")
        self._SilentFrameSwitch = params.get("SilentFrameSwitch")
        self._TimeSyncSwitch = params.get("TimeSyncSwitch")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class UpdateUserDeviceResponse(AbstractModel):
    r"""UpdateUserDevice返回参数结构体

    """

    def __init__(self):
        r"""
        :param _Data: <p>返回数据</p>
        :type Data: :class:`tencentcloud.iss.v20230517.models.UpdateDeviceData`
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._Data = None
        self._RequestId = None

    @property
    def Data(self):
        r"""<p>返回数据</p>
        :rtype: :class:`tencentcloud.iss.v20230517.models.UpdateDeviceData`
        """
        return self._Data

    @Data.setter
    def Data(self, Data):
        self._Data = Data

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
        if params.get("Data") is not None:
            self._Data = UpdateDeviceData()
            self._Data._deserialize(params.get("Data"))
        self._RequestId = params.get("RequestId")


class VLPlanInfo(AbstractModel):
    r"""视觉理解计划信息

    """

    def __init__(self):
        r"""
        :param _VLPlanId: <p>计划ID</p>
        :type VLPlanId: str
        :param _Name: <p>计划名称</p>
        :type Name: str
        :param _Describe: <p>计划描述</p>
        :type Describe: str
        :param _VLTemplateId: <p>视觉理解模板ID</p>
        :type VLTemplateId: str
        :param _Callback: <p>回调通知配置</p>
        :type Callback: :class:`tencentcloud.iss.v20230517.models.CallbackURL`
        :param _FileExpires: <p>文件过期时间（秒）</p>
        :type FileExpires: int
        :param _ChannelCount: <p>计划包含的通道数量</p>
        :type ChannelCount: int
        :param _CreatedAt: <p>创建时间</p>
        :type CreatedAt: str
        :param _UpdatedAt: <p>最近一次更新时间</p>
        :type UpdatedAt: str
        """
        self._VLPlanId = None
        self._Name = None
        self._Describe = None
        self._VLTemplateId = None
        self._Callback = None
        self._FileExpires = None
        self._ChannelCount = None
        self._CreatedAt = None
        self._UpdatedAt = None

    @property
    def VLPlanId(self):
        r"""<p>计划ID</p>
        :rtype: str
        """
        return self._VLPlanId

    @VLPlanId.setter
    def VLPlanId(self, VLPlanId):
        self._VLPlanId = VLPlanId

    @property
    def Name(self):
        r"""<p>计划名称</p>
        :rtype: str
        """
        return self._Name

    @Name.setter
    def Name(self, Name):
        self._Name = Name

    @property
    def Describe(self):
        r"""<p>计划描述</p>
        :rtype: str
        """
        return self._Describe

    @Describe.setter
    def Describe(self, Describe):
        self._Describe = Describe

    @property
    def VLTemplateId(self):
        r"""<p>视觉理解模板ID</p>
        :rtype: str
        """
        return self._VLTemplateId

    @VLTemplateId.setter
    def VLTemplateId(self, VLTemplateId):
        self._VLTemplateId = VLTemplateId

    @property
    def Callback(self):
        r"""<p>回调通知配置</p>
        :rtype: :class:`tencentcloud.iss.v20230517.models.CallbackURL`
        """
        return self._Callback

    @Callback.setter
    def Callback(self, Callback):
        self._Callback = Callback

    @property
    def FileExpires(self):
        r"""<p>文件过期时间（秒）</p>
        :rtype: int
        """
        return self._FileExpires

    @FileExpires.setter
    def FileExpires(self, FileExpires):
        self._FileExpires = FileExpires

    @property
    def ChannelCount(self):
        r"""<p>计划包含的通道数量</p>
        :rtype: int
        """
        return self._ChannelCount

    @ChannelCount.setter
    def ChannelCount(self, ChannelCount):
        self._ChannelCount = ChannelCount

    @property
    def CreatedAt(self):
        r"""<p>创建时间</p>
        :rtype: str
        """
        return self._CreatedAt

    @CreatedAt.setter
    def CreatedAt(self, CreatedAt):
        self._CreatedAt = CreatedAt

    @property
    def UpdatedAt(self):
        r"""<p>最近一次更新时间</p>
        :rtype: str
        """
        return self._UpdatedAt

    @UpdatedAt.setter
    def UpdatedAt(self, UpdatedAt):
        self._UpdatedAt = UpdatedAt


    def _deserialize(self, params):
        self._VLPlanId = params.get("VLPlanId")
        self._Name = params.get("Name")
        self._Describe = params.get("Describe")
        self._VLTemplateId = params.get("VLTemplateId")
        if params.get("Callback") is not None:
            self._Callback = CallbackURL()
            self._Callback._deserialize(params.get("Callback"))
        self._FileExpires = params.get("FileExpires")
        self._ChannelCount = params.get("ChannelCount")
        self._CreatedAt = params.get("CreatedAt")
        self._UpdatedAt = params.get("UpdatedAt")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class VLPlanResultDetailInfo(AbstractModel):
    r"""视觉理解计划结果详情

    """

    def __init__(self):
        r"""
        :param _VLPlanResultId: <p>分析结果 ID</p>
        :type VLPlanResultId: str
        :param _MediaType: <p>媒体类型，当前固定为 image</p>
        :type MediaType: str
        :param _VLPlanId: <p>所属分析计划 ID</p>
        :type VLPlanId: str
        :param _VLPlanName: <p>计划名称</p>
        :type VLPlanName: str
        :param _ChannelId: <p>通道 ID</p>
        :type ChannelId: str
        :param _ChannelName: <p>通道名称</p>
        :type ChannelName: str
        :param _DeviceId: <p>设备 ID</p>
        :type DeviceId: str
        :param _DeviceName: <p>设备名称</p>
        :type DeviceName: str
        :param _OrganizationId: <p>所属组织 ID</p>
        :type OrganizationId: str
        :param _OrganizationName: <p>所属组织名称</p>
        :type OrganizationName: str
        :param _VLResultTimestamp: <p>分析时间戳（秒）</p>
        :type VLResultTimestamp: int
        :param _SnapshotTimestamp: <p>图片模式截图时间戳（秒）</p>
        :type SnapshotTimestamp: int
        :param _VideoStartTimestamp: <p>视频片段开始时间戳（秒）</p>
        :type VideoStartTimestamp: int
        :param _VideoEndTimestamp: <p>视频片段结束时间戳（秒）</p>
        :type VideoEndTimestamp: int
        :param _BilledFrameCount: <p>视频模式计费帧数</p>
        :type BilledFrameCount: int
        :param _Content: <p>AI 分析结果内容（JSON 字符串）</p>
        :type Content: str
        :param _ImageUrl: <p>截图临时下载 URL（有效期 300 秒）</p>
        :type ImageUrl: str
        :param _ImageUrlExpire: <p>截图 URL 有效期（秒）</p>
        :type ImageUrlExpire: int
        :param _CreatedAt: <p>创建时间，格式 2006-01-02 15:04:05</p>
        :type CreatedAt: str
        :param _UpdatedAt: <p>更新时间，格式 2006-01-02 15:04:05</p>
        :type UpdatedAt: str
        """
        self._VLPlanResultId = None
        self._MediaType = None
        self._VLPlanId = None
        self._VLPlanName = None
        self._ChannelId = None
        self._ChannelName = None
        self._DeviceId = None
        self._DeviceName = None
        self._OrganizationId = None
        self._OrganizationName = None
        self._VLResultTimestamp = None
        self._SnapshotTimestamp = None
        self._VideoStartTimestamp = None
        self._VideoEndTimestamp = None
        self._BilledFrameCount = None
        self._Content = None
        self._ImageUrl = None
        self._ImageUrlExpire = None
        self._CreatedAt = None
        self._UpdatedAt = None

    @property
    def VLPlanResultId(self):
        r"""<p>分析结果 ID</p>
        :rtype: str
        """
        return self._VLPlanResultId

    @VLPlanResultId.setter
    def VLPlanResultId(self, VLPlanResultId):
        self._VLPlanResultId = VLPlanResultId

    @property
    def MediaType(self):
        r"""<p>媒体类型，当前固定为 image</p>
        :rtype: str
        """
        return self._MediaType

    @MediaType.setter
    def MediaType(self, MediaType):
        self._MediaType = MediaType

    @property
    def VLPlanId(self):
        r"""<p>所属分析计划 ID</p>
        :rtype: str
        """
        return self._VLPlanId

    @VLPlanId.setter
    def VLPlanId(self, VLPlanId):
        self._VLPlanId = VLPlanId

    @property
    def VLPlanName(self):
        r"""<p>计划名称</p>
        :rtype: str
        """
        return self._VLPlanName

    @VLPlanName.setter
    def VLPlanName(self, VLPlanName):
        self._VLPlanName = VLPlanName

    @property
    def ChannelId(self):
        r"""<p>通道 ID</p>
        :rtype: str
        """
        return self._ChannelId

    @ChannelId.setter
    def ChannelId(self, ChannelId):
        self._ChannelId = ChannelId

    @property
    def ChannelName(self):
        r"""<p>通道名称</p>
        :rtype: str
        """
        return self._ChannelName

    @ChannelName.setter
    def ChannelName(self, ChannelName):
        self._ChannelName = ChannelName

    @property
    def DeviceId(self):
        r"""<p>设备 ID</p>
        :rtype: str
        """
        return self._DeviceId

    @DeviceId.setter
    def DeviceId(self, DeviceId):
        self._DeviceId = DeviceId

    @property
    def DeviceName(self):
        r"""<p>设备名称</p>
        :rtype: str
        """
        return self._DeviceName

    @DeviceName.setter
    def DeviceName(self, DeviceName):
        self._DeviceName = DeviceName

    @property
    def OrganizationId(self):
        r"""<p>所属组织 ID</p>
        :rtype: str
        """
        return self._OrganizationId

    @OrganizationId.setter
    def OrganizationId(self, OrganizationId):
        self._OrganizationId = OrganizationId

    @property
    def OrganizationName(self):
        r"""<p>所属组织名称</p>
        :rtype: str
        """
        return self._OrganizationName

    @OrganizationName.setter
    def OrganizationName(self, OrganizationName):
        self._OrganizationName = OrganizationName

    @property
    def VLResultTimestamp(self):
        r"""<p>分析时间戳（秒）</p>
        :rtype: int
        """
        return self._VLResultTimestamp

    @VLResultTimestamp.setter
    def VLResultTimestamp(self, VLResultTimestamp):
        self._VLResultTimestamp = VLResultTimestamp

    @property
    def SnapshotTimestamp(self):
        r"""<p>图片模式截图时间戳（秒）</p>
        :rtype: int
        """
        return self._SnapshotTimestamp

    @SnapshotTimestamp.setter
    def SnapshotTimestamp(self, SnapshotTimestamp):
        self._SnapshotTimestamp = SnapshotTimestamp

    @property
    def VideoStartTimestamp(self):
        r"""<p>视频片段开始时间戳（秒）</p>
        :rtype: int
        """
        return self._VideoStartTimestamp

    @VideoStartTimestamp.setter
    def VideoStartTimestamp(self, VideoStartTimestamp):
        self._VideoStartTimestamp = VideoStartTimestamp

    @property
    def VideoEndTimestamp(self):
        r"""<p>视频片段结束时间戳（秒）</p>
        :rtype: int
        """
        return self._VideoEndTimestamp

    @VideoEndTimestamp.setter
    def VideoEndTimestamp(self, VideoEndTimestamp):
        self._VideoEndTimestamp = VideoEndTimestamp

    @property
    def BilledFrameCount(self):
        r"""<p>视频模式计费帧数</p>
        :rtype: int
        """
        return self._BilledFrameCount

    @BilledFrameCount.setter
    def BilledFrameCount(self, BilledFrameCount):
        self._BilledFrameCount = BilledFrameCount

    @property
    def Content(self):
        r"""<p>AI 分析结果内容（JSON 字符串）</p>
        :rtype: str
        """
        return self._Content

    @Content.setter
    def Content(self, Content):
        self._Content = Content

    @property
    def ImageUrl(self):
        r"""<p>截图临时下载 URL（有效期 300 秒）</p>
        :rtype: str
        """
        return self._ImageUrl

    @ImageUrl.setter
    def ImageUrl(self, ImageUrl):
        self._ImageUrl = ImageUrl

    @property
    def ImageUrlExpire(self):
        r"""<p>截图 URL 有效期（秒）</p>
        :rtype: int
        """
        return self._ImageUrlExpire

    @ImageUrlExpire.setter
    def ImageUrlExpire(self, ImageUrlExpire):
        self._ImageUrlExpire = ImageUrlExpire

    @property
    def CreatedAt(self):
        r"""<p>创建时间，格式 2006-01-02 15:04:05</p>
        :rtype: str
        """
        return self._CreatedAt

    @CreatedAt.setter
    def CreatedAt(self, CreatedAt):
        self._CreatedAt = CreatedAt

    @property
    def UpdatedAt(self):
        r"""<p>更新时间，格式 2006-01-02 15:04:05</p>
        :rtype: str
        """
        return self._UpdatedAt

    @UpdatedAt.setter
    def UpdatedAt(self, UpdatedAt):
        self._UpdatedAt = UpdatedAt


    def _deserialize(self, params):
        self._VLPlanResultId = params.get("VLPlanResultId")
        self._MediaType = params.get("MediaType")
        self._VLPlanId = params.get("VLPlanId")
        self._VLPlanName = params.get("VLPlanName")
        self._ChannelId = params.get("ChannelId")
        self._ChannelName = params.get("ChannelName")
        self._DeviceId = params.get("DeviceId")
        self._DeviceName = params.get("DeviceName")
        self._OrganizationId = params.get("OrganizationId")
        self._OrganizationName = params.get("OrganizationName")
        self._VLResultTimestamp = params.get("VLResultTimestamp")
        self._SnapshotTimestamp = params.get("SnapshotTimestamp")
        self._VideoStartTimestamp = params.get("VideoStartTimestamp")
        self._VideoEndTimestamp = params.get("VideoEndTimestamp")
        self._BilledFrameCount = params.get("BilledFrameCount")
        self._Content = params.get("Content")
        self._ImageUrl = params.get("ImageUrl")
        self._ImageUrlExpire = params.get("ImageUrlExpire")
        self._CreatedAt = params.get("CreatedAt")
        self._UpdatedAt = params.get("UpdatedAt")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class VLPlanResultInfo(AbstractModel):
    r"""视觉理解计划结果信息

    """

    def __init__(self):
        r"""
        :param _VLPlanResultId: <p>分析结果 ID</p>
        :type VLPlanResultId: str
        :param _VLPlanId: <p>所属分析计划 ID</p>
        :type VLPlanId: str
        :param _VLPlanName: <p>计划名称</p>
        :type VLPlanName: str
        :param _ChannelId: <p>通道 ID</p>
        :type ChannelId: str
        :param _ChannelName: <p>通道名称</p>
        :type ChannelName: str
        :param _AnalysisMode: <p>分析模式：image=图片模式，video=视频模式（预留）</p>
        :type AnalysisMode: str
        :param _VLResultTimestamp: <p>分析时间戳（秒）</p>
        :type VLResultTimestamp: int
        :param _SnapshotTimestamp: <p>截图时间戳</p>
        :type SnapshotTimestamp: int
        :param _VideoStartTimestamp: <p>视频开始时间戳</p>
        :type VideoStartTimestamp: int
        :param _VideoEndTimestamp: <p>视频结束时间戳</p>
        :type VideoEndTimestamp: int
        :param _BilledFrameCount: <p>视频模式计费帧数</p>
        :type BilledFrameCount: int
        :param _Content: <p>AI 分析结果内容（JSON 字符串）</p>
        :type Content: str
        :param _CreatedAt: <p>创建时间，格式 2006-01-02 15:04:05</p>
        :type CreatedAt: str
        :param _UpdatedAt: <p>更新时间，格式 2006-01-02 15:04:05</p>
        :type UpdatedAt: str
        """
        self._VLPlanResultId = None
        self._VLPlanId = None
        self._VLPlanName = None
        self._ChannelId = None
        self._ChannelName = None
        self._AnalysisMode = None
        self._VLResultTimestamp = None
        self._SnapshotTimestamp = None
        self._VideoStartTimestamp = None
        self._VideoEndTimestamp = None
        self._BilledFrameCount = None
        self._Content = None
        self._CreatedAt = None
        self._UpdatedAt = None

    @property
    def VLPlanResultId(self):
        r"""<p>分析结果 ID</p>
        :rtype: str
        """
        return self._VLPlanResultId

    @VLPlanResultId.setter
    def VLPlanResultId(self, VLPlanResultId):
        self._VLPlanResultId = VLPlanResultId

    @property
    def VLPlanId(self):
        r"""<p>所属分析计划 ID</p>
        :rtype: str
        """
        return self._VLPlanId

    @VLPlanId.setter
    def VLPlanId(self, VLPlanId):
        self._VLPlanId = VLPlanId

    @property
    def VLPlanName(self):
        r"""<p>计划名称</p>
        :rtype: str
        """
        return self._VLPlanName

    @VLPlanName.setter
    def VLPlanName(self, VLPlanName):
        self._VLPlanName = VLPlanName

    @property
    def ChannelId(self):
        r"""<p>通道 ID</p>
        :rtype: str
        """
        return self._ChannelId

    @ChannelId.setter
    def ChannelId(self, ChannelId):
        self._ChannelId = ChannelId

    @property
    def ChannelName(self):
        r"""<p>通道名称</p>
        :rtype: str
        """
        return self._ChannelName

    @ChannelName.setter
    def ChannelName(self, ChannelName):
        self._ChannelName = ChannelName

    @property
    def AnalysisMode(self):
        r"""<p>分析模式：image=图片模式，video=视频模式（预留）</p>
        :rtype: str
        """
        return self._AnalysisMode

    @AnalysisMode.setter
    def AnalysisMode(self, AnalysisMode):
        self._AnalysisMode = AnalysisMode

    @property
    def VLResultTimestamp(self):
        r"""<p>分析时间戳（秒）</p>
        :rtype: int
        """
        return self._VLResultTimestamp

    @VLResultTimestamp.setter
    def VLResultTimestamp(self, VLResultTimestamp):
        self._VLResultTimestamp = VLResultTimestamp

    @property
    def SnapshotTimestamp(self):
        r"""<p>截图时间戳</p>
        :rtype: int
        """
        return self._SnapshotTimestamp

    @SnapshotTimestamp.setter
    def SnapshotTimestamp(self, SnapshotTimestamp):
        self._SnapshotTimestamp = SnapshotTimestamp

    @property
    def VideoStartTimestamp(self):
        r"""<p>视频开始时间戳</p>
        :rtype: int
        """
        return self._VideoStartTimestamp

    @VideoStartTimestamp.setter
    def VideoStartTimestamp(self, VideoStartTimestamp):
        self._VideoStartTimestamp = VideoStartTimestamp

    @property
    def VideoEndTimestamp(self):
        r"""<p>视频结束时间戳</p>
        :rtype: int
        """
        return self._VideoEndTimestamp

    @VideoEndTimestamp.setter
    def VideoEndTimestamp(self, VideoEndTimestamp):
        self._VideoEndTimestamp = VideoEndTimestamp

    @property
    def BilledFrameCount(self):
        r"""<p>视频模式计费帧数</p>
        :rtype: int
        """
        return self._BilledFrameCount

    @BilledFrameCount.setter
    def BilledFrameCount(self, BilledFrameCount):
        self._BilledFrameCount = BilledFrameCount

    @property
    def Content(self):
        r"""<p>AI 分析结果内容（JSON 字符串）</p>
        :rtype: str
        """
        return self._Content

    @Content.setter
    def Content(self, Content):
        self._Content = Content

    @property
    def CreatedAt(self):
        r"""<p>创建时间，格式 2006-01-02 15:04:05</p>
        :rtype: str
        """
        return self._CreatedAt

    @CreatedAt.setter
    def CreatedAt(self, CreatedAt):
        self._CreatedAt = CreatedAt

    @property
    def UpdatedAt(self):
        r"""<p>更新时间，格式 2006-01-02 15:04:05</p>
        :rtype: str
        """
        return self._UpdatedAt

    @UpdatedAt.setter
    def UpdatedAt(self, UpdatedAt):
        self._UpdatedAt = UpdatedAt


    def _deserialize(self, params):
        self._VLPlanResultId = params.get("VLPlanResultId")
        self._VLPlanId = params.get("VLPlanId")
        self._VLPlanName = params.get("VLPlanName")
        self._ChannelId = params.get("ChannelId")
        self._ChannelName = params.get("ChannelName")
        self._AnalysisMode = params.get("AnalysisMode")
        self._VLResultTimestamp = params.get("VLResultTimestamp")
        self._SnapshotTimestamp = params.get("SnapshotTimestamp")
        self._VideoStartTimestamp = params.get("VideoStartTimestamp")
        self._VideoEndTimestamp = params.get("VideoEndTimestamp")
        self._BilledFrameCount = params.get("BilledFrameCount")
        self._Content = params.get("Content")
        self._CreatedAt = params.get("CreatedAt")
        self._UpdatedAt = params.get("UpdatedAt")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class VLPlanResultSnapshotImageUrlInfo(AbstractModel):
    r"""视觉理解计划源素材 URL 信息

    """

    def __init__(self):
        r"""
        :param _VLPlanResultId: <p>分析结果 ID</p>
        :type VLPlanResultId: str
        :param _SourceFileURL: <p>源素材下载 URL（失败时为空）</p>
        :type SourceFileURL: str
        :param _Expire: <p>URL 有效期（秒，失败时为 0）</p>
        :type Expire: int
        :param _ErrMsg: <p>错误信息（失败时有值）</p>
        :type ErrMsg: str
        """
        self._VLPlanResultId = None
        self._SourceFileURL = None
        self._Expire = None
        self._ErrMsg = None

    @property
    def VLPlanResultId(self):
        r"""<p>分析结果 ID</p>
        :rtype: str
        """
        return self._VLPlanResultId

    @VLPlanResultId.setter
    def VLPlanResultId(self, VLPlanResultId):
        self._VLPlanResultId = VLPlanResultId

    @property
    def SourceFileURL(self):
        r"""<p>源素材下载 URL（失败时为空）</p>
        :rtype: str
        """
        return self._SourceFileURL

    @SourceFileURL.setter
    def SourceFileURL(self, SourceFileURL):
        self._SourceFileURL = SourceFileURL

    @property
    def Expire(self):
        r"""<p>URL 有效期（秒，失败时为 0）</p>
        :rtype: int
        """
        return self._Expire

    @Expire.setter
    def Expire(self, Expire):
        self._Expire = Expire

    @property
    def ErrMsg(self):
        r"""<p>错误信息（失败时有值）</p>
        :rtype: str
        """
        return self._ErrMsg

    @ErrMsg.setter
    def ErrMsg(self, ErrMsg):
        self._ErrMsg = ErrMsg


    def _deserialize(self, params):
        self._VLPlanResultId = params.get("VLPlanResultId")
        self._SourceFileURL = params.get("SourceFileURL")
        self._Expire = params.get("Expire")
        self._ErrMsg = params.get("ErrMsg")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class VLTemplateInfo(AbstractModel):
    r"""视觉理解模板信息

    """

    def __init__(self):
        r"""
        :param _VLTemplateId: <p>模板ID</p>
        :type VLTemplateId: str
        :param _AIModel: <p>AI 模型</p><p>枚举值：</p><ul><li>IVC-G： 视图默认大模型</li></ul>
        :type AIModel: str
        :param _Name: <p>AI场景名称</p>
        :type Name: str
        :param _Describe: <p>AI场景描述</p>
        :type Describe: str
        :param _Prompt: <p>提示词</p>
        :type Prompt: str
        :param _AnalysisMode: <p>分析模式</p><p>枚举值：</p><ul><li>image： 图片模式</li><li>video： 视频模式</li></ul>
        :type AnalysisMode: str
        :param _ImageConfig: <p>图片场景配置</p>
        :type ImageConfig: :class:`tencentcloud.iss.v20230517.models.ImageSceneInfo`
        :param _Times: <p>生效时段列表</p>
        :type Times: list of EffectiveTime
        :param _CreatedAt: <p>创建时间</p>
        :type CreatedAt: str
        :param _UpdatedAt: <p>最近一次更新时间</p>
        :type UpdatedAt: str
        :param _IsUsed: <p>是否关联到视觉理解计划</p>
        :type IsUsed: bool
        :param _VideoConfig: <p>视频场景配置</p>
        :type VideoConfig: :class:`tencentcloud.iss.v20230517.models.VideoSceneInfo`
        """
        self._VLTemplateId = None
        self._AIModel = None
        self._Name = None
        self._Describe = None
        self._Prompt = None
        self._AnalysisMode = None
        self._ImageConfig = None
        self._Times = None
        self._CreatedAt = None
        self._UpdatedAt = None
        self._IsUsed = None
        self._VideoConfig = None

    @property
    def VLTemplateId(self):
        r"""<p>模板ID</p>
        :rtype: str
        """
        return self._VLTemplateId

    @VLTemplateId.setter
    def VLTemplateId(self, VLTemplateId):
        self._VLTemplateId = VLTemplateId

    @property
    def AIModel(self):
        r"""<p>AI 模型</p><p>枚举值：</p><ul><li>IVC-G： 视图默认大模型</li></ul>
        :rtype: str
        """
        return self._AIModel

    @AIModel.setter
    def AIModel(self, AIModel):
        self._AIModel = AIModel

    @property
    def Name(self):
        r"""<p>AI场景名称</p>
        :rtype: str
        """
        return self._Name

    @Name.setter
    def Name(self, Name):
        self._Name = Name

    @property
    def Describe(self):
        r"""<p>AI场景描述</p>
        :rtype: str
        """
        return self._Describe

    @Describe.setter
    def Describe(self, Describe):
        self._Describe = Describe

    @property
    def Prompt(self):
        r"""<p>提示词</p>
        :rtype: str
        """
        return self._Prompt

    @Prompt.setter
    def Prompt(self, Prompt):
        self._Prompt = Prompt

    @property
    def AnalysisMode(self):
        r"""<p>分析模式</p><p>枚举值：</p><ul><li>image： 图片模式</li><li>video： 视频模式</li></ul>
        :rtype: str
        """
        return self._AnalysisMode

    @AnalysisMode.setter
    def AnalysisMode(self, AnalysisMode):
        self._AnalysisMode = AnalysisMode

    @property
    def ImageConfig(self):
        r"""<p>图片场景配置</p>
        :rtype: :class:`tencentcloud.iss.v20230517.models.ImageSceneInfo`
        """
        return self._ImageConfig

    @ImageConfig.setter
    def ImageConfig(self, ImageConfig):
        self._ImageConfig = ImageConfig

    @property
    def Times(self):
        r"""<p>生效时段列表</p>
        :rtype: list of EffectiveTime
        """
        return self._Times

    @Times.setter
    def Times(self, Times):
        self._Times = Times

    @property
    def CreatedAt(self):
        r"""<p>创建时间</p>
        :rtype: str
        """
        return self._CreatedAt

    @CreatedAt.setter
    def CreatedAt(self, CreatedAt):
        self._CreatedAt = CreatedAt

    @property
    def UpdatedAt(self):
        r"""<p>最近一次更新时间</p>
        :rtype: str
        """
        return self._UpdatedAt

    @UpdatedAt.setter
    def UpdatedAt(self, UpdatedAt):
        self._UpdatedAt = UpdatedAt

    @property
    def IsUsed(self):
        r"""<p>是否关联到视觉理解计划</p>
        :rtype: bool
        """
        return self._IsUsed

    @IsUsed.setter
    def IsUsed(self, IsUsed):
        self._IsUsed = IsUsed

    @property
    def VideoConfig(self):
        r"""<p>视频场景配置</p>
        :rtype: :class:`tencentcloud.iss.v20230517.models.VideoSceneInfo`
        """
        return self._VideoConfig

    @VideoConfig.setter
    def VideoConfig(self, VideoConfig):
        self._VideoConfig = VideoConfig


    def _deserialize(self, params):
        self._VLTemplateId = params.get("VLTemplateId")
        self._AIModel = params.get("AIModel")
        self._Name = params.get("Name")
        self._Describe = params.get("Describe")
        self._Prompt = params.get("Prompt")
        self._AnalysisMode = params.get("AnalysisMode")
        if params.get("ImageConfig") is not None:
            self._ImageConfig = ImageSceneInfo()
            self._ImageConfig._deserialize(params.get("ImageConfig"))
        if params.get("Times") is not None:
            self._Times = []
            for item in params.get("Times"):
                obj = EffectiveTime()
                obj._deserialize(item)
                self._Times.append(obj)
        self._CreatedAt = params.get("CreatedAt")
        self._UpdatedAt = params.get("UpdatedAt")
        self._IsUsed = params.get("IsUsed")
        if params.get("VideoConfig") is not None:
            self._VideoConfig = VideoSceneInfo()
            self._VideoConfig._deserialize(params.get("VideoConfig"))
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class VideoDownloadTask(AbstractModel):
    r"""本地录像下载任务

    """

    def __init__(self):
        r"""
        :param _DownloadTaskId: <p>下载任务 ID</p>
        :type DownloadTaskId: str
        :param _ChannelId: <p>通道 ID</p>
        :type ChannelId: str
        :param _ChannelName: <p>通道名称</p>
        :type ChannelName: str
        :param _ChannelCode: <p>通道编码</p>
        :type ChannelCode: str
        :param _DeviceName: <p>设备名称</p>
        :type DeviceName: str
        :param _DeviceCode: <p>设备编码</p>
        :type DeviceCode: str
        :param _Status: <p>任务状态（0：未执行；1：执行中；2 任务完成；<br>3：任务失败）</p>
        :type Status: int
        :param _VideoTimeSection: <p>下载录像时间段</p>
        :type VideoTimeSection: str
        :param _Scale: <p>倍速</p>
        :type Scale: int
        :param _DownloadTime: <p>下载时长</p><p>单位：秒</p>
        :type DownloadTime: int
        :param _VideoSize: <p>录像大小</p><p>单位：字节（Byte）</p>
        :type VideoSize: int
        :param _StartTime: <p>任务开始时间</p>
        :type StartTime: str
        :param _EndTime: <p>任务结束时间</p>
        :type EndTime: str
        :param _FileDownloadUrl: <p>文件下载地址</p>
        :type FileDownloadUrl: str
        :param _FailedReason: <p>失败原因</p>
        :type FailedReason: str
        :param _Expire: <p>生命周期规则，热存天数</p>
        :type Expire: int
        :param _PreviewUrl: <p>mp4预览地址</p>
        :type PreviewUrl: str
        """
        self._DownloadTaskId = None
        self._ChannelId = None
        self._ChannelName = None
        self._ChannelCode = None
        self._DeviceName = None
        self._DeviceCode = None
        self._Status = None
        self._VideoTimeSection = None
        self._Scale = None
        self._DownloadTime = None
        self._VideoSize = None
        self._StartTime = None
        self._EndTime = None
        self._FileDownloadUrl = None
        self._FailedReason = None
        self._Expire = None
        self._PreviewUrl = None

    @property
    def DownloadTaskId(self):
        r"""<p>下载任务 ID</p>
        :rtype: str
        """
        return self._DownloadTaskId

    @DownloadTaskId.setter
    def DownloadTaskId(self, DownloadTaskId):
        self._DownloadTaskId = DownloadTaskId

    @property
    def ChannelId(self):
        r"""<p>通道 ID</p>
        :rtype: str
        """
        return self._ChannelId

    @ChannelId.setter
    def ChannelId(self, ChannelId):
        self._ChannelId = ChannelId

    @property
    def ChannelName(self):
        r"""<p>通道名称</p>
        :rtype: str
        """
        return self._ChannelName

    @ChannelName.setter
    def ChannelName(self, ChannelName):
        self._ChannelName = ChannelName

    @property
    def ChannelCode(self):
        r"""<p>通道编码</p>
        :rtype: str
        """
        return self._ChannelCode

    @ChannelCode.setter
    def ChannelCode(self, ChannelCode):
        self._ChannelCode = ChannelCode

    @property
    def DeviceName(self):
        r"""<p>设备名称</p>
        :rtype: str
        """
        return self._DeviceName

    @DeviceName.setter
    def DeviceName(self, DeviceName):
        self._DeviceName = DeviceName

    @property
    def DeviceCode(self):
        r"""<p>设备编码</p>
        :rtype: str
        """
        return self._DeviceCode

    @DeviceCode.setter
    def DeviceCode(self, DeviceCode):
        self._DeviceCode = DeviceCode

    @property
    def Status(self):
        r"""<p>任务状态（0：未执行；1：执行中；2 任务完成；<br>3：任务失败）</p>
        :rtype: int
        """
        return self._Status

    @Status.setter
    def Status(self, Status):
        self._Status = Status

    @property
    def VideoTimeSection(self):
        r"""<p>下载录像时间段</p>
        :rtype: str
        """
        return self._VideoTimeSection

    @VideoTimeSection.setter
    def VideoTimeSection(self, VideoTimeSection):
        self._VideoTimeSection = VideoTimeSection

    @property
    def Scale(self):
        r"""<p>倍速</p>
        :rtype: int
        """
        return self._Scale

    @Scale.setter
    def Scale(self, Scale):
        self._Scale = Scale

    @property
    def DownloadTime(self):
        r"""<p>下载时长</p><p>单位：秒</p>
        :rtype: int
        """
        return self._DownloadTime

    @DownloadTime.setter
    def DownloadTime(self, DownloadTime):
        self._DownloadTime = DownloadTime

    @property
    def VideoSize(self):
        r"""<p>录像大小</p><p>单位：字节（Byte）</p>
        :rtype: int
        """
        return self._VideoSize

    @VideoSize.setter
    def VideoSize(self, VideoSize):
        self._VideoSize = VideoSize

    @property
    def StartTime(self):
        r"""<p>任务开始时间</p>
        :rtype: str
        """
        return self._StartTime

    @StartTime.setter
    def StartTime(self, StartTime):
        self._StartTime = StartTime

    @property
    def EndTime(self):
        r"""<p>任务结束时间</p>
        :rtype: str
        """
        return self._EndTime

    @EndTime.setter
    def EndTime(self, EndTime):
        self._EndTime = EndTime

    @property
    def FileDownloadUrl(self):
        r"""<p>文件下载地址</p>
        :rtype: str
        """
        return self._FileDownloadUrl

    @FileDownloadUrl.setter
    def FileDownloadUrl(self, FileDownloadUrl):
        self._FileDownloadUrl = FileDownloadUrl

    @property
    def FailedReason(self):
        r"""<p>失败原因</p>
        :rtype: str
        """
        return self._FailedReason

    @FailedReason.setter
    def FailedReason(self, FailedReason):
        self._FailedReason = FailedReason

    @property
    def Expire(self):
        r"""<p>生命周期规则，热存天数</p>
        :rtype: int
        """
        return self._Expire

    @Expire.setter
    def Expire(self, Expire):
        self._Expire = Expire

    @property
    def PreviewUrl(self):
        r"""<p>mp4预览地址</p>
        :rtype: str
        """
        return self._PreviewUrl

    @PreviewUrl.setter
    def PreviewUrl(self, PreviewUrl):
        self._PreviewUrl = PreviewUrl


    def _deserialize(self, params):
        self._DownloadTaskId = params.get("DownloadTaskId")
        self._ChannelId = params.get("ChannelId")
        self._ChannelName = params.get("ChannelName")
        self._ChannelCode = params.get("ChannelCode")
        self._DeviceName = params.get("DeviceName")
        self._DeviceCode = params.get("DeviceCode")
        self._Status = params.get("Status")
        self._VideoTimeSection = params.get("VideoTimeSection")
        self._Scale = params.get("Scale")
        self._DownloadTime = params.get("DownloadTime")
        self._VideoSize = params.get("VideoSize")
        self._StartTime = params.get("StartTime")
        self._EndTime = params.get("EndTime")
        self._FileDownloadUrl = params.get("FileDownloadUrl")
        self._FailedReason = params.get("FailedReason")
        self._Expire = params.get("Expire")
        self._PreviewUrl = params.get("PreviewUrl")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class VideoDownloadTaskData(AbstractModel):
    r"""录像下载任务数据结构

    """

    def __init__(self):
        r"""
        :param _DownloadTaskId: 下载任务ID
        :type DownloadTaskId: str
        """
        self._DownloadTaskId = None

    @property
    def DownloadTaskId(self):
        r"""下载任务ID
        :rtype: str
        """
        return self._DownloadTaskId

    @DownloadTaskId.setter
    def DownloadTaskId(self, DownloadTaskId):
        self._DownloadTaskId = DownloadTaskId


    def _deserialize(self, params):
        self._DownloadTaskId = params.get("DownloadTaskId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class VideoSceneInfo(AbstractModel):
    r"""视频场景配置

    """

    def __init__(self):
        r"""
        :param _Interval: <p>分析周期（秒）：每隔多少秒从云端录像中截取一个视频片段进行分析。例如 Interval=3600、Duration=600，表示每隔1小时 取一个 10 分钟的视频片段进行分析。需满足 Duration ≤ Interval，否则相邻片段将重叠。取值范围［5,86400］。</p>
        :type Interval: int
        :param _Duration: <p>分析片段时长（秒）：每次分析截取的视频片段长度，即单次分析覆盖的视频时长。取值范围［5,12800］。</p>
        :type Duration: int
        :param _Fps: <p>抽帧率（FPS）：在片段内每隔1/Fps 秒截取一帧进行分析。取值越大，分析越精细，单次分析的帧数越多。默认值1，取值范围［0.1,1</p>
        :type Fps: float
        """
        self._Interval = None
        self._Duration = None
        self._Fps = None

    @property
    def Interval(self):
        r"""<p>分析周期（秒）：每隔多少秒从云端录像中截取一个视频片段进行分析。例如 Interval=3600、Duration=600，表示每隔1小时 取一个 10 分钟的视频片段进行分析。需满足 Duration ≤ Interval，否则相邻片段将重叠。取值范围［5,86400］。</p>
        :rtype: int
        """
        return self._Interval

    @Interval.setter
    def Interval(self, Interval):
        self._Interval = Interval

    @property
    def Duration(self):
        r"""<p>分析片段时长（秒）：每次分析截取的视频片段长度，即单次分析覆盖的视频时长。取值范围［5,12800］。</p>
        :rtype: int
        """
        return self._Duration

    @Duration.setter
    def Duration(self, Duration):
        self._Duration = Duration

    @property
    def Fps(self):
        r"""<p>抽帧率（FPS）：在片段内每隔1/Fps 秒截取一帧进行分析。取值越大，分析越精细，单次分析的帧数越多。默认值1，取值范围［0.1,1</p>
        :rtype: float
        """
        return self._Fps

    @Fps.setter
    def Fps(self, Fps):
        self._Fps = Fps


    def _deserialize(self, params):
        self._Interval = params.get("Interval")
        self._Duration = params.get("Duration")
        self._Fps = params.get("Fps")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class VideoSnapshotConfigInfo(AbstractModel):
    r"""截图配置信息

    """

    def __init__(self):
        r"""
        :param _ConfigId: <p>截图配置Id</p>
        :type ConfigId: str
        :param _Name: <p>截图配置名称</p>
        :type Name: str
        :param _TemplateId: <p>截图模板Id</p>
        :type TemplateId: str
        :param _TemplateName: <p>截图模板名称</p>
        :type TemplateName: str
        :param _Type: <p>截图类型</p><p>枚举值：</p><ul><li>1： 实时截帧</li><li>2： 低频截帧</li></ul>
        :type Type: int
        :param _FileExpires: <p>图片存储天数</p><p>单位：天</p>
        :type FileExpires: int
        :param _Callback: <p>回调配置</p>
        :type Callback: :class:`tencentcloud.iss.v20230517.models.CallbackURL`
        :param _RelatedChannelCount: <p>截图配置关联的通道数</p>
        :type RelatedChannelCount: int
        :param _CreateTime: <p>创建时间</p>
        :type CreateTime: str
        :param _UpdateTime: <p>最近一次更新时间</p>
        :type UpdateTime: str
        """
        self._ConfigId = None
        self._Name = None
        self._TemplateId = None
        self._TemplateName = None
        self._Type = None
        self._FileExpires = None
        self._Callback = None
        self._RelatedChannelCount = None
        self._CreateTime = None
        self._UpdateTime = None

    @property
    def ConfigId(self):
        r"""<p>截图配置Id</p>
        :rtype: str
        """
        return self._ConfigId

    @ConfigId.setter
    def ConfigId(self, ConfigId):
        self._ConfigId = ConfigId

    @property
    def Name(self):
        r"""<p>截图配置名称</p>
        :rtype: str
        """
        return self._Name

    @Name.setter
    def Name(self, Name):
        self._Name = Name

    @property
    def TemplateId(self):
        r"""<p>截图模板Id</p>
        :rtype: str
        """
        return self._TemplateId

    @TemplateId.setter
    def TemplateId(self, TemplateId):
        self._TemplateId = TemplateId

    @property
    def TemplateName(self):
        r"""<p>截图模板名称</p>
        :rtype: str
        """
        return self._TemplateName

    @TemplateName.setter
    def TemplateName(self, TemplateName):
        self._TemplateName = TemplateName

    @property
    def Type(self):
        r"""<p>截图类型</p><p>枚举值：</p><ul><li>1： 实时截帧</li><li>2： 低频截帧</li></ul>
        :rtype: int
        """
        return self._Type

    @Type.setter
    def Type(self, Type):
        self._Type = Type

    @property
    def FileExpires(self):
        r"""<p>图片存储天数</p><p>单位：天</p>
        :rtype: int
        """
        return self._FileExpires

    @FileExpires.setter
    def FileExpires(self, FileExpires):
        self._FileExpires = FileExpires

    @property
    def Callback(self):
        r"""<p>回调配置</p>
        :rtype: :class:`tencentcloud.iss.v20230517.models.CallbackURL`
        """
        return self._Callback

    @Callback.setter
    def Callback(self, Callback):
        self._Callback = Callback

    @property
    def RelatedChannelCount(self):
        r"""<p>截图配置关联的通道数</p>
        :rtype: int
        """
        return self._RelatedChannelCount

    @RelatedChannelCount.setter
    def RelatedChannelCount(self, RelatedChannelCount):
        self._RelatedChannelCount = RelatedChannelCount

    @property
    def CreateTime(self):
        r"""<p>创建时间</p>
        :rtype: str
        """
        return self._CreateTime

    @CreateTime.setter
    def CreateTime(self, CreateTime):
        self._CreateTime = CreateTime

    @property
    def UpdateTime(self):
        r"""<p>最近一次更新时间</p>
        :rtype: str
        """
        return self._UpdateTime

    @UpdateTime.setter
    def UpdateTime(self, UpdateTime):
        self._UpdateTime = UpdateTime


    def _deserialize(self, params):
        self._ConfigId = params.get("ConfigId")
        self._Name = params.get("Name")
        self._TemplateId = params.get("TemplateId")
        self._TemplateName = params.get("TemplateName")
        self._Type = params.get("Type")
        self._FileExpires = params.get("FileExpires")
        if params.get("Callback") is not None:
            self._Callback = CallbackURL()
            self._Callback._deserialize(params.get("Callback"))
        self._RelatedChannelCount = params.get("RelatedChannelCount")
        self._CreateTime = params.get("CreateTime")
        self._UpdateTime = params.get("UpdateTime")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class VideoSnapshotInfo(AbstractModel):
    r"""视频截图信息

    """

    def __init__(self):
        r"""
        :param _ImageId: <p>图片Id</p>
        :type ImageId: str
        :param _ConfigId: <p>截图配置Id</p>
        :type ConfigId: str
        :param _ConfigName: <p>截图配置名称</p>
        :type ConfigName: str
        :param _ChannelId: <p>通道Id</p>
        :type ChannelId: str
        :param _ChannelName: <p>通道名称</p>
        :type ChannelName: str
        :param _Type: <p>截图类型</p><p>枚举值：</p><ul><li>1： 实时截帧</li><li>2： 低频截帧</li></ul>
        :type Type: int
        :param _ImageUrl: <p>图片Url</p>
        :type ImageUrl: str
        :param _ImageUrlExpires: <p>图片Url有效期</p>
        :type ImageUrlExpires: int
        :param _Timestamp: <p>截图时间点</p>
        :type Timestamp: int
        :param _FileSize: <p>图片大小</p><p>单位：字节</p>
        :type FileSize: int
        """
        self._ImageId = None
        self._ConfigId = None
        self._ConfigName = None
        self._ChannelId = None
        self._ChannelName = None
        self._Type = None
        self._ImageUrl = None
        self._ImageUrlExpires = None
        self._Timestamp = None
        self._FileSize = None

    @property
    def ImageId(self):
        r"""<p>图片Id</p>
        :rtype: str
        """
        return self._ImageId

    @ImageId.setter
    def ImageId(self, ImageId):
        self._ImageId = ImageId

    @property
    def ConfigId(self):
        r"""<p>截图配置Id</p>
        :rtype: str
        """
        return self._ConfigId

    @ConfigId.setter
    def ConfigId(self, ConfigId):
        self._ConfigId = ConfigId

    @property
    def ConfigName(self):
        r"""<p>截图配置名称</p>
        :rtype: str
        """
        return self._ConfigName

    @ConfigName.setter
    def ConfigName(self, ConfigName):
        self._ConfigName = ConfigName

    @property
    def ChannelId(self):
        r"""<p>通道Id</p>
        :rtype: str
        """
        return self._ChannelId

    @ChannelId.setter
    def ChannelId(self, ChannelId):
        self._ChannelId = ChannelId

    @property
    def ChannelName(self):
        r"""<p>通道名称</p>
        :rtype: str
        """
        return self._ChannelName

    @ChannelName.setter
    def ChannelName(self, ChannelName):
        self._ChannelName = ChannelName

    @property
    def Type(self):
        r"""<p>截图类型</p><p>枚举值：</p><ul><li>1： 实时截帧</li><li>2： 低频截帧</li></ul>
        :rtype: int
        """
        return self._Type

    @Type.setter
    def Type(self, Type):
        self._Type = Type

    @property
    def ImageUrl(self):
        r"""<p>图片Url</p>
        :rtype: str
        """
        return self._ImageUrl

    @ImageUrl.setter
    def ImageUrl(self, ImageUrl):
        self._ImageUrl = ImageUrl

    @property
    def ImageUrlExpires(self):
        r"""<p>图片Url有效期</p>
        :rtype: int
        """
        return self._ImageUrlExpires

    @ImageUrlExpires.setter
    def ImageUrlExpires(self, ImageUrlExpires):
        self._ImageUrlExpires = ImageUrlExpires

    @property
    def Timestamp(self):
        r"""<p>截图时间点</p>
        :rtype: int
        """
        return self._Timestamp

    @Timestamp.setter
    def Timestamp(self, Timestamp):
        self._Timestamp = Timestamp

    @property
    def FileSize(self):
        r"""<p>图片大小</p><p>单位：字节</p>
        :rtype: int
        """
        return self._FileSize

    @FileSize.setter
    def FileSize(self, FileSize):
        self._FileSize = FileSize


    def _deserialize(self, params):
        self._ImageId = params.get("ImageId")
        self._ConfigId = params.get("ConfigId")
        self._ConfigName = params.get("ConfigName")
        self._ChannelId = params.get("ChannelId")
        self._ChannelName = params.get("ChannelName")
        self._Type = params.get("Type")
        self._ImageUrl = params.get("ImageUrl")
        self._ImageUrlExpires = params.get("ImageUrlExpires")
        self._Timestamp = params.get("Timestamp")
        self._FileSize = params.get("FileSize")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class VideoSnapshotTemplateInfo(AbstractModel):
    r"""截图模板信息

    """

    def __init__(self):
        r"""
        :param _TemplateId: <p>截图模板Id</p>
        :type TemplateId: str
        :param _Name: <p>截图模板名称</p>
        :type Name: str
        :param _Type: <p>截图类型</p><p>枚举值：</p><ul><li>1： 实时截帧</li><li>2： 低频截帧</li></ul>
        :type Type: int
        :param _Interval: <p>截帧频率</p>
        :type Interval: int
        :param _MultiMode: <p>多张模式</p>
        :type MultiMode: :class:`tencentcloud.iss.v20230517.models.MultiVideoSnapshotMode`
        :param _Times: <p>生效时段</p>
        :type Times: list of EffectiveTime
        :param _RelatedConfigCount: <p>模板关联的配置数</p>
        :type RelatedConfigCount: int
        :param _CreateTime: <p>创建时间</p>
        :type CreateTime: str
        :param _UpdateTime: <p>最近一次更新时间</p>
        :type UpdateTime: str
        """
        self._TemplateId = None
        self._Name = None
        self._Type = None
        self._Interval = None
        self._MultiMode = None
        self._Times = None
        self._RelatedConfigCount = None
        self._CreateTime = None
        self._UpdateTime = None

    @property
    def TemplateId(self):
        r"""<p>截图模板Id</p>
        :rtype: str
        """
        return self._TemplateId

    @TemplateId.setter
    def TemplateId(self, TemplateId):
        self._TemplateId = TemplateId

    @property
    def Name(self):
        r"""<p>截图模板名称</p>
        :rtype: str
        """
        return self._Name

    @Name.setter
    def Name(self, Name):
        self._Name = Name

    @property
    def Type(self):
        r"""<p>截图类型</p><p>枚举值：</p><ul><li>1： 实时截帧</li><li>2： 低频截帧</li></ul>
        :rtype: int
        """
        return self._Type

    @Type.setter
    def Type(self, Type):
        self._Type = Type

    @property
    def Interval(self):
        r"""<p>截帧频率</p>
        :rtype: int
        """
        return self._Interval

    @Interval.setter
    def Interval(self, Interval):
        self._Interval = Interval

    @property
    def MultiMode(self):
        r"""<p>多张模式</p>
        :rtype: :class:`tencentcloud.iss.v20230517.models.MultiVideoSnapshotMode`
        """
        return self._MultiMode

    @MultiMode.setter
    def MultiMode(self, MultiMode):
        self._MultiMode = MultiMode

    @property
    def Times(self):
        r"""<p>生效时段</p>
        :rtype: list of EffectiveTime
        """
        return self._Times

    @Times.setter
    def Times(self, Times):
        self._Times = Times

    @property
    def RelatedConfigCount(self):
        r"""<p>模板关联的配置数</p>
        :rtype: int
        """
        return self._RelatedConfigCount

    @RelatedConfigCount.setter
    def RelatedConfigCount(self, RelatedConfigCount):
        self._RelatedConfigCount = RelatedConfigCount

    @property
    def CreateTime(self):
        r"""<p>创建时间</p>
        :rtype: str
        """
        return self._CreateTime

    @CreateTime.setter
    def CreateTime(self, CreateTime):
        self._CreateTime = CreateTime

    @property
    def UpdateTime(self):
        r"""<p>最近一次更新时间</p>
        :rtype: str
        """
        return self._UpdateTime

    @UpdateTime.setter
    def UpdateTime(self, UpdateTime):
        self._UpdateTime = UpdateTime


    def _deserialize(self, params):
        self._TemplateId = params.get("TemplateId")
        self._Name = params.get("Name")
        self._Type = params.get("Type")
        self._Interval = params.get("Interval")
        if params.get("MultiMode") is not None:
            self._MultiMode = MultiVideoSnapshotMode()
            self._MultiMode._deserialize(params.get("MultiMode"))
        if params.get("Times") is not None:
            self._Times = []
            for item in params.get("Times"):
                obj = EffectiveTime()
                obj._deserialize(item)
                self._Times.append(obj)
        self._RelatedConfigCount = params.get("RelatedConfigCount")
        self._CreateTime = params.get("CreateTime")
        self._UpdateTime = params.get("UpdateTime")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        