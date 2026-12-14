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
from tencentcloud.hai.v20230812 import models


class HaiClient(AbstractClient):
    _apiVersion = '2023-08-12'
    _endpoint = 'hai.tencentcloudapi.com'
    _service = 'hai'


    def CreateApplication(self, request):
        r"""本接口（CreateApplication）用于对HAI实例制作自定义应用。

        :param request: Request instance for CreateApplication.
        :type request: :class:`tencentcloud.hai.v20230812.models.CreateApplicationRequest`
        :rtype: :class:`tencentcloud.hai.v20230812.models.CreateApplicationResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("CreateApplication", params, headers=headers)
            response = json.loads(body)
            model = models.CreateApplicationResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def CreateInferServiceByTemplate(self, request):
        r"""本接口(CreateInferServiceByTemplate)用于根据模板创建服务

        :param request: Request instance for CreateInferServiceByTemplate.
        :type request: :class:`tencentcloud.hai.v20230812.models.CreateInferServiceByTemplateRequest`
        :rtype: :class:`tencentcloud.hai.v20230812.models.CreateInferServiceByTemplateResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("CreateInferServiceByTemplate", params, headers=headers)
            response = json.loads(body)
            model = models.CreateInferServiceByTemplateResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def CreateMuskPrompt(self, request):
        r"""创建musk prompt 任务

        :param request: Request instance for CreateMuskPrompt.
        :type request: :class:`tencentcloud.hai.v20230812.models.CreateMuskPromptRequest`
        :rtype: :class:`tencentcloud.hai.v20230812.models.CreateMuskPromptResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("CreateMuskPrompt", params, headers=headers)
            response = json.loads(body)
            model = models.CreateMuskPromptResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DeleteService(self, request):
        r"""本接口 (DeleteService) 用于删除一个指定配置的实例。

        :param request: Request instance for DeleteService.
        :type request: :class:`tencentcloud.hai.v20230812.models.DeleteServiceRequest`
        :rtype: :class:`tencentcloud.hai.v20230812.models.DeleteServiceResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DeleteService", params, headers=headers)
            response = json.loads(body)
            model = models.DeleteServiceResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DeployInferService(self, request):
        r"""本接口(DeployInferService)用于部署推理服务

        :param request: Request instance for DeployInferService.
        :type request: :class:`tencentcloud.hai.v20230812.models.DeployInferServiceRequest`
        :rtype: :class:`tencentcloud.hai.v20230812.models.DeployInferServiceResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DeployInferService", params, headers=headers)
            response = json.loads(body)
            model = models.DeployInferServiceResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeApplications(self, request):
        r"""本接口（DescribeApplications）用于查询应用

        :param request: Request instance for DescribeApplications.
        :type request: :class:`tencentcloud.hai.v20230812.models.DescribeApplicationsRequest`
        :rtype: :class:`tencentcloud.hai.v20230812.models.DescribeApplicationsResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeApplications", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeApplicationsResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeDeployTemplates(self, request):
        r"""本接口(DescribeDeployTemplates)用于查询模型支持的部署模板。传入 ServiceId 时按当前服务占用过滤重装候选模板。

        :param request: Request instance for DescribeDeployTemplates.
        :type request: :class:`tencentcloud.hai.v20230812.models.DescribeDeployTemplatesRequest`
        :rtype: :class:`tencentcloud.hai.v20230812.models.DescribeDeployTemplatesResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeDeployTemplates", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeDeployTemplatesResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeInstanceNetworkStatus(self, request):
        r"""本接口（DescribeInstanceNetworkStatus）用于查询实例的网络配置及消耗情况

        :param request: Request instance for DescribeInstanceNetworkStatus.
        :type request: :class:`tencentcloud.hai.v20230812.models.DescribeInstanceNetworkStatusRequest`
        :rtype: :class:`tencentcloud.hai.v20230812.models.DescribeInstanceNetworkStatusResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeInstanceNetworkStatus", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeInstanceNetworkStatusResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeInstances(self, request):
        r"""本接口（DescribeInstances）用户查询实例

        :param request: Request instance for DescribeInstances.
        :type request: :class:`tencentcloud.hai.v20230812.models.DescribeInstancesRequest`
        :rtype: :class:`tencentcloud.hai.v20230812.models.DescribeInstancesResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeInstances", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeInstancesResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeModels(self, request):
        r"""本接口(DescribeModels)用于查询模型。传入 ServiceId 时按当前服务占用过滤重装候选模型。

        :param request: Request instance for DescribeModels.
        :type request: :class:`tencentcloud.hai.v20230812.models.DescribeModelsRequest`
        :rtype: :class:`tencentcloud.hai.v20230812.models.DescribeModelsResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeModels", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeModelsResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeMuskPrompts(self, request):
        r"""获取prompt任务列表

        :param request: Request instance for DescribeMuskPrompts.
        :type request: :class:`tencentcloud.hai.v20230812.models.DescribeMuskPromptsRequest`
        :rtype: :class:`tencentcloud.hai.v20230812.models.DescribeMuskPromptsResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeMuskPrompts", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeMuskPromptsResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeRegions(self, request):
        r"""本接口（DescribeRegions）用于查询地域列表

        :param request: Request instance for DescribeRegions.
        :type request: :class:`tencentcloud.hai.v20230812.models.DescribeRegionsRequest`
        :rtype: :class:`tencentcloud.hai.v20230812.models.DescribeRegionsResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeRegions", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeRegionsResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeScenes(self, request):
        r"""本接口（DescribeScenes）用于查询场景

        :param request: Request instance for DescribeScenes.
        :type request: :class:`tencentcloud.hai.v20230812.models.DescribeScenesRequest`
        :rtype: :class:`tencentcloud.hai.v20230812.models.DescribeScenesResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeScenes", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeScenesResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeServiceLoginSettings(self, request):
        r"""本接口（DescribeServiceLoginSettings）用于查询服务登录配置

        :param request: Request instance for DescribeServiceLoginSettings.
        :type request: :class:`tencentcloud.hai.v20230812.models.DescribeServiceLoginSettingsRequest`
        :rtype: :class:`tencentcloud.hai.v20230812.models.DescribeServiceLoginSettingsResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeServiceLoginSettings", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeServiceLoginSettingsResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeServices(self, request):
        r"""本接口 (DescribeServices) 用于查询一个或多个服务

        :param request: Request instance for DescribeServices.
        :type request: :class:`tencentcloud.hai.v20230812.models.DescribeServicesRequest`
        :rtype: :class:`tencentcloud.hai.v20230812.models.DescribeServicesResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeServices", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeServicesResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeServicesCallInfo(self, request):
        r"""本接口 (DescribeServciesCallInfo) 用于查询服务调用信息。

        :param request: Request instance for DescribeServicesCallInfo.
        :type request: :class:`tencentcloud.hai.v20230812.models.DescribeServicesCallInfoRequest`
        :rtype: :class:`tencentcloud.hai.v20230812.models.DescribeServicesCallInfoResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeServicesCallInfo", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeServicesCallInfoResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def GetServicePodLogs(self, request):
        r"""本接口(GetServicePodLogs)用于查询推理服务Pod日志

        :param request: Request instance for GetServicePodLogs.
        :type request: :class:`tencentcloud.hai.v20230812.models.GetServicePodLogsRequest`
        :rtype: :class:`tencentcloud.hai.v20230812.models.GetServicePodLogsResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("GetServicePodLogs", params, headers=headers)
            response = json.loads(body)
            model = models.GetServicePodLogsResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def InquirePriceDeleteService(self, request):
        r"""销毁包年包月推理服务-退款询价。POSTPAID服务不支持询价，返回UnsupportedOperation.NotSupportInquirePrice；PREPAID已隔离/欠费服务退款为0。

        :param request: Request instance for InquirePriceDeleteService.
        :type request: :class:`tencentcloud.hai.v20230812.models.InquirePriceDeleteServiceRequest`
        :rtype: :class:`tencentcloud.hai.v20230812.models.InquirePriceDeleteServiceResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("InquirePriceDeleteService", params, headers=headers)
            response = json.loads(body)
            model = models.InquirePriceDeleteServiceResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def InquirePriceRunInstances(self, request):
        r"""本接口 (InquirePriceRunInstances) 用于实例询价。

        :param request: Request instance for InquirePriceRunInstances.
        :type request: :class:`tencentcloud.hai.v20230812.models.InquirePriceRunInstancesRequest`
        :rtype: :class:`tencentcloud.hai.v20230812.models.InquirePriceRunInstancesResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("InquirePriceRunInstances", params, headers=headers)
            response = json.loads(body)
            model = models.InquirePriceRunInstancesResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def InquirePriceUpdateServiceConfigs(self, request):
        r"""本接口(InquirePriceUpdateServiceConfigs)用于更新服务配置询价

        :param request: Request instance for InquirePriceUpdateServiceConfigs.
        :type request: :class:`tencentcloud.hai.v20230812.models.InquirePriceUpdateServiceConfigsRequest`
        :rtype: :class:`tencentcloud.hai.v20230812.models.InquirePriceUpdateServiceConfigsResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("InquirePriceUpdateServiceConfigs", params, headers=headers)
            response = json.loads(body)
            model = models.InquirePriceUpdateServiceConfigsResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def RenewInferService(self, request):
        r"""续费包年包月推理服务(PREPAID 专用)。POSTPAID 服务调用返回 PostpaidByHourNotSupportRenew。

        :param request: Request instance for RenewInferService.
        :type request: :class:`tencentcloud.hai.v20230812.models.RenewInferServiceRequest`
        :rtype: :class:`tencentcloud.hai.v20230812.models.RenewInferServiceResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("RenewInferService", params, headers=headers)
            response = json.loads(body)
            model = models.RenewInferServiceResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def ResetInstancesPassword(self, request):
        r"""本接口 (ResetInstancesPassword) 用于重置实例的用户密码。

        :param request: Request instance for ResetInstancesPassword.
        :type request: :class:`tencentcloud.hai.v20230812.models.ResetInstancesPasswordRequest`
        :rtype: :class:`tencentcloud.hai.v20230812.models.ResetInstancesPasswordResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("ResetInstancesPassword", params, headers=headers)
            response = json.loads(body)
            model = models.ResetInstancesPasswordResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def ResizeInstanceDisk(self, request):
        r"""本接口（ResizeInstanceDisk）用于对指定HAI实例进行扩容云硬盘操作。

        :param request: Request instance for ResizeInstanceDisk.
        :type request: :class:`tencentcloud.hai.v20230812.models.ResizeInstanceDiskRequest`
        :rtype: :class:`tencentcloud.hai.v20230812.models.ResizeInstanceDiskResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("ResizeInstanceDisk", params, headers=headers)
            response = json.loads(body)
            model = models.ResizeInstanceDiskResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def RunInstances(self, request):
        r"""本接口 (RunInstances) 用于创建一个或多个指定配置的实例。

        :param request: Request instance for RunInstances.
        :type request: :class:`tencentcloud.hai.v20230812.models.RunInstancesRequest`
        :rtype: :class:`tencentcloud.hai.v20230812.models.RunInstancesResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("RunInstances", params, headers=headers)
            response = json.loads(body)
            model = models.RunInstancesResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def StartInstance(self, request):
        r"""本接口 (StartInstance) 用于主动启动实例。
        ‘运行中’、‘预付费’的实例不支持启动实例

        :param request: Request instance for StartInstance.
        :type request: :class:`tencentcloud.hai.v20230812.models.StartInstanceRequest`
        :rtype: :class:`tencentcloud.hai.v20230812.models.StartInstanceResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("StartInstance", params, headers=headers)
            response = json.loads(body)
            model = models.StartInstanceResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def StopInstance(self, request):
        r"""本接口 (StopInstance) 用于主动关闭实例。
        ‘已关机’、‘预付费’的实例不支持关机

        :param request: Request instance for StopInstance.
        :type request: :class:`tencentcloud.hai.v20230812.models.StopInstanceRequest`
        :rtype: :class:`tencentcloud.hai.v20230812.models.StopInstanceResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("StopInstance", params, headers=headers)
            response = json.loads(body)
            model = models.StopInstanceResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def TerminateInstances(self, request):
        r"""本接口 (TerminateInstances) 用于主动退还实例。

        :param request: Request instance for TerminateInstances.
        :type request: :class:`tencentcloud.hai.v20230812.models.TerminateInstancesRequest`
        :rtype: :class:`tencentcloud.hai.v20230812.models.TerminateInstancesResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("TerminateInstances", params, headers=headers)
            response = json.loads(body)
            model = models.TerminateInstancesResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def UpdateInferServiceRenewFlag(self, request):
        r"""修改包年包月推理服务自动续费开关。POSTPAID 服务返回 ServiceNotPrepaid。

        :param request: Request instance for UpdateInferServiceRenewFlag.
        :type request: :class:`tencentcloud.hai.v20230812.models.UpdateInferServiceRenewFlagRequest`
        :rtype: :class:`tencentcloud.hai.v20230812.models.UpdateInferServiceRenewFlagResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("UpdateInferServiceRenewFlag", params, headers=headers)
            response = json.loads(body)
            model = models.UpdateInferServiceRenewFlagResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def UpdateServiceConfigs(self, request):
        r"""本接口(UpdateServiceConfigs)用于更新服务配置。

        :param request: Request instance for UpdateServiceConfigs.
        :type request: :class:`tencentcloud.hai.v20230812.models.UpdateServiceConfigsRequest`
        :rtype: :class:`tencentcloud.hai.v20230812.models.UpdateServiceConfigsResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("UpdateServiceConfigs", params, headers=headers)
            response = json.loads(body)
            model = models.UpdateServiceConfigsResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))