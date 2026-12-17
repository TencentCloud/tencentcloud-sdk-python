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


class AcceleratorAreas(AbstractModel):
    r"""加速地域信息

    """

    def __init__(self):
        r"""
        :param _AccelerateRegion: <p>加速地域。</p>
        :type AccelerateRegion: str
        :param _AccelerateRegionName: <p>加速地域名称。</p>
        :type AccelerateRegionName: str
        :param _Bandwidth: <p>带宽。</p>
        :type Bandwidth: int
        :param _IspType: <p>支持&#39;BGP&#39;, &#39;QUALITY_BGP&#39;, &#39;STATIC_IP&#39;，默认BGP。</p><p>枚举值：</p><ul><li>BGP： BGP</li><li>STATIC_IP： 三网</li><li>QUALITY_BGP： 精品BGP</li></ul>
        :type IspType: str
        :param _IpVersion: <p>仅支持IPv4，默认是IPv4。</p>
        :type IpVersion: str
        :param _AcceleratorAreaId: <p>加速地域ID。</p>
        :type AcceleratorAreaId: str
        :param _IpAddress: <p>IP。</p>
        :type IpAddress: list of str
        :param _IpAddressInfoSet: <p>IP信息。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type IpAddressInfoSet: list of IpAddressInfoSet
        """
        self._AccelerateRegion = None
        self._AccelerateRegionName = None
        self._Bandwidth = None
        self._IspType = None
        self._IpVersion = None
        self._AcceleratorAreaId = None
        self._IpAddress = None
        self._IpAddressInfoSet = None

    @property
    def AccelerateRegion(self):
        r"""<p>加速地域。</p>
        :rtype: str
        """
        return self._AccelerateRegion

    @AccelerateRegion.setter
    def AccelerateRegion(self, AccelerateRegion):
        self._AccelerateRegion = AccelerateRegion

    @property
    def AccelerateRegionName(self):
        r"""<p>加速地域名称。</p>
        :rtype: str
        """
        return self._AccelerateRegionName

    @AccelerateRegionName.setter
    def AccelerateRegionName(self, AccelerateRegionName):
        self._AccelerateRegionName = AccelerateRegionName

    @property
    def Bandwidth(self):
        r"""<p>带宽。</p>
        :rtype: int
        """
        return self._Bandwidth

    @Bandwidth.setter
    def Bandwidth(self, Bandwidth):
        self._Bandwidth = Bandwidth

    @property
    def IspType(self):
        r"""<p>支持&#39;BGP&#39;, &#39;QUALITY_BGP&#39;, &#39;STATIC_IP&#39;，默认BGP。</p><p>枚举值：</p><ul><li>BGP： BGP</li><li>STATIC_IP： 三网</li><li>QUALITY_BGP： 精品BGP</li></ul>
        :rtype: str
        """
        return self._IspType

    @IspType.setter
    def IspType(self, IspType):
        self._IspType = IspType

    @property
    def IpVersion(self):
        r"""<p>仅支持IPv4，默认是IPv4。</p>
        :rtype: str
        """
        return self._IpVersion

    @IpVersion.setter
    def IpVersion(self, IpVersion):
        self._IpVersion = IpVersion

    @property
    def AcceleratorAreaId(self):
        r"""<p>加速地域ID。</p>
        :rtype: str
        """
        return self._AcceleratorAreaId

    @AcceleratorAreaId.setter
    def AcceleratorAreaId(self, AcceleratorAreaId):
        self._AcceleratorAreaId = AcceleratorAreaId

    @property
    def IpAddress(self):
        r"""<p>IP。</p>
        :rtype: list of str
        """
        return self._IpAddress

    @IpAddress.setter
    def IpAddress(self, IpAddress):
        self._IpAddress = IpAddress

    @property
    def IpAddressInfoSet(self):
        r"""<p>IP信息。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: list of IpAddressInfoSet
        """
        return self._IpAddressInfoSet

    @IpAddressInfoSet.setter
    def IpAddressInfoSet(self, IpAddressInfoSet):
        self._IpAddressInfoSet = IpAddressInfoSet


    def _deserialize(self, params):
        self._AccelerateRegion = params.get("AccelerateRegion")
        self._AccelerateRegionName = params.get("AccelerateRegionName")
        self._Bandwidth = params.get("Bandwidth")
        self._IspType = params.get("IspType")
        self._IpVersion = params.get("IpVersion")
        self._AcceleratorAreaId = params.get("AcceleratorAreaId")
        self._IpAddress = params.get("IpAddress")
        if params.get("IpAddressInfoSet") is not None:
            self._IpAddressInfoSet = []
            for item in params.get("IpAddressInfoSet"):
                obj = IpAddressInfoSet()
                obj._deserialize(item)
                self._IpAddressInfoSet.append(obj)
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class AcceleratorRegionSet(AbstractModel):
    r"""可加速地域信息

    """

    def __init__(self):
        r"""
        :param _Name: <p>地域名称。</p>
        :type Name: str
        :param _IsAvailable: <p>是否可用；0：不可用，1:可用。</p>
        :type IsAvailable: int
        :param _Region: <p>地域。</p>
        :type Region: str
        :param _AreaName: <p>地区名称。</p>
        :type AreaName: str
        :param _IsChinaMainland: <p>是否中国地域。1 代表是中国地域，0代表不是中国地域。</p>
        :type IsChinaMainland: int
        :param _SupportIspType: <p>支持IspType类型。</p>
        :type SupportIspType: list of str
        :param _IsTencentRegion: <p>是否腾讯云地域。1代表是腾讯云地域，0代表不是。</p>
        :type IsTencentRegion: int
        """
        self._Name = None
        self._IsAvailable = None
        self._Region = None
        self._AreaName = None
        self._IsChinaMainland = None
        self._SupportIspType = None
        self._IsTencentRegion = None

    @property
    def Name(self):
        r"""<p>地域名称。</p>
        :rtype: str
        """
        return self._Name

    @Name.setter
    def Name(self, Name):
        self._Name = Name

    @property
    def IsAvailable(self):
        r"""<p>是否可用；0：不可用，1:可用。</p>
        :rtype: int
        """
        return self._IsAvailable

    @IsAvailable.setter
    def IsAvailable(self, IsAvailable):
        self._IsAvailable = IsAvailable

    @property
    def Region(self):
        r"""<p>地域。</p>
        :rtype: str
        """
        return self._Region

    @Region.setter
    def Region(self, Region):
        self._Region = Region

    @property
    def AreaName(self):
        r"""<p>地区名称。</p>
        :rtype: str
        """
        return self._AreaName

    @AreaName.setter
    def AreaName(self, AreaName):
        self._AreaName = AreaName

    @property
    def IsChinaMainland(self):
        r"""<p>是否中国地域。1 代表是中国地域，0代表不是中国地域。</p>
        :rtype: int
        """
        return self._IsChinaMainland

    @IsChinaMainland.setter
    def IsChinaMainland(self, IsChinaMainland):
        self._IsChinaMainland = IsChinaMainland

    @property
    def SupportIspType(self):
        r"""<p>支持IspType类型。</p>
        :rtype: list of str
        """
        return self._SupportIspType

    @SupportIspType.setter
    def SupportIspType(self, SupportIspType):
        self._SupportIspType = SupportIspType

    @property
    def IsTencentRegion(self):
        r"""<p>是否腾讯云地域。1代表是腾讯云地域，0代表不是。</p>
        :rtype: int
        """
        return self._IsTencentRegion

    @IsTencentRegion.setter
    def IsTencentRegion(self, IsTencentRegion):
        self._IsTencentRegion = IsTencentRegion


    def _deserialize(self, params):
        self._Name = params.get("Name")
        self._IsAvailable = params.get("IsAvailable")
        self._Region = params.get("Region")
        self._AreaName = params.get("AreaName")
        self._IsChinaMainland = params.get("IsChinaMainland")
        self._SupportIspType = params.get("SupportIspType")
        self._IsTencentRegion = params.get("IsTencentRegion")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class AclEntries(AbstractModel):
    r"""Acl信息

    """

    def __init__(self):
        r"""
        :param _Protocol: <p>协议。</p><p>入参限制：支持配置&#39;TCP&#39;, &#39;UDP&#39;, &#39;ALL&#39;；</p>
        :type Protocol: str
        :param _Port: <p>端口。</p>
        :type Port: str
        :param _SourceCidrBlock: <p>网段。</p>
        :type SourceCidrBlock: str
        :param _Policy: <p>执行动作。</p><p>入参限制：支持配置&#39;ACCEPT&#39;, &#39;DROP&#39;；</p>
        :type Policy: str
        :param _Description: <p>描述信息，最大长度不能超过100个字节。</p>
        :type Description: str
        """
        self._Protocol = None
        self._Port = None
        self._SourceCidrBlock = None
        self._Policy = None
        self._Description = None

    @property
    def Protocol(self):
        r"""<p>协议。</p><p>入参限制：支持配置&#39;TCP&#39;, &#39;UDP&#39;, &#39;ALL&#39;；</p>
        :rtype: str
        """
        return self._Protocol

    @Protocol.setter
    def Protocol(self, Protocol):
        self._Protocol = Protocol

    @property
    def Port(self):
        r"""<p>端口。</p>
        :rtype: str
        """
        return self._Port

    @Port.setter
    def Port(self, Port):
        self._Port = Port

    @property
    def SourceCidrBlock(self):
        r"""<p>网段。</p>
        :rtype: str
        """
        return self._SourceCidrBlock

    @SourceCidrBlock.setter
    def SourceCidrBlock(self, SourceCidrBlock):
        self._SourceCidrBlock = SourceCidrBlock

    @property
    def Policy(self):
        r"""<p>执行动作。</p><p>入参限制：支持配置&#39;ACCEPT&#39;, &#39;DROP&#39;；</p>
        :rtype: str
        """
        return self._Policy

    @Policy.setter
    def Policy(self, Policy):
        self._Policy = Policy

    @property
    def Description(self):
        r"""<p>描述信息，最大长度不能超过100个字节。</p>
        :rtype: str
        """
        return self._Description

    @Description.setter
    def Description(self, Description):
        self._Description = Description


    def _deserialize(self, params):
        self._Protocol = params.get("Protocol")
        self._Port = params.get("Port")
        self._SourceCidrBlock = params.get("SourceCidrBlock")
        self._Policy = params.get("Policy")
        self._Description = params.get("Description")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class CreateAccelerateAreasRequest(AbstractModel):
    r"""CreateAccelerateAreas请求参数结构体

    """

    def __init__(self):
        r"""
        :param _GlobalAcceleratorId: <p>全球加速实例ID。</p>
        :type GlobalAcceleratorId: str
        :param _AcceleratorAreas: <p>加速地域信息。一次最多创建10组加速地域。</p>
        :type AcceleratorAreas: list of CreateAcceleratorAreasInfo
        """
        self._GlobalAcceleratorId = None
        self._AcceleratorAreas = None

    @property
    def GlobalAcceleratorId(self):
        r"""<p>全球加速实例ID。</p>
        :rtype: str
        """
        return self._GlobalAcceleratorId

    @GlobalAcceleratorId.setter
    def GlobalAcceleratorId(self, GlobalAcceleratorId):
        self._GlobalAcceleratorId = GlobalAcceleratorId

    @property
    def AcceleratorAreas(self):
        r"""<p>加速地域信息。一次最多创建10组加速地域。</p>
        :rtype: list of CreateAcceleratorAreasInfo
        """
        return self._AcceleratorAreas

    @AcceleratorAreas.setter
    def AcceleratorAreas(self, AcceleratorAreas):
        self._AcceleratorAreas = AcceleratorAreas


    def _deserialize(self, params):
        self._GlobalAcceleratorId = params.get("GlobalAcceleratorId")
        if params.get("AcceleratorAreas") is not None:
            self._AcceleratorAreas = []
            for item in params.get("AcceleratorAreas"):
                obj = CreateAcceleratorAreasInfo()
                obj._deserialize(item)
                self._AcceleratorAreas.append(obj)
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class CreateAccelerateAreasResponse(AbstractModel):
    r"""CreateAccelerateAreas返回参数结构体

    """

    def __init__(self):
        r"""
        :param _TaskId: <p>异步任务ID。</p>
        :type TaskId: str
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._TaskId = None
        self._RequestId = None

    @property
    def TaskId(self):
        r"""<p>异步任务ID。</p>
        :rtype: str
        """
        return self._TaskId

    @TaskId.setter
    def TaskId(self, TaskId):
        self._TaskId = TaskId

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
        self._RequestId = params.get("RequestId")


class CreateAcceleratorAreasInfo(AbstractModel):
    r"""创建加速地域信息

    """

    def __init__(self):
        r"""
        :param _AccelerateRegion: <p>加速地域</p>
        :type AccelerateRegion: str
        :param _Bandwidth: <p>带宽</p><p>单位：Mbps</p>
        :type Bandwidth: int
        :param _IspType: <p>公网质量类型</p><p>枚举值：</p><ul><li>BGP： BGP</li><li>QUALITY_BGP： 精品BGP</li><li>STATIC_IP： 三网</li></ul><p>默认值：BGP</p>
        :type IspType: str
        :param _IpVersion: <p>IP 地址协议</p><p>枚举值：</p><ul><li>IPv4： IPv4</li></ul><p>默认值：IPv4</p>
        :type IpVersion: str
        """
        self._AccelerateRegion = None
        self._Bandwidth = None
        self._IspType = None
        self._IpVersion = None

    @property
    def AccelerateRegion(self):
        r"""<p>加速地域</p>
        :rtype: str
        """
        return self._AccelerateRegion

    @AccelerateRegion.setter
    def AccelerateRegion(self, AccelerateRegion):
        self._AccelerateRegion = AccelerateRegion

    @property
    def Bandwidth(self):
        r"""<p>带宽</p><p>单位：Mbps</p>
        :rtype: int
        """
        return self._Bandwidth

    @Bandwidth.setter
    def Bandwidth(self, Bandwidth):
        self._Bandwidth = Bandwidth

    @property
    def IspType(self):
        r"""<p>公网质量类型</p><p>枚举值：</p><ul><li>BGP： BGP</li><li>QUALITY_BGP： 精品BGP</li><li>STATIC_IP： 三网</li></ul><p>默认值：BGP</p>
        :rtype: str
        """
        return self._IspType

    @IspType.setter
    def IspType(self, IspType):
        self._IspType = IspType

    @property
    def IpVersion(self):
        r"""<p>IP 地址协议</p><p>枚举值：</p><ul><li>IPv4： IPv4</li></ul><p>默认值：IPv4</p>
        :rtype: str
        """
        return self._IpVersion

    @IpVersion.setter
    def IpVersion(self, IpVersion):
        self._IpVersion = IpVersion


    def _deserialize(self, params):
        self._AccelerateRegion = params.get("AccelerateRegion")
        self._Bandwidth = params.get("Bandwidth")
        self._IspType = params.get("IspType")
        self._IpVersion = params.get("IpVersion")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class CreateEndpointGroupRequest(AbstractModel):
    r"""CreateEndpointGroup请求参数结构体

    """

    def __init__(self):
        r"""
        :param _GlobalAcceleratorId: <p>全球加速实例ID。</p>
        :type GlobalAcceleratorId: str
        :param _ListenerId: <p>监听器ID。</p>
        :type ListenerId: str
        :param _EndpointGroupType: <p>终端节点组类型。</p><p>枚举值：</p><ul><li>VIRTUAL： 自定义终端节点组</li><li>DEFAULT： 默认终端节点组</li></ul>
        :type EndpointGroupType: str
        :param _EndpointGroupConfiguration: <p>终端节点组配置。</p>
        :type EndpointGroupConfiguration: :class:`tencentcloud.ga2.v20250115.models.EndpointGroupConfiguration`
        """
        self._GlobalAcceleratorId = None
        self._ListenerId = None
        self._EndpointGroupType = None
        self._EndpointGroupConfiguration = None

    @property
    def GlobalAcceleratorId(self):
        r"""<p>全球加速实例ID。</p>
        :rtype: str
        """
        return self._GlobalAcceleratorId

    @GlobalAcceleratorId.setter
    def GlobalAcceleratorId(self, GlobalAcceleratorId):
        self._GlobalAcceleratorId = GlobalAcceleratorId

    @property
    def ListenerId(self):
        r"""<p>监听器ID。</p>
        :rtype: str
        """
        return self._ListenerId

    @ListenerId.setter
    def ListenerId(self, ListenerId):
        self._ListenerId = ListenerId

    @property
    def EndpointGroupType(self):
        r"""<p>终端节点组类型。</p><p>枚举值：</p><ul><li>VIRTUAL： 自定义终端节点组</li><li>DEFAULT： 默认终端节点组</li></ul>
        :rtype: str
        """
        return self._EndpointGroupType

    @EndpointGroupType.setter
    def EndpointGroupType(self, EndpointGroupType):
        self._EndpointGroupType = EndpointGroupType

    @property
    def EndpointGroupConfiguration(self):
        r"""<p>终端节点组配置。</p>
        :rtype: :class:`tencentcloud.ga2.v20250115.models.EndpointGroupConfiguration`
        """
        return self._EndpointGroupConfiguration

    @EndpointGroupConfiguration.setter
    def EndpointGroupConfiguration(self, EndpointGroupConfiguration):
        self._EndpointGroupConfiguration = EndpointGroupConfiguration


    def _deserialize(self, params):
        self._GlobalAcceleratorId = params.get("GlobalAcceleratorId")
        self._ListenerId = params.get("ListenerId")
        self._EndpointGroupType = params.get("EndpointGroupType")
        if params.get("EndpointGroupConfiguration") is not None:
            self._EndpointGroupConfiguration = EndpointGroupConfiguration()
            self._EndpointGroupConfiguration._deserialize(params.get("EndpointGroupConfiguration"))
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class CreateEndpointGroupResponse(AbstractModel):
    r"""CreateEndpointGroup返回参数结构体

    """

    def __init__(self):
        r"""
        :param _TaskId: <p>任务ID。</p>
        :type TaskId: str
        :param _EndpointGroupId: <p>终端节点组实例ID。</p>
        :type EndpointGroupId: str
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._TaskId = None
        self._EndpointGroupId = None
        self._RequestId = None

    @property
    def TaskId(self):
        r"""<p>任务ID。</p>
        :rtype: str
        """
        return self._TaskId

    @TaskId.setter
    def TaskId(self, TaskId):
        self._TaskId = TaskId

    @property
    def EndpointGroupId(self):
        r"""<p>终端节点组实例ID。</p>
        :rtype: str
        """
        return self._EndpointGroupId

    @EndpointGroupId.setter
    def EndpointGroupId(self, EndpointGroupId):
        self._EndpointGroupId = EndpointGroupId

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
        self._EndpointGroupId = params.get("EndpointGroupId")
        self._RequestId = params.get("RequestId")


class CreateForwardingPolicyRequest(AbstractModel):
    r"""CreateForwardingPolicy请求参数结构体

    """

    def __init__(self):
        r"""
        :param _GlobalAcceleratorId: <p>全球加速实例ID。</p>
        :type GlobalAcceleratorId: str
        :param _ListenerId: <p>监听器ID。</p>
        :type ListenerId: str
        :param _Host: <p>域名。</p><p>参数格式：必须满足正则表达式：^(?:*.)?(<a href="?:[a-zA-Z0-9-]{0,61}[a-zA-Z0-9]">a-zA-Z0-9</a>?.)+[a-zA-Z]{2,}$</p><p>入参限制：长度范围是1-128</p>
        :type Host: str
        """
        self._GlobalAcceleratorId = None
        self._ListenerId = None
        self._Host = None

    @property
    def GlobalAcceleratorId(self):
        r"""<p>全球加速实例ID。</p>
        :rtype: str
        """
        return self._GlobalAcceleratorId

    @GlobalAcceleratorId.setter
    def GlobalAcceleratorId(self, GlobalAcceleratorId):
        self._GlobalAcceleratorId = GlobalAcceleratorId

    @property
    def ListenerId(self):
        r"""<p>监听器ID。</p>
        :rtype: str
        """
        return self._ListenerId

    @ListenerId.setter
    def ListenerId(self, ListenerId):
        self._ListenerId = ListenerId

    @property
    def Host(self):
        r"""<p>域名。</p><p>参数格式：必须满足正则表达式：^(?:*.)?(<a href="?:[a-zA-Z0-9-]{0,61}[a-zA-Z0-9]">a-zA-Z0-9</a>?.)+[a-zA-Z]{2,}$</p><p>入参限制：长度范围是1-128</p>
        :rtype: str
        """
        return self._Host

    @Host.setter
    def Host(self, Host):
        self._Host = Host


    def _deserialize(self, params):
        self._GlobalAcceleratorId = params.get("GlobalAcceleratorId")
        self._ListenerId = params.get("ListenerId")
        self._Host = params.get("Host")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class CreateForwardingPolicyResponse(AbstractModel):
    r"""CreateForwardingPolicy返回参数结构体

    """

    def __init__(self):
        r"""
        :param _TaskId: <p>异步任务ID。</p>
        :type TaskId: str
        :param _ForwardingPolicyId: <p>七层转发策略ID。</p>
        :type ForwardingPolicyId: str
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._TaskId = None
        self._ForwardingPolicyId = None
        self._RequestId = None

    @property
    def TaskId(self):
        r"""<p>异步任务ID。</p>
        :rtype: str
        """
        return self._TaskId

    @TaskId.setter
    def TaskId(self, TaskId):
        self._TaskId = TaskId

    @property
    def ForwardingPolicyId(self):
        r"""<p>七层转发策略ID。</p>
        :rtype: str
        """
        return self._ForwardingPolicyId

    @ForwardingPolicyId.setter
    def ForwardingPolicyId(self, ForwardingPolicyId):
        self._ForwardingPolicyId = ForwardingPolicyId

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
        self._ForwardingPolicyId = params.get("ForwardingPolicyId")
        self._RequestId = params.get("RequestId")


class CreateForwardingRuleRequest(AbstractModel):
    r"""CreateForwardingRule请求参数结构体

    """

    def __init__(self):
        r"""
        :param _GlobalAcceleratorId: <p>全球加速实例ID。</p>
        :type GlobalAcceleratorId: str
        :param _ListenerId: <p>监听器ID。</p>
        :type ListenerId: str
        :param _ForwardingPolicyId: <p>策略ID。</p>
        :type ForwardingPolicyId: str
        :param _RuleConditions: <p>七层转发规则条件信息。</p><p>数组长度最大不能超过1。</p>
        :type RuleConditions: list of RuleCondition
        :param _RuleActions: <p>七层转发规则行为信息。</p><p>数组长度最大不能超过1。</p>
        :type RuleActions: list of RuleAction
        :param _OriginHeaders: <p>回源Header信息。</p><p>数组长度最大不能超过5。当RuleActions.RuleActionType是ForwardGroup时，此字段必传。</p>
        :type OriginHeaders: list of OriginHeader
        :param _EnableOriginSni: <p>是否开启回源sni。</p><p>默认值：True</p>
        :type EnableOriginSni: bool
        :param _OriginSni: <p>回源sni。长度不能超过80。</p><p>默认值：$host</p>
        :type OriginSni: str
        :param _OriginHost: <p>回源host。</p><p>入参限制：长度不超过80。</p><p>当RuleActions.RuleActionType是ForwardGroup时，此字段必传。</p>
        :type OriginHost: str
        :param _ResponseHeaders: <p>源站响应头</p><p>数组长度不超过5。可以传空数组，代表清空配置。</p>
        :type ResponseHeaders: list of ResponseHeaders
        :param _HideResponseHeaders: <p>删除源站响应头</p><p>数组长度不超过5。可以传空数组，代表清空配置。</p>
        :type HideResponseHeaders: list of HideResponseHeaders
        """
        self._GlobalAcceleratorId = None
        self._ListenerId = None
        self._ForwardingPolicyId = None
        self._RuleConditions = None
        self._RuleActions = None
        self._OriginHeaders = None
        self._EnableOriginSni = None
        self._OriginSni = None
        self._OriginHost = None
        self._ResponseHeaders = None
        self._HideResponseHeaders = None

    @property
    def GlobalAcceleratorId(self):
        r"""<p>全球加速实例ID。</p>
        :rtype: str
        """
        return self._GlobalAcceleratorId

    @GlobalAcceleratorId.setter
    def GlobalAcceleratorId(self, GlobalAcceleratorId):
        self._GlobalAcceleratorId = GlobalAcceleratorId

    @property
    def ListenerId(self):
        r"""<p>监听器ID。</p>
        :rtype: str
        """
        return self._ListenerId

    @ListenerId.setter
    def ListenerId(self, ListenerId):
        self._ListenerId = ListenerId

    @property
    def ForwardingPolicyId(self):
        r"""<p>策略ID。</p>
        :rtype: str
        """
        return self._ForwardingPolicyId

    @ForwardingPolicyId.setter
    def ForwardingPolicyId(self, ForwardingPolicyId):
        self._ForwardingPolicyId = ForwardingPolicyId

    @property
    def RuleConditions(self):
        r"""<p>七层转发规则条件信息。</p><p>数组长度最大不能超过1。</p>
        :rtype: list of RuleCondition
        """
        return self._RuleConditions

    @RuleConditions.setter
    def RuleConditions(self, RuleConditions):
        self._RuleConditions = RuleConditions

    @property
    def RuleActions(self):
        r"""<p>七层转发规则行为信息。</p><p>数组长度最大不能超过1。</p>
        :rtype: list of RuleAction
        """
        return self._RuleActions

    @RuleActions.setter
    def RuleActions(self, RuleActions):
        self._RuleActions = RuleActions

    @property
    def OriginHeaders(self):
        r"""<p>回源Header信息。</p><p>数组长度最大不能超过5。当RuleActions.RuleActionType是ForwardGroup时，此字段必传。</p>
        :rtype: list of OriginHeader
        """
        return self._OriginHeaders

    @OriginHeaders.setter
    def OriginHeaders(self, OriginHeaders):
        self._OriginHeaders = OriginHeaders

    @property
    def EnableOriginSni(self):
        r"""<p>是否开启回源sni。</p><p>默认值：True</p>
        :rtype: bool
        """
        return self._EnableOriginSni

    @EnableOriginSni.setter
    def EnableOriginSni(self, EnableOriginSni):
        self._EnableOriginSni = EnableOriginSni

    @property
    def OriginSni(self):
        r"""<p>回源sni。长度不能超过80。</p><p>默认值：$host</p>
        :rtype: str
        """
        return self._OriginSni

    @OriginSni.setter
    def OriginSni(self, OriginSni):
        self._OriginSni = OriginSni

    @property
    def OriginHost(self):
        r"""<p>回源host。</p><p>入参限制：长度不超过80。</p><p>当RuleActions.RuleActionType是ForwardGroup时，此字段必传。</p>
        :rtype: str
        """
        return self._OriginHost

    @OriginHost.setter
    def OriginHost(self, OriginHost):
        self._OriginHost = OriginHost

    @property
    def ResponseHeaders(self):
        r"""<p>源站响应头</p><p>数组长度不超过5。可以传空数组，代表清空配置。</p>
        :rtype: list of ResponseHeaders
        """
        return self._ResponseHeaders

    @ResponseHeaders.setter
    def ResponseHeaders(self, ResponseHeaders):
        self._ResponseHeaders = ResponseHeaders

    @property
    def HideResponseHeaders(self):
        r"""<p>删除源站响应头</p><p>数组长度不超过5。可以传空数组，代表清空配置。</p>
        :rtype: list of HideResponseHeaders
        """
        return self._HideResponseHeaders

    @HideResponseHeaders.setter
    def HideResponseHeaders(self, HideResponseHeaders):
        self._HideResponseHeaders = HideResponseHeaders


    def _deserialize(self, params):
        self._GlobalAcceleratorId = params.get("GlobalAcceleratorId")
        self._ListenerId = params.get("ListenerId")
        self._ForwardingPolicyId = params.get("ForwardingPolicyId")
        if params.get("RuleConditions") is not None:
            self._RuleConditions = []
            for item in params.get("RuleConditions"):
                obj = RuleCondition()
                obj._deserialize(item)
                self._RuleConditions.append(obj)
        if params.get("RuleActions") is not None:
            self._RuleActions = []
            for item in params.get("RuleActions"):
                obj = RuleAction()
                obj._deserialize(item)
                self._RuleActions.append(obj)
        if params.get("OriginHeaders") is not None:
            self._OriginHeaders = []
            for item in params.get("OriginHeaders"):
                obj = OriginHeader()
                obj._deserialize(item)
                self._OriginHeaders.append(obj)
        self._EnableOriginSni = params.get("EnableOriginSni")
        self._OriginSni = params.get("OriginSni")
        self._OriginHost = params.get("OriginHost")
        if params.get("ResponseHeaders") is not None:
            self._ResponseHeaders = []
            for item in params.get("ResponseHeaders"):
                obj = ResponseHeaders()
                obj._deserialize(item)
                self._ResponseHeaders.append(obj)
        if params.get("HideResponseHeaders") is not None:
            self._HideResponseHeaders = []
            for item in params.get("HideResponseHeaders"):
                obj = HideResponseHeaders()
                obj._deserialize(item)
                self._HideResponseHeaders.append(obj)
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class CreateForwardingRuleResponse(AbstractModel):
    r"""CreateForwardingRule返回参数结构体

    """

    def __init__(self):
        r"""
        :param _TaskId: <p>异步任务ID。</p>
        :type TaskId: str
        :param _ForwardingRuleId: <p>七层转发规则ID。</p>
        :type ForwardingRuleId: str
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._TaskId = None
        self._ForwardingRuleId = None
        self._RequestId = None

    @property
    def TaskId(self):
        r"""<p>异步任务ID。</p>
        :rtype: str
        """
        return self._TaskId

    @TaskId.setter
    def TaskId(self, TaskId):
        self._TaskId = TaskId

    @property
    def ForwardingRuleId(self):
        r"""<p>七层转发规则ID。</p>
        :rtype: str
        """
        return self._ForwardingRuleId

    @ForwardingRuleId.setter
    def ForwardingRuleId(self, ForwardingRuleId):
        self._ForwardingRuleId = ForwardingRuleId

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
        self._ForwardingRuleId = params.get("ForwardingRuleId")
        self._RequestId = params.get("RequestId")


