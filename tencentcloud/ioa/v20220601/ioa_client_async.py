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



from tencentcloud.common.abstract_client_async import AbstractClient
from tencentcloud.ioa.v20220601 import models
from typing import Dict


class IoaClient(AbstractClient):
    _apiVersion = '2022-06-01'
    _endpoint = 'ioa.tencentcloudapi.com'
    _service = 'ioa'

    async def BindBusinessResourceConnectorGroup(
            self,
            request: models.BindBusinessResourceConnectorGroupRequest,
            opts: Dict = None,
    ) -> models.BindBusinessResourceConnectorGroupResponse:
        """
        saas版本，创建/修改业务资源后，调用绑定连接器接口，私有化调用path为：capi/GatewayResource/BindBusinessResourceConnectorGroup
        """
        
        kwargs = {}
        kwargs["action"] = "BindBusinessResourceConnectorGroup"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.BindBusinessResourceConnectorGroupResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def BindVirtualAccounts(
            self,
            request: models.BindVirtualAccountsRequest,
            opts: Dict = None,
    ) -> models.BindVirtualAccountsResponse:
        """
        关联账户到虚拟组上，支持批量，私有化调用path为：capi/Assets/BindVirtualAccount，从7.x版本开始支持
        """
        
        kwargs = {}
        kwargs["action"] = "BindVirtualAccounts"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.BindVirtualAccountsResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CreateBusinessResource(
            self,
            request: models.CreateBusinessResourceRequest,
            opts: Dict = None,
    ) -> models.CreateBusinessResourceResponse:
        """
        创建业务资源，会对一些必填参数进行校验和参数合法性校验，创建业务资源时，先调用下校验相同业务资源接口，看资源是不是有冲突。创建时也会做校验，但没有返回对应的异常信息
        """
        
        kwargs = {}
        kwargs["action"] = "CreateBusinessResource"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CreateBusinessResourceResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CreateCompanyDirectoryConfig(
            self,
            request: models.CreateCompanyDirectoryConfigRequest,
            opts: Dict = None,
    ) -> models.CreateCompanyDirectoryConfigResponse:
        """
        创建企业目录配置
        """
        
        kwargs = {}
        kwargs["action"] = "CreateCompanyDirectoryConfig"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CreateCompanyDirectoryConfigResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CreateDLPFileDetectTask(
            self,
            request: models.CreateDLPFileDetectTaskRequest,
            opts: Dict = None,
    ) -> models.CreateDLPFileDetectTaskResponse:
        """
        创建文件鉴定任务，私有化调用path为：capi/DlpOpenApi/CreateDLPFileDetectTask
        """
        
        kwargs = {}
        kwargs["action"] = "CreateDLPFileDetectTask"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CreateDLPFileDetectTaskResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CreateDLPFileDetectionTask(
            self,
            request: models.CreateDLPFileDetectionTaskRequest,
            opts: Dict = None,
    ) -> models.CreateDLPFileDetectionTaskResponse:
        """
        提交送检任务
        """
        
        kwargs = {}
        kwargs["action"] = "CreateDLPFileDetectionTask"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CreateDLPFileDetectionTaskResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CreateDeviceTask(
            self,
            request: models.CreateDeviceTaskRequest,
            opts: Dict = None,
    ) -> models.CreateDeviceTaskResponse:
        """
        创建获取终端进程网络服务信息任务，私有化调用path为：capi/Assets/Device/DescribeDeviceInfo
        """
        
        kwargs = {}
        kwargs["action"] = "CreateDeviceTask"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CreateDeviceTaskResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CreateDeviceVirtualGroup(
            self,
            request: models.CreateDeviceVirtualGroupRequest,
            opts: Dict = None,
    ) -> models.CreateDeviceVirtualGroupResponse:
        """
        创建终端自定义分组，私有化调用path为：/capi/Assets/Device/CreateDeviceVirtualGroup
        """
        
        kwargs = {}
        kwargs["action"] = "CreateDeviceVirtualGroup"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CreateDeviceVirtualGroupResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CreateINacNetDev(
            self,
            request: models.CreateINacNetDevRequest,
            opts: Dict = None,
    ) -> models.CreateINacNetDevResponse:
        """
        创建网络设备
        """
        
        kwargs = {}
        kwargs["action"] = "CreateINacNetDev"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CreateINacNetDevResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CreatePrivilegeCode(
            self,
            request: models.CreatePrivilegeCodeRequest,
            opts: Dict = None,
    ) -> models.CreatePrivilegeCodeResponse:
        """
        生成特权码，私有化调用path为：capi/Assets/Device/CreatePrivilegeCode，生成的特权码、卸载码，仅对该设备当天有效
        """
        
        kwargs = {}
        kwargs["action"] = "CreatePrivilegeCode"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CreatePrivilegeCodeResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DeleteAccountGroup(
            self,
            request: models.DeleteAccountGroupRequest,
            opts: Dict = None,
    ) -> models.DeleteAccountGroupResponse:
        """
        管理员在目录管理页面删除一个分组，私有化调用path为：capi/Assets/DeleteAccountGroup
        """
        
        kwargs = {}
        kwargs["action"] = "DeleteAccountGroup"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DeleteAccountGroupResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DeleteAccountGroupResources(
            self,
            request: models.DeleteAccountGroupResourcesRequest,
            opts: Dict = None,
    ) -> models.DeleteAccountGroupResourcesResponse:
        """
        删除账户组资源授权，私有化调用path为：capi/NGN/DeleteAccountGroupResources
        """
        
        kwargs = {}
        kwargs["action"] = "DeleteAccountGroupResources"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DeleteAccountGroupResourcesResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DeleteBusinessResource(
            self,
            request: models.DeleteBusinessResourceRequest,
            opts: Dict = None,
    ) -> models.DeleteBusinessResourceResponse:
        """
        删除对应的业务资源，会进行权限校验,私有化调用path为：capi/GatewayResource/DeleteBusinessResource
        """
        
        kwargs = {}
        kwargs["action"] = "DeleteBusinessResource"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DeleteBusinessResourceResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DeleteDeliveryServer(
            self,
            request: models.DeleteDeliveryServerRequest,
            opts: Dict = None,
    ) -> models.DeleteDeliveryServerResponse:
        """
        删除转发服务器，私有化调用path为：capi/LogCenter/DeliveryLog/DeleteDeliveryServer
        """
        
        kwargs = {}
        kwargs["action"] = "DeleteDeliveryServer"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DeleteDeliveryServerResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DeleteDeliveryStrategy(
            self,
            request: models.DeleteDeliveryStrategyRequest,
            opts: Dict = None,
    ) -> models.DeleteDeliveryStrategyResponse:
        """
        删除转发策略，私有化调用path为：capi/LogCenter/DeliveryLog/DeleteDeliveryStrategy
        """
        
        kwargs = {}
        kwargs["action"] = "DeleteDeliveryStrategy"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DeleteDeliveryStrategyResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DeleteDeviceVirtualGroup(
            self,
            request: models.DeleteDeviceVirtualGroupRequest,
            opts: Dict = None,
    ) -> models.DeleteDeviceVirtualGroupResponse:
        """
        删除终端自定义分组，私有化调用path为：/capi/Assets/Device/DeleteDeviceVirtualGroup
        """
        
        kwargs = {}
        kwargs["action"] = "DeleteDeviceVirtualGroup"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DeleteDeviceVirtualGroupResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DeleteINacNetDev(
            self,
            request: models.DeleteINacNetDevRequest,
            opts: Dict = None,
    ) -> models.DeleteINacNetDevResponse:
        """
        删除网络设备
        """
        
        kwargs = {}
        kwargs["action"] = "DeleteINacNetDev"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DeleteINacNetDevResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeAccountGroups(
            self,
            request: models.DescribeAccountGroupsRequest,
            opts: Dict = None,
    ) -> models.DescribeAccountGroupsResponse:
        """
        以分页的方式查询账号分组列表
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeAccountGroups"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeAccountGroupsResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeAccountVirtualGroups(
            self,
            request: models.DescribeAccountVirtualGroupsRequest,
            opts: Dict = None,
    ) -> models.DescribeAccountVirtualGroupsResponse:
        """
        列表账户虚拟组，支持分页，名称搜索，私有化调用path为：capi/Assets/DescribeAccountVirtualGroups，从7.x版本开始支持
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeAccountVirtualGroups"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeAccountVirtualGroupsResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeAggrSoftCategorySoftList(
            self,
            request: models.DescribeAggrSoftCategorySoftListRequest,
            opts: Dict = None,
    ) -> models.DescribeAggrSoftCategorySoftListResponse:
        """
        聚合的分类软件列表
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeAggrSoftCategorySoftList"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeAggrSoftCategorySoftListResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeAggrSoftDetail(
            self,
            request: models.DescribeAggrSoftDetailRequest,
            opts: Dict = None,
    ) -> models.DescribeAggrSoftDetailResponse:
        """
        聚合的软件详情
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeAggrSoftDetail"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeAggrSoftDetailResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeAggrSoftDeviceList(
            self,
            request: models.DescribeAggrSoftDeviceListRequest,
            opts: Dict = None,
    ) -> models.DescribeAggrSoftDeviceListResponse:
        """
        聚合软件的已安装终端列表
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeAggrSoftDeviceList"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeAggrSoftDeviceListResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeBusinessResources(
            self,
            request: models.DescribeBusinessResourcesRequest,
            opts: Dict = None,
    ) -> models.DescribeBusinessResourcesResponse:
        """
        获取业务资源列表
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeBusinessResources"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeBusinessResourcesResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeCompanyDirectoryConfig(
            self,
            request: models.DescribeCompanyDirectoryConfigRequest,
            opts: Dict = None,
    ) -> models.DescribeCompanyDirectoryConfigResponse:
        """
        获取企业目录配置
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeCompanyDirectoryConfig"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeCompanyDirectoryConfigResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeDLPEdgeNodeGroups(
            self,
            request: models.DescribeDLPEdgeNodeGroupsRequest,
            opts: Dict = None,
    ) -> models.DescribeDLPEdgeNodeGroupsResponse:
        """
        查询边缘节点分组，私有化调用path为：capi/Connectors/DescribeDLPEdgeNodeGroups
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeDLPEdgeNodeGroups"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeDLPEdgeNodeGroupsResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeDLPEdgeNodes(
            self,
            request: models.DescribeDLPEdgeNodesRequest,
            opts: Dict = None,
    ) -> models.DescribeDLPEdgeNodesResponse:
        """
        查询边缘节点列表，私有化调用path为：capi/DlpOpenApi/DescribeDLPEdgeNodes
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeDLPEdgeNodes"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeDLPEdgeNodesResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeDLPFileDetectResult(
            self,
            request: models.DescribeDLPFileDetectResultRequest,
            opts: Dict = None,
    ) -> models.DescribeDLPFileDetectResultResponse:
        """
        webservice查询文件检测结果
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeDLPFileDetectResult"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeDLPFileDetectResultResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeDLPFileDetectTaskResult(
            self,
            request: models.DescribeDLPFileDetectTaskResultRequest,
            opts: Dict = None,
    ) -> models.DescribeDLPFileDetectTaskResultResponse:
        """
        查询文件鉴定任务结果
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeDLPFileDetectTaskResult"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeDLPFileDetectTaskResultResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeDeliveryServer(
            self,
            request: models.DescribeDeliveryServerRequest,
            opts: Dict = None,
    ) -> models.DescribeDeliveryServerResponse:
        """
        转发服务器详情，私有化调用path为：capi/LogCenter/DescribeDeliveryServer
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeDeliveryServer"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeDeliveryServerResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeDeliveryStrategy(
            self,
            request: models.DescribeDeliveryStrategyRequest,
            opts: Dict = None,
    ) -> models.DescribeDeliveryStrategyResponse:
        """
        转发策略详情，私有化调用path为：capi/LogCenter/DeliveryLog/DescribeDeliveryStrategy
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeDeliveryStrategy"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeDeliveryStrategyResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeDeviceChildGroups(
            self,
            request: models.DescribeDeviceChildGroupsRequest,
            opts: Dict = None,
    ) -> models.DescribeDeviceChildGroupsResponse:
        """
        查询设备组子分组详情，私有化调用path为：capi/Assets/Device/DescribeDeviceChildGroups
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeDeviceChildGroups"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeDeviceChildGroupsResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeDeviceDetailList(
            self,
            request: models.DescribeDeviceDetailListRequest,
            opts: Dict = None,
    ) -> models.DescribeDeviceDetailListResponse:
        """
        不使用了

        基于软件查看终端详情列表,私有化调用path为：capi/Software/DescribeDeviceDetailList
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeDeviceDetailList"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeDeviceDetailListResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeDeviceHardwareInfoList(
            self,
            request: models.DescribeDeviceHardwareInfoListRequest,
            opts: Dict = None,
    ) -> models.DescribeDeviceHardwareInfoListResponse:
        """
        查询满足条件的查询终端硬件信息列表，私有化调用path为：/capi/Assets/Device/DescribeDeviceHardwareInfoList
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeDeviceHardwareInfoList"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeDeviceHardwareInfoListResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeDeviceInfo(
            self,
            request: models.DescribeDeviceInfoRequest,
            opts: Dict = None,
    ) -> models.DescribeDeviceInfoResponse:
        """
        获取终端进程网络服务信息，私有化调用path为：capi/Assets/Device/DescribeDeviceInfo
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeDeviceInfo"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeDeviceInfoResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeDeviceSecurityInfo(
            self,
            request: models.DescribeDeviceSecurityInfoRequest,
            opts: Dict = None,
    ) -> models.DescribeDeviceSecurityInfoResponse:
        """
        查询指定终端的病毒库版本、漏洞库版本、系统修复引擎版本、防火墙状态和实时防护状态
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeDeviceSecurityInfo"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeDeviceSecurityInfoResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeDeviceVirtualGroups(
            self,
            request: models.DescribeDeviceVirtualGroupsRequest,
            opts: Dict = None,
    ) -> models.DescribeDeviceVirtualGroupsResponse:
        """
        查询终端自定义分组列表，私有化调用path为：/capi/Assets/Device/DescribeDeviceVirtualGroups
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeDeviceVirtualGroups"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeDeviceVirtualGroupsResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeDevices(
            self,
            request: models.DescribeDevicesRequest,
            opts: Dict = None,
    ) -> models.DescribeDevicesResponse:
        """
        查询满足条件的终端数据详情，私有化调用path为：/capi/Assets/Device/DescribeDevices
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeDevices"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeDevicesResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeDirectAccountGroupResources(
            self,
            request: models.DescribeDirectAccountGroupResourcesRequest,
            opts: Dict = None,
    ) -> models.DescribeDirectAccountGroupResourcesResponse:
        """
        列表账户组直接关联的资源，私有化调用path为：capi/NGN/DescribeDirectAccountGroupResources
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeDirectAccountGroupResources"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeDirectAccountGroupResourcesResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeINacNetDeviceList(
            self,
            request: models.DescribeINacNetDeviceListRequest,
            opts: Dict = None,
    ) -> models.DescribeINacNetDeviceListResponse:
        """
        获取网络设备列表
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeINacNetDeviceList"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeINacNetDeviceListResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeLocalAccounts(
            self,
            request: models.DescribeLocalAccountsRequest,
            opts: Dict = None,
    ) -> models.DescribeLocalAccountsResponse:
        """
        获取账号列表，支持分页，模糊搜索，私有化调用path为：/capi/Assets/Account/DescribeLocalAccounts
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeLocalAccounts"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeLocalAccountsResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeProfileFieldsMenu(
            self,
            request: models.DescribeProfileFieldsMenuRequest,
            opts: Dict = None,
    ) -> models.DescribeProfileFieldsMenuResponse:
        """
        查询终端描述字段数据,私有化调用path为：capi/Assets/Device/DescribeProfileFieldsMenu
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeProfileFieldsMenu"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeProfileFieldsMenuResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribePublicEncryptKey(
            self,
            request: models.DescribePublicEncryptKeyRequest,
            opts: Dict = None,
    ) -> models.DescribePublicEncryptKeyResponse:
        """
        获取用于RSA加密的公钥，对敏感数据进行加密传输。
        """
        
        kwargs = {}
        kwargs["action"] = "DescribePublicEncryptKey"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribePublicEncryptKeyResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeResourceGrantedAccountGroups(
            self,
            request: models.DescribeResourceGrantedAccountGroupsRequest,
            opts: Dict = None,
    ) -> models.DescribeResourceGrantedAccountGroupsResponse:
        """
        列表账户组直接关联的资源，私有化调用path为：capi/NGN/DescribeResourceGrantedAccounts
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeResourceGrantedAccountGroups"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeResourceGrantedAccountGroupsResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeResourceGrantedAccounts(
            self,
            request: models.DescribeResourceGrantedAccountsRequest,
            opts: Dict = None,
    ) -> models.DescribeResourceGrantedAccountsResponse:
        """
        列表账户组直接关联的资源，私有化调用path为：capi/NGN/DescribeResourceGrantedAccounts
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeResourceGrantedAccounts"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeResourceGrantedAccountsResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeResourceGrantedVirtualGroups(
            self,
            request: models.DescribeResourceGrantedVirtualGroupsRequest,
            opts: Dict = None,
    ) -> models.DescribeResourceGrantedVirtualGroupsResponse:
        """
        列表账户组直接关联的资源，私有化调用path为：capi/NGN/DescribeResourceGrantedVirtualGroups
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeResourceGrantedVirtualGroups"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeResourceGrantedVirtualGroupsResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeRootAccountGroup(
            self,
            request: models.DescribeRootAccountGroupRequest,
            opts: Dict = None,
    ) -> models.DescribeRootAccountGroupResponse:
        """
        查询账号根分组详情。对应“用户与授权管理”里内置不可见的全网根账号组，所有新建的目录，都挂在该全网根账号组下。
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeRootAccountGroup"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeRootAccountGroupResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeSoftCensusListByDevice(
            self,
            request: models.DescribeSoftCensusListByDeviceRequest,
            opts: Dict = None,
    ) -> models.DescribeSoftCensusListByDeviceResponse:
        """
        查看终端树下的软件列表,私有化调用path为：capi/Software/DescribeSoftCensusListByDevice
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeSoftCensusListByDevice"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeSoftCensusListByDeviceResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeSoftwareInformation(
            self,
            request: models.DescribeSoftwareInformationRequest,
            opts: Dict = None,
    ) -> models.DescribeSoftwareInformationResponse:
        """
        查看指定终端的软件详情列表,私有化调用path为：capi/Software/DescribeSoftwareInformation
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeSoftwareInformation"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeSoftwareInformationResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeVirtualAccounts(
            self,
            request: models.DescribeVirtualAccountsRequest,
            opts: Dict = None,
    ) -> models.DescribeVirtualAccountsResponse:
        """
        列表虚拟组的账户
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeVirtualAccounts"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeVirtualAccountsResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeVirtualDevices(
            self,
            request: models.DescribeVirtualDevicesRequest,
            opts: Dict = None,
    ) -> models.DescribeVirtualDevicesResponse:
        """
        展示自定义分组终端列表，私有化调用path为：/capi/Assets/DescribeVirtualDevices
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeVirtualDevices"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeVirtualDevicesResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ExportDeviceDownloadTask(
            self,
            request: models.ExportDeviceDownloadTaskRequest,
            opts: Dict = None,
    ) -> models.ExportDeviceDownloadTaskResponse:
        """
        创建终端导出任务，私有化调用path为：capi/Assets/Device/ExportDeviceDownloadTask
        """
        
        kwargs = {}
        kwargs["action"] = "ExportDeviceDownloadTask"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ExportDeviceDownloadTaskResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ExportSoftwareInformationList(
            self,
            request: models.ExportSoftwareInformationListRequest,
            opts: Dict = None,
    ) -> models.ExportSoftwareInformationListResponse:
        """
        导出基于指定终端查看软件信息详情列表查询,私有化调用path为：capi/Software/ExportSoftwareInformationList
        """
        
        kwargs = {}
        kwargs["action"] = "ExportSoftwareInformationList"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ExportSoftwareInformationListResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def GrantResourcesByAccountGroups(
            self,
            request: models.GrantResourcesByAccountGroupsRequest,
            opts: Dict = None,
    ) -> models.GrantResourcesByAccountGroupsResponse:
        """
        添加资源授权到账号组
        """
        
        kwargs = {}
        kwargs["action"] = "GrantResourcesByAccountGroups"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.GrantResourcesByAccountGroupsResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def GrantResourcesByAccounts(
            self,
            request: models.GrantResourcesByAccountsRequest,
            opts: Dict = None,
    ) -> models.GrantResourcesByAccountsResponse:
        """
        添加资源授权到账号组
        """
        
        kwargs = {}
        kwargs["action"] = "GrantResourcesByAccounts"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.GrantResourcesByAccountsResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def GrantResourcesByVirtualGroups(
            self,
            request: models.GrantResourcesByVirtualGroupsRequest,
            opts: Dict = None,
    ) -> models.GrantResourcesByVirtualGroupsResponse:
        """
        添加资源授权到账号组
        """
        
        kwargs = {}
        kwargs["action"] = "GrantResourcesByVirtualGroups"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.GrantResourcesByVirtualGroupsResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ModifyBusinessResource(
            self,
            request: models.ModifyBusinessResourceRequest,
            opts: Dict = None,
    ) -> models.ModifyBusinessResourceResponse:
        """
        修改业务资源，会对一些必填参数进行校验和参数合法性校验，修改业务资源时，先调用下校验相同业务资源接口，看资源是不是有冲突。修改时也会做校验，但没有返回对应的异常信息
        """
        
        kwargs = {}
        kwargs["action"] = "ModifyBusinessResource"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ModifyBusinessResourceResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ModifyCompanyDirectoryConfig(
            self,
            request: models.ModifyCompanyDirectoryConfigRequest,
            opts: Dict = None,
    ) -> models.ModifyCompanyDirectoryConfigResponse:
        """
        编辑企业目录配置
        """
        
        kwargs = {}
        kwargs["action"] = "ModifyCompanyDirectoryConfig"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ModifyCompanyDirectoryConfigResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ModifyDeliveryServer(
            self,
            request: models.ModifyDeliveryServerRequest,
            opts: Dict = None,
    ) -> models.ModifyDeliveryServerResponse:
        """
        创建或编辑日志转发服务器，私有化调用path为：capi/LogCenter/DeliveryLog/ModifyDeliveryServer
        """
        
        kwargs = {}
        kwargs["action"] = "ModifyDeliveryServer"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ModifyDeliveryServerResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ModifyDeliveryStrategy(
            self,
            request: models.ModifyDeliveryStrategyRequest,
            opts: Dict = None,
    ) -> models.ModifyDeliveryStrategyResponse:
        """
        创建或编辑日志转发策略，私有化调用path为：capi/LogCenter/DeliveryLog/ModifyDeliveryStrategy
        """
        
        kwargs = {}
        kwargs["action"] = "ModifyDeliveryStrategy"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ModifyDeliveryStrategyResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ModifyDeviceTrustStatus(
            self,
            request: models.ModifyDeviceTrustStatusRequest,
            opts: Dict = None,
    ) -> models.ModifyDeviceTrustStatusResponse:
        """
        给接入设备加黑加白,私有化调用path为：capi/NGN/ModifyDeviceTrustStatus
        """
        
        kwargs = {}
        kwargs["action"] = "ModifyDeviceTrustStatus"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ModifyDeviceTrustStatusResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ModifyINacNetDevConfig(
            self,
            request: models.ModifyINacNetDevConfigRequest,
            opts: Dict = None,
    ) -> models.ModifyINacNetDevConfigResponse:
        """
        修改网络设备配置
        """
        
        kwargs = {}
        kwargs["action"] = "ModifyINacNetDevConfig"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ModifyINacNetDevConfigResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ModifyVirtualDeviceGroups(
            self,
            request: models.ModifyVirtualDeviceGroupsRequest,
            opts: Dict = None,
    ) -> models.ModifyVirtualDeviceGroupsResponse:
        """
        终端自定义分组批量增减终端，私有化调用path为：/capi/Assets/Device/ModifyVirtualDeviceGroups
        """
        
        kwargs = {}
        kwargs["action"] = "ModifyVirtualDeviceGroups"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ModifyVirtualDeviceGroupsResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def UnbindVirtualAccounts(
            self,
            request: models.UnbindVirtualAccountsRequest,
            opts: Dict = None,
    ) -> models.UnbindVirtualAccountsResponse:
        """
        取消关联账户到虚拟组上，支持批量，私有化调用path为：capi/Assets/UnbindVirtualAccount，从7.x版本开始支持
        """
        
        kwargs = {}
        kwargs["action"] = "UnbindVirtualAccounts"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.UnbindVirtualAccountsResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)