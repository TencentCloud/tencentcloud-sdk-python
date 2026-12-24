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

import json

from tencentcloud.common.exception.tencent_cloud_sdk_exception import TencentCloudSDKException
from tencentcloud.common.abstract_client import AbstractClient
from tencentcloud.ioa.v20220601 import models


class IoaClient(AbstractClient):
    _apiVersion = '2022-06-01'
    _endpoint = 'ioa.tencentcloudapi.com'
    _service = 'ioa'


    def BindBusinessResourceConnectorGroup(self, request):
        r"""saas版本，创建/修改业务资源后，调用绑定连接器接口，私有化调用path为：capi/GatewayResource/BindBusinessResourceConnectorGroup

        :param request: Request instance for BindBusinessResourceConnectorGroup.
        :type request: :class:`tencentcloud.ioa.v20220601.models.BindBusinessResourceConnectorGroupRequest`
        :rtype: :class:`tencentcloud.ioa.v20220601.models.BindBusinessResourceConnectorGroupResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("BindBusinessResourceConnectorGroup", params, headers=headers)
            response = json.loads(body)
            model = models.BindBusinessResourceConnectorGroupResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def BindVirtualAccounts(self, request):
        r"""关联账户到虚拟组上，支持批量，私有化调用path为：capi/Assets/BindVirtualAccount，从7.x版本开始支持

        :param request: Request instance for BindVirtualAccounts.
        :type request: :class:`tencentcloud.ioa.v20220601.models.BindVirtualAccountsRequest`
        :rtype: :class:`tencentcloud.ioa.v20220601.models.BindVirtualAccountsResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("BindVirtualAccounts", params, headers=headers)
            response = json.loads(body)
            model = models.BindVirtualAccountsResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def CreateBusinessResource(self, request):
        r"""创建业务资源，会对一些必填参数进行校验和参数合法性校验，创建业务资源时，先调用下校验相同业务资源接口，看资源是不是有冲突。创建时也会做校验，但没有返回对应的异常信息

        :param request: Request instance for CreateBusinessResource.
        :type request: :class:`tencentcloud.ioa.v20220601.models.CreateBusinessResourceRequest`
        :rtype: :class:`tencentcloud.ioa.v20220601.models.CreateBusinessResourceResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("CreateBusinessResource", params, headers=headers)
            response = json.loads(body)
            model = models.CreateBusinessResourceResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def CreateCompanyDirectoryConfig(self, request):
        r"""创建企业目录配置

        :param request: Request instance for CreateCompanyDirectoryConfig.
        :type request: :class:`tencentcloud.ioa.v20220601.models.CreateCompanyDirectoryConfigRequest`
        :rtype: :class:`tencentcloud.ioa.v20220601.models.CreateCompanyDirectoryConfigResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("CreateCompanyDirectoryConfig", params, headers=headers)
            response = json.loads(body)
            model = models.CreateCompanyDirectoryConfigResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def CreateDLPFileDetectTask(self, request):
        r"""创建文件鉴定任务，私有化调用path为：capi/DlpOpenApi/CreateDLPFileDetectTask

        :param request: Request instance for CreateDLPFileDetectTask.
        :type request: :class:`tencentcloud.ioa.v20220601.models.CreateDLPFileDetectTaskRequest`
        :rtype: :class:`tencentcloud.ioa.v20220601.models.CreateDLPFileDetectTaskResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("CreateDLPFileDetectTask", params, headers=headers)
            response = json.loads(body)
            model = models.CreateDLPFileDetectTaskResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def CreateDLPFileDetectionTask(self, request):
        r"""提交送检任务

        :param request: Request instance for CreateDLPFileDetectionTask.
        :type request: :class:`tencentcloud.ioa.v20220601.models.CreateDLPFileDetectionTaskRequest`
        :rtype: :class:`tencentcloud.ioa.v20220601.models.CreateDLPFileDetectionTaskResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("CreateDLPFileDetectionTask", params, headers=headers)
            response = json.loads(body)
            model = models.CreateDLPFileDetectionTaskResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def CreateDeviceTask(self, request):
        r"""创建获取终端进程网络服务信息任务，私有化调用path为：capi/Assets/Device/DescribeDeviceInfo

        :param request: Request instance for CreateDeviceTask.
        :type request: :class:`tencentcloud.ioa.v20220601.models.CreateDeviceTaskRequest`
        :rtype: :class:`tencentcloud.ioa.v20220601.models.CreateDeviceTaskResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("CreateDeviceTask", params, headers=headers)
            response = json.loads(body)
            model = models.CreateDeviceTaskResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def CreateDeviceVirtualGroup(self, request):
        r"""创建终端自定义分组，私有化调用path为：/capi/Assets/Device/CreateDeviceVirtualGroup

        :param request: Request instance for CreateDeviceVirtualGroup.
        :type request: :class:`tencentcloud.ioa.v20220601.models.CreateDeviceVirtualGroupRequest`
        :rtype: :class:`tencentcloud.ioa.v20220601.models.CreateDeviceVirtualGroupResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("CreateDeviceVirtualGroup", params, headers=headers)
            response = json.loads(body)
            model = models.CreateDeviceVirtualGroupResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def CreateINacNetDev(self, request):
        r"""创建网络设备

        :param request: Request instance for CreateINacNetDev.
        :type request: :class:`tencentcloud.ioa.v20220601.models.CreateINacNetDevRequest`
        :rtype: :class:`tencentcloud.ioa.v20220601.models.CreateINacNetDevResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("CreateINacNetDev", params, headers=headers)
            response = json.loads(body)
            model = models.CreateINacNetDevResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def CreatePrivilegeCode(self, request):
        r"""生成特权码，私有化调用path为：capi/Assets/Device/CreatePrivilegeCode，生成的特权码、卸载码，仅对该设备当天有效

        :param request: Request instance for CreatePrivilegeCode.
        :type request: :class:`tencentcloud.ioa.v20220601.models.CreatePrivilegeCodeRequest`
        :rtype: :class:`tencentcloud.ioa.v20220601.models.CreatePrivilegeCodeResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("CreatePrivilegeCode", params, headers=headers)
            response = json.loads(body)
            model = models.CreatePrivilegeCodeResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DeleteAccountGroup(self, request):
        r"""管理员在目录管理页面删除一个分组，私有化调用path为：capi/Assets/DeleteAccountGroup

        :param request: Request instance for DeleteAccountGroup.
        :type request: :class:`tencentcloud.ioa.v20220601.models.DeleteAccountGroupRequest`
        :rtype: :class:`tencentcloud.ioa.v20220601.models.DeleteAccountGroupResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DeleteAccountGroup", params, headers=headers)
            response = json.loads(body)
            model = models.DeleteAccountGroupResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DeleteAccountGroupResources(self, request):
        r"""删除账户组资源授权，私有化调用path为：capi/NGN/DeleteAccountGroupResources

        :param request: Request instance for DeleteAccountGroupResources.
        :type request: :class:`tencentcloud.ioa.v20220601.models.DeleteAccountGroupResourcesRequest`
        :rtype: :class:`tencentcloud.ioa.v20220601.models.DeleteAccountGroupResourcesResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DeleteAccountGroupResources", params, headers=headers)
            response = json.loads(body)
            model = models.DeleteAccountGroupResourcesResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DeleteBusinessResource(self, request):
        r"""删除对应的业务资源，会进行权限校验,私有化调用path为：capi/GatewayResource/DeleteBusinessResource

        :param request: Request instance for DeleteBusinessResource.
        :type request: :class:`tencentcloud.ioa.v20220601.models.DeleteBusinessResourceRequest`
        :rtype: :class:`tencentcloud.ioa.v20220601.models.DeleteBusinessResourceResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DeleteBusinessResource", params, headers=headers)
            response = json.loads(body)
            model = models.DeleteBusinessResourceResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DeleteDeliveryServer(self, request):
        r"""删除转发服务器，私有化调用path为：capi/LogCenter/DeliveryLog/DeleteDeliveryServer

        :param request: Request instance for DeleteDeliveryServer.
        :type request: :class:`tencentcloud.ioa.v20220601.models.DeleteDeliveryServerRequest`
        :rtype: :class:`tencentcloud.ioa.v20220601.models.DeleteDeliveryServerResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DeleteDeliveryServer", params, headers=headers)
            response = json.loads(body)
            model = models.DeleteDeliveryServerResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DeleteDeliveryStrategy(self, request):
        r"""删除转发策略，私有化调用path为：capi/LogCenter/DeliveryLog/DeleteDeliveryStrategy

        :param request: Request instance for DeleteDeliveryStrategy.
        :type request: :class:`tencentcloud.ioa.v20220601.models.DeleteDeliveryStrategyRequest`
        :rtype: :class:`tencentcloud.ioa.v20220601.models.DeleteDeliveryStrategyResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DeleteDeliveryStrategy", params, headers=headers)
            response = json.loads(body)
            model = models.DeleteDeliveryStrategyResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DeleteDeviceVirtualGroup(self, request):
        r"""删除终端自定义分组，私有化调用path为：/capi/Assets/Device/DeleteDeviceVirtualGroup

        :param request: Request instance for DeleteDeviceVirtualGroup.
        :type request: :class:`tencentcloud.ioa.v20220601.models.DeleteDeviceVirtualGroupRequest`
        :rtype: :class:`tencentcloud.ioa.v20220601.models.DeleteDeviceVirtualGroupResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DeleteDeviceVirtualGroup", params, headers=headers)
            response = json.loads(body)
            model = models.DeleteDeviceVirtualGroupResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DeleteINacNetDev(self, request):
        r"""删除网络设备

        :param request: Request instance for DeleteINacNetDev.
        :type request: :class:`tencentcloud.ioa.v20220601.models.DeleteINacNetDevRequest`
        :rtype: :class:`tencentcloud.ioa.v20220601.models.DeleteINacNetDevResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DeleteINacNetDev", params, headers=headers)
            response = json.loads(body)
            model = models.DeleteINacNetDevResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeAccountGroups(self, request):
        r"""以分页的方式查询账号分组列表

        :param request: Request instance for DescribeAccountGroups.
        :type request: :class:`tencentcloud.ioa.v20220601.models.DescribeAccountGroupsRequest`
        :rtype: :class:`tencentcloud.ioa.v20220601.models.DescribeAccountGroupsResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeAccountGroups", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeAccountGroupsResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeAccountVirtualGroups(self, request):
        r"""列表账户虚拟组，支持分页，名称搜索，私有化调用path为：capi/Assets/DescribeAccountVirtualGroups，从7.x版本开始支持

        :param request: Request instance for DescribeAccountVirtualGroups.
        :type request: :class:`tencentcloud.ioa.v20220601.models.DescribeAccountVirtualGroupsRequest`
        :rtype: :class:`tencentcloud.ioa.v20220601.models.DescribeAccountVirtualGroupsResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeAccountVirtualGroups", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeAccountVirtualGroupsResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeAggrSoftCategorySoftList(self, request):
        r"""聚合的分类软件列表

        :param request: Request instance for DescribeAggrSoftCategorySoftList.
        :type request: :class:`tencentcloud.ioa.v20220601.models.DescribeAggrSoftCategorySoftListRequest`
        :rtype: :class:`tencentcloud.ioa.v20220601.models.DescribeAggrSoftCategorySoftListResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeAggrSoftCategorySoftList", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeAggrSoftCategorySoftListResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeAggrSoftDetail(self, request):
        r"""聚合的软件详情

        :param request: Request instance for DescribeAggrSoftDetail.
        :type request: :class:`tencentcloud.ioa.v20220601.models.DescribeAggrSoftDetailRequest`
        :rtype: :class:`tencentcloud.ioa.v20220601.models.DescribeAggrSoftDetailResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeAggrSoftDetail", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeAggrSoftDetailResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeAggrSoftDeviceList(self, request):
        r"""聚合软件的已安装终端列表

        :param request: Request instance for DescribeAggrSoftDeviceList.
        :type request: :class:`tencentcloud.ioa.v20220601.models.DescribeAggrSoftDeviceListRequest`
        :rtype: :class:`tencentcloud.ioa.v20220601.models.DescribeAggrSoftDeviceListResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeAggrSoftDeviceList", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeAggrSoftDeviceListResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeBusinessResources(self, request):
        r"""获取业务资源列表

        :param request: Request instance for DescribeBusinessResources.
        :type request: :class:`tencentcloud.ioa.v20220601.models.DescribeBusinessResourcesRequest`
        :rtype: :class:`tencentcloud.ioa.v20220601.models.DescribeBusinessResourcesResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeBusinessResources", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeBusinessResourcesResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeCompanyDirectoryConfig(self, request):
        r"""获取企业目录配置

        :param request: Request instance for DescribeCompanyDirectoryConfig.
        :type request: :class:`tencentcloud.ioa.v20220601.models.DescribeCompanyDirectoryConfigRequest`
        :rtype: :class:`tencentcloud.ioa.v20220601.models.DescribeCompanyDirectoryConfigResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeCompanyDirectoryConfig", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeCompanyDirectoryConfigResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeDLPEdgeNodeGroups(self, request):
        r"""查询边缘节点分组，私有化调用path为：capi/Connectors/DescribeDLPEdgeNodeGroups

        :param request: Request instance for DescribeDLPEdgeNodeGroups.
        :type request: :class:`tencentcloud.ioa.v20220601.models.DescribeDLPEdgeNodeGroupsRequest`
        :rtype: :class:`tencentcloud.ioa.v20220601.models.DescribeDLPEdgeNodeGroupsResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeDLPEdgeNodeGroups", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeDLPEdgeNodeGroupsResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeDLPEdgeNodes(self, request):
        r"""查询边缘节点列表，私有化调用path为：capi/DlpOpenApi/DescribeDLPEdgeNodes

        :param request: Request instance for DescribeDLPEdgeNodes.
        :type request: :class:`tencentcloud.ioa.v20220601.models.DescribeDLPEdgeNodesRequest`
        :rtype: :class:`tencentcloud.ioa.v20220601.models.DescribeDLPEdgeNodesResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeDLPEdgeNodes", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeDLPEdgeNodesResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeDLPFileDetectResult(self, request):
        r"""webservice查询文件检测结果

        :param request: Request instance for DescribeDLPFileDetectResult.
        :type request: :class:`tencentcloud.ioa.v20220601.models.DescribeDLPFileDetectResultRequest`
        :rtype: :class:`tencentcloud.ioa.v20220601.models.DescribeDLPFileDetectResultResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeDLPFileDetectResult", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeDLPFileDetectResultResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeDLPFileDetectTaskResult(self, request):
        r"""查询文件鉴定任务结果

        :param request: Request instance for DescribeDLPFileDetectTaskResult.
        :type request: :class:`tencentcloud.ioa.v20220601.models.DescribeDLPFileDetectTaskResultRequest`
        :rtype: :class:`tencentcloud.ioa.v20220601.models.DescribeDLPFileDetectTaskResultResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeDLPFileDetectTaskResult", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeDLPFileDetectTaskResultResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeDeliveryServer(self, request):
        r"""转发服务器详情，私有化调用path为：capi/LogCenter/DescribeDeliveryServer

        :param request: Request instance for DescribeDeliveryServer.
        :type request: :class:`tencentcloud.ioa.v20220601.models.DescribeDeliveryServerRequest`
        :rtype: :class:`tencentcloud.ioa.v20220601.models.DescribeDeliveryServerResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeDeliveryServer", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeDeliveryServerResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeDeliveryStrategy(self, request):
        r"""转发策略详情，私有化调用path为：capi/LogCenter/DeliveryLog/DescribeDeliveryStrategy

        :param request: Request instance for DescribeDeliveryStrategy.
        :type request: :class:`tencentcloud.ioa.v20220601.models.DescribeDeliveryStrategyRequest`
        :rtype: :class:`tencentcloud.ioa.v20220601.models.DescribeDeliveryStrategyResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeDeliveryStrategy", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeDeliveryStrategyResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeDeviceChildGroups(self, request):
        r"""查询设备组子分组详情，私有化调用path为：capi/Assets/Device/DescribeDeviceChildGroups

        :param request: Request instance for DescribeDeviceChildGroups.
        :type request: :class:`tencentcloud.ioa.v20220601.models.DescribeDeviceChildGroupsRequest`
        :rtype: :class:`tencentcloud.ioa.v20220601.models.DescribeDeviceChildGroupsResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeDeviceChildGroups", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeDeviceChildGroupsResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeDeviceDetailList(self, request):
        r"""不使用了

        基于软件查看终端详情列表,私有化调用path为：capi/Software/DescribeDeviceDetailList

        :param request: Request instance for DescribeDeviceDetailList.
        :type request: :class:`tencentcloud.ioa.v20220601.models.DescribeDeviceDetailListRequest`
        :rtype: :class:`tencentcloud.ioa.v20220601.models.DescribeDeviceDetailListResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeDeviceDetailList", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeDeviceDetailListResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeDeviceHardwareInfoList(self, request):
        r"""查询满足条件的查询终端硬件信息列表，私有化调用path为：/capi/Assets/Device/DescribeDeviceHardwareInfoList

        :param request: Request instance for DescribeDeviceHardwareInfoList.
        :type request: :class:`tencentcloud.ioa.v20220601.models.DescribeDeviceHardwareInfoListRequest`
        :rtype: :class:`tencentcloud.ioa.v20220601.models.DescribeDeviceHardwareInfoListResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeDeviceHardwareInfoList", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeDeviceHardwareInfoListResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeDeviceInfo(self, request):
        r"""获取终端进程网络服务信息，私有化调用path为：capi/Assets/Device/DescribeDeviceInfo

        :param request: Request instance for DescribeDeviceInfo.
        :type request: :class:`tencentcloud.ioa.v20220601.models.DescribeDeviceInfoRequest`
        :rtype: :class:`tencentcloud.ioa.v20220601.models.DescribeDeviceInfoResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeDeviceInfo", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeDeviceInfoResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeDeviceSecurityInfo(self, request):
        r"""查询指定终端的病毒库版本、漏洞库版本、系统修复引擎版本、防火墙状态和实时防护状态

        :param request: Request instance for DescribeDeviceSecurityInfo.
        :type request: :class:`tencentcloud.ioa.v20220601.models.DescribeDeviceSecurityInfoRequest`
        :rtype: :class:`tencentcloud.ioa.v20220601.models.DescribeDeviceSecurityInfoResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeDeviceSecurityInfo", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeDeviceSecurityInfoResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeDeviceVirtualGroups(self, request):
        r"""查询终端自定义分组列表，私有化调用path为：/capi/Assets/Device/DescribeDeviceVirtualGroups

        :param request: Request instance for DescribeDeviceVirtualGroups.
        :type request: :class:`tencentcloud.ioa.v20220601.models.DescribeDeviceVirtualGroupsRequest`
        :rtype: :class:`tencentcloud.ioa.v20220601.models.DescribeDeviceVirtualGroupsResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeDeviceVirtualGroups", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeDeviceVirtualGroupsResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeDevices(self, request):
        r"""查询满足条件的终端数据详情，私有化调用path为：/capi/Assets/Device/DescribeDevices

        :param request: Request instance for DescribeDevices.
        :type request: :class:`tencentcloud.ioa.v20220601.models.DescribeDevicesRequest`
        :rtype: :class:`tencentcloud.ioa.v20220601.models.DescribeDevicesResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeDevices", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeDevicesResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeDirectAccountGroupResources(self, request):
        r"""列表账户组直接关联的资源，私有化调用path为：capi/NGN/DescribeDirectAccountGroupResources

        :param request: Request instance for DescribeDirectAccountGroupResources.
        :type request: :class:`tencentcloud.ioa.v20220601.models.DescribeDirectAccountGroupResourcesRequest`
        :rtype: :class:`tencentcloud.ioa.v20220601.models.DescribeDirectAccountGroupResourcesResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeDirectAccountGroupResources", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeDirectAccountGroupResourcesResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeINacNetDeviceList(self, request):
        r"""获取网络设备列表

        :param request: Request instance for DescribeINacNetDeviceList.
        :type request: :class:`tencentcloud.ioa.v20220601.models.DescribeINacNetDeviceListRequest`
        :rtype: :class:`tencentcloud.ioa.v20220601.models.DescribeINacNetDeviceListResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeINacNetDeviceList", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeINacNetDeviceListResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeLocalAccounts(self, request):
        r"""获取账号列表，支持分页，模糊搜索，私有化调用path为：/capi/Assets/Account/DescribeLocalAccounts

        :param request: Request instance for DescribeLocalAccounts.
        :type request: :class:`tencentcloud.ioa.v20220601.models.DescribeLocalAccountsRequest`
        :rtype: :class:`tencentcloud.ioa.v20220601.models.DescribeLocalAccountsResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeLocalAccounts", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeLocalAccountsResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeProfileFieldsMenu(self, request):
        r"""查询终端描述字段数据,私有化调用path为：capi/Assets/Device/DescribeProfileFieldsMenu

        :param request: Request instance for DescribeProfileFieldsMenu.
        :type request: :class:`tencentcloud.ioa.v20220601.models.DescribeProfileFieldsMenuRequest`
        :rtype: :class:`tencentcloud.ioa.v20220601.models.DescribeProfileFieldsMenuResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeProfileFieldsMenu", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeProfileFieldsMenuResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribePublicEncryptKey(self, request):
        r"""获取用于RSA加密的公钥，对敏感数据进行加密传输。

        :param request: Request instance for DescribePublicEncryptKey.
        :type request: :class:`tencentcloud.ioa.v20220601.models.DescribePublicEncryptKeyRequest`
        :rtype: :class:`tencentcloud.ioa.v20220601.models.DescribePublicEncryptKeyResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribePublicEncryptKey", params, headers=headers)
            response = json.loads(body)
            model = models.DescribePublicEncryptKeyResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeResourceGrantedAccountGroups(self, request):
        r"""列表账户组直接关联的资源，私有化调用path为：capi/NGN/DescribeResourceGrantedAccounts

        :param request: Request instance for DescribeResourceGrantedAccountGroups.
        :type request: :class:`tencentcloud.ioa.v20220601.models.DescribeResourceGrantedAccountGroupsRequest`
        :rtype: :class:`tencentcloud.ioa.v20220601.models.DescribeResourceGrantedAccountGroupsResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeResourceGrantedAccountGroups", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeResourceGrantedAccountGroupsResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeResourceGrantedAccounts(self, request):
        r"""列表账户组直接关联的资源，私有化调用path为：capi/NGN/DescribeResourceGrantedAccounts

        :param request: Request instance for DescribeResourceGrantedAccounts.
        :type request: :class:`tencentcloud.ioa.v20220601.models.DescribeResourceGrantedAccountsRequest`
        :rtype: :class:`tencentcloud.ioa.v20220601.models.DescribeResourceGrantedAccountsResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeResourceGrantedAccounts", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeResourceGrantedAccountsResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeResourceGrantedVirtualGroups(self, request):
        r"""列表账户组直接关联的资源，私有化调用path为：capi/NGN/DescribeResourceGrantedVirtualGroups

        :param request: Request instance for DescribeResourceGrantedVirtualGroups.
        :type request: :class:`tencentcloud.ioa.v20220601.models.DescribeResourceGrantedVirtualGroupsRequest`
        :rtype: :class:`tencentcloud.ioa.v20220601.models.DescribeResourceGrantedVirtualGroupsResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeResourceGrantedVirtualGroups", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeResourceGrantedVirtualGroupsResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeRootAccountGroup(self, request):
        r"""查询账号根分组详情。对应“用户与授权管理”里内置不可见的全网根账号组，所有新建的目录，都挂在该全网根账号组下。

        :param request: Request instance for DescribeRootAccountGroup.
        :type request: :class:`tencentcloud.ioa.v20220601.models.DescribeRootAccountGroupRequest`
        :rtype: :class:`tencentcloud.ioa.v20220601.models.DescribeRootAccountGroupResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeRootAccountGroup", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeRootAccountGroupResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeSoftCensusListByDevice(self, request):
        r"""查看终端树下的软件列表,私有化调用path为：capi/Software/DescribeSoftCensusListByDevice

        :param request: Request instance for DescribeSoftCensusListByDevice.
        :type request: :class:`tencentcloud.ioa.v20220601.models.DescribeSoftCensusListByDeviceRequest`
        :rtype: :class:`tencentcloud.ioa.v20220601.models.DescribeSoftCensusListByDeviceResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeSoftCensusListByDevice", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeSoftCensusListByDeviceResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeSoftwareInformation(self, request):
        r"""查看指定终端的软件详情列表,私有化调用path为：capi/Software/DescribeSoftwareInformation

        :param request: Request instance for DescribeSoftwareInformation.
        :type request: :class:`tencentcloud.ioa.v20220601.models.DescribeSoftwareInformationRequest`
        :rtype: :class:`tencentcloud.ioa.v20220601.models.DescribeSoftwareInformationResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeSoftwareInformation", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeSoftwareInformationResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeVirtualAccounts(self, request):
        r"""列表虚拟组的账户

        :param request: Request instance for DescribeVirtualAccounts.
        :type request: :class:`tencentcloud.ioa.v20220601.models.DescribeVirtualAccountsRequest`
        :rtype: :class:`tencentcloud.ioa.v20220601.models.DescribeVirtualAccountsResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeVirtualAccounts", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeVirtualAccountsResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeVirtualDevices(self, request):
        r"""展示自定义分组终端列表，私有化调用path为：/capi/Assets/DescribeVirtualDevices

        :param request: Request instance for DescribeVirtualDevices.
        :type request: :class:`tencentcloud.ioa.v20220601.models.DescribeVirtualDevicesRequest`
        :rtype: :class:`tencentcloud.ioa.v20220601.models.DescribeVirtualDevicesResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeVirtualDevices", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeVirtualDevicesResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def ExportDeviceDownloadTask(self, request):
        r"""创建终端导出任务，私有化调用path为：capi/Assets/Device/ExportDeviceDownloadTask

        :param request: Request instance for ExportDeviceDownloadTask.
        :type request: :class:`tencentcloud.ioa.v20220601.models.ExportDeviceDownloadTaskRequest`
        :rtype: :class:`tencentcloud.ioa.v20220601.models.ExportDeviceDownloadTaskResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("ExportDeviceDownloadTask", params, headers=headers)
            response = json.loads(body)
            model = models.ExportDeviceDownloadTaskResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def ExportSoftwareInformationList(self, request):
        r"""导出基于指定终端查看软件信息详情列表查询,私有化调用path为：capi/Software/ExportSoftwareInformationList

        :param request: Request instance for ExportSoftwareInformationList.
        :type request: :class:`tencentcloud.ioa.v20220601.models.ExportSoftwareInformationListRequest`
        :rtype: :class:`tencentcloud.ioa.v20220601.models.ExportSoftwareInformationListResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("ExportSoftwareInformationList", params, headers=headers)
            response = json.loads(body)
            model = models.ExportSoftwareInformationListResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def GrantResourcesByAccountGroups(self, request):
        r"""添加资源授权到账号组

        :param request: Request instance for GrantResourcesByAccountGroups.
        :type request: :class:`tencentcloud.ioa.v20220601.models.GrantResourcesByAccountGroupsRequest`
        :rtype: :class:`tencentcloud.ioa.v20220601.models.GrantResourcesByAccountGroupsResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("GrantResourcesByAccountGroups", params, headers=headers)
            response = json.loads(body)
            model = models.GrantResourcesByAccountGroupsResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def GrantResourcesByAccounts(self, request):
        r"""添加资源授权到账号组

        :param request: Request instance for GrantResourcesByAccounts.
        :type request: :class:`tencentcloud.ioa.v20220601.models.GrantResourcesByAccountsRequest`
        :rtype: :class:`tencentcloud.ioa.v20220601.models.GrantResourcesByAccountsResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("GrantResourcesByAccounts", params, headers=headers)
            response = json.loads(body)
            model = models.GrantResourcesByAccountsResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def GrantResourcesByVirtualGroups(self, request):
        r"""添加资源授权到账号组

        :param request: Request instance for GrantResourcesByVirtualGroups.
        :type request: :class:`tencentcloud.ioa.v20220601.models.GrantResourcesByVirtualGroupsRequest`
        :rtype: :class:`tencentcloud.ioa.v20220601.models.GrantResourcesByVirtualGroupsResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("GrantResourcesByVirtualGroups", params, headers=headers)
            response = json.loads(body)
            model = models.GrantResourcesByVirtualGroupsResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def ModifyBusinessResource(self, request):
        r"""修改业务资源，会对一些必填参数进行校验和参数合法性校验，修改业务资源时，先调用下校验相同业务资源接口，看资源是不是有冲突。修改时也会做校验，但没有返回对应的异常信息

        :param request: Request instance for ModifyBusinessResource.
        :type request: :class:`tencentcloud.ioa.v20220601.models.ModifyBusinessResourceRequest`
        :rtype: :class:`tencentcloud.ioa.v20220601.models.ModifyBusinessResourceResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("ModifyBusinessResource", params, headers=headers)
            response = json.loads(body)
            model = models.ModifyBusinessResourceResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def ModifyCompanyDirectoryConfig(self, request):
        r"""编辑企业目录配置

        :param request: Request instance for ModifyCompanyDirectoryConfig.
        :type request: :class:`tencentcloud.ioa.v20220601.models.ModifyCompanyDirectoryConfigRequest`
        :rtype: :class:`tencentcloud.ioa.v20220601.models.ModifyCompanyDirectoryConfigResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("ModifyCompanyDirectoryConfig", params, headers=headers)
            response = json.loads(body)
            model = models.ModifyCompanyDirectoryConfigResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def ModifyDeliveryServer(self, request):
        r"""创建或编辑日志转发服务器，私有化调用path为：capi/LogCenter/DeliveryLog/ModifyDeliveryServer

        :param request: Request instance for ModifyDeliveryServer.
        :type request: :class:`tencentcloud.ioa.v20220601.models.ModifyDeliveryServerRequest`
        :rtype: :class:`tencentcloud.ioa.v20220601.models.ModifyDeliveryServerResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("ModifyDeliveryServer", params, headers=headers)
            response = json.loads(body)
            model = models.ModifyDeliveryServerResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def ModifyDeliveryStrategy(self, request):
        r"""创建或编辑日志转发策略，私有化调用path为：capi/LogCenter/DeliveryLog/ModifyDeliveryStrategy

        :param request: Request instance for ModifyDeliveryStrategy.
        :type request: :class:`tencentcloud.ioa.v20220601.models.ModifyDeliveryStrategyRequest`
        :rtype: :class:`tencentcloud.ioa.v20220601.models.ModifyDeliveryStrategyResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("ModifyDeliveryStrategy", params, headers=headers)
            response = json.loads(body)
            model = models.ModifyDeliveryStrategyResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def ModifyDeviceTrustStatus(self, request):
        r"""给接入设备加黑加白,私有化调用path为：capi/NGN/ModifyDeviceTrustStatus

        :param request: Request instance for ModifyDeviceTrustStatus.
        :type request: :class:`tencentcloud.ioa.v20220601.models.ModifyDeviceTrustStatusRequest`
        :rtype: :class:`tencentcloud.ioa.v20220601.models.ModifyDeviceTrustStatusResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("ModifyDeviceTrustStatus", params, headers=headers)
            response = json.loads(body)
            model = models.ModifyDeviceTrustStatusResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def ModifyINacNetDevConfig(self, request):
        r"""修改网络设备配置

        :param request: Request instance for ModifyINacNetDevConfig.
        :type request: :class:`tencentcloud.ioa.v20220601.models.ModifyINacNetDevConfigRequest`
        :rtype: :class:`tencentcloud.ioa.v20220601.models.ModifyINacNetDevConfigResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("ModifyINacNetDevConfig", params, headers=headers)
            response = json.loads(body)
            model = models.ModifyINacNetDevConfigResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def ModifyVirtualDeviceGroups(self, request):
        r"""终端自定义分组批量增减终端，私有化调用path为：/capi/Assets/Device/ModifyVirtualDeviceGroups

        :param request: Request instance for ModifyVirtualDeviceGroups.
        :type request: :class:`tencentcloud.ioa.v20220601.models.ModifyVirtualDeviceGroupsRequest`
        :rtype: :class:`tencentcloud.ioa.v20220601.models.ModifyVirtualDeviceGroupsResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("ModifyVirtualDeviceGroups", params, headers=headers)
            response = json.loads(body)
            model = models.ModifyVirtualDeviceGroupsResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def UnbindVirtualAccounts(self, request):
        r"""取消关联账户到虚拟组上，支持批量，私有化调用path为：capi/Assets/UnbindVirtualAccount，从7.x版本开始支持

        :param request: Request instance for UnbindVirtualAccounts.
        :type request: :class:`tencentcloud.ioa.v20220601.models.UnbindVirtualAccountsRequest`
        :rtype: :class:`tencentcloud.ioa.v20220601.models.UnbindVirtualAccountsResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("UnbindVirtualAccounts", params, headers=headers)
            response = json.loads(body)
            model = models.UnbindVirtualAccountsResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))