class CreateGlobalAcceleratorAccessLogRequest(AbstractModel):
    r"""CreateGlobalAcceleratorAccessLog请求参数结构体

    """

    def __init__(self):
        r"""
        :param _GlobalAcceleratorId: <p>GA实例唯一Id</p>
        :type GlobalAcceleratorId: str
        :param _ListenerId: <p>监听器Id</p>
        :type ListenerId: str
        :param _EndpointGroupId: <p>终端节点组Id</p>
        :type EndpointGroupId: str
        :param _CloudRegion: <p>日志集所在地域</p>
        :type CloudRegion: str
        :param _CloudLogId: <p>日志主题Id</p>
        :type CloudLogId: str
        :param _CloudLogSetId: <p>日志集Id</p>
        :type CloudLogSetId: str
        :param _FieldKeys: <p>指定采集字段</p><p>枚举值：</p><ul><li>session_time： 四层，会话持续时间</li><li>upstream_bytes_received： 四层、七层，从终端节点接收的字节数</li><li>upstream_bytes_sent： 四层、七层，发送给终端节点的字节数</li><li>request_method： 七层，GET/POST</li><li>scheme： 七层，http/https</li><li>request_uri： 七层，客户端原始请求的URI</li><li>uri： 七层，当前请求的URI</li><li>host： 七层，客户端访问域名（七层）</li><li>remote_user： 七层，基本认证时的用户名（未认证时为&quot;-&quot;）</li><li>http_user_agent： 七层，客户端浏览器标识</li><li>http_referer： 七层，请求来源URL（直接从地址栏访问时为&quot;-&quot;）</li><li>http_x_forwarded_for： 七层，记录客户端原始IP及经过的代理服务器IP链</li><li>content_type： 七层，content_type</li><li>body_bytes_sent： 七层，发送给客户端的http body大小，不包含header</li><li>request_time： 七层，从接收到客户端请求的第一个字节到发送完响应最后一个字节之间的总时间（单位：秒）</li><li>sent_http_content_type： 七层，响应内容类型</li><li>upstream_header_time： 七层，终端节点的响应头到达时间</li><li>upstream_response_length： 七层，终端节点返回的响应体长度</li><li>upstream_response_time： 七层，终端节点完整响应时间</li><li>upstream_status： 七层，终端节点返回的HTTP状态码</li></ul>
        :type FieldKeys: list of str
        :param _FlowLogDescription: <p>日志描述</p>
        :type FlowLogDescription: str
        """
        self._GlobalAcceleratorId = None
        self._ListenerId = None
        self._EndpointGroupId = None
        self._CloudRegion = None
        self._CloudLogId = None
        self._CloudLogSetId = None
        self._FieldKeys = None
        self._FlowLogDescription = None

    @property
    def GlobalAcceleratorId(self):
        r"""<p>GA实例唯一Id</p>
        :rtype: str
        """
        return self._GlobalAcceleratorId

    @GlobalAcceleratorId.setter
    def GlobalAcceleratorId(self, GlobalAcceleratorId):
        self._GlobalAcceleratorId = GlobalAcceleratorId

    @property
    def ListenerId(self):
        r"""<p>监听器Id</p>
        :rtype: str
        """
        return self._ListenerId

    @ListenerId.setter
    def ListenerId(self, ListenerId):
        self._ListenerId = ListenerId

    @property
    def EndpointGroupId(self):
        r"""<p>终端节点组Id</p>
        :rtype: str
        """
        return self._EndpointGroupId

    @EndpointGroupId.setter
    def EndpointGroupId(self, EndpointGroupId):
        self._EndpointGroupId = EndpointGroupId

    @property
    def CloudRegion(self):
        r"""<p>日志集所在地域</p>
        :rtype: str
        """
        return self._CloudRegion

    @CloudRegion.setter
    def CloudRegion(self, CloudRegion):
        self._CloudRegion = CloudRegion

    @property
    def CloudLogId(self):
        r"""<p>日志主题Id</p>
        :rtype: str
        """
        return self._CloudLogId

    @CloudLogId.setter
    def CloudLogId(self, CloudLogId):
        self._CloudLogId = CloudLogId

    @property
    def CloudLogSetId(self):
        r"""<p>日志集Id</p>
        :rtype: str
        """
        return self._CloudLogSetId

    @CloudLogSetId.setter
    def CloudLogSetId(self, CloudLogSetId):
        self._CloudLogSetId = CloudLogSetId

    @property
    def FieldKeys(self):
        r"""<p>指定采集字段</p><p>枚举值：</p><ul><li>session_time： 四层，会话持续时间</li><li>upstream_bytes_received： 四层、七层，从终端节点接收的字节数</li><li>upstream_bytes_sent： 四层、七层，发送给终端节点的字节数</li><li>request_method： 七层，GET/POST</li><li>scheme： 七层，http/https</li><li>request_uri： 七层，客户端原始请求的URI</li><li>uri： 七层，当前请求的URI</li><li>host： 七层，客户端访问域名（七层）</li><li>remote_user： 七层，基本认证时的用户名（未认证时为&quot;-&quot;）</li><li>http_user_agent： 七层，客户端浏览器标识</li><li>http_referer： 七层，请求来源URL（直接从地址栏访问时为&quot;-&quot;）</li><li>http_x_forwarded_for： 七层，记录客户端原始IP及经过的代理服务器IP链</li><li>content_type： 七层，content_type</li><li>body_bytes_sent： 七层，发送给客户端的http body大小，不包含header</li><li>request_time： 七层，从接收到客户端请求的第一个字节到发送完响应最后一个字节之间的总时间（单位：秒）</li><li>sent_http_content_type： 七层，响应内容类型</li><li>upstream_header_time： 七层，终端节点的响应头到达时间</li><li>upstream_response_length： 七层，终端节点返回的响应体长度</li><li>upstream_response_time： 七层，终端节点完整响应时间</li><li>upstream_status： 七层，终端节点返回的HTTP状态码</li></ul>
        :rtype: list of str
        """
        return self._FieldKeys

    @FieldKeys.setter
    def FieldKeys(self, FieldKeys):
        self._FieldKeys = FieldKeys

    @property
    def FlowLogDescription(self):
        r"""<p>日志描述</p>
        :rtype: str
        """
        return self._FlowLogDescription

    @FlowLogDescription.setter
    def FlowLogDescription(self, FlowLogDescription):
        self._FlowLogDescription = FlowLogDescription


    def _deserialize(self, params):
        self._GlobalAcceleratorId = params.get("GlobalAcceleratorId")
        self._ListenerId = params.get("ListenerId")
        self._EndpointGroupId = params.get("EndpointGroupId")
        self._CloudRegion = params.get("CloudRegion")
        self._CloudLogId = params.get("CloudLogId")
        self._CloudLogSetId = params.get("CloudLogSetId")
        self._FieldKeys = params.get("FieldKeys")
        self._FlowLogDescription = params.get("FlowLogDescription")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class CreateGlobalAcceleratorAccessLogResponse(AbstractModel):
    r"""CreateGlobalAcceleratorAccessLog返回参数结构体

    """

    def __init__(self):
        r"""
        :param _LogPushTaskId: <p>日志任务唯一Id</p>
        :type LogPushTaskId: str
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._LogPushTaskId = None
        self._RequestId = None

    @property
    def LogPushTaskId(self):
        r"""<p>日志任务唯一Id</p>
        :rtype: str
        """
        return self._LogPushTaskId

    @LogPushTaskId.setter
    def LogPushTaskId(self, LogPushTaskId):
        self._LogPushTaskId = LogPushTaskId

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
        self._LogPushTaskId = params.get("LogPushTaskId")
        self._RequestId = params.get("RequestId")


class CreateGlobalAcceleratorAclPolicyRequest(AbstractModel):
    r"""CreateGlobalAcceleratorAclPolicy请求参数结构体

    """

    def __init__(self):
        r"""
        :param _GlobalAcceleratorId: <p>全球加速实例ID。</p>
        :type GlobalAcceleratorId: str
        :param _DefaultAction: <p>默认行为。</p><p>枚举值：</p><ul><li>ACCEPT： 默认准许所有流量访问通道</li><li>DROP： 默认拒绝所有流量访问通道</li></ul>
        :type DefaultAction: str
        """
        self._GlobalAcceleratorId = None
        self._DefaultAction = None

    @property
    def GlobalAcceleratorId(self):
        r"""<p>全球加速实例ID。</p>
        :rtype: str
        """
        return self._GlobalAcceleratorId

    @GlobalAcceleratorId.setter
    def GlobalAcceleratorId(self, GlobalAcceleratorId):
        self._GlobalAcceleratorId = GlobalAcceleratorId

    @property
    def DefaultAction(self):
        r"""<p>默认行为。</p><p>枚举值：</p><ul><li>ACCEPT： 默认准许所有流量访问通道</li><li>DROP： 默认拒绝所有流量访问通道</li></ul>
        :rtype: str
        """
        return self._DefaultAction

    @DefaultAction.setter
    def DefaultAction(self, DefaultAction):
        self._DefaultAction = DefaultAction


    def _deserialize(self, params):
        self._GlobalAcceleratorId = params.get("GlobalAcceleratorId")
        self._DefaultAction = params.get("DefaultAction")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class CreateGlobalAcceleratorAclPolicyResponse(AbstractModel):
    r"""CreateGlobalAcceleratorAclPolicy返回参数结构体

    """

    def __init__(self):
        r"""
        :param _TaskId: <p>异步任务ID。</p>
        :type TaskId: str
        :param _GlobalAcceleratorAclPolicyId: <p>访问控制策略ID。</p>
        :type GlobalAcceleratorAclPolicyId: str
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._TaskId = None
        self._GlobalAcceleratorAclPolicyId = None
        self._RequestId = None

    @property
    def TaskId(self):
        r"""<p>异步任务ID。</p>
        :rtype: str
        """
        return self._TaskId

    @TaskId.setter
    def TaskId(self, TaskId):
        self._TaskId = TaskId

    @property
    def GlobalAcceleratorAclPolicyId(self):
        r"""<p>访问控制策略ID。</p>
        :rtype: str
        """
        return self._GlobalAcceleratorAclPolicyId

    @GlobalAcceleratorAclPolicyId.setter
    def GlobalAcceleratorAclPolicyId(self, GlobalAcceleratorAclPolicyId):
        self._GlobalAcceleratorAclPolicyId = GlobalAcceleratorAclPolicyId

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
        self._GlobalAcceleratorAclPolicyId = params.get("GlobalAcceleratorAclPolicyId")
        self._RequestId = params.get("RequestId")


class CreateGlobalAcceleratorAclRuleRequest(AbstractModel):
    r"""CreateGlobalAcceleratorAclRule请求参数结构体

    """

    def __init__(self):
        r"""
        :param _GlobalAcceleratorId: 全球加速实例ID。
        :type GlobalAcceleratorId: str
        :param _GlobalAcceleratorAclPolicyId: 安全策略ID
        :type GlobalAcceleratorAclPolicyId: str
        :param _AclEntries: Acl信息。
        :type AclEntries: list of AclEntries
        """
        self._GlobalAcceleratorId = None
        self._GlobalAcceleratorAclPolicyId = None
        self._AclEntries = None

    @property
    def GlobalAcceleratorId(self):
        r"""全球加速实例ID。
        :rtype: str
        """
        return self._GlobalAcceleratorId

    @GlobalAcceleratorId.setter
    def GlobalAcceleratorId(self, GlobalAcceleratorId):
        self._GlobalAcceleratorId = GlobalAcceleratorId

    @property
    def GlobalAcceleratorAclPolicyId(self):
        r"""安全策略ID
        :rtype: str
        """
        return self._GlobalAcceleratorAclPolicyId

    @GlobalAcceleratorAclPolicyId.setter
    def GlobalAcceleratorAclPolicyId(self, GlobalAcceleratorAclPolicyId):
        self._GlobalAcceleratorAclPolicyId = GlobalAcceleratorAclPolicyId

    @property
    def AclEntries(self):
        r"""Acl信息。
        :rtype: list of AclEntries
        """
        return self._AclEntries

    @AclEntries.setter
    def AclEntries(self, AclEntries):
        self._AclEntries = AclEntries


    def _deserialize(self, params):
        self._GlobalAcceleratorId = params.get("GlobalAcceleratorId")
        self._GlobalAcceleratorAclPolicyId = params.get("GlobalAcceleratorAclPolicyId")
        if params.get("AclEntries") is not None:
            self._AclEntries = []
            for item in params.get("AclEntries"):
                obj = AclEntries()
                obj._deserialize(item)
                self._AclEntries.append(obj)
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class CreateGlobalAcceleratorAclRuleResponse(AbstractModel):
    r"""CreateGlobalAcceleratorAclRule返回参数结构体

    """

    def __init__(self):
        r"""
        :param _TaskId: 异步任务ID。
        :type TaskId: str
        :param _GlobalAcceleratorAclRuleIds: ACL规则ID。
        :type GlobalAcceleratorAclRuleIds: list of str
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._TaskId = None
        self._GlobalAcceleratorAclRuleIds = None
        self._RequestId = None

    @property
    def TaskId(self):
        r"""异步任务ID。
        :rtype: str
        """
        return self._TaskId

    @TaskId.setter
    def TaskId(self, TaskId):
        self._TaskId = TaskId

    @property
    def GlobalAcceleratorAclRuleIds(self):
        r"""ACL规则ID。
        :rtype: list of str
        """
        return self._GlobalAcceleratorAclRuleIds

    @GlobalAcceleratorAclRuleIds.setter
    def GlobalAcceleratorAclRuleIds(self, GlobalAcceleratorAclRuleIds):
        self._GlobalAcceleratorAclRuleIds = GlobalAcceleratorAclRuleIds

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
        self._GlobalAcceleratorAclRuleIds = params.get("GlobalAcceleratorAclRuleIds")
        self._RequestId = params.get("RequestId")


class CreateGlobalAcceleratorRequest(AbstractModel):
    r"""CreateGlobalAccelerator请求参数结构体

    """

    def __init__(self):
        r"""
        :param _Name: <p>名称。</p><p>参数格式：以字母或中文开头，长度 2–128 个字符，支持字母、数字、中文、. - _</p>
        :type Name: str
        :param _InstanceChargeType: <p>计费模式。</p><p>枚举值：</p><ul><li>POSTPAID： 按量计费。</li></ul><p>默认值：POSTPAID</p>
        :type InstanceChargeType: str
        :param _Description: <p>描述信息。</p><p>参数格式：最大长度不超过100 个字符。</p>
        :type Description: str
        :param _CrossBorderType: <p>跨境类型；HighQuality：精品BGP-IP跨境；Unicom：联通专线跨境。</p>
        :type CrossBorderType: str
        :param _CrossBorderPromiseFlag: <p>此Flag代表签署跨境服务承诺书。当使用跨境服务时候，此字段必传。True：代表签署。</p>
        :type CrossBorderPromiseFlag: bool
        :param _Tags: <p>标签信息</p>
        :type Tags: list of Tag
        """
        self._Name = None
        self._InstanceChargeType = None
        self._Description = None
        self._CrossBorderType = None
        self._CrossBorderPromiseFlag = None
        self._Tags = None

    @property
    def Name(self):
        r"""<p>名称。</p><p>参数格式：以字母或中文开头，长度 2–128 个字符，支持字母、数字、中文、. - _</p>
        :rtype: str
        """
        return self._Name

    @Name.setter
    def Name(self, Name):
        self._Name = Name

    @property
    def InstanceChargeType(self):
        r"""<p>计费模式。</p><p>枚举值：</p><ul><li>POSTPAID： 按量计费。</li></ul><p>默认值：POSTPAID</p>
        :rtype: str
        """
        return self._InstanceChargeType

    @InstanceChargeType.setter
    def InstanceChargeType(self, InstanceChargeType):
        self._InstanceChargeType = InstanceChargeType

    @property
    def Description(self):
        r"""<p>描述信息。</p><p>参数格式：最大长度不超过100 个字符。</p>
        :rtype: str
        """
        return self._Description

    @Description.setter
    def Description(self, Description):
        self._Description = Description

    @property
    def CrossBorderType(self):
        r"""<p>跨境类型；HighQuality：精品BGP-IP跨境；Unicom：联通专线跨境。</p>
        :rtype: str
        """
        return self._CrossBorderType

    @CrossBorderType.setter
    def CrossBorderType(self, CrossBorderType):
        self._CrossBorderType = CrossBorderType

    @property
    def CrossBorderPromiseFlag(self):
        r"""<p>此Flag代表签署跨境服务承诺书。当使用跨境服务时候，此字段必传。True：代表签署。</p>
        :rtype: bool
        """
        return self._CrossBorderPromiseFlag

    @CrossBorderPromiseFlag.setter
    def CrossBorderPromiseFlag(self, CrossBorderPromiseFlag):
        self._CrossBorderPromiseFlag = CrossBorderPromiseFlag

    @property
    def Tags(self):
        r"""<p>标签信息</p>
        :rtype: list of Tag
        """
        return self._Tags

    @Tags.setter
    def Tags(self, Tags):
        self._Tags = Tags


    def _deserialize(self, params):
        self._Name = params.get("Name")
        self._InstanceChargeType = params.get("InstanceChargeType")
        self._Description = params.get("Description")
        self._CrossBorderType = params.get("CrossBorderType")
        self._CrossBorderPromiseFlag = params.get("CrossBorderPromiseFlag")
        if params.get("Tags") is not None:
            self._Tags = []
            for item in params.get("Tags"):
                obj = Tag()
                obj._deserialize(item)
                self._Tags.append(obj)
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class CreateGlobalAcceleratorResponse(AbstractModel):
    r"""CreateGlobalAccelerator返回参数结构体

    """

    def __init__(self):
        r"""
        :param _TaskId: <p>任务ID。</p>
        :type TaskId: str
        :param _GlobalAcceleratorId: <p>全球加速实例ID。</p>
        :type GlobalAcceleratorId: str
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._TaskId = None
        self._GlobalAcceleratorId = None
        self._RequestId = None

    @property
    def TaskId(self):
        r"""<p>任务ID。</p>
        :rtype: str
        """
        return self._TaskId

    @TaskId.setter
    def TaskId(self, TaskId):
        self._TaskId = TaskId

    @property
    def GlobalAcceleratorId(self):
        r"""<p>全球加速实例ID。</p>
        :rtype: str
        """
        return self._GlobalAcceleratorId

    @GlobalAcceleratorId.setter
    def GlobalAcceleratorId(self, GlobalAcceleratorId):
        self._GlobalAcceleratorId = GlobalAcceleratorId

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
        self._GlobalAcceleratorId = params.get("GlobalAcceleratorId")
        self._RequestId = params.get("RequestId")


class CreateListenerAdditionalCertRequest(AbstractModel):
    r"""CreateListenerAdditionalCert请求参数结构体

    """

    def __init__(self):
        r"""
        :param _GlobalAcceleratorId: <p>全球加速实例ID。</p>
        :type GlobalAcceleratorId: str
        :param _ListenerId: <p>监听器ID。</p>
        :type ListenerId: str
        :param _AdditionalCertificates: <p>证书ID。</p><p>当前只能添加服务器证书。</p>
        :type AdditionalCertificates: list of str
        """
        self._GlobalAcceleratorId = None
        self._ListenerId = None
        self._AdditionalCertificates = None

    @property
    def GlobalAcceleratorId(self):
        r"""<p>全球加速实例ID。</p>
        :rtype: str
        """
        return self._GlobalAcceleratorId

    @GlobalAcceleratorId.setter
    def GlobalAcceleratorId(self, GlobalAcceleratorId):
        self._GlobalAcceleratorId = GlobalAcceleratorId

    @property
    def ListenerId(self):
        r"""<p>监听器ID。</p>
        :rtype: str
        """
        return self._ListenerId

    @ListenerId.setter
    def ListenerId(self, ListenerId):
        self._ListenerId = ListenerId

    @property
    def AdditionalCertificates(self):
        r"""<p>证书ID。</p><p>当前只能添加服务器证书。</p>
        :rtype: list of str
        """
        return self._AdditionalCertificates

    @AdditionalCertificates.setter
    def AdditionalCertificates(self, AdditionalCertificates):
        self._AdditionalCertificates = AdditionalCertificates


    def _deserialize(self, params):
        self._GlobalAcceleratorId = params.get("GlobalAcceleratorId")
        self._ListenerId = params.get("ListenerId")
        self._AdditionalCertificates = params.get("AdditionalCertificates")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class CreateListenerAdditionalCertResponse(AbstractModel):
    r"""CreateListenerAdditionalCert返回参数结构体

    """

    def __init__(self):
        r"""
        :param _TaskId: <p>任务ID。</p>
        :type TaskId: str
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._TaskId = None
        self._RequestId = None

    @property
    def TaskId(self):
        r"""<p>任务ID。</p>
        :rtype: str
        """
        return self._TaskId

    @TaskId.setter
    def TaskId(self, TaskId):
        self._TaskId = TaskId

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
        self._RequestId = params.get("RequestId")


class CreateListenerRequest(AbstractModel):
    r"""CreateListener请求参数结构体

    """

    def __init__(self):
        r"""
        :param _GlobalAcceleratorId: <p>全球加速实例ID。</p>
        :type GlobalAcceleratorId: str
        :param _Name: <p>名称。</p><p>参数格式：以字母或中文开头，长度 2–128 个字符，支持字母、数字、中文、. - _</p>
        :type Name: str
        :param _PortRanges: <p>端口范围。</p>
        :type PortRanges: :class:`tencentcloud.ga2.v20250115.models.PortRanges`
        :param _Description: <p>描述信息，最大长度不能超过100个字符。</p>
        :type Description: str
        :param _ListenerType: <p>监听类型，默认为智能路由。</p><p>枚举值：</p><ul><li>Standard： 智能路由。</li></ul><p>默认值：Standard</p>
        :type ListenerType: str
        :param _Protocol: <p>协议。</p><p>枚举值：</p><ul><li>TCP： TCP</li><li>UDP： UDP</li><li>HTTP： HTTP</li><li>HTTPS： HTTPS</li></ul><p>默认值：TCP</p>
        :type Protocol: str
        :param _IdleTimeout: <p>连接空闲等待时间。</p><p>1、HTTP/HTTPS监听器，默认值为15，支持范围为1-60；<br>2、TCP监听器，默认值为900，支持范围为10-900；<br>3、UDP监听器，默认值为20，支持范围为10-20；</p>
        :type IdleTimeout: int
        :param _GetRealIpType: <p>四层获取源IP方式。</p><p>枚举值：</p><ul><li>TOA： TOA</li><li>ProxyProtocol： ProxyProtocol</li><li>ProxyProtocolV2： ProxyProtocolV2</li></ul><p>需要开启四层获取源IP方式，才填写此参数。</p>
        :type GetRealIpType: str
        :param _ClientAffinity: <p>是否开启会话保持。</p><p>枚举值：</p><ul><li>Open： 开启。</li><li>Close： 关闭。</li></ul><p>默认值：Close</p>
        :type ClientAffinity: str
        :param _RequestTimeout: <p>请求超时时间。</p><p>取值范围：[1, 180]</p><p>默认值：60</p><p>当HTTPS监听器时才可配置此参数。</p>
        :type RequestTimeout: int
        :param _XForwardedForRealIp: <p>是否打开七层获取源IP方式。</p>
        :type XForwardedForRealIp: bool
        :param _CertificationType: <p>解析方式。</p><p>枚举值：</p><ul><li>UNIDIRECTIONAL： 单向。</li><li>MUTUAL： 双向。</li></ul><p>HTTPS监听器，此字段必传。</p>
        :type CertificationType: str
        :param _CipherPolicyId: <p>加密算法套件。支持配置&#39;tls_policy_1.0-2&#39;, &#39;tls_policy_1.1-2&#39;, &#39;tls_policy_1.2&#39;, &#39;tls_policy_1.2_strict&#39;, &#39;tls_policy_1.2_strict-1.3&#39;。</p>
        :type CipherPolicyId: str
        :param _ServerCertificates: <p>服务器证书。</p><p>入参限制：当前仅支持传入一本证书；如果要使用多本证书，使用证书接口CreateListenerAdditionalCert来加其他证书。</p><p>当是HTTPS监听器时，此字段必传。</p>
        :type ServerCertificates: list of str
        :param _ClientCaCertificates: <p>客户端证书。</p><p>入参限制：1、当前仅支持传入一本证书；如果要使用多本证书，使用证书接口CreateListenerAdditionalCert来加其他证书。2、证书必须为CA证书。</p><p>当时HTTPS监听器且开启双向认证时，此字段必传。</p>
        :type ClientCaCertificates: list of str
        :param _HttpVersion: <p>HTTPS监听器支持选择版本</p><p>枚举值：</p><ul><li>HTTP/1.1： HTTP/1.1</li><li>HTTP/2： HTTP/2</li></ul>
        :type HttpVersion: str
        """
        self._GlobalAcceleratorId = None
        self._Name = None
        self._PortRanges = None
        self._Description = None
        self._ListenerType = None
        self._Protocol = None
        self._IdleTimeout = None
        self._GetRealIpType = None
        self._ClientAffinity = None
        self._RequestTimeout = None
        self._XForwardedForRealIp = None
        self._CertificationType = None
        self._CipherPolicyId = None
        self._ServerCertificates = None
        self._ClientCaCertificates = None
        self._HttpVersion = None

    @property
    def GlobalAcceleratorId(self):
        r"""<p>全球加速实例ID。</p>
        :rtype: str
        """
        return self._GlobalAcceleratorId

    @GlobalAcceleratorId.setter
    def GlobalAcceleratorId(self, GlobalAcceleratorId):
        self._GlobalAcceleratorId = GlobalAcceleratorId

    @property
    def Name(self):
        r"""<p>名称。</p><p>参数格式：以字母或中文开头，长度 2–128 个字符，支持字母、数字、中文、. - _</p>
        :rtype: str
        """
        return self._Name

    @Name.setter
    def Name(self, Name):
        self._Name = Name

    @property
    def PortRanges(self):
        r"""<p>端口范围。</p>
        :rtype: :class:`tencentcloud.ga2.v20250115.models.PortRanges`
        """
        return self._PortRanges

    @PortRanges.setter
    def PortRanges(self, PortRanges):
        self._PortRanges = PortRanges

    @property
    def Description(self):
        r"""<p>描述信息，最大长度不能超过100个字符。</p>
        :rtype: str
        """
        return self._Description

    @Description.setter
    def Description(self, Description):
        self._Description = Description

    @property
    def ListenerType(self):
        r"""<p>监听类型，默认为智能路由。</p><p>枚举值：</p><ul><li>Standard： 智能路由。</li></ul><p>默认值：Standard</p>
        :rtype: str
        """
        return self._ListenerType

    @ListenerType.setter
    def ListenerType(self, ListenerType):
        self._ListenerType = ListenerType

    @property
    def Protocol(self):
        r"""<p>协议。</p><p>枚举值：</p><ul><li>TCP： TCP</li><li>UDP： UDP</li><li>HTTP： HTTP</li><li>HTTPS： HTTPS</li></ul><p>默认值：TCP</p>
        :rtype: str
        """
        return self._Protocol

    @Protocol.setter
    def Protocol(self, Protocol):
        self._Protocol = Protocol

    @property
    def IdleTimeout(self):
        r"""<p>连接空闲等待时间。</p><p>1、HTTP/HTTPS监听器，默认值为15，支持范围为1-60；<br>2、TCP监听器，默认值为900，支持范围为10-900；<br>3、UDP监听器，默认值为20，支持范围为10-20；</p>
        :rtype: int
        """
        return self._IdleTimeout

    @IdleTimeout.setter
    def IdleTimeout(self, IdleTimeout):
        self._IdleTimeout = IdleTimeout

    @property
    def GetRealIpType(self):
        r"""<p>四层获取源IP方式。</p><p>枚举值：</p><ul><li>TOA： TOA</li><li>ProxyProtocol： ProxyProtocol</li><li>ProxyProtocolV2： ProxyProtocolV2</li></ul><p>需要开启四层获取源IP方式，才填写此参数。</p>
        :rtype: str
        """
        return self._GetRealIpType

    @GetRealIpType.setter
    def GetRealIpType(self, GetRealIpType):
        self._GetRealIpType = GetRealIpType

    @property
    def ClientAffinity(self):
        r"""<p>是否开启会话保持。</p><p>枚举值：</p><ul><li>Open： 开启。</li><li>Close： 关闭。</li></ul><p>默认值：Close</p>
        :rtype: str
        """
        return self._ClientAffinity

    @ClientAffinity.setter
    def ClientAffinity(self, ClientAffinity):
        self._ClientAffinity = ClientAffinity

    @property
    def RequestTimeout(self):
        r"""<p>请求超时时间。</p><p>取值范围：[1, 180]</p><p>默认值：60</p><p>当HTTPS监听器时才可配置此参数。</p>
        :rtype: int
        """
        return self._RequestTimeout

    @RequestTimeout.setter
    def RequestTimeout(self, RequestTimeout):
        self._RequestTimeout = RequestTimeout

    @property
    def XForwardedForRealIp(self):
        r"""<p>是否打开七层获取源IP方式。</p>
        :rtype: bool
        """
        return self._XForwardedForRealIp

    @XForwardedForRealIp.setter
    def XForwardedForRealIp(self, XForwardedForRealIp):
        self._XForwardedForRealIp = XForwardedForRealIp

    @property
    def CertificationType(self):
        r"""<p>解析方式。</p><p>枚举值：</p><ul><li>UNIDIRECTIONAL： 单向。</li><li>MUTUAL： 双向。</li></ul><p>HTTPS监听器，此字段必传。</p>
        :rtype: str
        """
        return self._CertificationType

    @CertificationType.setter
    def CertificationType(self, CertificationType):
        self._CertificationType = CertificationType

    @property
    def CipherPolicyId(self):
        r"""<p>加密算法套件。支持配置&#39;tls_policy_1.0-2&#39;, &#39;tls_policy_1.1-2&#39;, &#39;tls_policy_1.2&#39;, &#39;tls_policy_1.2_strict&#39;, &#39;tls_policy_1.2_strict-1.3&#39;。</p>
        :rtype: str
        """
        return self._CipherPolicyId

    @CipherPolicyId.setter
    def CipherPolicyId(self, CipherPolicyId):
        self._CipherPolicyId = CipherPolicyId

    @property
    def ServerCertificates(self):
        r"""<p>服务器证书。</p><p>入参限制：当前仅支持传入一本证书；如果要使用多本证书，使用证书接口CreateListenerAdditionalCert来加其他证书。</p><p>当是HTTPS监听器时，此字段必传。</p>
        :rtype: list of str
        """
        return self._ServerCertificates

    @ServerCertificates.setter
    def ServerCertificates(self, ServerCertificates):
        self._ServerCertificates = ServerCertificates

    @property
    def ClientCaCertificates(self):
        r"""<p>客户端证书。</p><p>入参限制：1、当前仅支持传入一本证书；如果要使用多本证书，使用证书接口CreateListenerAdditionalCert来加其他证书。2、证书必须为CA证书。</p><p>当时HTTPS监听器且开启双向认证时，此字段必传。</p>
        :rtype: list of str
        """
        return self._ClientCaCertificates

    @ClientCaCertificates.setter
    def ClientCaCertificates(self, ClientCaCertificates):
        self._ClientCaCertificates = ClientCaCertificates

    @property
    def HttpVersion(self):
        r"""<p>HTTPS监听器支持选择版本</p><p>枚举值：</p><ul><li>HTTP/1.1： HTTP/1.1</li><li>HTTP/2： HTTP/2</li></ul>
        :rtype: str
        """
        return self._HttpVersion

    @HttpVersion.setter
    def HttpVersion(self, HttpVersion):
        self._HttpVersion = HttpVersion


    def _deserialize(self, params):
        self._GlobalAcceleratorId = params.get("GlobalAcceleratorId")
        self._Name = params.get("Name")
        if params.get("PortRanges") is not None:
            self._PortRanges = PortRanges()
            self._PortRanges._deserialize(params.get("PortRanges"))
        self._Description = params.get("Description")
        self._ListenerType = params.get("ListenerType")
        self._Protocol = params.get("Protocol")
        self._IdleTimeout = params.get("IdleTimeout")
        self._GetRealIpType = params.get("GetRealIpType")
        self._ClientAffinity = params.get("ClientAffinity")
        self._RequestTimeout = params.get("RequestTimeout")
        self._XForwardedForRealIp = params.get("XForwardedForRealIp")
        self._CertificationType = params.get("CertificationType")
        self._CipherPolicyId = params.get("CipherPolicyId")
        self._ServerCertificates = params.get("ServerCertificates")
        self._ClientCaCertificates = params.get("ClientCaCertificates")
        self._HttpVersion = params.get("HttpVersion")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class CreateListenerResponse(AbstractModel):
    r"""CreateListener返回参数结构体

    """

    def __init__(self):
        r"""
        :param _TaskId: <p>任务ID。</p>
        :type TaskId: str
        :param _ListenerId: <p>监听器ID。</p>
        :type ListenerId: str
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._TaskId = None
        self._ListenerId = None
        self._RequestId = None

    @property
    def TaskId(self):
        r"""<p>任务ID。</p>
        :rtype: str
        """
        return self._TaskId

    @TaskId.setter
    def TaskId(self, TaskId):
        self._TaskId = TaskId

    @property
    def ListenerId(self):
        r"""<p>监听器ID。</p>
        :rtype: str
        """
        return self._ListenerId

    @ListenerId.setter
    def ListenerId(self, ListenerId):
        self._ListenerId = ListenerId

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
        self._ListenerId = params.get("ListenerId")
        self._RequestId = params.get("RequestId")


class DeleteAccelerateAreasRequest(AbstractModel):
    r"""DeleteAccelerateAreas请求参数结构体

    """

    def __init__(self):
        r"""
        :param _GlobalAcceleratorId: 全球加速实例ID。
        :type GlobalAcceleratorId: str
        :param _AcceleratorAreaIds: 加速地域ID。
        :type AcceleratorAreaIds: list of str
        """
        self._GlobalAcceleratorId = None
        self._AcceleratorAreaIds = None

    @property
    def GlobalAcceleratorId(self):
        r"""全球加速实例ID。
        :rtype: str
        """
        return self._GlobalAcceleratorId

    @GlobalAcceleratorId.setter
    def GlobalAcceleratorId(self, GlobalAcceleratorId):
        self._GlobalAcceleratorId = GlobalAcceleratorId

    @property
    def AcceleratorAreaIds(self):
        r"""加速地域ID。
        :rtype: list of str
        """
        return self._AcceleratorAreaIds

    @AcceleratorAreaIds.setter
    def AcceleratorAreaIds(self, AcceleratorAreaIds):
        self._AcceleratorAreaIds = AcceleratorAreaIds


    def _deserialize(self, params):
        self._GlobalAcceleratorId = params.get("GlobalAcceleratorId")
        self._AcceleratorAreaIds = params.get("AcceleratorAreaIds")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DeleteAccelerateAreasResponse(AbstractModel):
    r"""DeleteAccelerateAreas返回参数结构体

    """

    def __init__(self):
        r"""
        :param _TaskId: 异步任务ID。
        :type TaskId: str
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._TaskId = None
        self._RequestId = None

    @property
    def TaskId(self):
        r"""异步任务ID。
        :rtype: str
        """
        return self._TaskId

    @TaskId.setter
    def TaskId(self, TaskId):
        self._TaskId = TaskId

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
        self._RequestId = params.get("RequestId")


class DeleteEndpointGroupsRequest(AbstractModel):
    r"""DeleteEndpointGroups请求参数结构体

    """

    def __init__(self):
        r"""
        :param _GlobalAcceleratorId: 全球加速实例ID。
        :type GlobalAcceleratorId: str
        :param _ListenerId: 监听器ID。
        :type ListenerId: str
        :param _EndpointGroupIds: 终端节点组ID。
        :type EndpointGroupIds: list of str
        """
        self._GlobalAcceleratorId = None
        self._ListenerId = None
        self._EndpointGroupIds = None

    @property
    def GlobalAcceleratorId(self):
        r"""全球加速实例ID。
        :rtype: str
        """
        return self._GlobalAcceleratorId

    @GlobalAcceleratorId.setter
    def GlobalAcceleratorId(self, GlobalAcceleratorId):
        self._GlobalAcceleratorId = GlobalAcceleratorId

    @property
    def ListenerId(self):
        r"""监听器ID。
        :rtype: str
        """
        return self._ListenerId

    @ListenerId.setter
    def ListenerId(self, ListenerId):
        self._ListenerId = ListenerId

    @property
    def EndpointGroupIds(self):
        r"""终端节点组ID。
        :rtype: list of str
        """
        return self._EndpointGroupIds

    @EndpointGroupIds.setter
    def EndpointGroupIds(self, EndpointGroupIds):
        self._EndpointGroupIds = EndpointGroupIds


    def _deserialize(self, params):
        self._GlobalAcceleratorId = params.get("GlobalAcceleratorId")
        self._ListenerId = params.get("ListenerId")
        self._EndpointGroupIds = params.get("EndpointGroupIds")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DeleteEndpointGroupsResponse(AbstractModel):
    r"""DeleteEndpointGroups返回参数结构体

    """

    def __init__(self):
        r"""
        :param _TaskId: 任务ID。
        :type TaskId: str
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._TaskId = None
        self._RequestId = None

    @property
    def TaskId(self):
        r"""任务ID。
        :rtype: str
        """
        return self._TaskId

    @TaskId.setter
    def TaskId(self, TaskId):
        self._TaskId = TaskId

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
        self._RequestId = params.get("RequestId")


class DeleteForwardingPolicyRequest(AbstractModel):
    r"""DeleteForwardingPolicy请求参数结构体

    """

    def __init__(self):
        r"""
        :param _GlobalAcceleratorId: 全球加速实例ID。
        :type GlobalAcceleratorId: str
        :param _ListenerId: 监听器ID。
        :type ListenerId: str
        :param _ForwardingPolicyId: 策略ID。
        :type ForwardingPolicyId: str
        """
        self._GlobalAcceleratorId = None
        self._ListenerId = None
        self._ForwardingPolicyId = None

    @property
    def GlobalAcceleratorId(self):
        r"""全球加速实例ID。
        :rtype: str
        """
        return self._GlobalAcceleratorId

    @GlobalAcceleratorId.setter
    def GlobalAcceleratorId(self, GlobalAcceleratorId):
        self._GlobalAcceleratorId = GlobalAcceleratorId

    @property
    def ListenerId(self):
        r"""监听器ID。
        :rtype: str
        """
        return self._ListenerId

    @ListenerId.setter
    def ListenerId(self, ListenerId):
        self._ListenerId = ListenerId

    @property
    def ForwardingPolicyId(self):
        r"""策略ID。
        :rtype: str
        """
        return self._ForwardingPolicyId

    @ForwardingPolicyId.setter
    def ForwardingPolicyId(self, ForwardingPolicyId):
        self._ForwardingPolicyId = ForwardingPolicyId


    def _deserialize(self, params):
        self._GlobalAcceleratorId = params.get("GlobalAcceleratorId")
        self._ListenerId = params.get("ListenerId")
        self._ForwardingPolicyId = params.get("ForwardingPolicyId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DeleteForwardingPolicyResponse(AbstractModel):
    r"""DeleteForwardingPolicy返回参数结构体

    """

    def __init__(self):
        r"""
        :param _TaskId: 异步任务ID。
        :type TaskId: str
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._TaskId = None
        self._RequestId = None

    @property
    def TaskId(self):
        r"""异步任务ID。
        :rtype: str
        """
        return self._TaskId

    @TaskId.setter
    def TaskId(self, TaskId):
        self._TaskId = TaskId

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
        self._RequestId = params.get("RequestId")


class DeleteForwardingRuleRequest(AbstractModel):
    r"""DeleteForwardingRule请求参数结构体

    """

    def __init__(self):
        r"""
        :param _GlobalAcceleratorId: <p>全球加速实例ID。</p>
        :type GlobalAcceleratorId: str
        :param _ListenerId: <p>监听器ID。</p>
        :type ListenerId: str
        :param _ForwardingPolicyId: <p>七层转发策略ID。</p>
        :type ForwardingPolicyId: str
        :param _ForwardingRuleId: <p>七层转发规则ID。</p>
        :type ForwardingRuleId: str
        """
        self._GlobalAcceleratorId = None
        self._ListenerId = None
        self._ForwardingPolicyId = None
        self._ForwardingRuleId = None

    @property
    def GlobalAcceleratorId(self):
        r"""<p>全球加速实例ID。</p>
        :rtype: str
        """
        return self._GlobalAcceleratorId

    @GlobalAcceleratorId.setter
    def GlobalAcceleratorId(self, GlobalAcceleratorId):
        self._GlobalAcceleratorId = GlobalAcceleratorId

    @property
    def ListenerId(self):
        r"""<p>监听器ID。</p>
        :rtype: str
        """
        return self._ListenerId

    @ListenerId.setter
    def ListenerId(self, ListenerId):
        self._ListenerId = ListenerId

    @property
    def ForwardingPolicyId(self):
        r"""<p>七层转发策略ID。</p>
        :rtype: str
        """
        return self._ForwardingPolicyId

    @ForwardingPolicyId.setter
    def ForwardingPolicyId(self, ForwardingPolicyId):
        self._ForwardingPolicyId = ForwardingPolicyId

    @property
    def ForwardingRuleId(self):
        r"""<p>七层转发规则ID。</p>
        :rtype: str
        """
        return self._ForwardingRuleId

    @ForwardingRuleId.setter
    def ForwardingRuleId(self, ForwardingRuleId):
        self._ForwardingRuleId = ForwardingRuleId


    def _deserialize(self, params):
        self._GlobalAcceleratorId = params.get("GlobalAcceleratorId")
        self._ListenerId = params.get("ListenerId")
        self._ForwardingPolicyId = params.get("ForwardingPolicyId")
        self._ForwardingRuleId = params.get("ForwardingRuleId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DeleteForwardingRuleResponse(AbstractModel):
    r"""DeleteForwardingRule返回参数结构体

    """

    def __init__(self):
        r"""
        :param _TaskId: <p>异步任务ID。</p>
        :type TaskId: str
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._TaskId = None
        self._RequestId = None

    @property
    def TaskId(self):
        r"""<p>异步任务ID。</p>
        :rtype: str
        """
        return self._TaskId

    @TaskId.setter
    def TaskId(self, TaskId):
        self._TaskId = TaskId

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
        self._RequestId = params.get("RequestId")


class DeleteGlobalAcceleratorAccessLogRequest(AbstractModel):
    r"""DeleteGlobalAcceleratorAccessLog请求参数结构体

    """

    def __init__(self):
        r"""
        :param _LogPushTaskId: <p>日志唯一Id</p>
        :type LogPushTaskId: str
        :param _GlobalAcceleratorId: <p>全球加速实例ID</p>
        :type GlobalAcceleratorId: str
        """
        self._LogPushTaskId = None
        self._GlobalAcceleratorId = None

    @property
    def LogPushTaskId(self):
        r"""<p>日志唯一Id</p>
        :rtype: str
        """
        return self._LogPushTaskId

    @LogPushTaskId.setter
    def LogPushTaskId(self, LogPushTaskId):
        self._LogPushTaskId = LogPushTaskId

    @property
    def GlobalAcceleratorId(self):
        r"""<p>全球加速实例ID</p>
        :rtype: str
        """
        return self._GlobalAcceleratorId

    @GlobalAcceleratorId.setter
    def GlobalAcceleratorId(self, GlobalAcceleratorId):
        self._GlobalAcceleratorId = GlobalAcceleratorId


    def _deserialize(self, params):
        self._LogPushTaskId = params.get("LogPushTaskId")
        self._GlobalAcceleratorId = params.get("GlobalAcceleratorId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DeleteGlobalAcceleratorAccessLogResponse(AbstractModel):
    r"""DeleteGlobalAcceleratorAccessLog返回参数结构体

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


class DeleteGlobalAcceleratorAclPolicyRequest(AbstractModel):
    r"""DeleteGlobalAcceleratorAclPolicy请求参数结构体

    """

    def __init__(self):
        r"""
        :param _GlobalAcceleratorId: 全球加速实例ID。
        :type GlobalAcceleratorId: str
        :param _GlobalAcceleratorAclPolicyId: 访问控制策略ID。
        :type GlobalAcceleratorAclPolicyId: str
        """
        self._GlobalAcceleratorId = None
        self._GlobalAcceleratorAclPolicyId = None

    @property
    def GlobalAcceleratorId(self):
        r"""全球加速实例ID。
        :rtype: str
        """
        return self._GlobalAcceleratorId

    @GlobalAcceleratorId.setter
    def GlobalAcceleratorId(self, GlobalAcceleratorId):
        self._GlobalAcceleratorId = GlobalAcceleratorId

    @property
    def GlobalAcceleratorAclPolicyId(self):
        r"""访问控制策略ID。
        :rtype: str
        """
        return self._GlobalAcceleratorAclPolicyId

    @GlobalAcceleratorAclPolicyId.setter
    def GlobalAcceleratorAclPolicyId(self, GlobalAcceleratorAclPolicyId):
        self._GlobalAcceleratorAclPolicyId = GlobalAcceleratorAclPolicyId


    def _deserialize(self, params):
        self._GlobalAcceleratorId = params.get("GlobalAcceleratorId")
        self._GlobalAcceleratorAclPolicyId = params.get("GlobalAcceleratorAclPolicyId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DeleteGlobalAcceleratorAclPolicyResponse(AbstractModel):
    r"""DeleteGlobalAcceleratorAclPolicy返回参数结构体

    """

    def __init__(self):
        r"""
        :param _TaskId: 异步任务ID。
        :type TaskId: str
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._TaskId = None
        self._RequestId = None

    @property
    def TaskId(self):
        r"""异步任务ID。
        :rtype: str
        """
        return self._TaskId

    @TaskId.setter
    def TaskId(self, TaskId):
        self._TaskId = TaskId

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
        self._RequestId = params.get("RequestId")


class DeleteGlobalAcceleratorAclRuleRequest(AbstractModel):
    r"""DeleteGlobalAcceleratorAclRule请求参数结构体

    """

    def __init__(self):
        r"""
        :param _GlobalAcceleratorId: <p>全球加速实例ID。</p>
        :type GlobalAcceleratorId: str
        :param _GlobalAcceleratorAclPolicyId: <p>访问控制策略ID</p>
        :type GlobalAcceleratorAclPolicyId: str
        :param _GlobalAcceleratorAclRuleIds: <p>访问规则ID</p>
        :type GlobalAcceleratorAclRuleIds: list of str
        """
        self._GlobalAcceleratorId = None
        self._GlobalAcceleratorAclPolicyId = None
        self._GlobalAcceleratorAclRuleIds = None

    @property
    def GlobalAcceleratorId(self):
        r"""<p>全球加速实例ID。</p>
        :rtype: str
        """
        return self._GlobalAcceleratorId

    @GlobalAcceleratorId.setter
    def GlobalAcceleratorId(self, GlobalAcceleratorId):
        self._GlobalAcceleratorId = GlobalAcceleratorId

    @property
    def GlobalAcceleratorAclPolicyId(self):
        r"""<p>访问控制策略ID</p>
        :rtype: str
        """
        return self._GlobalAcceleratorAclPolicyId

    @GlobalAcceleratorAclPolicyId.setter
    def GlobalAcceleratorAclPolicyId(self, GlobalAcceleratorAclPolicyId):
        self._GlobalAcceleratorAclPolicyId = GlobalAcceleratorAclPolicyId

    @property
    def GlobalAcceleratorAclRuleIds(self):
        r"""<p>访问规则ID</p>
        :rtype: list of str
        """
        return self._GlobalAcceleratorAclRuleIds

    @GlobalAcceleratorAclRuleIds.setter
    def GlobalAcceleratorAclRuleIds(self, GlobalAcceleratorAclRuleIds):
        self._GlobalAcceleratorAclRuleIds = GlobalAcceleratorAclRuleIds


    def _deserialize(self, params):
        self._GlobalAcceleratorId = params.get("GlobalAcceleratorId")
        self._GlobalAcceleratorAclPolicyId = params.get("GlobalAcceleratorAclPolicyId")
        self._GlobalAcceleratorAclRuleIds = params.get("GlobalAcceleratorAclRuleIds")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DeleteGlobalAcceleratorAclRuleResponse(AbstractModel):
    r"""DeleteGlobalAcceleratorAclRule返回参数结构体

    """

    def __init__(self):
        r"""
        :param _TaskId: <p>异步任务ID。</p>
        :type TaskId: str
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._TaskId = None
        self._RequestId = None

    @property
    def TaskId(self):
        r"""<p>异步任务ID。</p>
        :rtype: str
        """
        return self._TaskId

    @TaskId.setter
    def TaskId(self, TaskId):
        self._TaskId = TaskId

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
        self._RequestId = params.get("RequestId")


class DeleteGlobalAcceleratorRequest(AbstractModel):
    r"""DeleteGlobalAccelerator请求参数结构体

    """

    def __init__(self):
        r"""
        :param _GlobalAcceleratorId: 全球加速实例ID。
        :type GlobalAcceleratorId: str
        """
        self._GlobalAcceleratorId = None

    @property
    def GlobalAcceleratorId(self):
        r"""全球加速实例ID。
        :rtype: str
        """
        return self._GlobalAcceleratorId

    @GlobalAcceleratorId.setter
    def GlobalAcceleratorId(self, GlobalAcceleratorId):
        self._GlobalAcceleratorId = GlobalAcceleratorId


    def _deserialize(self, params):
        self._GlobalAcceleratorId = params.get("GlobalAcceleratorId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DeleteGlobalAcceleratorResponse(AbstractModel):
    r"""DeleteGlobalAccelerator返回参数结构体

    """

    def __init__(self):
        r"""
        :param _TaskId: 任务ID。
        :type TaskId: str
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._TaskId = None
        self._RequestId = None

    @property
    def TaskId(self):
        r"""任务ID。
        :rtype: str
        """
        return self._TaskId

    @TaskId.setter
    def TaskId(self, TaskId):
        self._TaskId = TaskId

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
        self._RequestId = params.get("RequestId")


class DeleteListenerAdditionalCertRequest(AbstractModel):
    r"""DeleteListenerAdditionalCert请求参数结构体

    """

    def __init__(self):
        r"""
        :param _GlobalAcceleratorId: 全球加速实例ID。
        :type GlobalAcceleratorId: str
        :param _ListenerId: 监听器ID。
        :type ListenerId: str
        :param _AdditionalCertificates: 证书ID。
        :type AdditionalCertificates: list of str
        """
        self._GlobalAcceleratorId = None
        self._ListenerId = None
        self._AdditionalCertificates = None

    @property
    def GlobalAcceleratorId(self):
        r"""全球加速实例ID。
        :rtype: str
        """
        return self._GlobalAcceleratorId

    @GlobalAcceleratorId.setter
    def GlobalAcceleratorId(self, GlobalAcceleratorId):
        self._GlobalAcceleratorId = GlobalAcceleratorId

    @property
    def ListenerId(self):
        r"""监听器ID。
        :rtype: str
        """
        return self._ListenerId

    @ListenerId.setter
    def ListenerId(self, ListenerId):
        self._ListenerId = ListenerId

    @property
    def AdditionalCertificates(self):
        r"""证书ID。
        :rtype: list of str
        """
        return self._AdditionalCertificates

    @AdditionalCertificates.setter
    def AdditionalCertificates(self, AdditionalCertificates):
        self._AdditionalCertificates = AdditionalCertificates


    def _deserialize(self, params):
        self._GlobalAcceleratorId = params.get("GlobalAcceleratorId")
        self._ListenerId = params.get("ListenerId")
        self._AdditionalCertificates = params.get("AdditionalCertificates")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DeleteListenerAdditionalCertResponse(AbstractModel):
    r"""DeleteListenerAdditionalCert返回参数结构体

    """

    def __init__(self):
        r"""
        :param _TaskId: 任务ID。
        :type TaskId: str
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._TaskId = None
        self._RequestId = None

    @property
    def TaskId(self):
        r"""任务ID。
        :rtype: str
        """
        return self._TaskId

    @TaskId.setter
    def TaskId(self, TaskId):
        self._TaskId = TaskId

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
        self._RequestId = params.get("RequestId")


class DeleteListenerRequest(AbstractModel):
    r"""DeleteListener请求参数结构体

    """

    def __init__(self):
        r"""
        :param _GlobalAcceleratorId: 全球加速实例ID。
        :type GlobalAcceleratorId: str
        :param _ListenerId: 监听器ID。
        :type ListenerId: str
        """
        self._GlobalAcceleratorId = None
        self._ListenerId = None

    @property
    def GlobalAcceleratorId(self):
        r"""全球加速实例ID。
        :rtype: str
        """
        return self._GlobalAcceleratorId

    @GlobalAcceleratorId.setter
    def GlobalAcceleratorId(self, GlobalAcceleratorId):
        self._GlobalAcceleratorId = GlobalAcceleratorId

    @property
    def ListenerId(self):
        r"""监听器ID。
        :rtype: str
        """
        return self._ListenerId

    @ListenerId.setter
    def ListenerId(self, ListenerId):
        self._ListenerId = ListenerId


    def _deserialize(self, params):
        self._GlobalAcceleratorId = params.get("GlobalAcceleratorId")
        self._ListenerId = params.get("ListenerId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DeleteListenerResponse(AbstractModel):
    r"""DeleteListener返回参数结构体

    """

    def __init__(self):
        r"""
        :param _TaskId: 任务ID。
        :type TaskId: str
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._TaskId = None
        self._RequestId = None

    @property
    def TaskId(self):
        r"""任务ID。
        :rtype: str
        """
        return self._TaskId

    @TaskId.setter
    def TaskId(self, TaskId):
        self._TaskId = TaskId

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
        self._RequestId = params.get("RequestId")


class DescribeAccelerateAreasRequest(AbstractModel):
    r"""DescribeAccelerateAreas请求参数结构体

    """

    def __init__(self):
        r"""
        :param _GlobalAcceleratorId: <p>全球加速实例ID。</p>
        :type GlobalAcceleratorId: str
        :param _Offset: <p>偏移量。默认为0。</p>
        :type Offset: int
        :param _Limit: <p>符合条件实例数量。默认为20，最大200。</p>
        :type Limit: int
        :param _Filters: <p>过滤条件。 accelerate-region- String -（过滤条件）终端节点组地域。</p>
        :type Filters: list of Filter
        """
        self._GlobalAcceleratorId = None
        self._Offset = None
        self._Limit = None
        self._Filters = None

    @property
    def GlobalAcceleratorId(self):
        r"""<p>全球加速实例ID。</p>
        :rtype: str
        """
        return self._GlobalAcceleratorId

    @GlobalAcceleratorId.setter
    def GlobalAcceleratorId(self, GlobalAcceleratorId):
        self._GlobalAcceleratorId = GlobalAcceleratorId

    @property
    def Offset(self):
        r"""<p>偏移量。默认为0。</p>
        :rtype: int
        """
        return self._Offset

    @Offset.setter
    def Offset(self, Offset):
        self._Offset = Offset

    @property
    def Limit(self):
        r"""<p>符合条件实例数量。默认为20，最大200。</p>
        :rtype: int
        """
        return self._Limit

    @Limit.setter
    def Limit(self, Limit):
        self._Limit = Limit

    @property
    def Filters(self):
        r"""<p>过滤条件。 accelerate-region- String -（过滤条件）终端节点组地域。</p>
        :rtype: list of Filter
        """
        return self._Filters

    @Filters.setter
    def Filters(self, Filters):
        self._Filters = Filters


    def _deserialize(self, params):
        self._GlobalAcceleratorId = params.get("GlobalAcceleratorId")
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
        


class DescribeAccelerateAreasResponse(AbstractModel):
    r"""DescribeAccelerateAreas返回参数结构体

    """

    def __init__(self):
        r"""
        :param _AccelerateAreaSet: <p>加速地域信息。</p>
        :type AccelerateAreaSet: list of AcceleratorAreas
        :param _TotalCount: <p>实例个数。</p>
        :type TotalCount: int
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._AccelerateAreaSet = None
        self._TotalCount = None
        self._RequestId = None

    @property
    def AccelerateAreaSet(self):
        r"""<p>加速地域信息。</p>
        :rtype: list of AcceleratorAreas
        """
        return self._AccelerateAreaSet

    @AccelerateAreaSet.setter
    def AccelerateAreaSet(self, AccelerateAreaSet):
        self._AccelerateAreaSet = AccelerateAreaSet

    @property
    def TotalCount(self):
        r"""<p>实例个数。</p>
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
        if params.get("AccelerateAreaSet") is not None:
            self._AccelerateAreaSet = []
            for item in params.get("AccelerateAreaSet"):
                obj = AcceleratorAreas()
                obj._deserialize(item)
                self._AccelerateAreaSet.append(obj)
        self._TotalCount = params.get("TotalCount")
        self._RequestId = params.get("RequestId")


class DescribeAccelerateRegionsRequest(AbstractModel):
    r"""DescribeAccelerateRegions请求参数结构体

    """


class DescribeAccelerateRegionsResponse(AbstractModel):
    r"""DescribeAccelerateRegions返回参数结构体

    """

    def __init__(self):
        r"""
        :param _AcceleratorRegionSet: <p>加速地域信息。</p>
        :type AcceleratorRegionSet: list of AcceleratorRegionSet
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._AcceleratorRegionSet = None
        self._RequestId = None

    @property
    def AcceleratorRegionSet(self):
        r"""<p>加速地域信息。</p>
        :rtype: list of AcceleratorRegionSet
        """
        return self._AcceleratorRegionSet

    @AcceleratorRegionSet.setter
    def AcceleratorRegionSet(self, AcceleratorRegionSet):
        self._AcceleratorRegionSet = AcceleratorRegionSet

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
        if params.get("AcceleratorRegionSet") is not None:
            self._AcceleratorRegionSet = []
            for item in params.get("AcceleratorRegionSet"):
                obj = AcceleratorRegionSet()
                obj._deserialize(item)
                self._AcceleratorRegionSet.append(obj)
        self._RequestId = params.get("RequestId")


class DescribeAccessLogParamRequest(AbstractModel):
    r"""DescribeAccessLogParam请求参数结构体

    """

    def __init__(self):
        r"""
        :param _GlobalAcceleratorId: <p>全球加速实例ID。</p>
        :type GlobalAcceleratorId: str
        """
        self._GlobalAcceleratorId = None

    @property
    def GlobalAcceleratorId(self):
        r"""<p>全球加速实例ID。</p>
        :rtype: str
        """
        return self._GlobalAcceleratorId

    @GlobalAcceleratorId.setter
    def GlobalAcceleratorId(self, GlobalAcceleratorId):
        self._GlobalAcceleratorId = GlobalAcceleratorId


    def _deserialize(self, params):
        self._GlobalAcceleratorId = params.get("GlobalAcceleratorId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeAccessLogParamResponse(AbstractModel):
    r"""DescribeAccessLogParam返回参数结构体

    """

    def __init__(self):
        r"""
        :param _L7Param: <p>七层可选参数</p>
        :type L7Param: list of str
        :param _L4Param: <p>四层可选参数</p>
        :type L4Param: list of str
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._L7Param = None
        self._L4Param = None
        self._RequestId = None

    @property
    def L7Param(self):
        r"""<p>七层可选参数</p>
        :rtype: list of str
        """
        return self._L7Param

    @L7Param.setter
    def L7Param(self, L7Param):
        self._L7Param = L7Param

    @property
    def L4Param(self):
        r"""<p>四层可选参数</p>
        :rtype: list of str
        """
        return self._L4Param

    @L4Param.setter
    def L4Param(self, L4Param):
        self._L4Param = L4Param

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
        self._L7Param = params.get("L7Param")
        self._L4Param = params.get("L4Param")
        self._RequestId = params.get("RequestId")


class DescribeCrossBorderSettlementRequest(AbstractModel):
    r"""DescribeCrossBorderSettlement请求参数结构体

    """

    def __init__(self):
        r"""
        :param _GlobalAcceleratorId: 全球加速实例ID。
        :type GlobalAcceleratorId: str
        :param _AccelerateRegion: 加速地域。
        :type AccelerateRegion: str
        :param _EndpointGroupRegion: 终端节点组地域。
        :type EndpointGroupRegion: str
        :param _SettlementMonth: 账单年月时间。
        :type SettlementMonth: int
        """
        self._GlobalAcceleratorId = None
        self._AccelerateRegion = None
        self._EndpointGroupRegion = None
        self._SettlementMonth = None

    @property
    def GlobalAcceleratorId(self):
        r"""全球加速实例ID。
        :rtype: str
        """
        return self._GlobalAcceleratorId

    @GlobalAcceleratorId.setter
    def GlobalAcceleratorId(self, GlobalAcceleratorId):
        self._GlobalAcceleratorId = GlobalAcceleratorId

    @property
    def AccelerateRegion(self):
        r"""加速地域。
        :rtype: str
        """
        return self._AccelerateRegion

    @AccelerateRegion.setter
    def AccelerateRegion(self, AccelerateRegion):
        self._AccelerateRegion = AccelerateRegion

    @property
    def EndpointGroupRegion(self):
        r"""终端节点组地域。
        :rtype: str
        """
        return self._EndpointGroupRegion

    @EndpointGroupRegion.setter
    def EndpointGroupRegion(self, EndpointGroupRegion):
        self._EndpointGroupRegion = EndpointGroupRegion

    @property
    def SettlementMonth(self):
        r"""账单年月时间。
        :rtype: int
        """
        return self._SettlementMonth

    @SettlementMonth.setter
    def SettlementMonth(self, SettlementMonth):
        self._SettlementMonth = SettlementMonth


    def _deserialize(self, params):
        self._GlobalAcceleratorId = params.get("GlobalAcceleratorId")
        self._AccelerateRegion = params.get("AccelerateRegion")
        self._EndpointGroupRegion = params.get("EndpointGroupRegion")
        self._SettlementMonth = params.get("SettlementMonth")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeCrossBorderSettlementResponse(AbstractModel):
    r"""DescribeCrossBorderSettlement返回参数结构体

    """

    def __init__(self):
        r"""
        :param _Traffic: 流量用量，单位是GB；精度为保留小数点6位。
        :type Traffic: float
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._Traffic = None
        self._RequestId = None

    @property
    def Traffic(self):
        r"""流量用量，单位是GB；精度为保留小数点6位。
        :rtype: float
        """
        return self._Traffic

    @Traffic.setter
    def Traffic(self, Traffic):
        self._Traffic = Traffic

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
        self._Traffic = params.get("Traffic")
        self._RequestId = params.get("RequestId")


class DescribeEndpointGroupsRequest(AbstractModel):
    r"""DescribeEndpointGroups请求参数结构体

    """

    def __init__(self):
        r"""
        :param _GlobalAcceleratorId: <p>全球加速实例ID。</p>
        :type GlobalAcceleratorId: str
        :param _Offset: <p>偏移量</p><p>默认值：0</p>
        :type Offset: int
        :param _Limit: <p>返回数量</p><p>取值范围：[1, 10]</p><p>默认值：10</p>
        :type Limit: int
        :param _Filters: <p>过滤条件。  endpoint-group-id- String -（过滤条件）终端节点组实例ID。endpoint-group-type- String -（过滤条件）终端节点组实例类型。listener-id- String -（过滤条件）监听器实例ID。endpoint-group-name- String -（过滤条件）终端节点组名称。</p>
        :type Filters: list of Filter
        """
        self._GlobalAcceleratorId = None
        self._Offset = None
        self._Limit = None
        self._Filters = None

    @property
    def GlobalAcceleratorId(self):
        r"""<p>全球加速实例ID。</p>
        :rtype: str
        """
        return self._GlobalAcceleratorId

    @GlobalAcceleratorId.setter
    def GlobalAcceleratorId(self, GlobalAcceleratorId):
        self._GlobalAcceleratorId = GlobalAcceleratorId

    @property
    def Offset(self):
        r"""<p>偏移量</p><p>默认值：0</p>
        :rtype: int
        """
        return self._Offset

    @Offset.setter
    def Offset(self, Offset):
        self._Offset = Offset

    @property
    def Limit(self):
        r"""<p>返回数量</p><p>取值范围：[1, 10]</p><p>默认值：10</p>
        :rtype: int
        """
        return self._Limit

    @Limit.setter
    def Limit(self, Limit):
        self._Limit = Limit

    @property
    def Filters(self):
        r"""<p>过滤条件。  endpoint-group-id- String -（过滤条件）终端节点组实例ID。endpoint-group-type- String -（过滤条件）终端节点组实例类型。listener-id- String -（过滤条件）监听器实例ID。endpoint-group-name- String -（过滤条件）终端节点组名称。</p>
        :rtype: list of Filter
        """
        return self._Filters

    @Filters.setter
    def Filters(self, Filters):
        self._Filters = Filters


    def _deserialize(self, params):
        self._GlobalAcceleratorId = params.get("GlobalAcceleratorId")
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
        


class DescribeEndpointGroupsResponse(AbstractModel):
    r"""DescribeEndpointGroups返回参数结构体

    """

    def __init__(self):
        r"""
        :param _EndpointGroupConfigurationSet: <p>符合条件的终端节点组。</p>
        :type EndpointGroupConfigurationSet: list of EndpointGroupConfigurationSet
        :param _TotalCount: <p>符合条件的实例个数。</p>
        :type TotalCount: int
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._EndpointGroupConfigurationSet = None
        self._TotalCount = None
        self._RequestId = None

    @property
    def EndpointGroupConfigurationSet(self):
        r"""<p>符合条件的终端节点组。</p>
        :rtype: list of EndpointGroupConfigurationSet
        """
        return self._EndpointGroupConfigurationSet

    @EndpointGroupConfigurationSet.setter
    def EndpointGroupConfigurationSet(self, EndpointGroupConfigurationSet):
        self._EndpointGroupConfigurationSet = EndpointGroupConfigurationSet

    @property
    def TotalCount(self):
        r"""<p>符合条件的实例个数。</p>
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
        if params.get("EndpointGroupConfigurationSet") is not None:
            self._EndpointGroupConfigurationSet = []
            for item in params.get("EndpointGroupConfigurationSet"):
                obj = EndpointGroupConfigurationSet()
                obj._deserialize(item)
                self._EndpointGroupConfigurationSet.append(obj)
        self._TotalCount = params.get("TotalCount")
        self._RequestId = params.get("RequestId")


class DescribeForwardingPolicyRequest(AbstractModel):
    r"""DescribeForwardingPolicy请求参数结构体

    """

    def __init__(self):
        r"""
        :param _GlobalAcceleratorId: <p>全球加速实例ID。</p>
        :type GlobalAcceleratorId: str
        :param _ListenerId: <p>监听器ID。</p>
        :type ListenerId: str
        :param _Offset: <p>偏移量</p><p>默认值：0</p>
        :type Offset: int
        :param _Limit: <p>返回数量</p><p>取值范围：[0, 200]</p><p>默认值：20</p>
        :type Limit: int
        :param _Filters: <p>过滤条件。<li>forwarding-policy-id - String -（过滤条件）策略ID。</li></p>
        :type Filters: list of Filter
        """
        self._GlobalAcceleratorId = None
        self._ListenerId = None
        self._Offset = None
        self._Limit = None
        self._Filters = None

    @property
    def GlobalAcceleratorId(self):
        r"""<p>全球加速实例ID。</p>
        :rtype: str
        """
        return self._GlobalAcceleratorId

    @GlobalAcceleratorId.setter
    def GlobalAcceleratorId(self, GlobalAcceleratorId):
        self._GlobalAcceleratorId = GlobalAcceleratorId

    @property
    def ListenerId(self):
        r"""<p>监听器ID。</p>
        :rtype: str
        """
        return self._ListenerId

    @ListenerId.setter
    def ListenerId(self, ListenerId):
        self._ListenerId = ListenerId

    @property
    def Offset(self):
        r"""<p>偏移量</p><p>默认值：0</p>
        :rtype: int
        """
        return self._Offset

    @Offset.setter
    def Offset(self, Offset):
        self._Offset = Offset

    @property
    def Limit(self):
        r"""<p>返回数量</p><p>取值范围：[0, 200]</p><p>默认值：20</p>
        :rtype: int
        """
        return self._Limit

    @Limit.setter
    def Limit(self, Limit):
        self._Limit = Limit

    @property
    def Filters(self):
        r"""<p>过滤条件。<li>forwarding-policy-id - String -（过滤条件）策略ID。</li></p>
        :rtype: list of Filter
        """
        return self._Filters

    @Filters.setter
    def Filters(self, Filters):
        self._Filters = Filters


    def _deserialize(self, params):
        self._GlobalAcceleratorId = params.get("GlobalAcceleratorId")
        self._ListenerId = params.get("ListenerId")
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
        


class DescribeForwardingPolicyResponse(AbstractModel):
    r"""DescribeForwardingPolicy返回参数结构体

    """

    def __init__(self):
        r"""
        :param _ForwardingPolicySet: <p>符合条件的策略信息。</p>
        :type ForwardingPolicySet: list of ForwardingPolicySet
        :param _TotalCount: <p>符合条件的实例个数。</p>
        :type TotalCount: int
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._ForwardingPolicySet = None
        self._TotalCount = None
        self._RequestId = None

    @property
    def ForwardingPolicySet(self):
        r"""<p>符合条件的策略信息。</p>
        :rtype: list of ForwardingPolicySet
        """
        return self._ForwardingPolicySet

    @ForwardingPolicySet.setter
    def ForwardingPolicySet(self, ForwardingPolicySet):
        self._ForwardingPolicySet = ForwardingPolicySet

    @property
    def TotalCount(self):
        r"""<p>符合条件的实例个数。</p>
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
        if params.get("ForwardingPolicySet") is not None:
            self._ForwardingPolicySet = []
            for item in params.get("ForwardingPolicySet"):
                obj = ForwardingPolicySet()
                obj._deserialize(item)
                self._ForwardingPolicySet.append(obj)
        self._TotalCount = params.get("TotalCount")
        self._RequestId = params.get("RequestId")


class DescribeForwardingRuleRequest(AbstractModel):
    r"""DescribeForwardingRule请求参数结构体

    """

    def __init__(self):
        r"""
        :param _GlobalAcceleratorId: <p>全球加速实例ID。</p>
        :type GlobalAcceleratorId: str
        :param _ListenerId: <p>监听器ID。</p>
        :type ListenerId: str
        :param _ForwardingPolicyId: <p>七层转发规则ID。</p>
        :type ForwardingPolicyId: str
        :param _Offset: <p>偏移量</p><p>默认值：0</p>
        :type Offset: int
        :param _Limit: <p>返回数量</p><p>取值范围：[0, 200]</p><p>默认值：20</p>
        :type Limit: int
        :param _Filters: <p>过滤条件。<li>forwarding-rule-id - String -（过滤条件）规则ID。</li></p>
        :type Filters: list of Filter
        """
        self._GlobalAcceleratorId = None
        self._ListenerId = None
        self._ForwardingPolicyId = None
        self._Offset = None
        self._Limit = None
        self._Filters = None

    @property
    def GlobalAcceleratorId(self):
        r"""<p>全球加速实例ID。</p>
        :rtype: str
        """
        return self._GlobalAcceleratorId

    @GlobalAcceleratorId.setter
    def GlobalAcceleratorId(self, GlobalAcceleratorId):
        self._GlobalAcceleratorId = GlobalAcceleratorId

    @property
    def ListenerId(self):
        r"""<p>监听器ID。</p>
        :rtype: str
        """
        return self._ListenerId

    @ListenerId.setter
    def ListenerId(self, ListenerId):
        self._ListenerId = ListenerId

    @property
    def ForwardingPolicyId(self):
        r"""<p>七层转发规则ID。</p>
        :rtype: str
        """
        return self._ForwardingPolicyId

    @ForwardingPolicyId.setter
    def ForwardingPolicyId(self, ForwardingPolicyId):
        self._ForwardingPolicyId = ForwardingPolicyId

    @property
    def Offset(self):
        r"""<p>偏移量</p><p>默认值：0</p>
        :rtype: int
        """
        return self._Offset

    @Offset.setter
    def Offset(self, Offset):
        self._Offset = Offset

    @property
    def Limit(self):
        r"""<p>返回数量</p><p>取值范围：[0, 200]</p><p>默认值：20</p>
        :rtype: int
        """
        return self._Limit

    @Limit.setter
    def Limit(self, Limit):
        self._Limit = Limit

    @property
    def Filters(self):
        r"""<p>过滤条件。<li>forwarding-rule-id - String -（过滤条件）规则ID。</li></p>
        :rtype: list of Filter
        """
        return self._Filters

    @Filters.setter
    def Filters(self, Filters):
        self._Filters = Filters


    def _deserialize(self, params):
        self._GlobalAcceleratorId = params.get("GlobalAcceleratorId")
        self._ListenerId = params.get("ListenerId")
        self._ForwardingPolicyId = params.get("ForwardingPolicyId")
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
        


class DescribeForwardingRuleResponse(AbstractModel):
    r"""DescribeForwardingRule返回参数结构体

    """

    def __init__(self):
        r"""
        :param _ForwardingRuleSet: <p>符合条件的规则信息。</p>
        :type ForwardingRuleSet: list of ForwardingRuleSet
        :param _TotalCount: <p>符合条件的实例个数。</p>
        :type TotalCount: int
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._ForwardingRuleSet = None
        self._TotalCount = None
        self._RequestId = None

    @property
    def ForwardingRuleSet(self):
        r"""<p>符合条件的规则信息。</p>
        :rtype: list of ForwardingRuleSet
        """
        return self._ForwardingRuleSet

    @ForwardingRuleSet.setter
    def ForwardingRuleSet(self, ForwardingRuleSet):
        self._ForwardingRuleSet = ForwardingRuleSet

    @property
    def TotalCount(self):
        r"""<p>符合条件的实例个数。</p>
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
        if params.get("ForwardingRuleSet") is not None:
            self._ForwardingRuleSet = []
            for item in params.get("ForwardingRuleSet"):
                obj = ForwardingRuleSet()
                obj._deserialize(item)
                self._ForwardingRuleSet.append(obj)
        self._TotalCount = params.get("TotalCount")
        self._RequestId = params.get("RequestId")


class DescribeGlobalAcceleratorAccessLogRequest(AbstractModel):
    r"""DescribeGlobalAcceleratorAccessLog请求参数结构体

    """

    def __init__(self):
        r"""
        :param _GlobalAcceleratorId: <p>ga实例唯一Id</p>
        :type GlobalAcceleratorId: str
        :param _Filters: <p>查询过滤参数。{ &quot;Name&quot;: &quot;listener-id&quot;, &quot;Values&quot;: [&quot;监听器唯一Id&quot;] },{ &quot;Name&quot;: &quot;endpoint-group-id&quot;, &quot;Values&quot;: [&quot;终端节点组唯一Id&quot;] },{ &quot;Name&quot;: &quot;access_log_id&quot;, &quot;Values&quot;: [&quot;日志唯一Id&quot;] }</p>
        :type Filters: list of Filter
        :param _Offset: <p>偏移量，默认为0。</p>
        :type Offset: int
        :param _Limit: <p>返回数量。</p><p>取值范围：[1, 200]</p>
        :type Limit: int
        """
        self._GlobalAcceleratorId = None
        self._Filters = None
        self._Offset = None
        self._Limit = None

    @property
    def GlobalAcceleratorId(self):
        r"""<p>ga实例唯一Id</p>
        :rtype: str
        """
        return self._GlobalAcceleratorId

    @GlobalAcceleratorId.setter
    def GlobalAcceleratorId(self, GlobalAcceleratorId):
        self._GlobalAcceleratorId = GlobalAcceleratorId

    @property
    def Filters(self):
        r"""<p>查询过滤参数。{ &quot;Name&quot;: &quot;listener-id&quot;, &quot;Values&quot;: [&quot;监听器唯一Id&quot;] },{ &quot;Name&quot;: &quot;endpoint-group-id&quot;, &quot;Values&quot;: [&quot;终端节点组唯一Id&quot;] },{ &quot;Name&quot;: &quot;access_log_id&quot;, &quot;Values&quot;: [&quot;日志唯一Id&quot;] }</p>
        :rtype: list of Filter
        """
        return self._Filters

    @Filters.setter
    def Filters(self, Filters):
        self._Filters = Filters

    @property
    def Offset(self):
        r"""<p>偏移量，默认为0。</p>
        :rtype: int
        """
        return self._Offset

    @Offset.setter
    def Offset(self, Offset):
        self._Offset = Offset

    @property
    def Limit(self):
        r"""<p>返回数量。</p><p>取值范围：[1, 200]</p>
        :rtype: int
        """
        return self._Limit

    @Limit.setter
    def Limit(self, Limit):
        self._Limit = Limit


    def _deserialize(self, params):
        self._GlobalAcceleratorId = params.get("GlobalAcceleratorId")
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
        


class DescribeGlobalAcceleratorAccessLogResponse(AbstractModel):
    r"""DescribeGlobalAcceleratorAccessLog返回参数结构体

    """

    def __init__(self):
        r"""
        :param _GlobalAcceleratorAccessLog: <p>返回日志任务详情</p>
        :type GlobalAcceleratorAccessLog: list of GlobalAcceleratorAccessLog
        :param _TotalCount: <p>日志任务条数。</p>
        :type TotalCount: int
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._GlobalAcceleratorAccessLog = None
        self._TotalCount = None
        self._RequestId = None

    @property
    def GlobalAcceleratorAccessLog(self):
        r"""<p>返回日志任务详情</p>
        :rtype: list of GlobalAcceleratorAccessLog
        """
        return self._GlobalAcceleratorAccessLog

    @GlobalAcceleratorAccessLog.setter
    def GlobalAcceleratorAccessLog(self, GlobalAcceleratorAccessLog):
        self._GlobalAcceleratorAccessLog = GlobalAcceleratorAccessLog

    @property
    def TotalCount(self):
        r"""<p>日志任务条数。</p>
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
        if params.get("GlobalAcceleratorAccessLog") is not None:
            self._GlobalAcceleratorAccessLog = []
            for item in params.get("GlobalAcceleratorAccessLog"):
                obj = GlobalAcceleratorAccessLog()
                obj._deserialize(item)
                self._GlobalAcceleratorAccessLog.append(obj)
        self._TotalCount = params.get("TotalCount")
        self._RequestId = params.get("RequestId")


class DescribeGlobalAcceleratorAclPoliciesRequest(AbstractModel):
    r"""DescribeGlobalAcceleratorAclPolicies请求参数结构体

    """

    def __init__(self):
        r"""
        :param _GlobalAcceleratorId: <p>全球加速实例ID。</p>
        :type GlobalAcceleratorId: str
        :param _Offset: <p>偏移量</p><p>默认值：0</p>
        :type Offset: int
        :param _Limit: <p>返回数量</p><p>入参限制：取值范围：[1, 200]</p><p>默认值：20</p>
        :type Limit: str
        """
        self._GlobalAcceleratorId = None
        self._Offset = None
        self._Limit = None

    @property
    def GlobalAcceleratorId(self):
        r"""<p>全球加速实例ID。</p>
        :rtype: str
        """
        return self._GlobalAcceleratorId

    @GlobalAcceleratorId.setter
    def GlobalAcceleratorId(self, GlobalAcceleratorId):
        self._GlobalAcceleratorId = GlobalAcceleratorId

    @property
    def Offset(self):
        r"""<p>偏移量</p><p>默认值：0</p>
        :rtype: int
        """
        return self._Offset

    @Offset.setter
    def Offset(self, Offset):
        self._Offset = Offset

    @property
    def Limit(self):
        r"""<p>返回数量</p><p>入参限制：取值范围：[1, 200]</p><p>默认值：20</p>
        :rtype: str
        """
        return self._Limit

    @Limit.setter
    def Limit(self, Limit):
        self._Limit = Limit


    def _deserialize(self, params):
        self._GlobalAcceleratorId = params.get("GlobalAcceleratorId")
        self._Offset = params.get("Offset")
        self._Limit = params.get("Limit")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class DescribeGlobalAcceleratorAclPoliciesResponse(AbstractModel):
    r"""DescribeGlobalAcceleratorAclPolicies返回参数结构体

    """

    def __init__(self):
        r"""
        :param _GlobalAcceleratorAclPolicySet: <p>访问控制策略信息。</p>
        :type GlobalAcceleratorAclPolicySet: list of GlobalAcceleratorAclPolicies
        :param _TotalCount: <p>符合条件实例总个数。</p>
        :type TotalCount: int
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._GlobalAcceleratorAclPolicySet = None
        self._TotalCount = None
        self._RequestId = None

    @property
    def GlobalAcceleratorAclPolicySet(self):
        r"""<p>访问控制策略信息。</p>
        :rtype: list of GlobalAcceleratorAclPolicies
        """
        return self._GlobalAcceleratorAclPolicySet

    @GlobalAcceleratorAclPolicySet.setter
    def GlobalAcceleratorAclPolicySet(self, GlobalAcceleratorAclPolicySet):
        self._GlobalAcceleratorAclPolicySet = GlobalAcceleratorAclPolicySet

    @property
    def TotalCount(self):
        r"""<p>符合条件实例总个数。</p>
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
        if params.get("GlobalAcceleratorAclPolicySet") is not None:
            self._GlobalAcceleratorAclPolicySet = []
            for item in params.get("GlobalAcceleratorAclPolicySet"):
                obj = GlobalAcceleratorAclPolicies()
                obj._deserialize(item)
                self._GlobalAcceleratorAclPolicySet.append(obj)
        self._TotalCount = params.get("TotalCount")
        self._RequestId = params.get("RequestId")


class DescribeGlobalAcceleratorAclRulesRequest(AbstractModel):
    r"""DescribeGlobalAcceleratorAclRules请求参数结构体

    """

    def __init__(self):
        r"""
        :param _GlobalAcceleratorAclPolicyId: <p>访问控制策略ID。</p>
        :type GlobalAcceleratorAclPolicyId: str
        :param _Offset: <p>偏移量</p><p>默认值：0</p>
        :type Offset: int
        :param _Limit: <p>返回数量</p><p>取值范围：[1, 200]</p><p>默认值：20</p>
        :type Limit: int
        :param _Filters: <p>过滤条件。<li>global-accelerator-acl-rule-id - String -（过滤条件）ACL规则ID。</li></p>
        :type Filters: list of Filter
        """
        self._GlobalAcceleratorAclPolicyId = None
        self._Offset = None
        self._Limit = None
        self._Filters = None

    @property
    def GlobalAcceleratorAclPolicyId(self):
        r"""<p>访问控制策略ID。</p>
        :rtype: str
        """
        return self._GlobalAcceleratorAclPolicyId

    @GlobalAcceleratorAclPolicyId.setter
    def GlobalAcceleratorAclPolicyId(self, GlobalAcceleratorAclPolicyId):
        self._GlobalAcceleratorAclPolicyId = GlobalAcceleratorAclPolicyId

    @property
    def Offset(self):
        r"""<p>偏移量</p><p>默认值：0</p>
        :rtype: int
        """
        return self._Offset

    @Offset.setter
    def Offset(self, Offset):
        self._Offset = Offset

    @property
    def Limit(self):
        r"""<p>返回数量</p><p>取值范围：[1, 200]</p><p>默认值：20</p>
        :rtype: int
        """
        return self._Limit

    @Limit.setter
    def Limit(self, Limit):
        self._Limit = Limit

    @property
    def Filters(self):
        r"""<p>过滤条件。<li>global-accelerator-acl-rule-id - String -（过滤条件）ACL规则ID。</li></p>
        :rtype: list of Filter
        """
        return self._Filters

    @Filters.setter
    def Filters(self, Filters):
        self._Filters = Filters


    def _deserialize(self, params):
        self._GlobalAcceleratorAclPolicyId = params.get("GlobalAcceleratorAclPolicyId")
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
        


class DescribeGlobalAcceleratorAclRulesResponse(AbstractModel):
    r"""DescribeGlobalAcceleratorAclRules返回参数结构体

    """

    def __init__(self):
        r"""
        :param _GlobalAcceleratorAclRuleSet: <p>符合条件的Acl规则实例。</p>
        :type GlobalAcceleratorAclRuleSet: list of GlobalAcceleratorAclRuleSet
        :param _TotalCount: <p>符合条件的实例个数。</p>
        :type TotalCount: int
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._GlobalAcceleratorAclRuleSet = None
        self._TotalCount = None
        self._RequestId = None

    @property
    def GlobalAcceleratorAclRuleSet(self):
        r"""<p>符合条件的Acl规则实例。</p>
        :rtype: list of GlobalAcceleratorAclRuleSet
        """
        return self._GlobalAcceleratorAclRuleSet

    @GlobalAcceleratorAclRuleSet.setter
    def GlobalAcceleratorAclRuleSet(self, GlobalAcceleratorAclRuleSet):
        self._GlobalAcceleratorAclRuleSet = GlobalAcceleratorAclRuleSet

    @property
    def TotalCount(self):
        r"""<p>符合条件的实例个数。</p>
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
        if params.get("GlobalAcceleratorAclRuleSet") is not None:
            self._GlobalAcceleratorAclRuleSet = []
            for item in params.get("GlobalAcceleratorAclRuleSet"):
                obj = GlobalAcceleratorAclRuleSet()
                obj._deserialize(item)
                self._GlobalAcceleratorAclRuleSet.append(obj)
        self._TotalCount = params.get("TotalCount")
        self._RequestId = params.get("RequestId")


class DescribeGlobalAcceleratorsRequest(AbstractModel):
    r"""DescribeGlobalAccelerators请求参数结构体

    """

    def __init__(self):
        r"""
        :param _Offset: <p>偏移量。</p><p>默认值：0</p>
        :type Offset: int
        :param _Limit: <p>返回数量。</p><p>取值范围：[1, 200]</p><p>默认值：20</p>
        :type Limit: int
        :param _Filters: <p>过滤条件。<li>global-accelerator-id - String -（过滤条件）全球加速实例ID。</li> <li>global-accelerator-state - String -（过滤条件）全球加速实例状态。</li><li>global-accelerator-name - String -（过滤条件）全球加速实例名称。</li></p>
        :type Filters: list of Filter
        """
        self._Offset = None
        self._Limit = None
        self._Filters = None

    @property
    def Offset(self):
        r"""<p>偏移量。</p><p>默认值：0</p>
        :rtype: int
        """
        return self._Offset

    @Offset.setter
    def Offset(self, Offset):
        self._Offset = Offset

    @property
    def Limit(self):
        r"""<p>返回数量。</p><p>取值范围：[1, 200]</p><p>默认值：20</p>
        :rtype: int
        """
        return self._Limit

    @Limit.setter
    def Limit(self, Limit):
        self._Limit = Limit

    @property
    def Filters(self):
        r"""<p>过滤条件。<li>global-accelerator-id - String -（过滤条件）全球加速实例ID。</li> <li>global-accelerator-state - String -（过滤条件）全球加速实例状态。</li><li>global-accelerator-name - String -（过滤条件）全球加速实例名称。</li></p>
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
        


class DescribeGlobalAcceleratorsResponse(AbstractModel):
    r"""DescribeGlobalAccelerators返回参数结构体

    """

    def __init__(self):
        r"""
        :param _GlobalAcceleratorSet: <p>符合条件的全球加速实例。</p>
        :type GlobalAcceleratorSet: list of GlobalAcceleratorSet
        :param _TotalCount: <p>符合条件的实例个数。</p>
        :type TotalCount: int
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._GlobalAcceleratorSet = None
        self._TotalCount = None
        self._RequestId = None

    @property
    def GlobalAcceleratorSet(self):
        r"""<p>符合条件的全球加速实例。</p>
        :rtype: list of GlobalAcceleratorSet
        """
        return self._GlobalAcceleratorSet

    @GlobalAcceleratorSet.setter
    def GlobalAcceleratorSet(self, GlobalAcceleratorSet):
        self._GlobalAcceleratorSet = GlobalAcceleratorSet

    @property
    def TotalCount(self):
        r"""<p>符合条件的实例个数。</p>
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
        if params.get("GlobalAcceleratorSet") is not None:
            self._GlobalAcceleratorSet = []
            for item in params.get("GlobalAcceleratorSet"):
                obj = GlobalAcceleratorSet()
                obj._deserialize(item)
                self._GlobalAcceleratorSet.append(obj)
        self._TotalCount = params.get("TotalCount")
        self._RequestId = params.get("RequestId")


class DescribeListenersRequest(AbstractModel):
    r"""DescribeListeners请求参数结构体

    """

    def __init__(self):
        r"""
        :param _GlobalAcceleratorId: <p>全球加速实例ID。</p>
        :type GlobalAcceleratorId: str
        :param _Offset: <p>偏移量</p><p>默认值：0</p>
        :type Offset: int
        :param _Limit: <p>返回数量。</p><p>取值范围：[1, 200]</p><p>默认值：20</p>
        :type Limit: int
        :param _Filters: <p>过滤条件。  listener-id- String -（过滤条件）监听器实例ID。</p>
        :type Filters: list of Filter
        """
        self._GlobalAcceleratorId = None
        self._Offset = None
        self._Limit = None
        self._Filters = None

    @property
    def GlobalAcceleratorId(self):
        r"""<p>全球加速实例ID。</p>
        :rtype: str
        """
        return self._GlobalAcceleratorId

    @GlobalAcceleratorId.setter
    def GlobalAcceleratorId(self, GlobalAcceleratorId):
        self._GlobalAcceleratorId = GlobalAcceleratorId

    @property
    def Offset(self):
        r"""<p>偏移量</p><p>默认值：0</p>
        :rtype: int
        """
        return self._Offset

    @Offset.setter
    def Offset(self, Offset):
        self._Offset = Offset

    @property
    def Limit(self):
        r"""<p>返回数量。</p><p>取值范围：[1, 200]</p><p>默认值：20</p>
        :rtype: int
        """
        return self._Limit

    @Limit.setter
    def Limit(self, Limit):
        self._Limit = Limit

    @property
    def Filters(self):
        r"""<p>过滤条件。  listener-id- String -（过滤条件）监听器实例ID。</p>
        :rtype: list of Filter
        """
        return self._Filters

    @Filters.setter
    def Filters(self, Filters):
        self._Filters = Filters


    def _deserialize(self, params):
        self._GlobalAcceleratorId = params.get("GlobalAcceleratorId")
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
        


class DescribeListenersResponse(AbstractModel):
    r"""DescribeListeners返回参数结构体

    """

    def __init__(self):
        r"""
        :param _ListenerSet: <p>符合条件的监听器实例。</p>
        :type ListenerSet: list of ListenerSet
        :param _TotalCount: <p>符合条件的实例个数。</p>
        :type TotalCount: int
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._ListenerSet = None
        self._TotalCount = None
        self._RequestId = None

    @property
    def ListenerSet(self):
        r"""<p>符合条件的监听器实例。</p>
        :rtype: list of ListenerSet
        """
        return self._ListenerSet

    @ListenerSet.setter
    def ListenerSet(self, ListenerSet):
        self._ListenerSet = ListenerSet

    @property
    def TotalCount(self):
        r"""<p>符合条件的实例个数。</p>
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
        if params.get("ListenerSet") is not None:
            self._ListenerSet = []
            for item in params.get("ListenerSet"):
                obj = ListenerSet()
                obj._deserialize(item)
                self._ListenerSet.append(obj)
        self._TotalCount = params.get("TotalCount")
        self._RequestId = params.get("RequestId")


class DescribeTaskResultRequest(AbstractModel):
    r"""DescribeTaskResult请求参数结构体

    """

    def __init__(self):
        r"""
        :param _TaskId: <p>异步任务ID。</p>
        :type TaskId: str
        """
        self._TaskId = None

    @property
    def TaskId(self):
        r"""<p>异步任务ID。</p>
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
        


class DescribeTaskResultResponse(AbstractModel):
    r"""DescribeTaskResult返回参数结构体

    """

    def __init__(self):
        r"""
        :param _Status: <p>任务状态。</p><p>枚举值：</p><ul><li>SUCCESS： 任务成功。</li><li>FAILURE： 任务失败。</li><li>RUNNING： 任务运行。</li></ul>
        :type Status: str
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._Status = None
        self._RequestId = None

    @property
    def Status(self):
        r"""<p>任务状态。</p><p>枚举值：</p><ul><li>SUCCESS： 任务成功。</li><li>FAILURE： 任务失败。</li><li>RUNNING： 任务运行。</li></ul>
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


class EndpointConfigurationInfo(AbstractModel):
    r"""终端节点配置

    """

    def __init__(self):
        r"""
        :param _EndpointType: <p>终端节点服务类型。</p><p>枚举值：</p><ul><li>CustomDomain： 自定义域名。</li><li>CustomPublicIp： 自定义公网IP。</li><li>VpcPrivateIp： 自定义私网IP。</li><li>CVM： 云服务器。</li><li>ENI： 弹性网卡。</li><li>CLB： 负载均衡。</li><li>COS： 对象存储。</li></ul>
        :type EndpointType: str
        :param _EndpointService: <p>域名。</p>
        :type EndpointService: str
        :param _Weight: <p>权重。</p>
        :type Weight: int
        :param _EndpointPrivateAddress: <p>内网IP地址/域名</p>
        :type EndpointPrivateAddress: str
        :param _VpcId: <p>VPC实例ID</p>
        :type VpcId: str
        :param _SubnetId: <p>VPC子网ID</p>
        :type SubnetId: str
        """
        self._EndpointType = None
        self._EndpointService = None
        self._Weight = None
        self._EndpointPrivateAddress = None
        self._VpcId = None
        self._SubnetId = None

    @property
    def EndpointType(self):
        r"""<p>终端节点服务类型。</p><p>枚举值：</p><ul><li>CustomDomain： 自定义域名。</li><li>CustomPublicIp： 自定义公网IP。</li><li>VpcPrivateIp： 自定义私网IP。</li><li>CVM： 云服务器。</li><li>ENI： 弹性网卡。</li><li>CLB： 负载均衡。</li><li>COS： 对象存储。</li></ul>
        :rtype: str
        """
        return self._EndpointType

    @EndpointType.setter
    def EndpointType(self, EndpointType):
        self._EndpointType = EndpointType

    @property
    def EndpointService(self):
        r"""<p>域名。</p>
        :rtype: str
        """
        return self._EndpointService

    @EndpointService.setter
    def EndpointService(self, EndpointService):
        self._EndpointService = EndpointService

    @property
    def Weight(self):
        r"""<p>权重。</p>
        :rtype: int
        """
        return self._Weight

    @Weight.setter
    def Weight(self, Weight):
        self._Weight = Weight

    @property
    def EndpointPrivateAddress(self):
        r"""<p>内网IP地址/域名</p>
        :rtype: str
        """
        return self._EndpointPrivateAddress

    @EndpointPrivateAddress.setter
    def EndpointPrivateAddress(self, EndpointPrivateAddress):
        self._EndpointPrivateAddress = EndpointPrivateAddress

    @property
    def VpcId(self):
        r"""<p>VPC实例ID</p>
        :rtype: str
        """
        return self._VpcId

    @VpcId.setter
    def VpcId(self, VpcId):
        self._VpcId = VpcId

    @property
    def SubnetId(self):
        r"""<p>VPC子网ID</p>
        :rtype: str
        """
        return self._SubnetId

    @SubnetId.setter
    def SubnetId(self, SubnetId):
        self._SubnetId = SubnetId


    def _deserialize(self, params):
        self._EndpointType = params.get("EndpointType")
        self._EndpointService = params.get("EndpointService")
        self._Weight = params.get("Weight")
        self._EndpointPrivateAddress = params.get("EndpointPrivateAddress")
        self._VpcId = params.get("VpcId")
        self._SubnetId = params.get("SubnetId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class EndpointConfigurations(AbstractModel):
    r"""终端节点配置

    """

    def __init__(self):
        r"""
        :param _EndpointType: <p>终端节点服务类型</p><p>枚举值：</p><ul><li>CustomDomain： 自定义域名</li><li>CustomPublicIp： 自定义公网IP</li><li>VpcPrivateIp： 自定义私网IP</li><li>CVM： CVM实例。</li><li>ENI： 弹性网卡</li><li>CLB： 负载均衡</li><li>COS： 对象存储</li></ul>
        :type EndpointType: str
        :param _EndpointService: <p>域名。</p>
        :type EndpointService: str
        :param _Weight: <p>权重。</p>
        :type Weight: int
        :param _HealthCheckStatus: <p>健康检查状态；HEALTH：健康；UNHEALTH：不健康。</p>
        :type HealthCheckStatus: str
        """
        self._EndpointType = None
        self._EndpointService = None
        self._Weight = None
        self._HealthCheckStatus = None

    @property
    def EndpointType(self):
        r"""<p>终端节点服务类型</p><p>枚举值：</p><ul><li>CustomDomain： 自定义域名</li><li>CustomPublicIp： 自定义公网IP</li><li>VpcPrivateIp： 自定义私网IP</li><li>CVM： CVM实例。</li><li>ENI： 弹性网卡</li><li>CLB： 负载均衡</li><li>COS： 对象存储</li></ul>
        :rtype: str
        """
        return self._EndpointType

    @EndpointType.setter
    def EndpointType(self, EndpointType):
        self._EndpointType = EndpointType

    @property
    def EndpointService(self):
        r"""<p>域名。</p>
        :rtype: str
        """
        return self._EndpointService

    @EndpointService.setter
    def EndpointService(self, EndpointService):
        self._EndpointService = EndpointService

    @property
    def Weight(self):
        r"""<p>权重。</p>
        :rtype: int
        """
        return self._Weight

    @Weight.setter
    def Weight(self, Weight):
        self._Weight = Weight

    @property
    def HealthCheckStatus(self):
        r"""<p>健康检查状态；HEALTH：健康；UNHEALTH：不健康。</p>
        :rtype: str
        """
        return self._HealthCheckStatus

    @HealthCheckStatus.setter
    def HealthCheckStatus(self, HealthCheckStatus):
        self._HealthCheckStatus = HealthCheckStatus


    def _deserialize(self, params):
        self._EndpointType = params.get("EndpointType")
        self._EndpointService = params.get("EndpointService")
        self._Weight = params.get("Weight")
        self._HealthCheckStatus = params.get("HealthCheckStatus")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class EndpointGroupConfiguration(AbstractModel):
    r"""终端节点组配置

    """

    def __init__(self):
        r"""
        :param _Name: <p>终端节点组名称。</p><p>参数格式：以字母或中文开头，长度 2–128 个字符，支持字母、数字、中文、. - _</p>
        :type Name: str
        :param _EndpointGroupRegion: <p>终端节点组所在地域。</p>
        :type EndpointGroupRegion: str
        :param _EndpointConfigurations: <p>终端节点配置。</p>
        :type EndpointConfigurations: list of EndpointConfigurationInfo
        :param _CheckType: <p>检查协议。支持配置&#39;TCP&#39;, &#39;HTTP&#39;, &#39;PING&#39;, &#39;CUSTOM&#39;。</p><p>枚举值：</p><ul><li>TCP： 当终端节点组所在监听器协议是TCP时，可以选择检查协议为TCP。</li><li>HTTP： 当终端节点组所在监听器协议是HTTP或HTTPS时，可以选择检查协议为HTTP。</li><li>PING： 当终端节点组所在监听器协议是UDP时，可以选择检查协议为PING。</li><li>CUSTOM： 当终端节点组所在监听器协议是UDP或TCP时，可以选择检查协议为CUSTOM。</li><li>HTTPS： 当终端节点组所在监听器协议是HTTPS时，可以选择检查协议为HTTPS。</li></ul><p>当开启健康检查时此字段必传。</p>
        :type CheckType: str
        :param _Description: <p>描述信息。</p><p>默认值：默认值为空，代表不配置描述信息。</p><p>最大长度不能超过100个字节。</p>
        :type Description: str
        :param _CheckPort: <p>检查端口。</p><p>入参限制：范围是1-65535。</p><p>当CheckType为CUSTOM时候，此字段必传。</p>
        :type CheckPort: str
        :param _ContextType: <p>检查内容。支持配置&#39;TEXT&#39;。</p><p>枚举值：</p><ul><li>TEXT： 文本内容。</li></ul><p>当CheckType为CUSTOM时候，此字段必传。</p>
        :type ContextType: str
        :param _CheckSendContext: <p>检查请求。</p><p>入参限制：字节长度要在1-500范围内。</p><p>当CheckType为CUSTOM时候，此字段必传。</p>
        :type CheckSendContext: str
        :param _CheckRecvContext: <p>检查返回结果。</p><p>入参限制：字节长度要在1-500范围内。</p><p>当CheckType为CUSTOM时候，此字段必传。</p>
        :type CheckRecvContext: str
        :param _EnableHealthCheck: <p>是否开启健康检查。</p><p>默认值：False</p>
        :type EnableHealthCheck: bool
        :param _ConnectTimeout: <p>响应超时时间。</p><p>取值范围：[1, 100]</p><p>默认值：2</p><p>开启健康检查时，此字段必传。</p>
        :type ConnectTimeout: int
        :param _HealthCheckInterval: <p>健康检查间隔。</p><p>取值范围：[5, 300]</p><p>默认值：30</p><p>开启健康检查，此字段必传。</p>
        :type HealthCheckInterval: int
        :param _UnhealthyThreshold: <p>不健康阀值。</p><p>取值范围：[1, 10]</p><p>默认值：3</p><p>开启健康检查，此字段必传。</p>
        :type UnhealthyThreshold: int
        :param _HealthyThreshold: <p>健康阈值。</p><p>取值范围：[1, 10]</p><p>默认值：3</p><p>开启健康检查，此字段必传。</p>
        :type HealthyThreshold: int
        :param _ForwardProtocol: <p>回源协议。支持配置&#39;HTTP&#39;, &#39;HTTPS&#39;。</p><p>枚举值：</p><ul><li>HTTP： HTTP回源；当终端节点组所在监听器协议是HTTP或HTTPS时可以配置HTTP。</li><li>HTTPS： HTTPS回源；当终端节点组所在监听器协议是HTTPS时可以配置HTTPS。</li></ul><p>当终端节点组所在监听器协议为HTTP或HTTPS时候，此字段必传。</p>
        :type ForwardProtocol: str
        :param _CheckDomain: <p>检查域名。</p><p>入参限制：字节长度范围是3-80。</p><p>当CheckType是HTTP时，此字段必传。</p>
        :type CheckDomain: str
        :param _CheckPath: <p>检查URL。</p><p>参数格式：必须满足正则：^[a-zA-Z0-9_.\-\/]{1,80}$</p><p>当CheckType是HTTP时，此字段必传。</p>
        :type CheckPath: str
        :param _CheckMethod: <p>请求方式。支持配置&#39;GET&#39;, &#39;HEAD&#39;。</p><p>枚举值：</p><ul><li>GET： 请求方式为GET。</li><li>HEAD： 请求方式为HEAD。</li></ul><p>当CheckType是HTTP时，此字段必传。</p>
        :type CheckMethod: str
        :param _StatusMask: <p>状态检测码。支持配置&#39;http_2xx&#39;, &#39;http_3xx&#39;, &#39;http_4xx&#39;, &#39;http_5xx&#39;。</p><p>枚举值：</p><ul><li>http_2xx： 2开头的http code。</li><li>http_3xx： 3开头的http code。</li><li>http_4xx： 4开头的http code。</li><li>http_5xx： 5开头的http code。</li></ul><p>当CheckType是HTTP时，此字段必传。</p>
        :type StatusMask: list of str
        :param _PortOverrides: <p>端口映射。</p><p>入参限制：七层支持1个端口映射，四层支持最多30个端口映射。</p>
        :type PortOverrides: list of PortOverride
        :param _IspType: <p>运营商类型。支持配置&#39;CMCC&#39;, &#39;CTCC&#39;, &#39;CUCC&#39;。</p><p>枚举值：</p><ul><li>CMCC： 中国移动</li><li>CUCC： 中国联通</li><li>CTCC： 中国电信</li></ul><p>当终端节点组地域为三网地域时，此字段必传。</p>
        :type IspType: str
        :param _CipherPolicyId: <p>HPPTS加密算法套件；支持配置&#39;tls_policy_1.0-2&#39;, &#39;tls_policy_1.1-2&#39;, &#39;tls_policy_1.2&#39;, &#39;tls_policy_1.2_strict&#39;, &#39;tls_policy_1.2_strict-1.3&#39;；</p><p>枚举值：</p><ul><li>tls_policy_1.0-2： 加密算法套件。</li><li>tls_policy_1.1-2： 加密算法套件。</li><li>tls_policy_1.2： 加密算法套件。</li><li>tls_policy_1.2_strict： 加密算法套件。</li><li>tls_policy_1.2_strict-1.3： 加密算法套件。</li></ul><p>当回源协议为HTTPS，此字段必传。</p>
        :type CipherPolicyId: str
        :param _HttpVersion: <p>回源协议。支持配置&#39;HTTP/1.1&#39;, &#39;HTTP/2&#39;。</p><p>枚举值：</p><ul><li>HTTP/1.1： 版本HTTP/1.1</li><li>HTTP/2： 版本HTTP/2</li></ul><p>当回源协议为HTTPS时，此字段必传。</p>
        :type HttpVersion: str
        """
        self._Name = None
        self._EndpointGroupRegion = None
        self._EndpointConfigurations = None
        self._CheckType = None
        self._Description = None
        self._CheckPort = None
        self._ContextType = None
        self._CheckSendContext = None
        self._CheckRecvContext = None
        self._EnableHealthCheck = None
        self._ConnectTimeout = None
        self._HealthCheckInterval = None
        self._UnhealthyThreshold = None
        self._HealthyThreshold = None
        self._ForwardProtocol = None
        self._CheckDomain = None
        self._CheckPath = None
        self._CheckMethod = None
        self._StatusMask = None
        self._PortOverrides = None
        self._IspType = None
        self._CipherPolicyId = None
        self._HttpVersion = None

    @property
    def Name(self):
        r"""<p>终端节点组名称。</p><p>参数格式：以字母或中文开头，长度 2–128 个字符，支持字母、数字、中文、. - _</p>
        :rtype: str
        """
        return self._Name

    @Name.setter
    def Name(self, Name):
        self._Name = Name

    @property
    def EndpointGroupRegion(self):
        r"""<p>终端节点组所在地域。</p>
        :rtype: str
        """
        return self._EndpointGroupRegion

    @EndpointGroupRegion.setter
    def EndpointGroupRegion(self, EndpointGroupRegion):
        self._EndpointGroupRegion = EndpointGroupRegion

    @property
    def EndpointConfigurations(self):
        r"""<p>终端节点配置。</p>
        :rtype: list of EndpointConfigurationInfo
        """
        return self._EndpointConfigurations

    @EndpointConfigurations.setter
    def EndpointConfigurations(self, EndpointConfigurations):
        self._EndpointConfigurations = EndpointConfigurations

    @property
    def CheckType(self):
        r"""<p>检查协议。支持配置&#39;TCP&#39;, &#39;HTTP&#39;, &#39;PING&#39;, &#39;CUSTOM&#39;。</p><p>枚举值：</p><ul><li>TCP： 当终端节点组所在监听器协议是TCP时，可以选择检查协议为TCP。</li><li>HTTP： 当终端节点组所在监听器协议是HTTP或HTTPS时，可以选择检查协议为HTTP。</li><li>PING： 当终端节点组所在监听器协议是UDP时，可以选择检查协议为PING。</li><li>CUSTOM： 当终端节点组所在监听器协议是UDP或TCP时，可以选择检查协议为CUSTOM。</li><li>HTTPS： 当终端节点组所在监听器协议是HTTPS时，可以选择检查协议为HTTPS。</li></ul><p>当开启健康检查时此字段必传。</p>
        :rtype: str
        """
        return self._CheckType

    @CheckType.setter
    def CheckType(self, CheckType):
        self._CheckType = CheckType

    @property
    def Description(self):
        r"""<p>描述信息。</p><p>默认值：默认值为空，代表不配置描述信息。</p><p>最大长度不能超过100个字节。</p>
        :rtype: str
        """
        return self._Description

    @Description.setter
    def Description(self, Description):
        self._Description = Description

    @property
    def CheckPort(self):
        r"""<p>检查端口。</p><p>入参限制：范围是1-65535。</p><p>当CheckType为CUSTOM时候，此字段必传。</p>
        :rtype: str
        """
        return self._CheckPort

    @CheckPort.setter
    def CheckPort(self, CheckPort):
        self._CheckPort = CheckPort

    @property
    def ContextType(self):
        r"""<p>检查内容。支持配置&#39;TEXT&#39;。</p><p>枚举值：</p><ul><li>TEXT： 文本内容。</li></ul><p>当CheckType为CUSTOM时候，此字段必传。</p>
        :rtype: str
        """
        return self._ContextType

    @ContextType.setter
    def ContextType(self, ContextType):
        self._ContextType = ContextType

    @property
    def CheckSendContext(self):
        r"""<p>检查请求。</p><p>入参限制：字节长度要在1-500范围内。</p><p>当CheckType为CUSTOM时候，此字段必传。</p>
        :rtype: str
        """
        return self._CheckSendContext

    @CheckSendContext.setter
    def CheckSendContext(self, CheckSendContext):
        self._CheckSendContext = CheckSendContext

    @property
    def CheckRecvContext(self):
        r"""<p>检查返回结果。</p><p>入参限制：字节长度要在1-500范围内。</p><p>当CheckType为CUSTOM时候，此字段必传。</p>
        :rtype: str
        """
        return self._CheckRecvContext

    @CheckRecvContext.setter
    def CheckRecvContext(self, CheckRecvContext):
        self._CheckRecvContext = CheckRecvContext

    @property
    def EnableHealthCheck(self):
        r"""<p>是否开启健康检查。</p><p>默认值：False</p>
        :rtype: bool
        """
        return self._EnableHealthCheck

    @EnableHealthCheck.setter
    def EnableHealthCheck(self, EnableHealthCheck):
        self._EnableHealthCheck = EnableHealthCheck

    @property
    def ConnectTimeout(self):
        r"""<p>响应超时时间。</p><p>取值范围：[1, 100]</p><p>默认值：2</p><p>开启健康检查时，此字段必传。</p>
        :rtype: int
        """
        return self._ConnectTimeout

    @ConnectTimeout.setter
    def ConnectTimeout(self, ConnectTimeout):
        self._ConnectTimeout = ConnectTimeout

    @property
    def HealthCheckInterval(self):
        r"""<p>健康检查间隔。</p><p>取值范围：[5, 300]</p><p>默认值：30</p><p>开启健康检查，此字段必传。</p>
        :rtype: int
        """
        return self._HealthCheckInterval

    @HealthCheckInterval.setter
    def HealthCheckInterval(self, HealthCheckInterval):
        self._HealthCheckInterval = HealthCheckInterval

    @property
    def UnhealthyThreshold(self):
        r"""<p>不健康阀值。</p><p>取值范围：[1, 10]</p><p>默认值：3</p><p>开启健康检查，此字段必传。</p>
        :rtype: int
        """
        return self._UnhealthyThreshold

    @UnhealthyThreshold.setter
    def UnhealthyThreshold(self, UnhealthyThreshold):
        self._UnhealthyThreshold = UnhealthyThreshold

    @property
    def HealthyThreshold(self):
        r"""<p>健康阈值。</p><p>取值范围：[1, 10]</p><p>默认值：3</p><p>开启健康检查，此字段必传。</p>
        :rtype: int
        """
        return self._HealthyThreshold

    @HealthyThreshold.setter
    def HealthyThreshold(self, HealthyThreshold):
        self._HealthyThreshold = HealthyThreshold

    @property
    def ForwardProtocol(self):
        r"""<p>回源协议。支持配置&#39;HTTP&#39;, &#39;HTTPS&#39;。</p><p>枚举值：</p><ul><li>HTTP： HTTP回源；当终端节点组所在监听器协议是HTTP或HTTPS时可以配置HTTP。</li><li>HTTPS： HTTPS回源；当终端节点组所在监听器协议是HTTPS时可以配置HTTPS。</li></ul><p>当终端节点组所在监听器协议为HTTP或HTTPS时候，此字段必传。</p>
        :rtype: str
        """
        return self._ForwardProtocol

    @ForwardProtocol.setter
    def ForwardProtocol(self, ForwardProtocol):
        self._ForwardProtocol = ForwardProtocol

    @property
    def CheckDomain(self):
        r"""<p>检查域名。</p><p>入参限制：字节长度范围是3-80。</p><p>当CheckType是HTTP时，此字段必传。</p>
        :rtype: str
        """
        return self._CheckDomain

    @CheckDomain.setter
    def CheckDomain(self, CheckDomain):
        self._CheckDomain = CheckDomain

    @property
    def CheckPath(self):
        r"""<p>检查URL。</p><p>参数格式：必须满足正则：^[a-zA-Z0-9_.\-\/]{1,80}$</p><p>当CheckType是HTTP时，此字段必传。</p>
        :rtype: str
        """
        return self._CheckPath

    @CheckPath.setter
    def CheckPath(self, CheckPath):
        self._CheckPath = CheckPath

    @property
    def CheckMethod(self):
        r"""<p>请求方式。支持配置&#39;GET&#39;, &#39;HEAD&#39;。</p><p>枚举值：</p><ul><li>GET： 请求方式为GET。</li><li>HEAD： 请求方式为HEAD。</li></ul><p>当CheckType是HTTP时，此字段必传。</p>
        :rtype: str
        """
        return self._CheckMethod

    @CheckMethod.setter
    def CheckMethod(self, CheckMethod):
        self._CheckMethod = CheckMethod

    @property
    def StatusMask(self):
        r"""<p>状态检测码。支持配置&#39;http_2xx&#39;, &#39;http_3xx&#39;, &#39;http_4xx&#39;, &#39;http_5xx&#39;。</p><p>枚举值：</p><ul><li>http_2xx： 2开头的http code。</li><li>http_3xx： 3开头的http code。</li><li>http_4xx： 4开头的http code。</li><li>http_5xx： 5开头的http code。</li></ul><p>当CheckType是HTTP时，此字段必传。</p>
        :rtype: list of str
        """
        return self._StatusMask

    @StatusMask.setter
    def StatusMask(self, StatusMask):
        self._StatusMask = StatusMask

    @property
    def PortOverrides(self):
        r"""<p>端口映射。</p><p>入参限制：七层支持1个端口映射，四层支持最多30个端口映射。</p>
        :rtype: list of PortOverride
        """
        return self._PortOverrides

    @PortOverrides.setter
    def PortOverrides(self, PortOverrides):
        self._PortOverrides = PortOverrides

    @property
    def IspType(self):
        r"""<p>运营商类型。支持配置&#39;CMCC&#39;, &#39;CTCC&#39;, &#39;CUCC&#39;。</p><p>枚举值：</p><ul><li>CMCC： 中国移动</li><li>CUCC： 中国联通</li><li>CTCC： 中国电信</li></ul><p>当终端节点组地域为三网地域时，此字段必传。</p>
        :rtype: str
        """
        return self._IspType

    @IspType.setter
    def IspType(self, IspType):
        self._IspType = IspType

    @property
    def CipherPolicyId(self):
        r"""<p>HPPTS加密算法套件；支持配置&#39;tls_policy_1.0-2&#39;, &#39;tls_policy_1.1-2&#39;, &#39;tls_policy_1.2&#39;, &#39;tls_policy_1.2_strict&#39;, &#39;tls_policy_1.2_strict-1.3&#39;；</p><p>枚举值：</p><ul><li>tls_policy_1.0-2： 加密算法套件。</li><li>tls_policy_1.1-2： 加密算法套件。</li><li>tls_policy_1.2： 加密算法套件。</li><li>tls_policy_1.2_strict： 加密算法套件。</li><li>tls_policy_1.2_strict-1.3： 加密算法套件。</li></ul><p>当回源协议为HTTPS，此字段必传。</p>
        :rtype: str
        """
        return self._CipherPolicyId

    @CipherPolicyId.setter
    def CipherPolicyId(self, CipherPolicyId):
        self._CipherPolicyId = CipherPolicyId

    @property
    def HttpVersion(self):
        r"""<p>回源协议。支持配置&#39;HTTP/1.1&#39;, &#39;HTTP/2&#39;。</p><p>枚举值：</p><ul><li>HTTP/1.1： 版本HTTP/1.1</li><li>HTTP/2： 版本HTTP/2</li></ul><p>当回源协议为HTTPS时，此字段必传。</p>
        :rtype: str
        """
        return self._HttpVersion

    @HttpVersion.setter
    def HttpVersion(self, HttpVersion):
        self._HttpVersion = HttpVersion


    def _deserialize(self, params):
        self._Name = params.get("Name")
        self._EndpointGroupRegion = params.get("EndpointGroupRegion")
        if params.get("EndpointConfigurations") is not None:
            self._EndpointConfigurations = []
            for item in params.get("EndpointConfigurations"):
                obj = EndpointConfigurationInfo()
                obj._deserialize(item)
                self._EndpointConfigurations.append(obj)
        self._CheckType = params.get("CheckType")
        self._Description = params.get("Description")
        self._CheckPort = params.get("CheckPort")
        self._ContextType = params.get("ContextType")
        self._CheckSendContext = params.get("CheckSendContext")
        self._CheckRecvContext = params.get("CheckRecvContext")
        self._EnableHealthCheck = params.get("EnableHealthCheck")
        self._ConnectTimeout = params.get("ConnectTimeout")
        self._HealthCheckInterval = params.get("HealthCheckInterval")
        self._UnhealthyThreshold = params.get("UnhealthyThreshold")
        self._HealthyThreshold = params.get("HealthyThreshold")
        self._ForwardProtocol = params.get("ForwardProtocol")
        self._CheckDomain = params.get("CheckDomain")
        self._CheckPath = params.get("CheckPath")
        self._CheckMethod = params.get("CheckMethod")
        self._StatusMask = params.get("StatusMask")
        if params.get("PortOverrides") is not None:
            self._PortOverrides = []
            for item in params.get("PortOverrides"):
                obj = PortOverride()
                obj._deserialize(item)
                self._PortOverrides.append(obj)
        self._IspType = params.get("IspType")
        self._CipherPolicyId = params.get("CipherPolicyId")
        self._HttpVersion = params.get("HttpVersion")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class EndpointGroupConfigurationSet(AbstractModel):
    r"""终端节点组信息

    """

    def __init__(self):
        r"""
        :param _GlobalAcceleratorId: <p>全球加速实例ID。</p>
        :type GlobalAcceleratorId: str
        :param _ListenerId: <p>监听器实例ID。</p>
        :type ListenerId: str
        :param _EndpointGroupId: <p>终端节点组ID。</p>
        :type EndpointGroupId: str
        :param _Name: <p>名称。</p>
        :type Name: str
        :param _EndpointGroupRegion: <p>地域。</p>
        :type EndpointGroupRegion: str
        :param _Description: <p>描述。</p>
        :type Description: str
        :param _EndpointConfigurations: <p>终端节点信息。</p>
        :type EndpointConfigurations: list of EndpointConfigurations
        :param _EnableHealthCheck: <p>是否开启健康检查。</p>
        :type EnableHealthCheck: bool
        :param _ConnectTimeout: <p>响应超时时间。</p>
        :type ConnectTimeout: int
        :param _HealthCheckInterval: <p>健康检查间隔。</p>
        :type HealthCheckInterval: int
        :param _UnhealthyThreshold: <p>不健康阈值。</p>
        :type UnhealthyThreshold: int
        :param _HealthyThreshold: <p>健康阈值。</p>
        :type HealthyThreshold: int
        :param _CheckType: <p>检查协议。</p>
        :type CheckType: str
        :param _CheckPort: <p>检查端口。</p>
        :type CheckPort: int
        :param _ContextType: <p>检查内容。</p>
        :type ContextType: str
        :param _CheckSendContext: <p>检查请求。</p>
        :type CheckSendContext: str
        :param _CheckRecvContext: <p>检查返回结果。</p>
        :type CheckRecvContext: str
        :param _CheckDomain: <p>检查域名。</p>
        :type CheckDomain: str
        :param _CheckPath: <p>检查URL。</p>
        :type CheckPath: str
        :param _CheckMethod: <p>请求方式。</p>
        :type CheckMethod: str
        :param _StatusMask: <p>状态检测码。</p>
        :type StatusMask: list of str
        :param _EndpointGroupType: <p>终端节点组类型。</p>
        :type EndpointGroupType: str
        :param _ForwardProtocol: <p>回源协议。</p>
        :type ForwardProtocol: str
        :param _PortOverrides: <p>端口映射信息。</p>
        :type PortOverrides: list of PortOverride
        :param _VirtualExistForwardingRuleFlag: <p>自定义终端节点组是否绑定七层转发规则。</p>
        :type VirtualExistForwardingRuleFlag: bool
        :param _OriginPublicIps: <p>出终端节点组公网IP。</p>
        :type OriginPublicIps: list of str
        :param _IspType: <p>运营商类型；中国移动(CMCC)，中国联通(CUCC)，中国电信(CTCC)。</p>
        :type IspType: str
        :param _CipherPolicyId: <p>HPPTS加密算法套件</p>
        :type CipherPolicyId: str
        :param _HttpVersion: <p>仅HTTPS回源协议支持选择[&#39;HTTP/1.1&#39;, &#39;HTTP/2&#39;]</p><p>枚举值：</p><ul><li>HTTP/1.1： 版本HTTP/1.1</li><li>HTTP/2： 版本HTTP/2</li></ul>
        :type HttpVersion: str
        :param _OriginPrivateIps: <p>出终端节点组内网IP</p>
        :type OriginPrivateIps: list of str
        :param _OriginPublicCidrs: <p>出终端节点组公网CIDR</p>
        :type OriginPublicCidrs: list of str
        """
        self._GlobalAcceleratorId = None
        self._ListenerId = None
        self._EndpointGroupId = None
        self._Name = None
        self._EndpointGroupRegion = None
        self._Description = None
        self._EndpointConfigurations = None
        self._EnableHealthCheck = None
        self._ConnectTimeout = None
        self._HealthCheckInterval = None
        self._UnhealthyThreshold = None
        self._HealthyThreshold = None
        self._CheckType = None
        self._CheckPort = None
        self._ContextType = None
        self._CheckSendContext = None
        self._CheckRecvContext = None
        self._CheckDomain = None
        self._CheckPath = None
        self._CheckMethod = None
        self._StatusMask = None
        self._EndpointGroupType = None
        self._ForwardProtocol = None
        self._PortOverrides = None
        self._VirtualExistForwardingRuleFlag = None
        self._OriginPublicIps = None
        self._IspType = None
        self._CipherPolicyId = None
        self._HttpVersion = None
        self._OriginPrivateIps = None
        self._OriginPublicCidrs = None

    @property
    def GlobalAcceleratorId(self):
        r"""<p>全球加速实例ID。</p>
        :rtype: str
        """
        return self._GlobalAcceleratorId

    @GlobalAcceleratorId.setter
    def GlobalAcceleratorId(self, GlobalAcceleratorId):
        self._GlobalAcceleratorId = GlobalAcceleratorId

    @property
    def ListenerId(self):
        r"""<p>监听器实例ID。</p>
        :rtype: str
        """
        return self._ListenerId

    @ListenerId.setter
    def ListenerId(self, ListenerId):
        self._ListenerId = ListenerId

    @property
    def EndpointGroupId(self):
        r"""<p>终端节点组ID。</p>
        :rtype: str
        """
        return self._EndpointGroupId

    @EndpointGroupId.setter
    def EndpointGroupId(self, EndpointGroupId):
        self._EndpointGroupId = EndpointGroupId

    @property
    def Name(self):
        r"""<p>名称。</p>
        :rtype: str
        """
        return self._Name

    @Name.setter
    def Name(self, Name):
        self._Name = Name

    @property
    def EndpointGroupRegion(self):
        r"""<p>地域。</p>
        :rtype: str
        """
        return self._EndpointGroupRegion

    @EndpointGroupRegion.setter
    def EndpointGroupRegion(self, EndpointGroupRegion):
        self._EndpointGroupRegion = EndpointGroupRegion

    @property
    def Description(self):
        r"""<p>描述。</p>
        :rtype: str
        """
        return self._Description

    @Description.setter
    def Description(self, Description):
        self._Description = Description

    @property
    def EndpointConfigurations(self):
        r"""<p>终端节点信息。</p>
        :rtype: list of EndpointConfigurations
        """
        return self._EndpointConfigurations

    @EndpointConfigurations.setter
    def EndpointConfigurations(self, EndpointConfigurations):
        self._EndpointConfigurations = EndpointConfigurations

    @property
    def EnableHealthCheck(self):
        r"""<p>是否开启健康检查。</p>
        :rtype: bool
        """
        return self._EnableHealthCheck

    @EnableHealthCheck.setter
    def EnableHealthCheck(self, EnableHealthCheck):
        self._EnableHealthCheck = EnableHealthCheck

    @property
    def ConnectTimeout(self):
        r"""<p>响应超时时间。</p>
        :rtype: int
        """
        return self._ConnectTimeout

    @ConnectTimeout.setter
    def ConnectTimeout(self, ConnectTimeout):
        self._ConnectTimeout = ConnectTimeout

    @property
    def HealthCheckInterval(self):
        r"""<p>健康检查间隔。</p>
        :rtype: int
        """
        return self._HealthCheckInterval

    @HealthCheckInterval.setter
    def HealthCheckInterval(self, HealthCheckInterval):
        self._HealthCheckInterval = HealthCheckInterval

    @property
    def UnhealthyThreshold(self):
        r"""<p>不健康阈值。</p>
        :rtype: int
        """
        return self._UnhealthyThreshold

    @UnhealthyThreshold.setter
    def UnhealthyThreshold(self, UnhealthyThreshold):
        self._UnhealthyThreshold = UnhealthyThreshold

    @property
    def HealthyThreshold(self):
        r"""<p>健康阈值。</p>
        :rtype: int
        """
        return self._HealthyThreshold

    @HealthyThreshold.setter
    def HealthyThreshold(self, HealthyThreshold):
        self._HealthyThreshold = HealthyThreshold

    @property
    def CheckType(self):
        r"""<p>检查协议。</p>
        :rtype: str
        """
        return self._CheckType

    @CheckType.setter
    def CheckType(self, CheckType):
        self._CheckType = CheckType

    @property
    def CheckPort(self):
        r"""<p>检查端口。</p>
        :rtype: int
        """
        return self._CheckPort

    @CheckPort.setter
    def CheckPort(self, CheckPort):
        self._CheckPort = CheckPort

    @property
    def ContextType(self):
        r"""<p>检查内容。</p>
        :rtype: str
        """
        return self._ContextType

    @ContextType.setter
    def ContextType(self, ContextType):
        self._ContextType = ContextType

    @property
    def CheckSendContext(self):
        r"""<p>检查请求。</p>
        :rtype: str
        """
        return self._CheckSendContext

    @CheckSendContext.setter
    def CheckSendContext(self, CheckSendContext):
        self._CheckSendContext = CheckSendContext

    @property
    def CheckRecvContext(self):
        r"""<p>检查返回结果。</p>
        :rtype: str
        """
        return self._CheckRecvContext

    @CheckRecvContext.setter
    def CheckRecvContext(self, CheckRecvContext):
        self._CheckRecvContext = CheckRecvContext

    @property
    def CheckDomain(self):
        r"""<p>检查域名。</p>
        :rtype: str
        """
        return self._CheckDomain

    @CheckDomain.setter
    def CheckDomain(self, CheckDomain):
        self._CheckDomain = CheckDomain

    @property
    def CheckPath(self):
        r"""<p>检查URL。</p>
        :rtype: str
        """
        return self._CheckPath

    @CheckPath.setter
    def CheckPath(self, CheckPath):
        self._CheckPath = CheckPath

    @property
    def CheckMethod(self):
        r"""<p>请求方式。</p>
        :rtype: str
        """
        return self._CheckMethod

    @CheckMethod.setter
    def CheckMethod(self, CheckMethod):
        self._CheckMethod = CheckMethod

    @property
    def StatusMask(self):
        r"""<p>状态检测码。</p>
        :rtype: list of str
        """
        return self._StatusMask

    @StatusMask.setter
    def StatusMask(self, StatusMask):
        self._StatusMask = StatusMask

    @property
    def EndpointGroupType(self):
        r"""<p>终端节点组类型。</p>
        :rtype: str
        """
        return self._EndpointGroupType

    @EndpointGroupType.setter
    def EndpointGroupType(self, EndpointGroupType):
        self._EndpointGroupType = EndpointGroupType

    @property
    def ForwardProtocol(self):
        r"""<p>回源协议。</p>
        :rtype: str
        """
        return self._ForwardProtocol

    @ForwardProtocol.setter
    def ForwardProtocol(self, ForwardProtocol):
        self._ForwardProtocol = ForwardProtocol

    @property
    def PortOverrides(self):
        r"""<p>端口映射信息。</p>
        :rtype: list of PortOverride
        """
        return self._PortOverrides

    @PortOverrides.setter
    def PortOverrides(self, PortOverrides):
        self._PortOverrides = PortOverrides

    @property
    def VirtualExistForwardingRuleFlag(self):
        r"""<p>自定义终端节点组是否绑定七层转发规则。</p>
        :rtype: bool
        """
        return self._VirtualExistForwardingRuleFlag

    @VirtualExistForwardingRuleFlag.setter
    def VirtualExistForwardingRuleFlag(self, VirtualExistForwardingRuleFlag):
        self._VirtualExistForwardingRuleFlag = VirtualExistForwardingRuleFlag

    @property
    def OriginPublicIps(self):
        r"""<p>出终端节点组公网IP。</p>
        :rtype: list of str
        """
        return self._OriginPublicIps

    @OriginPublicIps.setter
    def OriginPublicIps(self, OriginPublicIps):
        self._OriginPublicIps = OriginPublicIps

    @property
    def IspType(self):
        r"""<p>运营商类型；中国移动(CMCC)，中国联通(CUCC)，中国电信(CTCC)。</p>
        :rtype: str
        """
        return self._IspType

    @IspType.setter
    def IspType(self, IspType):
        self._IspType = IspType

    @property
    def CipherPolicyId(self):
        r"""<p>HPPTS加密算法套件</p>
        :rtype: str
        """
        return self._CipherPolicyId

    @CipherPolicyId.setter
    def CipherPolicyId(self, CipherPolicyId):
        self._CipherPolicyId = CipherPolicyId

    @property
    def HttpVersion(self):
        r"""<p>仅HTTPS回源协议支持选择[&#39;HTTP/1.1&#39;, &#39;HTTP/2&#39;]</p><p>枚举值：</p><ul><li>HTTP/1.1： 版本HTTP/1.1</li><li>HTTP/2： 版本HTTP/2</li></ul>
        :rtype: str
        """
        return self._HttpVersion

    @HttpVersion.setter
    def HttpVersion(self, HttpVersion):
        self._HttpVersion = HttpVersion

    @property
    def OriginPrivateIps(self):
        r"""<p>出终端节点组内网IP</p>
        :rtype: list of str
        """
        return self._OriginPrivateIps

    @OriginPrivateIps.setter
    def OriginPrivateIps(self, OriginPrivateIps):
        self._OriginPrivateIps = OriginPrivateIps

    @property
    def OriginPublicCidrs(self):
        r"""<p>出终端节点组公网CIDR</p>
        :rtype: list of str
        """
        return self._OriginPublicCidrs

    @OriginPublicCidrs.setter
    def OriginPublicCidrs(self, OriginPublicCidrs):
        self._OriginPublicCidrs = OriginPublicCidrs


    def _deserialize(self, params):
        self._GlobalAcceleratorId = params.get("GlobalAcceleratorId")
        self._ListenerId = params.get("ListenerId")
        self._EndpointGroupId = params.get("EndpointGroupId")
        self._Name = params.get("Name")
        self._EndpointGroupRegion = params.get("EndpointGroupRegion")
        self._Description = params.get("Description")
        if params.get("EndpointConfigurations") is not None:
            self._EndpointConfigurations = []
            for item in params.get("EndpointConfigurations"):
                obj = EndpointConfigurations()
                obj._deserialize(item)
                self._EndpointConfigurations.append(obj)
        self._EnableHealthCheck = params.get("EnableHealthCheck")
        self._ConnectTimeout = params.get("ConnectTimeout")
        self._HealthCheckInterval = params.get("HealthCheckInterval")
        self._UnhealthyThreshold = params.get("UnhealthyThreshold")
        self._HealthyThreshold = params.get("HealthyThreshold")
        self._CheckType = params.get("CheckType")
        self._CheckPort = params.get("CheckPort")
        self._ContextType = params.get("ContextType")
        self._CheckSendContext = params.get("CheckSendContext")
        self._CheckRecvContext = params.get("CheckRecvContext")
        self._CheckDomain = params.get("CheckDomain")
        self._CheckPath = params.get("CheckPath")
        self._CheckMethod = params.get("CheckMethod")
        self._StatusMask = params.get("StatusMask")
        self._EndpointGroupType = params.get("EndpointGroupType")
        self._ForwardProtocol = params.get("ForwardProtocol")
        if params.get("PortOverrides") is not None:
            self._PortOverrides = []
            for item in params.get("PortOverrides"):
                obj = PortOverride()
                obj._deserialize(item)
                self._PortOverrides.append(obj)
        self._VirtualExistForwardingRuleFlag = params.get("VirtualExistForwardingRuleFlag")
        self._OriginPublicIps = params.get("OriginPublicIps")
        self._IspType = params.get("IspType")
        self._CipherPolicyId = params.get("CipherPolicyId")
        self._HttpVersion = params.get("HttpVersion")
        self._OriginPrivateIps = params.get("OriginPrivateIps")
        self._OriginPublicCidrs = params.get("OriginPublicCidrs")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class Filter(AbstractModel):
    r"""过滤器

    """

    def __init__(self):
        r"""
        :param _Name: 属性名称, 若存在多个Filter时，Filter间的关系为逻辑与（AND）关系。
        :type Name: str
        :param _Values: 属性值, 若同一个Filter存在多个Values，同一Filter下Values间的关系为逻辑或（OR）关系。
        :type Values: list of str
        """
        self._Name = None
        self._Values = None

    @property
    def Name(self):
        r"""属性名称, 若存在多个Filter时，Filter间的关系为逻辑与（AND）关系。
        :rtype: str
        """
        return self._Name

    @Name.setter
    def Name(self, Name):
        self._Name = Name

    @property
    def Values(self):
        r"""属性值, 若同一个Filter存在多个Values，同一Filter下Values间的关系为逻辑或（OR）关系。
        :rtype: list of str
        """
        return self._Values

    @Values.setter
    def Values(self, Values):
        self._Values = Values


    def _deserialize(self, params):
        self._Name = params.get("Name")
        self._Values = params.get("Values")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ForwardingPolicySet(AbstractModel):
    r"""七层转发策略信息

    """

    def __init__(self):
        r"""
        :param _GlobalAcceleratorId: 全球加速实例ID。
        :type GlobalAcceleratorId: str
        :param _ListenerId: 监听器ID。
        :type ListenerId: str
        :param _ForwardingPolicyId: 策略ID。
        :type ForwardingPolicyId: str
        :param _Host: 域名。
        :type Host: str
        :param _DefaultHostFlag: 是否为默认域名。
        :type DefaultHostFlag: bool
        """
        self._GlobalAcceleratorId = None
        self._ListenerId = None
        self._ForwardingPolicyId = None
        self._Host = None
        self._DefaultHostFlag = None

    @property
    def GlobalAcceleratorId(self):
        r"""全球加速实例ID。
        :rtype: str
        """
        return self._GlobalAcceleratorId

    @GlobalAcceleratorId.setter
    def GlobalAcceleratorId(self, GlobalAcceleratorId):
        self._GlobalAcceleratorId = GlobalAcceleratorId

    @property
    def ListenerId(self):
        r"""监听器ID。
        :rtype: str
        """
        return self._ListenerId

    @ListenerId.setter
    def ListenerId(self, ListenerId):
        self._ListenerId = ListenerId

    @property
    def ForwardingPolicyId(self):
        r"""策略ID。
        :rtype: str
        """
        return self._ForwardingPolicyId

    @ForwardingPolicyId.setter
    def ForwardingPolicyId(self, ForwardingPolicyId):
        self._ForwardingPolicyId = ForwardingPolicyId

    @property
    def Host(self):
        r"""域名。
        :rtype: str
        """
        return self._Host

    @Host.setter
    def Host(self, Host):
        self._Host = Host

    @property
    def DefaultHostFlag(self):
        r"""是否为默认域名。
        :rtype: bool
        """
        return self._DefaultHostFlag

    @DefaultHostFlag.setter
    def DefaultHostFlag(self, DefaultHostFlag):
        self._DefaultHostFlag = DefaultHostFlag


    def _deserialize(self, params):
        self._GlobalAcceleratorId = params.get("GlobalAcceleratorId")
        self._ListenerId = params.get("ListenerId")
        self._ForwardingPolicyId = params.get("ForwardingPolicyId")
        self._Host = params.get("Host")
        self._DefaultHostFlag = params.get("DefaultHostFlag")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ForwardingRuleSet(AbstractModel):
    r"""七层转发规则信息

    """

    def __init__(self):
        r"""
        :param _RuleCondition: <p>七层转发规则条件信息。</p>
        :type RuleCondition: list of RuleCondition
        :param _RuleAction: <p>七层转发规则行为信息。</p>
        :type RuleAction: list of RuleAction
        :param _EnableOriginSni: <p>是否开启回源Sni。</p>
        :type EnableOriginSni: bool
        :param _OriginSni: <p>回源Sni。</p>
        :type OriginSni: str
        :param _OriginHeaders: <p>回源Header信息。</p>
        :type OriginHeaders: list of OriginHeader
        :param _OriginHost: <p>回源Host。</p>
        :type OriginHost: str
        :param _GlobalAcceleratorId: <p>全球加速实例ID。</p>
        :type GlobalAcceleratorId: str
        :param _ListenerId: <p>监听器ID。</p>
        :type ListenerId: str
        :param _ForwardingPolicyId: <p>七层转发策略ID。</p>
        :type ForwardingPolicyId: str
        :param _ForwardingRuleId: <p>七层转发规则ID。</p>
        :type ForwardingRuleId: str
        :param _HideResponseHeaders: <p>删除源站响应头</p>
        :type HideResponseHeaders: list of HideResponseHeaders
        :param _ResponseHeaders: <p>源站响应头</p>
        :type ResponseHeaders: list of ResponseHeaders
        """
        self._RuleCondition = None
        self._RuleAction = None
        self._EnableOriginSni = None
        self._OriginSni = None
        self._OriginHeaders = None
        self._OriginHost = None
        self._GlobalAcceleratorId = None
        self._ListenerId = None
        self._ForwardingPolicyId = None
        self._ForwardingRuleId = None
        self._HideResponseHeaders = None
        self._ResponseHeaders = None

    @property
    def RuleCondition(self):
        r"""<p>七层转发规则条件信息。</p>
        :rtype: list of RuleCondition
        """
        return self._RuleCondition

    @RuleCondition.setter
    def RuleCondition(self, RuleCondition):
        self._RuleCondition = RuleCondition

    @property
    def RuleAction(self):
        r"""<p>七层转发规则行为信息。</p>
        :rtype: list of RuleAction
        """
        return self._RuleAction

    @RuleAction.setter
    def RuleAction(self, RuleAction):
        self._RuleAction = RuleAction

    @property
    def EnableOriginSni(self):
        r"""<p>是否开启回源Sni。</p>
        :rtype: bool
        """
        return self._EnableOriginSni

    @EnableOriginSni.setter
    def EnableOriginSni(self, EnableOriginSni):
        self._EnableOriginSni = EnableOriginSni

    @property
    def OriginSni(self):
        r"""<p>回源Sni。</p>
        :rtype: str
        """
        return self._OriginSni

    @OriginSni.setter
    def OriginSni(self, OriginSni):
        self._OriginSni = OriginSni

    @property
    def OriginHeaders(self):
        r"""<p>回源Header信息。</p>
        :rtype: list of OriginHeader
        """
        return self._OriginHeaders

    @OriginHeaders.setter
    def OriginHeaders(self, OriginHeaders):
        self._OriginHeaders = OriginHeaders

    @property
    def OriginHost(self):
        r"""<p>回源Host。</p>
        :rtype: str
        """
        return self._OriginHost

    @OriginHost.setter
    def OriginHost(self, OriginHost):
        self._OriginHost = OriginHost

    @property
    def GlobalAcceleratorId(self):
        r"""<p>全球加速实例ID。</p>
        :rtype: str
        """
        return self._GlobalAcceleratorId

    @GlobalAcceleratorId.setter
    def GlobalAcceleratorId(self, GlobalAcceleratorId):
        self._GlobalAcceleratorId = GlobalAcceleratorId

    @property
    def ListenerId(self):
        r"""<p>监听器ID。</p>
        :rtype: str
        """
        return self._ListenerId

    @ListenerId.setter
    def ListenerId(self, ListenerId):
        self._ListenerId = ListenerId

    @property
    def ForwardingPolicyId(self):
        r"""<p>七层转发策略ID。</p>
        :rtype: str
        """
        return self._ForwardingPolicyId

    @ForwardingPolicyId.setter
    def ForwardingPolicyId(self, ForwardingPolicyId):
        self._ForwardingPolicyId = ForwardingPolicyId

    @property
    def ForwardingRuleId(self):
        r"""<p>七层转发规则ID。</p>
        :rtype: str
        """
        return self._ForwardingRuleId

    @ForwardingRuleId.setter
    def ForwardingRuleId(self, ForwardingRuleId):
        self._ForwardingRuleId = ForwardingRuleId

    @property
    def HideResponseHeaders(self):
        r"""<p>删除源站响应头</p>
        :rtype: list of HideResponseHeaders
        """
        return self._HideResponseHeaders

    @HideResponseHeaders.setter
    def HideResponseHeaders(self, HideResponseHeaders):
        self._HideResponseHeaders = HideResponseHeaders

    @property
    def ResponseHeaders(self):
        r"""<p>源站响应头</p>
        :rtype: list of ResponseHeaders
        """
        return self._ResponseHeaders

    @ResponseHeaders.setter
    def ResponseHeaders(self, ResponseHeaders):
        self._ResponseHeaders = ResponseHeaders


    def _deserialize(self, params):
        if params.get("RuleCondition") is not None:
            self._RuleCondition = []
            for item in params.get("RuleCondition"):
                obj = RuleCondition()
                obj._deserialize(item)
                self._RuleCondition.append(obj)
        if params.get("RuleAction") is not None:
            self._RuleAction = []
            for item in params.get("RuleAction"):
                obj = RuleAction()
                obj._deserialize(item)
                self._RuleAction.append(obj)
        self._EnableOriginSni = params.get("EnableOriginSni")
        self._OriginSni = params.get("OriginSni")
        if params.get("OriginHeaders") is not None:
            self._OriginHeaders = []
            for item in params.get("OriginHeaders"):
                obj = OriginHeader()
                obj._deserialize(item)
                self._OriginHeaders.append(obj)
        self._OriginHost = params.get("OriginHost")
        self._GlobalAcceleratorId = params.get("GlobalAcceleratorId")
        self._ListenerId = params.get("ListenerId")
        self._ForwardingPolicyId = params.get("ForwardingPolicyId")
        self._ForwardingRuleId = params.get("ForwardingRuleId")
        if params.get("HideResponseHeaders") is not None:
            self._HideResponseHeaders = []
            for item in params.get("HideResponseHeaders"):
                obj = HideResponseHeaders()
                obj._deserialize(item)
                self._HideResponseHeaders.append(obj)
        if params.get("ResponseHeaders") is not None:
            self._ResponseHeaders = []
            for item in params.get("ResponseHeaders"):
                obj = ResponseHeaders()
                obj._deserialize(item)
                self._ResponseHeaders.append(obj)
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class GlobalAcceleratorAccessLog(AbstractModel):
    r"""GA访问日志

    """

    def __init__(self):
        r"""
        :param _LogPushTaskId: <p>日志唯一Id</p>
        :type LogPushTaskId: str
        :param _GlobalAcceleratorId: <p>GA实例唯一Id</p>
        :type GlobalAcceleratorId: str
        :param _ListenerId: <p>监听器唯一Id</p>
        :type ListenerId: str
        :param _EndpointGroupId: <p>终端节点组唯一Id</p>
        :type EndpointGroupId: str
        :param _FlowLogDescription: <p>日志任务描述</p>
        :type FlowLogDescription: str
        :param _CloudRegion: <p>日志所在地域</p>
        :type CloudRegion: str
        :param _CloudLogId: <p>日志主题Id</p>
        :type CloudLogId: str
        :param _CloudLogSetId: <p>日志集Id</p>
        :type CloudLogSetId: str
        :param _FieldKeys: <p>选择日志采集字段</p>
        :type FieldKeys: list of str
        :param _Status: <p>日志任务状态</p><p>枚举值：</p><ul><li>active： 运行中</li><li>stopped： 已暂停</li></ul>
        :type Status: str
        """
        self._LogPushTaskId = None
        self._GlobalAcceleratorId = None
        self._ListenerId = None
        self._EndpointGroupId = None
        self._FlowLogDescription = None
        self._CloudRegion = None
        self._CloudLogId = None
        self._CloudLogSetId = None
        self._FieldKeys = None
        self._Status = None

    @property
    def LogPushTaskId(self):
        r"""<p>日志唯一Id</p>
        :rtype: str
        """
        return self._LogPushTaskId

    @LogPushTaskId.setter
    def LogPushTaskId(self, LogPushTaskId):
        self._LogPushTaskId = LogPushTaskId

    @property
    def GlobalAcceleratorId(self):
        r"""<p>GA实例唯一Id</p>
        :rtype: str
        """
        return self._GlobalAcceleratorId

    @GlobalAcceleratorId.setter
    def GlobalAcceleratorId(self, GlobalAcceleratorId):
        self._GlobalAcceleratorId = GlobalAcceleratorId

    @property
    def ListenerId(self):
        r"""<p>监听器唯一Id</p>
        :rtype: str
        """
        return self._ListenerId

    @ListenerId.setter
    def ListenerId(self, ListenerId):
        self._ListenerId = ListenerId

    @property
    def EndpointGroupId(self):
        r"""<p>终端节点组唯一Id</p>
        :rtype: str
        """
        return self._EndpointGroupId

    @EndpointGroupId.setter
    def EndpointGroupId(self, EndpointGroupId):
        self._EndpointGroupId = EndpointGroupId

    @property
    def FlowLogDescription(self):
        r"""<p>日志任务描述</p>
        :rtype: str
        """
        return self._FlowLogDescription

    @FlowLogDescription.setter
    def FlowLogDescription(self, FlowLogDescription):
        self._FlowLogDescription = FlowLogDescription

    @property
    def CloudRegion(self):
        r"""<p>日志所在地域</p>
        :rtype: str
        """
        return self._CloudRegion

    @CloudRegion.setter
    def CloudRegion(self, CloudRegion):
        self._CloudRegion = CloudRegion

    @property
    def CloudLogId(self):
        r"""<p>日志主题Id</p>
        :rtype: str
        """
        return self._CloudLogId

    @CloudLogId.setter
    def CloudLogId(self, CloudLogId):
        self._CloudLogId = CloudLogId

    @property
    def CloudLogSetId(self):
        r"""<p>日志集Id</p>
        :rtype: str
        """
        return self._CloudLogSetId

    @CloudLogSetId.setter
    def CloudLogSetId(self, CloudLogSetId):
        self._CloudLogSetId = CloudLogSetId

    @property
    def FieldKeys(self):
        r"""<p>选择日志采集字段</p>
        :rtype: list of str
        """
        return self._FieldKeys

    @FieldKeys.setter
    def FieldKeys(self, FieldKeys):
        self._FieldKeys = FieldKeys

    @property
    def Status(self):
        r"""<p>日志任务状态</p><p>枚举值：</p><ul><li>active： 运行中</li><li>stopped： 已暂停</li></ul>
        :rtype: str
        """
        return self._Status

    @Status.setter
    def Status(self, Status):
        self._Status = Status


    def _deserialize(self, params):
        self._LogPushTaskId = params.get("LogPushTaskId")
        self._GlobalAcceleratorId = params.get("GlobalAcceleratorId")
        self._ListenerId = params.get("ListenerId")
        self._EndpointGroupId = params.get("EndpointGroupId")
        self._FlowLogDescription = params.get("FlowLogDescription")
        self._CloudRegion = params.get("CloudRegion")
        self._CloudLogId = params.get("CloudLogId")
        self._CloudLogSetId = params.get("CloudLogSetId")
        self._FieldKeys = params.get("FieldKeys")
        self._Status = params.get("Status")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class GlobalAcceleratorAclPolicies(AbstractModel):
    r"""访问控制策略

    """

    def __init__(self):
        r"""
        :param _GlobalAcceleratorAclPolicyId: 访问控制策略ID。
        :type GlobalAcceleratorAclPolicyId: str
        :param _DefaultAction: 默认动作。
        :type DefaultAction: str
        :param _Status: 状态。
        :type Status: str
        """
        self._GlobalAcceleratorAclPolicyId = None
        self._DefaultAction = None
        self._Status = None

    @property
    def GlobalAcceleratorAclPolicyId(self):
        r"""访问控制策略ID。
        :rtype: str
        """
        return self._GlobalAcceleratorAclPolicyId

    @GlobalAcceleratorAclPolicyId.setter
    def GlobalAcceleratorAclPolicyId(self, GlobalAcceleratorAclPolicyId):
        self._GlobalAcceleratorAclPolicyId = GlobalAcceleratorAclPolicyId

    @property
    def DefaultAction(self):
        r"""默认动作。
        :rtype: str
        """
        return self._DefaultAction

    @DefaultAction.setter
    def DefaultAction(self, DefaultAction):
        self._DefaultAction = DefaultAction

    @property
    def Status(self):
        r"""状态。
        :rtype: str
        """
        return self._Status

    @Status.setter
    def Status(self, Status):
        self._Status = Status


    def _deserialize(self, params):
        self._GlobalAcceleratorAclPolicyId = params.get("GlobalAcceleratorAclPolicyId")
        self._DefaultAction = params.get("DefaultAction")
        self._Status = params.get("Status")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class GlobalAcceleratorAclRuleSet(AbstractModel):
    r"""Acl规则信息

    """

    def __init__(self):
        r"""
        :param _GlobalAcceleratorPolicyId: 访问控制策略ID。
        :type GlobalAcceleratorPolicyId: str
        :param _GlobalAcceleratorAclRuleId: Acl规则ID。
        :type GlobalAcceleratorAclRuleId: str
        :param _Protocol: 协议。
        :type Protocol: str
        :param _Port: 端口。
        :type Port: str
        :param _SourceCidrBlock: 网段。
        :type SourceCidrBlock: str
        :param _Policy: 动作。
        :type Policy: str
        :param _Description: 描述。
        :type Description: str
        """
        self._GlobalAcceleratorPolicyId = None
        self._GlobalAcceleratorAclRuleId = None
        self._Protocol = None
        self._Port = None
        self._SourceCidrBlock = None
        self._Policy = None
        self._Description = None

    @property
    def GlobalAcceleratorPolicyId(self):
        r"""访问控制策略ID。
        :rtype: str
        """
        return self._GlobalAcceleratorPolicyId

    @GlobalAcceleratorPolicyId.setter
    def GlobalAcceleratorPolicyId(self, GlobalAcceleratorPolicyId):
        self._GlobalAcceleratorPolicyId = GlobalAcceleratorPolicyId

    @property
    def GlobalAcceleratorAclRuleId(self):
        r"""Acl规则ID。
        :rtype: str
        """
        return self._GlobalAcceleratorAclRuleId

    @GlobalAcceleratorAclRuleId.setter
    def GlobalAcceleratorAclRuleId(self, GlobalAcceleratorAclRuleId):
        self._GlobalAcceleratorAclRuleId = GlobalAcceleratorAclRuleId

    @property
    def Protocol(self):
        r"""协议。
        :rtype: str
        """
        return self._Protocol

    @Protocol.setter
    def Protocol(self, Protocol):
        self._Protocol = Protocol

    @property
    def Port(self):
        r"""端口。
        :rtype: str
        """
        return self._Port

    @Port.setter
    def Port(self, Port):
        self._Port = Port

    @property
    def SourceCidrBlock(self):
        r"""网段。
        :rtype: str
        """
        return self._SourceCidrBlock

    @SourceCidrBlock.setter
    def SourceCidrBlock(self, SourceCidrBlock):
        self._SourceCidrBlock = SourceCidrBlock

    @property
    def Policy(self):
        r"""动作。
        :rtype: str
        """
        return self._Policy

    @Policy.setter
    def Policy(self, Policy):
        self._Policy = Policy

    @property
    def Description(self):
        r"""描述。
        :rtype: str
        """
        return self._Description

    @Description.setter
    def Description(self, Description):
        self._Description = Description


    def _deserialize(self, params):
        self._GlobalAcceleratorPolicyId = params.get("GlobalAcceleratorPolicyId")
        self._GlobalAcceleratorAclRuleId = params.get("GlobalAcceleratorAclRuleId")
        self._Protocol = params.get("Protocol")
        self._Port = params.get("Port")
        self._SourceCidrBlock = params.get("SourceCidrBlock")
        self._Policy = params.get("Policy")
        self._Description = params.get("Description")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class GlobalAcceleratorSet(AbstractModel):
    r"""全球加速实例信息

    """

    def __init__(self):
        r"""
        :param _GlobalAcceleratorId: <p>全球加速实例ID。</p>
        :type GlobalAcceleratorId: str
        :param _Name: <p>全球加速实例名称。</p>
        :type Name: str
        :param _Description: <p>全球加速实例描述。</p>
        :type Description: str
        :param _CreateTime: <p>全球加速实例创建时间。</p>
        :type CreateTime: str
        :param _State: <p>全球加速实例状态。</p>
        :type State: str
        :param _InstanceChargeType: <p>全球加速实例付费类型。</p>
        :type InstanceChargeType: str
        :param _DdosId: <p>全球加速实例DdosId。</p>
        :type DdosId: str
        :param _ListenerCounts: <p>所属加速实例监听器个数。</p>
        :type ListenerCounts: int
        :param _AcceleratorAreaCounts: <p>所属加速实例加速地域个数。</p>
        :type AcceleratorAreaCounts: int
        :param _Status: <p>全球加速实例状态。</p>
        :type Status: str
        :param _Cname: <p>域名。</p>
        :type Cname: str
        :param _CrossBorderType: <p>跨境类型；HighQuality（精品跨境）、Unicom（联通跨境）、NotAvailable（未开通）。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type CrossBorderType: str
        :param _TagSet: <p>标签信息。</p>
        :type TagSet: list of Tag
        :param _WafProtectRegionType: <p>WAF防护地域类型</p><p>枚举值：</p><ul><li>0： 未关联</li><li>1： 中国大陆</li><li>2： 海外</li></ul>
        :type WafProtectRegionType: list of int non-negative
        """
        self._GlobalAcceleratorId = None
        self._Name = None
        self._Description = None
        self._CreateTime = None
        self._State = None
        self._InstanceChargeType = None
        self._DdosId = None
        self._ListenerCounts = None
        self._AcceleratorAreaCounts = None
        self._Status = None
        self._Cname = None
        self._CrossBorderType = None
        self._TagSet = None
        self._WafProtectRegionType = None

    @property
    def GlobalAcceleratorId(self):
        r"""<p>全球加速实例ID。</p>
        :rtype: str
        """
        return self._GlobalAcceleratorId

    @GlobalAcceleratorId.setter
    def GlobalAcceleratorId(self, GlobalAcceleratorId):
        self._GlobalAcceleratorId = GlobalAcceleratorId

    @property
    def Name(self):
        r"""<p>全球加速实例名称。</p>
        :rtype: str
        """
        return self._Name

    @Name.setter
    def Name(self, Name):
        self._Name = Name

    @property
    def Description(self):
        r"""<p>全球加速实例描述。</p>
        :rtype: str
        """
        return self._Description

    @Description.setter
    def Description(self, Description):
        self._Description = Description

    @property
    def CreateTime(self):
        r"""<p>全球加速实例创建时间。</p>
        :rtype: str
        """
        return self._CreateTime

    @CreateTime.setter
    def CreateTime(self, CreateTime):
        self._CreateTime = CreateTime

    @property
    def State(self):
        r"""<p>全球加速实例状态。</p>
        :rtype: str
        """
        return self._State

    @State.setter
    def State(self, State):
        self._State = State

    @property
    def InstanceChargeType(self):
        r"""<p>全球加速实例付费类型。</p>
        :rtype: str
        """
        return self._InstanceChargeType

    @InstanceChargeType.setter
    def InstanceChargeType(self, InstanceChargeType):
        self._InstanceChargeType = InstanceChargeType

    @property
    def DdosId(self):
        r"""<p>全球加速实例DdosId。</p>
        :rtype: str
        """
        return self._DdosId

    @DdosId.setter
    def DdosId(self, DdosId):
        self._DdosId = DdosId

    @property
    def ListenerCounts(self):
        r"""<p>所属加速实例监听器个数。</p>
        :rtype: int
        """
        return self._ListenerCounts

    @ListenerCounts.setter
    def ListenerCounts(self, ListenerCounts):
        self._ListenerCounts = ListenerCounts

    @property
    def AcceleratorAreaCounts(self):
        r"""<p>所属加速实例加速地域个数。</p>
        :rtype: int
        """
        return self._AcceleratorAreaCounts

    @AcceleratorAreaCounts.setter
    def AcceleratorAreaCounts(self, AcceleratorAreaCounts):
        self._AcceleratorAreaCounts = AcceleratorAreaCounts

    @property
    def Status(self):
        r"""<p>全球加速实例状态。</p>
        :rtype: str
        """
        return self._Status

    @Status.setter
    def Status(self, Status):
        self._Status = Status

    @property
    def Cname(self):
        r"""<p>域名。</p>
        :rtype: str
        """
        return self._Cname

    @Cname.setter
    def Cname(self, Cname):
        self._Cname = Cname

    @property
    def CrossBorderType(self):
        r"""<p>跨境类型；HighQuality（精品跨境）、Unicom（联通跨境）、NotAvailable（未开通）。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._CrossBorderType

    @CrossBorderType.setter
    def CrossBorderType(self, CrossBorderType):
        self._CrossBorderType = CrossBorderType

    @property
    def TagSet(self):
        r"""<p>标签信息。</p>
        :rtype: list of Tag
        """
        return self._TagSet

    @TagSet.setter
    def TagSet(self, TagSet):
        self._TagSet = TagSet

    @property
    def WafProtectRegionType(self):
        r"""<p>WAF防护地域类型</p><p>枚举值：</p><ul><li>0： 未关联</li><li>1： 中国大陆</li><li>2： 海外</li></ul>
        :rtype: list of int non-negative
        """
        return self._WafProtectRegionType

    @WafProtectRegionType.setter
    def WafProtectRegionType(self, WafProtectRegionType):
        self._WafProtectRegionType = WafProtectRegionType


    def _deserialize(self, params):
        self._GlobalAcceleratorId = params.get("GlobalAcceleratorId")
        self._Name = params.get("Name")
        self._Description = params.get("Description")
        self._CreateTime = params.get("CreateTime")
        self._State = params.get("State")
        self._InstanceChargeType = params.get("InstanceChargeType")
        self._DdosId = params.get("DdosId")
        self._ListenerCounts = params.get("ListenerCounts")
        self._AcceleratorAreaCounts = params.get("AcceleratorAreaCounts")
        self._Status = params.get("Status")
        self._Cname = params.get("Cname")
        self._CrossBorderType = params.get("CrossBorderType")
        if params.get("TagSet") is not None:
            self._TagSet = []
            for item in params.get("TagSet"):
                obj = Tag()
                obj._deserialize(item)
                self._TagSet.append(obj)
        self._WafProtectRegionType = params.get("WafProtectRegionType")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class HideResponseHeaders(AbstractModel):
    r"""隐藏Header

    """

    def __init__(self):
        r"""
        :param _Key: <p>key</p><p>参数格式：1、字符串只包含可打印的ASCII字符 2、不能包含这些字符()&lt;&gt;@,;:\&quot;/[ ]?={ }</p><p>入参限制：长度在1-40。</p>
        :type Key: str
        :param _Value: <p>value值</p><p>枚举值：</p><ul><li>&#39;&#39;： &#39;&#39;</li></ul>
        :type Value: str
        """
        self._Key = None
        self._Value = None

    @property
    def Key(self):
        r"""<p>key</p><p>参数格式：1、字符串只包含可打印的ASCII字符 2、不能包含这些字符()&lt;&gt;@,;:\&quot;/[ ]?={ }</p><p>入参限制：长度在1-40。</p>
        :rtype: str
        """
        return self._Key

    @Key.setter
    def Key(self, Key):
        self._Key = Key

    @property
    def Value(self):
        r"""<p>value值</p><p>枚举值：</p><ul><li>&#39;&#39;： &#39;&#39;</li></ul>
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
        


class IpAddressInfoSet(AbstractModel):
    r"""加速地域公网IP信息

    """

    def __init__(self):
        r"""
        :param _IpAddress: <p>IP地址。</p>
        :type IpAddress: str
        :param _IspType: <p>IP类型。</p>
        :type IspType: str
        :param _DdosProtectionType: <p>Ddos类型</p>
        :type DdosProtectionType: str
        """
        self._IpAddress = None
        self._IspType = None
        self._DdosProtectionType = None

    @property
    def IpAddress(self):
        r"""<p>IP地址。</p>
        :rtype: str
        """
        return self._IpAddress

    @IpAddress.setter
    def IpAddress(self, IpAddress):
        self._IpAddress = IpAddress

    @property
    def IspType(self):
        r"""<p>IP类型。</p>
        :rtype: str
        """
        return self._IspType

    @IspType.setter
    def IspType(self, IspType):
        self._IspType = IspType

    @property
    def DdosProtectionType(self):
        r"""<p>Ddos类型</p>
        :rtype: str
        """
        return self._DdosProtectionType

    @DdosProtectionType.setter
    def DdosProtectionType(self, DdosProtectionType):
        self._DdosProtectionType = DdosProtectionType


    def _deserialize(self, params):
        self._IpAddress = params.get("IpAddress")
        self._IspType = params.get("IspType")
        self._DdosProtectionType = params.get("DdosProtectionType")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ListenerSet(AbstractModel):
    r"""监听器信息

    """

    def __init__(self):
        r"""
        :param _GlobalAcceleratorId: <p>全球加速实例ID。</p>
        :type GlobalAcceleratorId: str
        :param _ListenerId: <p>监听器ID。</p>
        :type ListenerId: str
        :param _Name: <p>监听器名称。</p>
        :type Name: str
        :param _Description: <p>监听器描述。</p>
        :type Description: str
        :param _Protocol: <p>协议。</p>
        :type Protocol: str
        :param _PortRanges: <p>端口范围。</p>
        :type PortRanges: :class:`tencentcloud.ga2.v20250115.models.PortRanges`
        :param _XForwardedForRealIp: <p>是否打开七层获取源IP方式。</p>
        :type XForwardedForRealIp: bool
        :param _ClientAffinity: <p>开启会话保持。</p>
        :type ClientAffinity: str
        :param _ClientAffinityTime: <p>会话保持时间。</p>
        :type ClientAffinityTime: int
        :param _CertificationType: <p>SSL解析方式。</p>
        :type CertificationType: str
        :param _ServerCertificates: <p>服务器证书。</p>
        :type ServerCertificates: list of str
        :param _ClientCaCertificates: <p>客户端证书。</p>
        :type ClientCaCertificates: list of str
        :param _CipherPolicyId: <p>TLS密码套件包。</p>
        :type CipherPolicyId: str
        :param _HttpVersion: <p>HTTP版本。</p>
        :type HttpVersion: str
        :param _RequestTimeout: <p>请求超时时间。</p>
        :type RequestTimeout: int
        :param _CreateTime: <p>创建时间。</p>
        :type CreateTime: str
        :param _ListenerType: <p>监听路由类型。</p>
        :type ListenerType: str
        :param _Status: <p>监听器状态。</p><p>枚举值：</p><ul><li>ACTIVE： 可用。</li><li>CREATING： 创建中。</li><li>DELETING： 删除中。</li><li>CONFIGURING： 修改配置中。</li></ul>
        :type Status: str
        :param _EndpointGroupCounts: <p>所属监听器终端节点组个数。</p>
        :type EndpointGroupCounts: int
        :param _GetRealIpType: <p>四层获取源IP方式。</p>
        :type GetRealIpType: str
        :param _IdleTimeout: <p>连接超时时间。</p>
        :type IdleTimeout: int
        """
        self._GlobalAcceleratorId = None
        self._ListenerId = None
        self._Name = None
        self._Description = None
        self._Protocol = None
        self._PortRanges = None
        self._XForwardedForRealIp = None
        self._ClientAffinity = None
        self._ClientAffinityTime = None
        self._CertificationType = None
        self._ServerCertificates = None
        self._ClientCaCertificates = None
        self._CipherPolicyId = None
        self._HttpVersion = None
        self._RequestTimeout = None
        self._CreateTime = None
        self._ListenerType = None
        self._Status = None
        self._EndpointGroupCounts = None
        self._GetRealIpType = None
        self._IdleTimeout = None

    @property
    def GlobalAcceleratorId(self):
        r"""<p>全球加速实例ID。</p>
        :rtype: str
        """
        return self._GlobalAcceleratorId

    @GlobalAcceleratorId.setter
    def GlobalAcceleratorId(self, GlobalAcceleratorId):
        self._GlobalAcceleratorId = GlobalAcceleratorId

    @property
    def ListenerId(self):
        r"""<p>监听器ID。</p>
        :rtype: str
        """
        return self._ListenerId

    @ListenerId.setter
    def ListenerId(self, ListenerId):
        self._ListenerId = ListenerId

    @property
    def Name(self):
        r"""<p>监听器名称。</p>
        :rtype: str
        """
        return self._Name

    @Name.setter
    def Name(self, Name):
        self._Name = Name

    @property
    def Description(self):
        r"""<p>监听器描述。</p>
        :rtype: str
        """
        return self._Description

    @Description.setter
    def Description(self, Description):
        self._Description = Description

    @property
    def Protocol(self):
        r"""<p>协议。</p>
        :rtype: str
        """
        return self._Protocol

    @Protocol.setter
    def Protocol(self, Protocol):
        self._Protocol = Protocol

    @property
    def PortRanges(self):
        r"""<p>端口范围。</p>
        :rtype: :class:`tencentcloud.ga2.v20250115.models.PortRanges`
        """
        return self._PortRanges

    @PortRanges.setter
    def PortRanges(self, PortRanges):
        self._PortRanges = PortRanges

    @property
    def XForwardedForRealIp(self):
        r"""<p>是否打开七层获取源IP方式。</p>
        :rtype: bool
        """
        return self._XForwardedForRealIp

    @XForwardedForRealIp.setter
    def XForwardedForRealIp(self, XForwardedForRealIp):
        self._XForwardedForRealIp = XForwardedForRealIp

    @property
    def ClientAffinity(self):
        r"""<p>开启会话保持。</p>
        :rtype: str
        """
        return self._ClientAffinity

    @ClientAffinity.setter
    def ClientAffinity(self, ClientAffinity):
        self._ClientAffinity = ClientAffinity

    @property
    def ClientAffinityTime(self):
        r"""<p>会话保持时间。</p>
        :rtype: int
        """
        return self._ClientAffinityTime

    @ClientAffinityTime.setter
    def ClientAffinityTime(self, ClientAffinityTime):
        self._ClientAffinityTime = ClientAffinityTime

    @property
    def CertificationType(self):
        r"""<p>SSL解析方式。</p>
        :rtype: str
        """
        return self._CertificationType

    @CertificationType.setter
    def CertificationType(self, CertificationType):
        self._CertificationType = CertificationType

    @property
    def ServerCertificates(self):
        r"""<p>服务器证书。</p>
        :rtype: list of str
        """
        return self._ServerCertificates

    @ServerCertificates.setter
    def ServerCertificates(self, ServerCertificates):
        self._ServerCertificates = ServerCertificates

    @property
    def ClientCaCertificates(self):
        r"""<p>客户端证书。</p>
        :rtype: list of str
        """
        return self._ClientCaCertificates

    @ClientCaCertificates.setter
    def ClientCaCertificates(self, ClientCaCertificates):
        self._ClientCaCertificates = ClientCaCertificates

    @property
    def CipherPolicyId(self):
        r"""<p>TLS密码套件包。</p>
        :rtype: str
        """
        return self._CipherPolicyId

    @CipherPolicyId.setter
    def CipherPolicyId(self, CipherPolicyId):
        self._CipherPolicyId = CipherPolicyId

    @property
    def HttpVersion(self):
        r"""<p>HTTP版本。</p>
        :rtype: str
        """
        return self._HttpVersion

    @HttpVersion.setter
    def HttpVersion(self, HttpVersion):
        self._HttpVersion = HttpVersion

    @property
    def RequestTimeout(self):
        r"""<p>请求超时时间。</p>
        :rtype: int
        """
        return self._RequestTimeout

    @RequestTimeout.setter
    def RequestTimeout(self, RequestTimeout):
        self._RequestTimeout = RequestTimeout

    @property
    def CreateTime(self):
        r"""<p>创建时间。</p>
        :rtype: str
        """
        return self._CreateTime

    @CreateTime.setter
    def CreateTime(self, CreateTime):
        self._CreateTime = CreateTime

    @property
    def ListenerType(self):
        r"""<p>监听路由类型。</p>
        :rtype: str
        """
        return self._ListenerType

    @ListenerType.setter
    def ListenerType(self, ListenerType):
        self._ListenerType = ListenerType

    @property
    def Status(self):
        r"""<p>监听器状态。</p><p>枚举值：</p><ul><li>ACTIVE： 可用。</li><li>CREATING： 创建中。</li><li>DELETING： 删除中。</li><li>CONFIGURING： 修改配置中。</li></ul>
        :rtype: str
        """
        return self._Status

    @Status.setter
    def Status(self, Status):
        self._Status = Status

    @property
    def EndpointGroupCounts(self):
        r"""<p>所属监听器终端节点组个数。</p>
        :rtype: int
        """
        return self._EndpointGroupCounts

    @EndpointGroupCounts.setter
    def EndpointGroupCounts(self, EndpointGroupCounts):
        self._EndpointGroupCounts = EndpointGroupCounts

    @property
    def GetRealIpType(self):
        r"""<p>四层获取源IP方式。</p>
        :rtype: str
        """
        return self._GetRealIpType

    @GetRealIpType.setter
    def GetRealIpType(self, GetRealIpType):
        self._GetRealIpType = GetRealIpType

    @property
    def IdleTimeout(self):
        r"""<p>连接超时时间。</p>
        :rtype: int
        """
        return self._IdleTimeout

    @IdleTimeout.setter
    def IdleTimeout(self, IdleTimeout):
        self._IdleTimeout = IdleTimeout


    def _deserialize(self, params):
        self._GlobalAcceleratorId = params.get("GlobalAcceleratorId")
        self._ListenerId = params.get("ListenerId")
        self._Name = params.get("Name")
        self._Description = params.get("Description")
        self._Protocol = params.get("Protocol")
        if params.get("PortRanges") is not None:
            self._PortRanges = PortRanges()
            self._PortRanges._deserialize(params.get("PortRanges"))
        self._XForwardedForRealIp = params.get("XForwardedForRealIp")
        self._ClientAffinity = params.get("ClientAffinity")
        self._ClientAffinityTime = params.get("ClientAffinityTime")
        self._CertificationType = params.get("CertificationType")
        self._ServerCertificates = params.get("ServerCertificates")
        self._ClientCaCertificates = params.get("ClientCaCertificates")
        self._CipherPolicyId = params.get("CipherPolicyId")
        self._HttpVersion = params.get("HttpVersion")
        self._RequestTimeout = params.get("RequestTimeout")
        self._CreateTime = params.get("CreateTime")
        self._ListenerType = params.get("ListenerType")
        self._Status = params.get("Status")
        self._EndpointGroupCounts = params.get("EndpointGroupCounts")
        self._GetRealIpType = params.get("GetRealIpType")
        self._IdleTimeout = params.get("IdleTimeout")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ModifyAccelerateAreasInfo(AbstractModel):
    r"""修改加速地域信息

    """

    def __init__(self):
        r"""
        :param _AccelerateRegion: <p>加速地域</p>
        :type AccelerateRegion: str
        :param _Bandwidth: <p>带宽</p><p>单位：Mbps</p>
        :type Bandwidth: int
        :param _IspType: <p>公网质量类型</p><p>枚举值：</p><ul><li>BGP： BGP</li><li>QUALITY_BGP： 精品BGP</li><li>STATIC_IP： 三网</li></ul>
        :type IspType: str
        :param _IpVersion: <p>IP 地址协议</p><p>枚举值：</p><ul><li>IPv4： IPv4</li></ul>
        :type IpVersion: str
        """
        self._AccelerateRegion = None
        self._Bandwidth = None
        self._IspType = None
        self._IpVersion = None

    @property
    def AccelerateRegion(self):
        r"""<p>加速地域</p>
        :rtype: str
        """
        return self._AccelerateRegion

    @AccelerateRegion.setter
    def AccelerateRegion(self, AccelerateRegion):
        self._AccelerateRegion = AccelerateRegion

    @property
    def Bandwidth(self):
        r"""<p>带宽</p><p>单位：Mbps</p>
        :rtype: int
        """
        return self._Bandwidth

    @Bandwidth.setter
    def Bandwidth(self, Bandwidth):
        self._Bandwidth = Bandwidth

    @property
    def IspType(self):
        r"""<p>公网质量类型</p><p>枚举值：</p><ul><li>BGP： BGP</li><li>QUALITY_BGP： 精品BGP</li><li>STATIC_IP： 三网</li></ul>
        :rtype: str
        """
        return self._IspType

    @IspType.setter
    def IspType(self, IspType):
        self._IspType = IspType

    @property
    def IpVersion(self):
        r"""<p>IP 地址协议</p><p>枚举值：</p><ul><li>IPv4： IPv4</li></ul>
        :rtype: str
        """
        return self._IpVersion

    @IpVersion.setter
    def IpVersion(self, IpVersion):
        self._IpVersion = IpVersion


    def _deserialize(self, params):
        self._AccelerateRegion = params.get("AccelerateRegion")
        self._Bandwidth = params.get("Bandwidth")
        self._IspType = params.get("IspType")
        self._IpVersion = params.get("IpVersion")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ModifyAccelerateAreasRequest(AbstractModel):
    r"""ModifyAccelerateAreas请求参数结构体

    """

    def __init__(self):
        r"""
        :param _GlobalAcceleratorId: <p>全球加速实例ID。</p>
        :type GlobalAcceleratorId: str
        :param _AcceleratorAreas: <p>加速地域信息。</p><p>入参限制：数组长度不能超过10。</p>
        :type AcceleratorAreas: list of ModifyAccelerateAreasInfo
        """
        self._GlobalAcceleratorId = None
        self._AcceleratorAreas = None

    @property
    def GlobalAcceleratorId(self):
        r"""<p>全球加速实例ID。</p>
        :rtype: str
        """
        return self._GlobalAcceleratorId

    @GlobalAcceleratorId.setter
    def GlobalAcceleratorId(self, GlobalAcceleratorId):
        self._GlobalAcceleratorId = GlobalAcceleratorId

    @property
    def AcceleratorAreas(self):
        r"""<p>加速地域信息。</p><p>入参限制：数组长度不能超过10。</p>
        :rtype: list of ModifyAccelerateAreasInfo
        """
        return self._AcceleratorAreas

    @AcceleratorAreas.setter
    def AcceleratorAreas(self, AcceleratorAreas):
        self._AcceleratorAreas = AcceleratorAreas


    def _deserialize(self, params):
        self._GlobalAcceleratorId = params.get("GlobalAcceleratorId")
        if params.get("AcceleratorAreas") is not None:
            self._AcceleratorAreas = []
            for item in params.get("AcceleratorAreas"):
                obj = ModifyAccelerateAreasInfo()
                obj._deserialize(item)
                self._AcceleratorAreas.append(obj)
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ModifyAccelerateAreasResponse(AbstractModel):
    r"""ModifyAccelerateAreas返回参数结构体

    """

    def __init__(self):
        r"""
        :param _TaskId: <p>异步任务ID。</p>
        :type TaskId: str
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._TaskId = None
        self._RequestId = None

    @property
    def TaskId(self):
        r"""<p>异步任务ID。</p>
        :rtype: str
        """
        return self._TaskId

    @TaskId.setter
    def TaskId(self, TaskId):
        self._TaskId = TaskId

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
        self._RequestId = params.get("RequestId")


class ModifyAccessLogStatusRequest(AbstractModel):
    r"""ModifyAccessLogStatus请求参数结构体

    """

    def __init__(self):
        r"""
        :param _LogPushTaskId: <p>日志唯一Id</p>
        :type LogPushTaskId: str
        :param _Status: <p>状态（启动START， 停止STOP）</p><p>枚举值：</p><ul><li>START： 启动</li><li>STOP： 停止</li></ul>
        :type Status: str
        :param _GlobalAcceleratorId: <p>全球加速实例ID。</p>
        :type GlobalAcceleratorId: str
        """
        self._LogPushTaskId = None
        self._Status = None
        self._GlobalAcceleratorId = None

    @property
    def LogPushTaskId(self):
        r"""<p>日志唯一Id</p>
        :rtype: str
        """
        return self._LogPushTaskId

    @LogPushTaskId.setter
    def LogPushTaskId(self, LogPushTaskId):
        self._LogPushTaskId = LogPushTaskId

    @property
    def Status(self):
        r"""<p>状态（启动START， 停止STOP）</p><p>枚举值：</p><ul><li>START： 启动</li><li>STOP： 停止</li></ul>
        :rtype: str
        """
        return self._Status

    @Status.setter
    def Status(self, Status):
        self._Status = Status

    @property
    def GlobalAcceleratorId(self):
        r"""<p>全球加速实例ID。</p>
        :rtype: str
        """
        return self._GlobalAcceleratorId

    @GlobalAcceleratorId.setter
    def GlobalAcceleratorId(self, GlobalAcceleratorId):
        self._GlobalAcceleratorId = GlobalAcceleratorId


    def _deserialize(self, params):
        self._LogPushTaskId = params.get("LogPushTaskId")
        self._Status = params.get("Status")
        self._GlobalAcceleratorId = params.get("GlobalAcceleratorId")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ModifyAccessLogStatusResponse(AbstractModel):
    r"""ModifyAccessLogStatus返回参数结构体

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


class ModifyEndpointGroupRequest(AbstractModel):
    r"""ModifyEndpointGroup请求参数结构体

    """

    def __init__(self):
        r"""
        :param _GlobalAcceleratorId: <p>全球加速实例ID。</p>
        :type GlobalAcceleratorId: str
        :param _ListenerId: <p>监听器ID。</p>
        :type ListenerId: str
        :param _EndpointGroupId: <p>终端节点组ID。</p>
        :type EndpointGroupId: str
        :param _EndpointConfigurations: <p>终端节点配置。</p>
        :type EndpointConfigurations: list of EndpointConfigurations
        :param _Name: <p>名称。</p><p>参数格式：以字母或中文开头，长度 2–128 个字符，支持字母、数字、中文、. - _</p>
        :type Name: str
        :param _Description: <p>描述信息。</p><p>入参限制：最大长度不能超过100个字节。</p>
        :type Description: str
        :param _EnableHealthCheck: <p>是否开启健康检查。</p>
        :type EnableHealthCheck: bool
        :param _ConnectTimeout: <p>响应超时时间。</p><p>取值范围：[1, 100]</p><p>当开启健康检查时候，此参数必传。</p>
        :type ConnectTimeout: int
        :param _HealthCheckInterval: <p>健康检查间隔。</p><p>取值范围：[5, 300]</p><p>当开启健康检查时，此参数必传。</p>
        :type HealthCheckInterval: int
        :param _UnhealthyThreshold: <p>不健康阀值。</p><p>取值范围：[1, 10]</p><p>当开启健康检查时，此字段必传。</p>
        :type UnhealthyThreshold: int
        :param _HealthyThreshold: <p>健康阀值。</p><p>取值范围：[1, 10]</p><p>当开启健康检查时，此字段必传。</p>
        :type HealthyThreshold: int
        :param _CheckType: <p>检查协议。</p><p>入参限制：支持填写：&#39;TCP&#39;, &#39;HTTP&#39;, &#39;PING&#39;, &#39;CUSTOM&#39;,&#39;HTTPS&#39;。</p><p>1、当监听器是TCP时，可以选CUSTOM+TCP。2、当监听器是UDP时，可以选PING+CUSTOM。3、当监听器是HTTP或HTTPS时，可以选HTTP。4、当监听器是HTTS时，可以选HTTPS。</p>
        :type CheckType: str
        :param _CheckPort: <p>检查端口。</p><p>取值范围：[1, 65535]</p><p>当CheckType是CUSTOM时，此字段必传。</p>
        :type CheckPort: int
        :param _ContextType: <p>检查内容。</p><p>入参限制：仅支持TEXT。</p><p>当CheckType是CUSTOM时，此字段必传。</p>
        :type ContextType: str
        :param _CheckSendContext: <p>检查请求。</p><p>入参限制：长度范围在1-500。</p><p>当CheckType是CUSTOM时，此字段必传。</p>
        :type CheckSendContext: str
        :param _CheckRecvContext: <p>检查返回结果。</p><p>入参限制：长度范围在1-500。</p><p>当CheckType是CUSTOM时，此字段必传。</p>
        :type CheckRecvContext: str
        :param _CheckDomain: <p>检查域名。</p><p>入参限制：长度范围在3-80。</p><p>当CheckType是HTTP时，此字段必传。</p>
        :type CheckDomain: str
        :param _CheckPath: <p>检查URL。</p><p>入参限制：长度范围在3-80。</p><p>当CheckType是HTTP时，此字段必传。</p>
        :type CheckPath: str
        :param _CheckMethod: <p>请求方式。</p><p>入参限制：支持填写 &#39;GET&#39;, &#39;HEAD&#39;。</p><p>当CheckType是HTTP时，此字段必传。</p>
        :type CheckMethod: str
        :param _StatusMask: <p>状态检测码。</p><p>入参限制：支持选择&#39;http_2xx&#39;, &#39;http_3xx&#39;, &#39;http_4xx&#39;, &#39;http_5xx&#39;。</p><p>当CheckType是HTTP时，此字段必传。</p>
        :type StatusMask: list of str
        :param _ForwardProtocol: <p>回源协议。</p><p>入参限制：支持选择：&#39;HTTP&#39;, &#39;HTTPS&#39;。</p><p>当监听器协议是HTTP时只能配置HTTP，是HTTPS时能配HTTP或HTTPS。</p>
        :type ForwardProtocol: str
        :param _PortOverrides: <p>端口映射。</p><p>当监听器协议是HTTP或HTTPS支持配置一对。当监听器协议是UDP或TCP支持配置最多30对。</p>
        :type PortOverrides: list of PortOverride
        :param _CipherPolicyId: <p>HPPTS加密算法套件</p><p>入参限制：支持选择&#39;tls_policy_1.0-2&#39;, &#39;tls_policy_1.1-2&#39;, &#39;tls_policy_1.2&#39;, &#39;tls_policy_1.2_strict&#39;, &#39;tls_policy_1.2_strict-1.3&#39;。</p><p>当监听器协议是HTTPS时，才支持修改此参数。</p>
        :type CipherPolicyId: str
        :param _HttpVersion: <p>仅HTTPS回源协议支持选择[&#39;HTTP/1.1&#39;, &#39;HTTP/2&#39;]</p><p>枚举值：</p><ul><li>HTTP/1.1： 版本HTTP/1.1</li><li>HTTP/2： 版本HTTP/2</li></ul>
        :type HttpVersion: str
        """
        self._GlobalAcceleratorId = None
        self._ListenerId = None
        self._EndpointGroupId = None
        self._EndpointConfigurations = None
        self._Name = None
        self._Description = None
        self._EnableHealthCheck = None
        self._ConnectTimeout = None
        self._HealthCheckInterval = None
        self._UnhealthyThreshold = None
        self._HealthyThreshold = None
        self._CheckType = None
        self._CheckPort = None
        self._ContextType = None
        self._CheckSendContext = None
        self._CheckRecvContext = None
        self._CheckDomain = None
        self._CheckPath = None
        self._CheckMethod = None
        self._StatusMask = None
        self._ForwardProtocol = None
        self._PortOverrides = None
        self._CipherPolicyId = None
        self._HttpVersion = None

    @property
    def GlobalAcceleratorId(self):
        r"""<p>全球加速实例ID。</p>
        :rtype: str
        """
        return self._GlobalAcceleratorId

    @GlobalAcceleratorId.setter
    def GlobalAcceleratorId(self, GlobalAcceleratorId):
        self._GlobalAcceleratorId = GlobalAcceleratorId

    @property
    def ListenerId(self):
        r"""<p>监听器ID。</p>
        :rtype: str
        """
        return self._ListenerId

    @ListenerId.setter
    def ListenerId(self, ListenerId):
        self._ListenerId = ListenerId

    @property
    def EndpointGroupId(self):
        r"""<p>终端节点组ID。</p>
        :rtype: str
        """
        return self._EndpointGroupId

    @EndpointGroupId.setter
    def EndpointGroupId(self, EndpointGroupId):
        self._EndpointGroupId = EndpointGroupId

    @property
    def EndpointConfigurations(self):
        r"""<p>终端节点配置。</p>
        :rtype: list of EndpointConfigurations
        """
        return self._EndpointConfigurations

    @EndpointConfigurations.setter
    def EndpointConfigurations(self, EndpointConfigurations):
        self._EndpointConfigurations = EndpointConfigurations

    @property
    def Name(self):
        r"""<p>名称。</p><p>参数格式：以字母或中文开头，长度 2–128 个字符，支持字母、数字、中文、. - _</p>
        :rtype: str
        """
        return self._Name

    @Name.setter
    def Name(self, Name):
        self._Name = Name

    @property
    def Description(self):
        r"""<p>描述信息。</p><p>入参限制：最大长度不能超过100个字节。</p>
        :rtype: str
        """
        return self._Description

    @Description.setter
    def Description(self, Description):
        self._Description = Description

    @property
    def EnableHealthCheck(self):
        r"""<p>是否开启健康检查。</p>
        :rtype: bool
        """
        return self._EnableHealthCheck

    @EnableHealthCheck.setter
    def EnableHealthCheck(self, EnableHealthCheck):
        self._EnableHealthCheck = EnableHealthCheck

    @property
    def ConnectTimeout(self):
        r"""<p>响应超时时间。</p><p>取值范围：[1, 100]</p><p>当开启健康检查时候，此参数必传。</p>
        :rtype: int
        """
        return self._ConnectTimeout

    @ConnectTimeout.setter
    def ConnectTimeout(self, ConnectTimeout):
        self._ConnectTimeout = ConnectTimeout

    @property
    def HealthCheckInterval(self):
        r"""<p>健康检查间隔。</p><p>取值范围：[5, 300]</p><p>当开启健康检查时，此参数必传。</p>
        :rtype: int
        """
        return self._HealthCheckInterval

    @HealthCheckInterval.setter
    def HealthCheckInterval(self, HealthCheckInterval):
        self._HealthCheckInterval = HealthCheckInterval

    @property
    def UnhealthyThreshold(self):
        r"""<p>不健康阀值。</p><p>取值范围：[1, 10]</p><p>当开启健康检查时，此字段必传。</p>
        :rtype: int
        """
        return self._UnhealthyThreshold

    @UnhealthyThreshold.setter
    def UnhealthyThreshold(self, UnhealthyThreshold):
        self._UnhealthyThreshold = UnhealthyThreshold

    @property
    def HealthyThreshold(self):
        r"""<p>健康阀值。</p><p>取值范围：[1, 10]</p><p>当开启健康检查时，此字段必传。</p>
        :rtype: int
        """
        return self._HealthyThreshold

    @HealthyThreshold.setter
    def HealthyThreshold(self, HealthyThreshold):
        self._HealthyThreshold = HealthyThreshold

    @property
    def CheckType(self):
        r"""<p>检查协议。</p><p>入参限制：支持填写：&#39;TCP&#39;, &#39;HTTP&#39;, &#39;PING&#39;, &#39;CUSTOM&#39;,&#39;HTTPS&#39;。</p><p>1、当监听器是TCP时，可以选CUSTOM+TCP。2、当监听器是UDP时，可以选PING+CUSTOM。3、当监听器是HTTP或HTTPS时，可以选HTTP。4、当监听器是HTTS时，可以选HTTPS。</p>
        :rtype: str
        """
        return self._CheckType

    @CheckType.setter
    def CheckType(self, CheckType):
        self._CheckType = CheckType

    @property
    def CheckPort(self):
        r"""<p>检查端口。</p><p>取值范围：[1, 65535]</p><p>当CheckType是CUSTOM时，此字段必传。</p>
        :rtype: int
        """
        return self._CheckPort

    @CheckPort.setter
    def CheckPort(self, CheckPort):
        self._CheckPort = CheckPort

    @property
    def ContextType(self):
        r"""<p>检查内容。</p><p>入参限制：仅支持TEXT。</p><p>当CheckType是CUSTOM时，此字段必传。</p>
        :rtype: str
        """
        return self._ContextType

    @ContextType.setter
    def ContextType(self, ContextType):
        self._ContextType = ContextType

    @property
    def CheckSendContext(self):
        r"""<p>检查请求。</p><p>入参限制：长度范围在1-500。</p><p>当CheckType是CUSTOM时，此字段必传。</p>
        :rtype: str
        """
        return self._CheckSendContext

    @CheckSendContext.setter
    def CheckSendContext(self, CheckSendContext):
        self._CheckSendContext = CheckSendContext

    @property
    def CheckRecvContext(self):
        r"""<p>检查返回结果。</p><p>入参限制：长度范围在1-500。</p><p>当CheckType是CUSTOM时，此字段必传。</p>
        :rtype: str
        """
        return self._CheckRecvContext

    @CheckRecvContext.setter
    def CheckRecvContext(self, CheckRecvContext):
        self._CheckRecvContext = CheckRecvContext

    @property
    def CheckDomain(self):
        r"""<p>检查域名。</p><p>入参限制：长度范围在3-80。</p><p>当CheckType是HTTP时，此字段必传。</p>
        :rtype: str
        """
        return self._CheckDomain

    @CheckDomain.setter
    def CheckDomain(self, CheckDomain):
        self._CheckDomain = CheckDomain

    @property
    def CheckPath(self):
        r"""<p>检查URL。</p><p>入参限制：长度范围在3-80。</p><p>当CheckType是HTTP时，此字段必传。</p>
        :rtype: str
        """
        return self._CheckPath

    @CheckPath.setter
    def CheckPath(self, CheckPath):
        self._CheckPath = CheckPath

    @property
    def CheckMethod(self):
        r"""<p>请求方式。</p><p>入参限制：支持填写 &#39;GET&#39;, &#39;HEAD&#39;。</p><p>当CheckType是HTTP时，此字段必传。</p>
        :rtype: str
        """
        return self._CheckMethod

    @CheckMethod.setter
    def CheckMethod(self, CheckMethod):
        self._CheckMethod = CheckMethod

    @property
    def StatusMask(self):
        r"""<p>状态检测码。</p><p>入参限制：支持选择&#39;http_2xx&#39;, &#39;http_3xx&#39;, &#39;http_4xx&#39;, &#39;http_5xx&#39;。</p><p>当CheckType是HTTP时，此字段必传。</p>
        :rtype: list of str
        """
        return self._StatusMask

    @StatusMask.setter
    def StatusMask(self, StatusMask):
        self._StatusMask = StatusMask

    @property
    def ForwardProtocol(self):
        r"""<p>回源协议。</p><p>入参限制：支持选择：&#39;HTTP&#39;, &#39;HTTPS&#39;。</p><p>当监听器协议是HTTP时只能配置HTTP，是HTTPS时能配HTTP或HTTPS。</p>
        :rtype: str
        """
        return self._ForwardProtocol

    @ForwardProtocol.setter
    def ForwardProtocol(self, ForwardProtocol):
        self._ForwardProtocol = ForwardProtocol

    @property
    def PortOverrides(self):
        r"""<p>端口映射。</p><p>当监听器协议是HTTP或HTTPS支持配置一对。当监听器协议是UDP或TCP支持配置最多30对。</p>
        :rtype: list of PortOverride
        """
        return self._PortOverrides

    @PortOverrides.setter
    def PortOverrides(self, PortOverrides):
        self._PortOverrides = PortOverrides

    @property
    def CipherPolicyId(self):
        r"""<p>HPPTS加密算法套件</p><p>入参限制：支持选择&#39;tls_policy_1.0-2&#39;, &#39;tls_policy_1.1-2&#39;, &#39;tls_policy_1.2&#39;, &#39;tls_policy_1.2_strict&#39;, &#39;tls_policy_1.2_strict-1.3&#39;。</p><p>当监听器协议是HTTPS时，才支持修改此参数。</p>
        :rtype: str
        """
        return self._CipherPolicyId

    @CipherPolicyId.setter
    def CipherPolicyId(self, CipherPolicyId):
        self._CipherPolicyId = CipherPolicyId

    @property
    def HttpVersion(self):
        r"""<p>仅HTTPS回源协议支持选择[&#39;HTTP/1.1&#39;, &#39;HTTP/2&#39;]</p><p>枚举值：</p><ul><li>HTTP/1.1： 版本HTTP/1.1</li><li>HTTP/2： 版本HTTP/2</li></ul>
        :rtype: str
        """
        return self._HttpVersion

    @HttpVersion.setter
    def HttpVersion(self, HttpVersion):
        self._HttpVersion = HttpVersion


    def _deserialize(self, params):
        self._GlobalAcceleratorId = params.get("GlobalAcceleratorId")
        self._ListenerId = params.get("ListenerId")
        self._EndpointGroupId = params.get("EndpointGroupId")
        if params.get("EndpointConfigurations") is not None:
            self._EndpointConfigurations = []
            for item in params.get("EndpointConfigurations"):
                obj = EndpointConfigurations()
                obj._deserialize(item)
                self._EndpointConfigurations.append(obj)
        self._Name = params.get("Name")
        self._Description = params.get("Description")
        self._EnableHealthCheck = params.get("EnableHealthCheck")
        self._ConnectTimeout = params.get("ConnectTimeout")
        self._HealthCheckInterval = params.get("HealthCheckInterval")
        self._UnhealthyThreshold = params.get("UnhealthyThreshold")
        self._HealthyThreshold = params.get("HealthyThreshold")
        self._CheckType = params.get("CheckType")
        self._CheckPort = params.get("CheckPort")
        self._ContextType = params.get("ContextType")
        self._CheckSendContext = params.get("CheckSendContext")
        self._CheckRecvContext = params.get("CheckRecvContext")
        self._CheckDomain = params.get("CheckDomain")
        self._CheckPath = params.get("CheckPath")
        self._CheckMethod = params.get("CheckMethod")
        self._StatusMask = params.get("StatusMask")
        self._ForwardProtocol = params.get("ForwardProtocol")
        if params.get("PortOverrides") is not None:
            self._PortOverrides = []
            for item in params.get("PortOverrides"):
                obj = PortOverride()
                obj._deserialize(item)
                self._PortOverrides.append(obj)
        self._CipherPolicyId = params.get("CipherPolicyId")
        self._HttpVersion = params.get("HttpVersion")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ModifyEndpointGroupResponse(AbstractModel):
    r"""ModifyEndpointGroup返回参数结构体

    """

    def __init__(self):
        r"""
        :param _TaskId: <p>任务ID。</p>
        :type TaskId: str
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._TaskId = None
        self._RequestId = None

    @property
    def TaskId(self):
        r"""<p>任务ID。</p>
        :rtype: str
        """
        return self._TaskId

    @TaskId.setter
    def TaskId(self, TaskId):
        self._TaskId = TaskId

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
        self._RequestId = params.get("RequestId")


class ModifyForwardingPolicyRequest(AbstractModel):
    r"""ModifyForwardingPolicy请求参数结构体

    """

    def __init__(self):
        r"""
        :param _GlobalAcceleratorId: <p>全球加速实例ID。</p>
        :type GlobalAcceleratorId: str
        :param _ListenerId: <p>监听器ID。</p>
        :type ListenerId: str
        :param _ForwardingPolicyId: <p>策略ID。</p>
        :type ForwardingPolicyId: str
        :param _Host: <p>域名。</p><p>参数格式：必须满足正则表达式：^(?:*.)?(<a href="?:[a-zA-Z0-9-]{0,61}[a-zA-Z0-9]">a-zA-Z0-9</a>?.)+[a-zA-Z]{2,}$</p><p>入参限制：长度范围在1-128</p>
        :type Host: str
        """
        self._GlobalAcceleratorId = None
        self._ListenerId = None
        self._ForwardingPolicyId = None
        self._Host = None

    @property
    def GlobalAcceleratorId(self):
        r"""<p>全球加速实例ID。</p>
        :rtype: str
        """
        return self._GlobalAcceleratorId

    @GlobalAcceleratorId.setter
    def GlobalAcceleratorId(self, GlobalAcceleratorId):
        self._GlobalAcceleratorId = GlobalAcceleratorId

    @property
    def ListenerId(self):
        r"""<p>监听器ID。</p>
        :rtype: str
        """
        return self._ListenerId

    @ListenerId.setter
    def ListenerId(self, ListenerId):
        self._ListenerId = ListenerId

    @property
    def ForwardingPolicyId(self):
        r"""<p>策略ID。</p>
        :rtype: str
        """
        return self._ForwardingPolicyId

    @ForwardingPolicyId.setter
    def ForwardingPolicyId(self, ForwardingPolicyId):
        self._ForwardingPolicyId = ForwardingPolicyId

    @property
    def Host(self):
        r"""<p>域名。</p><p>参数格式：必须满足正则表达式：^(?:*.)?(<a href="?:[a-zA-Z0-9-]{0,61}[a-zA-Z0-9]">a-zA-Z0-9</a>?.)+[a-zA-Z]{2,}$</p><p>入参限制：长度范围在1-128</p>
        :rtype: str
        """
        return self._Host

    @Host.setter
    def Host(self, Host):
        self._Host = Host


    def _deserialize(self, params):
        self._GlobalAcceleratorId = params.get("GlobalAcceleratorId")
        self._ListenerId = params.get("ListenerId")
        self._ForwardingPolicyId = params.get("ForwardingPolicyId")
        self._Host = params.get("Host")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ModifyForwardingPolicyResponse(AbstractModel):
    r"""ModifyForwardingPolicy返回参数结构体

    """

    def __init__(self):
        r"""
        :param _TaskId: <p>异步任务ID。</p>
        :type TaskId: str
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._TaskId = None
        self._RequestId = None

    @property
    def TaskId(self):
        r"""<p>异步任务ID。</p>
        :rtype: str
        """
        return self._TaskId

    @TaskId.setter
    def TaskId(self, TaskId):
        self._TaskId = TaskId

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
        self._RequestId = params.get("RequestId")


class ModifyForwardingRuleRequest(AbstractModel):
    r"""ModifyForwardingRule请求参数结构体

    """

    def __init__(self):
        r"""
        :param _GlobalAcceleratorId: <p>全球加速实例ID。</p>
        :type GlobalAcceleratorId: str
        :param _ListenerId: <p>监听器ID。</p>
        :type ListenerId: str
        :param _ForwardingPolicyId: <p>策略ID。</p>
        :type ForwardingPolicyId: str
        :param _ForwardingRuleId: <p>七层转发规则ID。</p>
        :type ForwardingRuleId: str
        :param _RuleConditions: <p>七层转发规则条件信息。</p><p>入参限制：数组长度不能超过1。</p>
        :type RuleConditions: list of RuleCondition
        :param _RuleActions: <p>七层转发规则行为信息。</p><p>入参限制：数组长度不能超过1。</p>
        :type RuleActions: list of RuleAction
        :param _OriginHeaders: <p>回源Header信息。</p><p>入参限制：数组长度在1-5。</p>
        :type OriginHeaders: list of OriginHeader
        :param _EnableOriginSni: <p>是否开启回源sni。</p>
        :type EnableOriginSni: bool
        :param _OriginSni: <p>回源sni。</p><p>入参限制：长度不能超过80。</p><p>当开启回源sni时，此字段必传。</p>
        :type OriginSni: str
        :param _OriginHost: <p>回源host。</p><p>入参限制：长度不能超过80。</p><p>当开启回源sni时，此字段必传。</p>
        :type OriginHost: str
        :param _ResponseHeaders: <p>源站响应头</p><p>入参限制：数组长度不能超过5。</p>
        :type ResponseHeaders: list of ResponseHeaders
        :param _HideResponseHeaders: <p>删除源站响应头</p><p>入参限制：数组长度不能超过5。</p>
        :type HideResponseHeaders: list of HideResponseHeaders
        """
        self._GlobalAcceleratorId = None
        self._ListenerId = None
        self._ForwardingPolicyId = None
        self._ForwardingRuleId = None
        self._RuleConditions = None
        self._RuleActions = None
        self._OriginHeaders = None
        self._EnableOriginSni = None
        self._OriginSni = None
        self._OriginHost = None
        self._ResponseHeaders = None
        self._HideResponseHeaders = None

    @property
    def GlobalAcceleratorId(self):
        r"""<p>全球加速实例ID。</p>
        :rtype: str
        """
        return self._GlobalAcceleratorId

    @GlobalAcceleratorId.setter
    def GlobalAcceleratorId(self, GlobalAcceleratorId):
        self._GlobalAcceleratorId = GlobalAcceleratorId

    @property
    def ListenerId(self):
        r"""<p>监听器ID。</p>
        :rtype: str
        """
        return self._ListenerId

    @ListenerId.setter
    def ListenerId(self, ListenerId):
        self._ListenerId = ListenerId

    @property
    def ForwardingPolicyId(self):
        r"""<p>策略ID。</p>
        :rtype: str
        """
        return self._ForwardingPolicyId

    @ForwardingPolicyId.setter
    def ForwardingPolicyId(self, ForwardingPolicyId):
        self._ForwardingPolicyId = ForwardingPolicyId

    @property
    def ForwardingRuleId(self):
        r"""<p>七层转发规则ID。</p>
        :rtype: str
        """
        return self._ForwardingRuleId

    @ForwardingRuleId.setter
    def ForwardingRuleId(self, ForwardingRuleId):
        self._ForwardingRuleId = ForwardingRuleId

    @property
    def RuleConditions(self):
        r"""<p>七层转发规则条件信息。</p><p>入参限制：数组长度不能超过1。</p>
        :rtype: list of RuleCondition
        """
        return self._RuleConditions

    @RuleConditions.setter
    def RuleConditions(self, RuleConditions):
        self._RuleConditions = RuleConditions

    @property
    def RuleActions(self):
        r"""<p>七层转发规则行为信息。</p><p>入参限制：数组长度不能超过1。</p>
        :rtype: list of RuleAction
        """
        return self._RuleActions

    @RuleActions.setter
    def RuleActions(self, RuleActions):
        self._RuleActions = RuleActions

    @property
    def OriginHeaders(self):
        r"""<p>回源Header信息。</p><p>入参限制：数组长度在1-5。</p>
        :rtype: list of OriginHeader
        """
        return self._OriginHeaders

    @OriginHeaders.setter
    def OriginHeaders(self, OriginHeaders):
        self._OriginHeaders = OriginHeaders

    @property
    def EnableOriginSni(self):
        r"""<p>是否开启回源sni。</p>
        :rtype: bool
        """
        return self._EnableOriginSni

    @EnableOriginSni.setter
    def EnableOriginSni(self, EnableOriginSni):
        self._EnableOriginSni = EnableOriginSni

    @property
    def OriginSni(self):
        r"""<p>回源sni。</p><p>入参限制：长度不能超过80。</p><p>当开启回源sni时，此字段必传。</p>
        :rtype: str
        """
        return self._OriginSni

    @OriginSni.setter
    def OriginSni(self, OriginSni):
        self._OriginSni = OriginSni

    @property
    def OriginHost(self):
        r"""<p>回源host。</p><p>入参限制：长度不能超过80。</p><p>当开启回源sni时，此字段必传。</p>
        :rtype: str
        """
        return self._OriginHost

    @OriginHost.setter
    def OriginHost(self, OriginHost):
        self._OriginHost = OriginHost

    @property
    def ResponseHeaders(self):
        r"""<p>源站响应头</p><p>入参限制：数组长度不能超过5。</p>
        :rtype: list of ResponseHeaders
        """
        return self._ResponseHeaders

    @ResponseHeaders.setter
    def ResponseHeaders(self, ResponseHeaders):
        self._ResponseHeaders = ResponseHeaders

    @property
    def HideResponseHeaders(self):
        r"""<p>删除源站响应头</p><p>入参限制：数组长度不能超过5。</p>
        :rtype: list of HideResponseHeaders
        """
        return self._HideResponseHeaders

    @HideResponseHeaders.setter
    def HideResponseHeaders(self, HideResponseHeaders):
        self._HideResponseHeaders = HideResponseHeaders


    def _deserialize(self, params):
        self._GlobalAcceleratorId = params.get("GlobalAcceleratorId")
        self._ListenerId = params.get("ListenerId")
        self._ForwardingPolicyId = params.get("ForwardingPolicyId")
        self._ForwardingRuleId = params.get("ForwardingRuleId")
        if params.get("RuleConditions") is not None:
            self._RuleConditions = []
            for item in params.get("RuleConditions"):
                obj = RuleCondition()
                obj._deserialize(item)
                self._RuleConditions.append(obj)
        if params.get("RuleActions") is not None:
            self._RuleActions = []
            for item in params.get("RuleActions"):
                obj = RuleAction()
                obj._deserialize(item)
                self._RuleActions.append(obj)
        if params.get("OriginHeaders") is not None:
            self._OriginHeaders = []
            for item in params.get("OriginHeaders"):
                obj = OriginHeader()
                obj._deserialize(item)
                self._OriginHeaders.append(obj)
        self._EnableOriginSni = params.get("EnableOriginSni")
        self._OriginSni = params.get("OriginSni")
        self._OriginHost = params.get("OriginHost")
        if params.get("ResponseHeaders") is not None:
            self._ResponseHeaders = []
            for item in params.get("ResponseHeaders"):
                obj = ResponseHeaders()
                obj._deserialize(item)
                self._ResponseHeaders.append(obj)
        if params.get("HideResponseHeaders") is not None:
            self._HideResponseHeaders = []
            for item in params.get("HideResponseHeaders"):
                obj = HideResponseHeaders()
                obj._deserialize(item)
                self._HideResponseHeaders.append(obj)
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ModifyForwardingRuleResponse(AbstractModel):
    r"""ModifyForwardingRule返回参数结构体

    """

    def __init__(self):
        r"""
        :param _TaskId: <p>异步任务ID。</p>
        :type TaskId: str
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._TaskId = None
        self._RequestId = None

    @property
    def TaskId(self):
        r"""<p>异步任务ID。</p>
        :rtype: str
        """
        return self._TaskId

    @TaskId.setter
    def TaskId(self, TaskId):
        self._TaskId = TaskId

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
        self._RequestId = params.get("RequestId")


class ModifyGlobalAcceleratorAccessLogRequest(AbstractModel):
    r"""ModifyGlobalAcceleratorAccessLog请求参数结构体

    """

    def __init__(self):
        r"""
        :param _LogPushTaskId: <p>日志唯一Id</p>
        :type LogPushTaskId: str
        :param _GlobalAcceleratorId: <p>GA实例唯一Id</p>
        :type GlobalAcceleratorId: str
        :param _CloudLogId: <p>日志主题Id</p>
        :type CloudLogId: str
        :param _CloudLogSetId: <p>日志集Id</p>
        :type CloudLogSetId: str
        :param _FieldKeys: <p>用户可选日志监听字段</p><p>枚举值：</p><ul><li>session_time： 四层，会话持续时间</li><li>upstream_bytes_received： 四层、七层，从终端节点接收的字节数</li><li>upstream_bytes_sent： 四层、七层，发送给终端节点的字节数</li><li>request_method： 七层，GET/POST</li><li>scheme： 七层，http/https</li><li>request_uri： 七层，客户端原始请求的URI</li><li>uri： 七层，当前请求的URI</li><li>host： 七层，客户端访问域名（七层）</li><li>remote_user： 七层，基本认证时的用户名（未认证时为&quot;-&quot;）</li><li>http_user_agent： 七层，客户端浏览器标识</li><li>http_referer： 七层，请求来源URL（直接从地址栏访问时为&quot;-&quot;）</li><li>http_x_forwarded_for： 七层，记录客户端原始IP及经过的代理服务器IP链</li><li>content_type： 七层，content_type</li><li>body_bytes_sent： 七层，发送给客户端的http body大小，不包含header</li><li>request_time： 七层，从接收到客户端请求的第一个字节到发送完响应最后一个字节之间的总时间（单位：秒）</li><li>sent_http_content_type： 七层，响应内容类型</li><li>upstream_header_time： 七层，终端节点的响应头到达时间</li><li>upstream_response_length： 七层，终端节点返回的响应体长度</li><li>upstream_response_time： 七层，终端节点完整响应时间</li><li>upstream_status： 七层，终端节点返回的HTTP状态码</li></ul>
        :type FieldKeys: list of str
        :param _FlowLogDescription: <p>日志描述</p>
        :type FlowLogDescription: str
        """
        self._LogPushTaskId = None
        self._GlobalAcceleratorId = None
        self._CloudLogId = None
        self._CloudLogSetId = None
        self._FieldKeys = None
        self._FlowLogDescription = None

    @property
    def LogPushTaskId(self):
        r"""<p>日志唯一Id</p>
        :rtype: str
        """
        return self._LogPushTaskId

    @LogPushTaskId.setter
    def LogPushTaskId(self, LogPushTaskId):
        self._LogPushTaskId = LogPushTaskId

    @property
    def GlobalAcceleratorId(self):
        r"""<p>GA实例唯一Id</p>
        :rtype: str
        """
        return self._GlobalAcceleratorId

    @GlobalAcceleratorId.setter
    def GlobalAcceleratorId(self, GlobalAcceleratorId):
        self._GlobalAcceleratorId = GlobalAcceleratorId

    @property
    def CloudLogId(self):
        r"""<p>日志主题Id</p>
        :rtype: str
        """
        return self._CloudLogId

    @CloudLogId.setter
    def CloudLogId(self, CloudLogId):
        self._CloudLogId = CloudLogId

    @property
    def CloudLogSetId(self):
        r"""<p>日志集Id</p>
        :rtype: str
        """
        return self._CloudLogSetId

    @CloudLogSetId.setter
    def CloudLogSetId(self, CloudLogSetId):
        self._CloudLogSetId = CloudLogSetId

    @property
    def FieldKeys(self):
        r"""<p>用户可选日志监听字段</p><p>枚举值：</p><ul><li>session_time： 四层，会话持续时间</li><li>upstream_bytes_received： 四层、七层，从终端节点接收的字节数</li><li>upstream_bytes_sent： 四层、七层，发送给终端节点的字节数</li><li>request_method： 七层，GET/POST</li><li>scheme： 七层，http/https</li><li>request_uri： 七层，客户端原始请求的URI</li><li>uri： 七层，当前请求的URI</li><li>host： 七层，客户端访问域名（七层）</li><li>remote_user： 七层，基本认证时的用户名（未认证时为&quot;-&quot;）</li><li>http_user_agent： 七层，客户端浏览器标识</li><li>http_referer： 七层，请求来源URL（直接从地址栏访问时为&quot;-&quot;）</li><li>http_x_forwarded_for： 七层，记录客户端原始IP及经过的代理服务器IP链</li><li>content_type： 七层，content_type</li><li>body_bytes_sent： 七层，发送给客户端的http body大小，不包含header</li><li>request_time： 七层，从接收到客户端请求的第一个字节到发送完响应最后一个字节之间的总时间（单位：秒）</li><li>sent_http_content_type： 七层，响应内容类型</li><li>upstream_header_time： 七层，终端节点的响应头到达时间</li><li>upstream_response_length： 七层，终端节点返回的响应体长度</li><li>upstream_response_time： 七层，终端节点完整响应时间</li><li>upstream_status： 七层，终端节点返回的HTTP状态码</li></ul>
        :rtype: list of str
        """
        return self._FieldKeys

    @FieldKeys.setter
    def FieldKeys(self, FieldKeys):
        self._FieldKeys = FieldKeys

    @property
    def FlowLogDescription(self):
        r"""<p>日志描述</p>
        :rtype: str
        """
        return self._FlowLogDescription

    @FlowLogDescription.setter
    def FlowLogDescription(self, FlowLogDescription):
        self._FlowLogDescription = FlowLogDescription


    def _deserialize(self, params):
        self._LogPushTaskId = params.get("LogPushTaskId")
        self._GlobalAcceleratorId = params.get("GlobalAcceleratorId")
        self._CloudLogId = params.get("CloudLogId")
        self._CloudLogSetId = params.get("CloudLogSetId")
        self._FieldKeys = params.get("FieldKeys")
        self._FlowLogDescription = params.get("FlowLogDescription")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ModifyGlobalAcceleratorAccessLogResponse(AbstractModel):
    r"""ModifyGlobalAcceleratorAccessLog返回参数结构体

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


class ModifyGlobalAcceleratorAclPolicyRequest(AbstractModel):
    r"""ModifyGlobalAcceleratorAclPolicy请求参数结构体

    """

    def __init__(self):
        r"""
        :param _GlobalAcceleratorId: <p>全球加速实例ID。</p>
        :type GlobalAcceleratorId: str
        :param _GlobalAcceleratorAclPolicyId: <p>访问控制策略ID。</p>
        :type GlobalAcceleratorAclPolicyId: str
        :param _Status: <p>访问控制策略状态。</p><p>枚举值：</p><ul><li>OPEN： 打开。</li><li>CLOSE： 关闭。</li></ul>
        :type Status: str
        """
        self._GlobalAcceleratorId = None
        self._GlobalAcceleratorAclPolicyId = None
        self._Status = None

    @property
    def GlobalAcceleratorId(self):
        r"""<p>全球加速实例ID。</p>
        :rtype: str
        """
        return self._GlobalAcceleratorId

    @GlobalAcceleratorId.setter
    def GlobalAcceleratorId(self, GlobalAcceleratorId):
        self._GlobalAcceleratorId = GlobalAcceleratorId

    @property
    def GlobalAcceleratorAclPolicyId(self):
        r"""<p>访问控制策略ID。</p>
        :rtype: str
        """
        return self._GlobalAcceleratorAclPolicyId

    @GlobalAcceleratorAclPolicyId.setter
    def GlobalAcceleratorAclPolicyId(self, GlobalAcceleratorAclPolicyId):
        self._GlobalAcceleratorAclPolicyId = GlobalAcceleratorAclPolicyId

    @property
    def Status(self):
        r"""<p>访问控制策略状态。</p><p>枚举值：</p><ul><li>OPEN： 打开。</li><li>CLOSE： 关闭。</li></ul>
        :rtype: str
        """
        return self._Status

    @Status.setter
    def Status(self, Status):
        self._Status = Status


    def _deserialize(self, params):
        self._GlobalAcceleratorId = params.get("GlobalAcceleratorId")
        self._GlobalAcceleratorAclPolicyId = params.get("GlobalAcceleratorAclPolicyId")
        self._Status = params.get("Status")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ModifyGlobalAcceleratorAclPolicyResponse(AbstractModel):
    r"""ModifyGlobalAcceleratorAclPolicy返回参数结构体

    """

    def __init__(self):
        r"""
        :param _TaskId: <p>异步任务ID。</p>
        :type TaskId: str
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._TaskId = None
        self._RequestId = None

    @property
    def TaskId(self):
        r"""<p>异步任务ID。</p>
        :rtype: str
        """
        return self._TaskId

    @TaskId.setter
    def TaskId(self, TaskId):
        self._TaskId = TaskId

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
        self._RequestId = params.get("RequestId")


class ModifyGlobalAcceleratorAclRuleRequest(AbstractModel):
    r"""ModifyGlobalAcceleratorAclRule请求参数结构体

    """

    def __init__(self):
        r"""
        :param _GlobalAcceleratorId: <p>全球加速实例ID。</p>
        :type GlobalAcceleratorId: str
        :param _GlobalAcceleratorAclPolicyId: <p>安全策略ID</p>
        :type GlobalAcceleratorAclPolicyId: str
        :param _GlobalAcceleratorAclRuleId: <p>Acl规则ID。</p>
        :type GlobalAcceleratorAclRuleId: str
        :param _Protocol: <p>协议。</p><p>入参限制：支持选择&#39;TCP&#39;, &#39;UDP&#39;。</p>
        :type Protocol: str
        :param _Port: <p>端口。</p>
        :type Port: str
        :param _SourceCidrBlock: <p>网段。</p>
        :type SourceCidrBlock: str
        :param _Policy: <p>动作。</p><p>入参限制：支持选择&#39;ACCEPT&#39;, &#39;DROP&#39;。</p><p>枚举值：</p><ul><li>ACCEPT： 允许。</li><li>DROP： 拒绝。</li></ul>
        :type Policy: str
        :param _Description: <p>描述信息，最大长度不能超过100个字节。</p>
        :type Description: str
        """
        self._GlobalAcceleratorId = None
        self._GlobalAcceleratorAclPolicyId = None
        self._GlobalAcceleratorAclRuleId = None
        self._Protocol = None
        self._Port = None
        self._SourceCidrBlock = None
        self._Policy = None
        self._Description = None

    @property
    def GlobalAcceleratorId(self):
        r"""<p>全球加速实例ID。</p>
        :rtype: str
        """
        return self._GlobalAcceleratorId

    @GlobalAcceleratorId.setter
    def GlobalAcceleratorId(self, GlobalAcceleratorId):
        self._GlobalAcceleratorId = GlobalAcceleratorId

    @property
    def GlobalAcceleratorAclPolicyId(self):
        r"""<p>安全策略ID</p>
        :rtype: str
        """
        return self._GlobalAcceleratorAclPolicyId

    @GlobalAcceleratorAclPolicyId.setter
    def GlobalAcceleratorAclPolicyId(self, GlobalAcceleratorAclPolicyId):
        self._GlobalAcceleratorAclPolicyId = GlobalAcceleratorAclPolicyId

    @property
    def GlobalAcceleratorAclRuleId(self):
        r"""<p>Acl规则ID。</p>
        :rtype: str
        """
        return self._GlobalAcceleratorAclRuleId

    @GlobalAcceleratorAclRuleId.setter
    def GlobalAcceleratorAclRuleId(self, GlobalAcceleratorAclRuleId):
        self._GlobalAcceleratorAclRuleId = GlobalAcceleratorAclRuleId

    @property
    def Protocol(self):
        r"""<p>协议。</p><p>入参限制：支持选择&#39;TCP&#39;, &#39;UDP&#39;。</p>
        :rtype: str
        """
        return self._Protocol

    @Protocol.setter
    def Protocol(self, Protocol):
        self._Protocol = Protocol

    @property
    def Port(self):
        r"""<p>端口。</p>
        :rtype: str
        """
        return self._Port

    @Port.setter
    def Port(self, Port):
        self._Port = Port

    @property
    def SourceCidrBlock(self):
        r"""<p>网段。</p>
        :rtype: str
        """
        return self._SourceCidrBlock

    @SourceCidrBlock.setter
    def SourceCidrBlock(self, SourceCidrBlock):
        self._SourceCidrBlock = SourceCidrBlock

    @property
    def Policy(self):
        r"""<p>动作。</p><p>入参限制：支持选择&#39;ACCEPT&#39;, &#39;DROP&#39;。</p><p>枚举值：</p><ul><li>ACCEPT： 允许。</li><li>DROP： 拒绝。</li></ul>
        :rtype: str
        """
        return self._Policy

    @Policy.setter
    def Policy(self, Policy):
        self._Policy = Policy

    @property
    def Description(self):
        r"""<p>描述信息，最大长度不能超过100个字节。</p>
        :rtype: str
        """
        return self._Description

    @Description.setter
    def Description(self, Description):
        self._Description = Description


    def _deserialize(self, params):
        self._GlobalAcceleratorId = params.get("GlobalAcceleratorId")
        self._GlobalAcceleratorAclPolicyId = params.get("GlobalAcceleratorAclPolicyId")
        self._GlobalAcceleratorAclRuleId = params.get("GlobalAcceleratorAclRuleId")
        self._Protocol = params.get("Protocol")
        self._Port = params.get("Port")
        self._SourceCidrBlock = params.get("SourceCidrBlock")
        self._Policy = params.get("Policy")
        self._Description = params.get("Description")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ModifyGlobalAcceleratorAclRuleResponse(AbstractModel):
    r"""ModifyGlobalAcceleratorAclRule返回参数结构体

    """

    def __init__(self):
        r"""
        :param _TaskId: <p>异步任务ID。</p>
        :type TaskId: str
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._TaskId = None
        self._RequestId = None

    @property
    def TaskId(self):
        r"""<p>异步任务ID。</p>
        :rtype: str
        """
        return self._TaskId

    @TaskId.setter
    def TaskId(self, TaskId):
        self._TaskId = TaskId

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
        self._RequestId = params.get("RequestId")


class ModifyGlobalAcceleratorRequest(AbstractModel):
    r"""ModifyGlobalAccelerator请求参数结构体

    """

    def __init__(self):
        r"""
        :param _GlobalAcceleratorId: <p>全球加速实例ID。</p>
        :type GlobalAcceleratorId: str
        :param _Name: <p>名称。</p><p>参数格式：以字母或中文开头，长度 2–128 个字符，支持字母、数字、中文、. - _</p>
        :type Name: str
        :param _Description: <p>描述信息。</p><p>参数格式：最大长度不超过100 个字符。</p>
        :type Description: str
        :param _CrossBorderType: <p>跨境类型。</p><p>枚举值：</p><ul><li>HighQuality： 精品跨境。</li><li>Unicom： 联通跨境。</li></ul>
        :type CrossBorderType: str
        :param _CrossBorderPromiseFlag: <p>代表是否填写跨境服务承诺书。</p><p>当CrossBorderType传入时，此字段必须填ture，代表填写跨境承诺书。</p>
        :type CrossBorderPromiseFlag: bool
        """
        self._GlobalAcceleratorId = None
        self._Name = None
        self._Description = None
        self._CrossBorderType = None
        self._CrossBorderPromiseFlag = None

    @property
    def GlobalAcceleratorId(self):
        r"""<p>全球加速实例ID。</p>
        :rtype: str
        """
        return self._GlobalAcceleratorId

    @GlobalAcceleratorId.setter
    def GlobalAcceleratorId(self, GlobalAcceleratorId):
        self._GlobalAcceleratorId = GlobalAcceleratorId

    @property
    def Name(self):
        r"""<p>名称。</p><p>参数格式：以字母或中文开头，长度 2–128 个字符，支持字母、数字、中文、. - _</p>
        :rtype: str
        """
        return self._Name

    @Name.setter
    def Name(self, Name):
        self._Name = Name

    @property
    def Description(self):
        r"""<p>描述信息。</p><p>参数格式：最大长度不超过100 个字符。</p>
        :rtype: str
        """
        return self._Description

    @Description.setter
    def Description(self, Description):
        self._Description = Description

    @property
    def CrossBorderType(self):
        r"""<p>跨境类型。</p><p>枚举值：</p><ul><li>HighQuality： 精品跨境。</li><li>Unicom： 联通跨境。</li></ul>
        :rtype: str
        """
        return self._CrossBorderType

    @CrossBorderType.setter
    def CrossBorderType(self, CrossBorderType):
        self._CrossBorderType = CrossBorderType

    @property
    def CrossBorderPromiseFlag(self):
        r"""<p>代表是否填写跨境服务承诺书。</p><p>当CrossBorderType传入时，此字段必须填ture，代表填写跨境承诺书。</p>
        :rtype: bool
        """
        return self._CrossBorderPromiseFlag

    @CrossBorderPromiseFlag.setter
    def CrossBorderPromiseFlag(self, CrossBorderPromiseFlag):
        self._CrossBorderPromiseFlag = CrossBorderPromiseFlag


    def _deserialize(self, params):
        self._GlobalAcceleratorId = params.get("GlobalAcceleratorId")
        self._Name = params.get("Name")
        self._Description = params.get("Description")
        self._CrossBorderType = params.get("CrossBorderType")
        self._CrossBorderPromiseFlag = params.get("CrossBorderPromiseFlag")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ModifyGlobalAcceleratorResponse(AbstractModel):
    r"""ModifyGlobalAccelerator返回参数结构体

    """

    def __init__(self):
        r"""
        :param _TaskId: <p>异步任务ID。</p>
        :type TaskId: str
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._TaskId = None
        self._RequestId = None

    @property
    def TaskId(self):
        r"""<p>异步任务ID。</p>
        :rtype: str
        """
        return self._TaskId

    @TaskId.setter
    def TaskId(self, TaskId):
        self._TaskId = TaskId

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
        self._RequestId = params.get("RequestId")


class ModifyListenerRequest(AbstractModel):
    r"""ModifyListener请求参数结构体

    """

    def __init__(self):
        r"""
        :param _GlobalAcceleratorId: <p>全球加速实例ID。</p>
        :type GlobalAcceleratorId: str
        :param _ListenerId: <p>监听器ID。</p>
        :type ListenerId: str
        :param _Name: <p>名称。</p><p>参数格式：以字母或中文开头，长度 2–128 个字符，支持字母、数字、中文、. - _</p>
        :type Name: str
        :param _Description: <p>描述信息，最大长度不能超过100个字节。</p>
        :type Description: str
        :param _IdleTimeout: <p>连接空闲等待时间。</p><p>1、HTTP/HTTPS监听器，支持范围为1-60；2、TCP监听器，支持范围为10-900；3、UDP监听器，支持范围为10-20；</p>
        :type IdleTimeout: int
        :param _ClientAffinity: <p>是否开启会话保持。</p><p>枚举值：</p><ul><li>Open： 打开。</li><li>Close： 关闭。</li></ul>
        :type ClientAffinity: str
        :param _ClientAffinityTime: <p>会话保持时间。</p><p>取值范围：[60, 3600]</p>
        :type ClientAffinityTime: int
        :param _RequestTimeout: <p>请求超时时间。</p><p>取值范围：[1, 180]</p><p>HTTPS监听器才支持此参数修改。</p>
        :type RequestTimeout: int
        :param _XForwardedForRealIp: <p>是否打开七层获取源IP方式。</p><p>HTTPS/HTTP监听器才支持此参数修改。</p>
        :type XForwardedForRealIp: bool
        :param _CertificationType: <p>解析方式。</p><p>枚举值：</p><ul><li>UNIDIRECTIONAL： 双向。</li><li>MUTUAL： 单向。</li></ul><p>HTTPS/HTTP监听器才支持修改此参数。</p>
        :type CertificationType: str
        :param _CipherPolicyId: <p>加密算法套件。</p><p>入参限制：支持选择tls_policy_1.0-2&#39;, &#39;tls_policy_1.1-2&#39;, &#39;tls_policy_1.2&#39;, &#39;tls_policy_1.2_strict&#39;, &#39;tls_policy_1.2_strict-1.3&#39;。</p><p>HTTPS监听器才支持此参数修改。</p>
        :type CipherPolicyId: str
        :param _ServerCertificates: <p>服务器证书。</p><p>入参限制：当前仅支持传入一本证书；如果要使用多本证书，使用证书接口CreateListenerAdditionalCert来加其他证书。</p><p>HTTPS监听器才支持此参数修改。</p>
        :type ServerCertificates: list of str
        :param _ClientCaCertificates: <p>客户端证书。</p><p>入参限制：1、当前仅支持传入一本证书；如果要使用多本证书，使用证书接口CreateListenerAdditionalCert来加其他证书。2、证书必须为CA证书。</p><p>HTTPS监听器才支持此参数修改，并且开启双向认证。</p>
        :type ClientCaCertificates: list of str
        :param _GetRealIpType: <p>获取源IP方式。</p><p>入参限制：支持选择&#39;ProxyProtocol&#39;, &#39;Close&#39;, &#39;ProxyProtocolV2&#39;, &#39;TOA&#39;。</p><p>TCP监听器才支持此参数修改。</p>
        :type GetRealIpType: str
        :param _HttpVersion: <p>HTTPS监听器支持选择版本</p><p>枚举值：</p><ul><li>HTTP/1.1： 版本HTTP/1.1</li><li>HTTP/2： 版本HTTP/2</li></ul><p>当前还支持修改。</p>
        :type HttpVersion: str
        """
        self._GlobalAcceleratorId = None
        self._ListenerId = None
        self._Name = None
        self._Description = None
        self._IdleTimeout = None
        self._ClientAffinity = None
        self._ClientAffinityTime = None
        self._RequestTimeout = None
        self._XForwardedForRealIp = None
        self._CertificationType = None
        self._CipherPolicyId = None
        self._ServerCertificates = None
        self._ClientCaCertificates = None
        self._GetRealIpType = None
        self._HttpVersion = None

    @property
    def GlobalAcceleratorId(self):
        r"""<p>全球加速实例ID。</p>
        :rtype: str
        """
        return self._GlobalAcceleratorId

    @GlobalAcceleratorId.setter
    def GlobalAcceleratorId(self, GlobalAcceleratorId):
        self._GlobalAcceleratorId = GlobalAcceleratorId

    @property
    def ListenerId(self):
        r"""<p>监听器ID。</p>
        :rtype: str
        """
        return self._ListenerId

    @ListenerId.setter
    def ListenerId(self, ListenerId):
        self._ListenerId = ListenerId

    @property
    def Name(self):
        r"""<p>名称。</p><p>参数格式：以字母或中文开头，长度 2–128 个字符，支持字母、数字、中文、. - _</p>
        :rtype: str
        """
        return self._Name

    @Name.setter
    def Name(self, Name):
        self._Name = Name

    @property
    def Description(self):
        r"""<p>描述信息，最大长度不能超过100个字节。</p>
        :rtype: str
        """
        return self._Description

    @Description.setter
    def Description(self, Description):
        self._Description = Description

    @property
    def IdleTimeout(self):
        r"""<p>连接空闲等待时间。</p><p>1、HTTP/HTTPS监听器，支持范围为1-60；2、TCP监听器，支持范围为10-900；3、UDP监听器，支持范围为10-20；</p>
        :rtype: int
        """
        return self._IdleTimeout

    @IdleTimeout.setter
    def IdleTimeout(self, IdleTimeout):
        self._IdleTimeout = IdleTimeout

    @property
    def ClientAffinity(self):
        r"""<p>是否开启会话保持。</p><p>枚举值：</p><ul><li>Open： 打开。</li><li>Close： 关闭。</li></ul>
        :rtype: str
        """
        return self._ClientAffinity

    @ClientAffinity.setter
    def ClientAffinity(self, ClientAffinity):
        self._ClientAffinity = ClientAffinity

    @property
    def ClientAffinityTime(self):
        r"""<p>会话保持时间。</p><p>取值范围：[60, 3600]</p>
        :rtype: int
        """
        return self._ClientAffinityTime

    @ClientAffinityTime.setter
    def ClientAffinityTime(self, ClientAffinityTime):
        self._ClientAffinityTime = ClientAffinityTime

    @property
    def RequestTimeout(self):
        r"""<p>请求超时时间。</p><p>取值范围：[1, 180]</p><p>HTTPS监听器才支持此参数修改。</p>
        :rtype: int
        """
        return self._RequestTimeout

    @RequestTimeout.setter
    def RequestTimeout(self, RequestTimeout):
        self._RequestTimeout = RequestTimeout

    @property
    def XForwardedForRealIp(self):
        r"""<p>是否打开七层获取源IP方式。</p><p>HTTPS/HTTP监听器才支持此参数修改。</p>
        :rtype: bool
        """
        return self._XForwardedForRealIp

    @XForwardedForRealIp.setter
    def XForwardedForRealIp(self, XForwardedForRealIp):
        self._XForwardedForRealIp = XForwardedForRealIp

    @property
    def CertificationType(self):
        r"""<p>解析方式。</p><p>枚举值：</p><ul><li>UNIDIRECTIONAL： 双向。</li><li>MUTUAL： 单向。</li></ul><p>HTTPS/HTTP监听器才支持修改此参数。</p>
        :rtype: str
        """
        return self._CertificationType

    @CertificationType.setter
    def CertificationType(self, CertificationType):
        self._CertificationType = CertificationType

    @property
    def CipherPolicyId(self):
        r"""<p>加密算法套件。</p><p>入参限制：支持选择tls_policy_1.0-2&#39;, &#39;tls_policy_1.1-2&#39;, &#39;tls_policy_1.2&#39;, &#39;tls_policy_1.2_strict&#39;, &#39;tls_policy_1.2_strict-1.3&#39;。</p><p>HTTPS监听器才支持此参数修改。</p>
        :rtype: str
        """
        return self._CipherPolicyId

    @CipherPolicyId.setter
    def CipherPolicyId(self, CipherPolicyId):
        self._CipherPolicyId = CipherPolicyId

    @property
    def ServerCertificates(self):
        r"""<p>服务器证书。</p><p>入参限制：当前仅支持传入一本证书；如果要使用多本证书，使用证书接口CreateListenerAdditionalCert来加其他证书。</p><p>HTTPS监听器才支持此参数修改。</p>
        :rtype: list of str
        """
        return self._ServerCertificates

    @ServerCertificates.setter
    def ServerCertificates(self, ServerCertificates):
        self._ServerCertificates = ServerCertificates

    @property
    def ClientCaCertificates(self):
        r"""<p>客户端证书。</p><p>入参限制：1、当前仅支持传入一本证书；如果要使用多本证书，使用证书接口CreateListenerAdditionalCert来加其他证书。2、证书必须为CA证书。</p><p>HTTPS监听器才支持此参数修改，并且开启双向认证。</p>
        :rtype: list of str
        """
        return self._ClientCaCertificates

    @ClientCaCertificates.setter
    def ClientCaCertificates(self, ClientCaCertificates):
        self._ClientCaCertificates = ClientCaCertificates

    @property
    def GetRealIpType(self):
        r"""<p>获取源IP方式。</p><p>入参限制：支持选择&#39;ProxyProtocol&#39;, &#39;Close&#39;, &#39;ProxyProtocolV2&#39;, &#39;TOA&#39;。</p><p>TCP监听器才支持此参数修改。</p>
        :rtype: str
        """
        return self._GetRealIpType

    @GetRealIpType.setter
    def GetRealIpType(self, GetRealIpType):
        self._GetRealIpType = GetRealIpType

    @property
    def HttpVersion(self):
        r"""<p>HTTPS监听器支持选择版本</p><p>枚举值：</p><ul><li>HTTP/1.1： 版本HTTP/1.1</li><li>HTTP/2： 版本HTTP/2</li></ul><p>当前还支持修改。</p>
        :rtype: str
        """
        return self._HttpVersion

    @HttpVersion.setter
    def HttpVersion(self, HttpVersion):
        self._HttpVersion = HttpVersion


    def _deserialize(self, params):
        self._GlobalAcceleratorId = params.get("GlobalAcceleratorId")
        self._ListenerId = params.get("ListenerId")
        self._Name = params.get("Name")
        self._Description = params.get("Description")
        self._IdleTimeout = params.get("IdleTimeout")
        self._ClientAffinity = params.get("ClientAffinity")
        self._ClientAffinityTime = params.get("ClientAffinityTime")
        self._RequestTimeout = params.get("RequestTimeout")
        self._XForwardedForRealIp = params.get("XForwardedForRealIp")
        self._CertificationType = params.get("CertificationType")
        self._CipherPolicyId = params.get("CipherPolicyId")
        self._ServerCertificates = params.get("ServerCertificates")
        self._ClientCaCertificates = params.get("ClientCaCertificates")
        self._GetRealIpType = params.get("GetRealIpType")
        self._HttpVersion = params.get("HttpVersion")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ModifyListenerResponse(AbstractModel):
    r"""ModifyListener返回参数结构体

    """

    def __init__(self):
        r"""
        :param _TaskId: <p>任务ID。</p>
        :type TaskId: str
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._TaskId = None
        self._RequestId = None

    @property
    def TaskId(self):
        r"""<p>任务ID。</p>
        :rtype: str
        """
        return self._TaskId

    @TaskId.setter
    def TaskId(self, TaskId):
        self._TaskId = TaskId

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
        self._RequestId = params.get("RequestId")


class OriginHeader(AbstractModel):
    r"""回源Header信息

    """

    def __init__(self):
        r"""
        :param _Key: <p>键。</p><p>参数格式：1、字符串只包含可打印的ASCII字符 2、不能包含这些字符()&lt;&gt;@,;:\&quot;/[ ]?={ }</p><p>入参限制：长度在1-40。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Key: str
        :param _Value: <p>值。</p><p>入参限制：长度不能超过128</p><p>如果字符串包含$，那仅能配置&#39;$remote_addr&#39;, &#39;$remote_port&#39;，否则不支持。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type Value: str
        """
        self._Key = None
        self._Value = None

    @property
    def Key(self):
        r"""<p>键。</p><p>参数格式：1、字符串只包含可打印的ASCII字符 2、不能包含这些字符()&lt;&gt;@,;:\&quot;/[ ]?={ }</p><p>入参限制：长度在1-40。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._Key

    @Key.setter
    def Key(self, Key):
        self._Key = Key

    @property
    def Value(self):
        r"""<p>值。</p><p>入参限制：长度不能超过128</p><p>如果字符串包含$，那仅能配置&#39;$remote_addr&#39;, &#39;$remote_port&#39;，否则不支持。</p>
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
        


class PortOverride(AbstractModel):
    r"""端口映射

    """

    def __init__(self):
        r"""
        :param _ListenerPort: 监听端口。
注意：此字段可能返回 null，表示取不到有效值。
        :type ListenerPort: int
        :param _EndpointPort: 映射端口。
注意：此字段可能返回 null，表示取不到有效值。
        :type EndpointPort: int
        """
        self._ListenerPort = None
        self._EndpointPort = None

    @property
    def ListenerPort(self):
        r"""监听端口。
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._ListenerPort

    @ListenerPort.setter
    def ListenerPort(self, ListenerPort):
        self._ListenerPort = ListenerPort

    @property
    def EndpointPort(self):
        r"""映射端口。
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._EndpointPort

    @EndpointPort.setter
    def EndpointPort(self, EndpointPort):
        self._EndpointPort = EndpointPort


    def _deserialize(self, params):
        self._ListenerPort = params.get("ListenerPort")
        self._EndpointPort = params.get("EndpointPort")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class PortRanges(AbstractModel):
    r"""端口范围

    """

    def __init__(self):
        r"""
        :param _FromPort: 起始端口。
注意：此字段可能返回 null，表示取不到有效值。
        :type FromPort: int
        :param _ToPort: 终点端口。
注意：此字段可能返回 null，表示取不到有效值。
        :type ToPort: int
        """
        self._FromPort = None
        self._ToPort = None

    @property
    def FromPort(self):
        r"""起始端口。
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._FromPort

    @FromPort.setter
    def FromPort(self, FromPort):
        self._FromPort = FromPort

    @property
    def ToPort(self):
        r"""终点端口。
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: int
        """
        return self._ToPort

    @ToPort.setter
    def ToPort(self, ToPort):
        self._ToPort = ToPort


    def _deserialize(self, params):
        self._FromPort = params.get("FromPort")
        self._ToPort = params.get("ToPort")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ReplaceListenerAdditionalCertRequest(AbstractModel):
    r"""ReplaceListenerAdditionalCert请求参数结构体

    """

    def __init__(self):
        r"""
        :param _GlobalAcceleratorId: 全球加速实例ID。
        :type GlobalAcceleratorId: str
        :param _ListenerId: 监听器ID。
        :type ListenerId: str
        :param _AdditionalCertificate: 证书ID。
        :type AdditionalCertificate: str
        :param _OldCertificate: 旧的证书ID。
        :type OldCertificate: str
        """
        self._GlobalAcceleratorId = None
        self._ListenerId = None
        self._AdditionalCertificate = None
        self._OldCertificate = None

    @property
    def GlobalAcceleratorId(self):
        r"""全球加速实例ID。
        :rtype: str
        """
        return self._GlobalAcceleratorId

    @GlobalAcceleratorId.setter
    def GlobalAcceleratorId(self, GlobalAcceleratorId):
        self._GlobalAcceleratorId = GlobalAcceleratorId

    @property
    def ListenerId(self):
        r"""监听器ID。
        :rtype: str
        """
        return self._ListenerId

    @ListenerId.setter
    def ListenerId(self, ListenerId):
        self._ListenerId = ListenerId

    @property
    def AdditionalCertificate(self):
        r"""证书ID。
        :rtype: str
        """
        return self._AdditionalCertificate

    @AdditionalCertificate.setter
    def AdditionalCertificate(self, AdditionalCertificate):
        self._AdditionalCertificate = AdditionalCertificate

    @property
    def OldCertificate(self):
        r"""旧的证书ID。
        :rtype: str
        """
        return self._OldCertificate

    @OldCertificate.setter
    def OldCertificate(self, OldCertificate):
        self._OldCertificate = OldCertificate


    def _deserialize(self, params):
        self._GlobalAcceleratorId = params.get("GlobalAcceleratorId")
        self._ListenerId = params.get("ListenerId")
        self._AdditionalCertificate = params.get("AdditionalCertificate")
        self._OldCertificate = params.get("OldCertificate")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class ReplaceListenerAdditionalCertResponse(AbstractModel):
    r"""ReplaceListenerAdditionalCert返回参数结构体

    """

    def __init__(self):
        r"""
        :param _TaskId: 任务ID。
        :type TaskId: str
        :param _RequestId: 唯一请求 ID，由服务端生成，每次请求都会返回（若请求因其他原因未能抵达服务端，则该次请求不会获得 RequestId）。定位问题时需要提供该次请求的 RequestId。
        :type RequestId: str
        """
        self._TaskId = None
        self._RequestId = None

    @property
    def TaskId(self):
        r"""任务ID。
        :rtype: str
        """
        return self._TaskId

    @TaskId.setter
    def TaskId(self, TaskId):
        self._TaskId = TaskId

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
        self._RequestId = params.get("RequestId")


class ResponseHeaders(AbstractModel):
    r"""响应Header

    """

    def __init__(self):
        r"""
        :param _Key: <p>key</p><p>参数格式：1、字符串只包含可打印的ASCII字符 2、不能包含这些字符()&lt;&gt;@,;:\&quot;/[ ]?={ }</p><p>入参限制：长度在1-40。</p>
        :type Key: str
        :param _Value: <p>value</p><p>入参限制：长度不能超过128</p><p>如果字符串包含$，那仅能配置&#39;$remote_addr&#39;, &#39;$remote_port&#39;，否则不支持。</p>
        :type Value: str
        """
        self._Key = None
        self._Value = None

    @property
    def Key(self):
        r"""<p>key</p><p>参数格式：1、字符串只包含可打印的ASCII字符 2、不能包含这些字符()&lt;&gt;@,;:\&quot;/[ ]?={ }</p><p>入参限制：长度在1-40。</p>
        :rtype: str
        """
        return self._Key

    @Key.setter
    def Key(self, Key):
        self._Key = Key

    @property
    def Value(self):
        r"""<p>value</p><p>入参限制：长度不能超过128</p><p>如果字符串包含$，那仅能配置&#39;$remote_addr&#39;, &#39;$remote_port&#39;，否则不支持。</p>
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
        


class RuleAction(AbstractModel):
    r"""七层转发规则行为信息

    """

    def __init__(self):
        r"""
        :param _RuleActionType: <p>七层转发规则行为类型</p><p>枚举值：</p><ul><li>ForwardGroup： 转发策略为转发至终端节点组。</li><li>Drop： 转发策略为丢弃。</li></ul>
注意：此字段可能返回 null，表示取不到有效值。
        :type RuleActionType: str
        :param _RuleActionValue: <p>七层转发规则行为值</p><p>当RuleActionType是Drop时，此字段不用传；当RuleActionType是ForwardGroup时，此字段必传，需要填写的是自定义终端节点组ID， 不支持配置默认终端节点组。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :type RuleActionValue: str
        """
        self._RuleActionType = None
        self._RuleActionValue = None

    @property
    def RuleActionType(self):
        r"""<p>七层转发规则行为类型</p><p>枚举值：</p><ul><li>ForwardGroup： 转发策略为转发至终端节点组。</li><li>Drop： 转发策略为丢弃。</li></ul>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._RuleActionType

    @RuleActionType.setter
    def RuleActionType(self, RuleActionType):
        self._RuleActionType = RuleActionType

    @property
    def RuleActionValue(self):
        r"""<p>七层转发规则行为值</p><p>当RuleActionType是Drop时，此字段不用传；当RuleActionType是ForwardGroup时，此字段必传，需要填写的是自定义终端节点组ID， 不支持配置默认终端节点组。</p>
注意：此字段可能返回 null，表示取不到有效值。
        :rtype: str
        """
        return self._RuleActionValue

    @RuleActionValue.setter
    def RuleActionValue(self, RuleActionValue):
        self._RuleActionValue = RuleActionValue


    def _deserialize(self, params):
        self._RuleActionType = params.get("RuleActionType")
        self._RuleActionValue = params.get("RuleActionValue")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class RuleCondition(AbstractModel):
    r"""七层转发规则条件信息

    """

    def __init__(self):
        r"""
        :param _RuleConditionType: <p>七层转发规则条件类型</p><p>枚举值：</p><ul><li>Path： Path</li></ul>
        :type RuleConditionType: str
        :param _RuleConditionValue: <p>七层转发规则条件值</p><p>参数格式：当 PathMatchType 为 LEGACY 时，只允许大小写字母、数字及 $ - _ . + / &amp; ~ @ : 单引号；当 PathMatchType 为 REGEX 或 REGEX_IGNORE_CASE 时，为 PCRE 兼容的正则表达式（不带 ~ 前缀），只允许大小写字母、数字及 . - _ / = ? ~ ^ * $ : ( ) [ ] + | ! &amp; 单引号 @ 反斜杠；</p><p>入参限制：数组长度不能超过1</p>
        :type RuleConditionValue: list of str
        :param _PathMatchType: <p>七层转发规则路径匹配类型</p><p>枚举值：</p><ul><li>LEGACY： 精确匹配</li><li>REGEX： 正则匹配（区分大小写）</li><li>REGEX_IGNORE_CASE： 正则匹配（不区分大小写）</li></ul><p>默认值：LEGACY</p>
        :type PathMatchType: str
        """
        self._RuleConditionType = None
        self._RuleConditionValue = None
        self._PathMatchType = None

    @property
    def RuleConditionType(self):
        r"""<p>七层转发规则条件类型</p><p>枚举值：</p><ul><li>Path： Path</li></ul>
        :rtype: str
        """
        return self._RuleConditionType

    @RuleConditionType.setter
    def RuleConditionType(self, RuleConditionType):
        self._RuleConditionType = RuleConditionType

    @property
    def RuleConditionValue(self):
        r"""<p>七层转发规则条件值</p><p>参数格式：当 PathMatchType 为 LEGACY 时，只允许大小写字母、数字及 $ - _ . + / &amp; ~ @ : 单引号；当 PathMatchType 为 REGEX 或 REGEX_IGNORE_CASE 时，为 PCRE 兼容的正则表达式（不带 ~ 前缀），只允许大小写字母、数字及 . - _ / = ? ~ ^ * $ : ( ) [ ] + | ! &amp; 单引号 @ 反斜杠；</p><p>入参限制：数组长度不能超过1</p>
        :rtype: list of str
        """
        return self._RuleConditionValue

    @RuleConditionValue.setter
    def RuleConditionValue(self, RuleConditionValue):
        self._RuleConditionValue = RuleConditionValue

    @property
    def PathMatchType(self):
        r"""<p>七层转发规则路径匹配类型</p><p>枚举值：</p><ul><li>LEGACY： 精确匹配</li><li>REGEX： 正则匹配（区分大小写）</li><li>REGEX_IGNORE_CASE： 正则匹配（不区分大小写）</li></ul><p>默认值：LEGACY</p>
        :rtype: str
        """
        return self._PathMatchType

    @PathMatchType.setter
    def PathMatchType(self, PathMatchType):
        self._PathMatchType = PathMatchType


    def _deserialize(self, params):
        self._RuleConditionType = params.get("RuleConditionType")
        self._RuleConditionValue = params.get("RuleConditionValue")
        self._PathMatchType = params.get("PathMatchType")
        memeber_set = set(params.keys())
        for name, value in vars(self).items():
            property_name = name[1:]
            if property_name in memeber_set:
                memeber_set.remove(property_name)
        if len(memeber_set) > 0:
            warnings.warn("%s fileds are useless." % ",".join(memeber_set))
        


class Tag(AbstractModel):
    r"""标签键值对

    """

    def __init__(self):
        r"""
        :param _Key: 标签键
        :type Key: str
        :param _Value: 标签值
        :type Value: str
        """
        self._Key = None
        self._Value = None

    @property
    def Key(self):
        r"""标签键
        :rtype: str
        """
        return self._Key

    @Key.setter
    def Key(self, Key):
        self._Key = Key

    @property
    def Value(self):
        r"""标签值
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
        