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
from tencentcloud.makers.v20261113 import models


class MakersClient(AbstractClient):
    _apiVersion = '2026-11-13'
    _endpoint = 'makers.tencentcloudapi.com'
    _service = 'makers'


    def BindDatabase(self, request):
        r"""把 READY 的库绑到同站点项目。下次部署按别名注入 {Alias}_URL、{Alias}_PUBLISHABLE_KEY、{Alias}_SECRET_KEY。别名缺省 MY_PG。

        :param request: Request instance for BindDatabase.
        :type request: :class:`tencentcloud.makers.v20261113.models.BindDatabaseRequest`
        :rtype: :class:`tencentcloud.makers.v20261113.models.BindDatabaseResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("BindDatabase", params, headers=headers)
            response = json.loads(body)
            model = models.BindDatabaseResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def BindKVNamespaceToProject(self, request):
        r"""将当前账号和站点下的新 KV 命名空间按变量名绑定到同站点的存活项目；不接受旧 KV 命名空间。成功时无业务返回字段。

        :param request: Request instance for BindKVNamespaceToProject.
        :type request: :class:`tencentcloud.makers.v20261113.models.BindKVNamespaceToProjectRequest`
        :rtype: :class:`tencentcloud.makers.v20261113.models.BindKVNamespaceToProjectResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("BindKVNamespaceToProject", params, headers=headers)
            response = json.loads(body)
            model = models.BindKVNamespaceToProjectResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def BlockProject(self, request):
        r"""封禁或解封当前账号指定站点下的项目及域名。Status 支持 Ban或Normal。

        :param request: Request instance for BlockProject.
        :type request: :class:`tencentcloud.makers.v20261113.models.BlockProjectRequest`
        :rtype: :class:`tencentcloud.makers.v20261113.models.BlockProjectResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("BlockProject", params, headers=headers)
            response = json.loads(body)
            model = models.BlockProjectResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def CancelDeployment(self, request):
        r"""取消 Pending 或 Process 状态的部署。

        :param request: Request instance for CancelDeployment.
        :type request: :class:`tencentcloud.makers.v20261113.models.CancelDeploymentRequest`
        :rtype: :class:`tencentcloud.makers.v20261113.models.CancelDeploymentResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("CancelDeployment", params, headers=headers)
            response = json.loads(body)
            model = models.CancelDeploymentResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def CreateDatabase(self, request):
        r"""创建平台托管 PostgreSQL。同步完成，成功时 Status 为 READY。库地域用 DatabaseRegion，不能用公共参数 Region。可选在就绪后绑定到项目。

        :param request: Request instance for CreateDatabase.
        :type request: :class:`tencentcloud.makers.v20261113.models.CreateDatabaseRequest`
        :rtype: :class:`tencentcloud.makers.v20261113.models.CreateDatabaseResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("CreateDatabase", params, headers=headers)
            response = json.loads(body)
            model = models.CreateDatabaseResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def CreateDeployment(self, request):
        r"""创建部署。上传制品时 ViaMeta 和 Provider 传 Upload，TempBucketPath 传已上传对象的路径。

        :param request: Request instance for CreateDeployment.
        :type request: :class:`tencentcloud.makers.v20261113.models.CreateDeploymentRequest`
        :rtype: :class:`tencentcloud.makers.v20261113.models.CreateDeploymentResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("CreateDeployment", params, headers=headers)
            response = json.loads(body)
            model = models.CreateDeploymentResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def CreateEnvironment(self, request):
        r"""为项目创建自定义环境（Custom 类型）。可指定环境标识 Slug、关联 Git 分支、自动部署开关及环境专属环境变量。自定义环境数量受站点套餐限制，免费版不支持；分支规则不能与项目内其他环境重叠。

        :param request: Request instance for CreateEnvironment.
        :type request: :class:`tencentcloud.makers.v20261113.models.CreateEnvironmentRequest`
        :rtype: :class:`tencentcloud.makers.v20261113.models.CreateEnvironmentResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("CreateEnvironment", params, headers=headers)
            response = json.loads(body)
            model = models.CreateEnvironmentResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def CreateEventSubscriptions(self, request):
        r"""在站点下创建事件订阅，项目部署、项目变更、域名变更等事件发生时按通知方式推送。每个站点每种通知方式只能创建一个订阅。Webhook 方式需提供推送地址，推送时通过 WebhookToken 供接收方校验来源，未指定时自动生成。

        :param request: Request instance for CreateEventSubscriptions.
        :type request: :class:`tencentcloud.makers.v20261113.models.CreateEventSubscriptionsRequest`
        :rtype: :class:`tencentcloud.makers.v20261113.models.CreateEventSubscriptionsResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("CreateEventSubscriptions", params, headers=headers)
            response = json.loads(body)
            model = models.CreateEventSubscriptionsResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def CreateKVNamespace(self, request):
        r"""在显式指定的站点创建新 KV 命名空间，返回其 NamespaceId；创建时不可传入 NamespaceId。

        :param request: Request instance for CreateKVNamespace.
        :type request: :class:`tencentcloud.makers.v20261113.models.CreateKVNamespaceRequest`
        :rtype: :class:`tencentcloud.makers.v20261113.models.CreateKVNamespaceResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("CreateKVNamespace", params, headers=headers)
            response = json.loads(body)
            model = models.CreateKVNamespaceResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def CreateProject(self, request):
        r"""创建项目。上传制品时 Provider 传 Upload，Channel 传 Custom。

        :param request: Request instance for CreateProject.
        :type request: :class:`tencentcloud.makers.v20261113.models.CreateProjectRequest`
        :rtype: :class:`tencentcloud.makers.v20261113.models.CreateProjectResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("CreateProject", params, headers=headers)
            response = json.loads(body)
            model = models.CreateProjectResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def CreateTenantToken(self, request):
        r"""为租户签发子 API Token（Type 为 tenant）。子 Token 只能访问 TenantId 相同的项目。同一租户只有一个子 Token，再次签发会按新的 Expired 续期并返回同一个 Token。可用 DeleteTokens 接口按 TenantId 删除。

        :param request: Request instance for CreateTenantToken.
        :type request: :class:`tencentcloud.makers.v20261113.models.CreateTenantTokenRequest`
        :rtype: :class:`tencentcloud.makers.v20261113.models.CreateTenantTokenResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("CreateTenantToken", params, headers=headers)
            response = json.loads(body)
            model = models.CreateTenantTokenResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def CreateZoneCustomDomain(self, request):
        r"""把一个自定义域名绑到项目的指定环境。

        :param request: Request instance for CreateZoneCustomDomain.
        :type request: :class:`tencentcloud.makers.v20261113.models.CreateZoneCustomDomainRequest`
        :rtype: :class:`tencentcloud.makers.v20261113.models.CreateZoneCustomDomainResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("CreateZoneCustomDomain", params, headers=headers)
            response = json.loads(body)
            model = models.CreateZoneCustomDomainResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DeleteDatabase(self, request):
        r"""删除平台托管 PostgreSQL。已经是 DELETED 时直接成功。MIGRATING 时拒绝。

        :param request: Request instance for DeleteDatabase.
        :type request: :class:`tencentcloud.makers.v20261113.models.DeleteDatabaseRequest`
        :rtype: :class:`tencentcloud.makers.v20261113.models.DeleteDatabaseResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DeleteDatabase", params, headers=headers)
            response = json.loads(body)
            model = models.DeleteDatabaseResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DeleteEnvironment(self, request):
        r"""删除项目的自定义环境，内置环境（Production、Preview）不可删除。删除后该环境下的部署记录归入 Preview 环境；仅作用于该环境的环境变量被删除，多环境共享的变量仅移除该环境作用域。

        :param request: Request instance for DeleteEnvironment.
        :type request: :class:`tencentcloud.makers.v20261113.models.DeleteEnvironmentRequest`
        :rtype: :class:`tencentcloud.makers.v20261113.models.DeleteEnvironmentResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DeleteEnvironment", params, headers=headers)
            response = json.loads(body)
            model = models.DeleteEnvironmentResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DeleteEventSubscriptions(self, request):
        r"""批量删除站点下的事件订阅，单次最多 100 个，重复 ID 自动去重。任一订阅不存在或不属于该站点时整批不删除并返回错误。

        :param request: Request instance for DeleteEventSubscriptions.
        :type request: :class:`tencentcloud.makers.v20261113.models.DeleteEventSubscriptionsRequest`
        :rtype: :class:`tencentcloud.makers.v20261113.models.DeleteEventSubscriptionsResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DeleteEventSubscriptions", params, headers=headers)
            response = json.loads(body)
            model = models.DeleteEventSubscriptionsResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DeleteKVNamespace(self, request):
        r"""删除指定站点内已无项目绑定的新 KV 命名空间。仍被任何项目绑定时返回 ResourceInUse.KVNamespaceBound，须先解除全部绑定；不支持 Force 参数，不级联解绑。命名空间不存在时返回错误，不按删除成功处理。成功时无业务返回字段。

        :param request: Request instance for DeleteKVNamespace.
        :type request: :class:`tencentcloud.makers.v20261113.models.DeleteKVNamespaceRequest`
        :rtype: :class:`tencentcloud.makers.v20261113.models.DeleteKVNamespaceResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DeleteKVNamespace", params, headers=headers)
            response = json.loads(body)
            model = models.DeleteKVNamespaceResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DeleteKVRecord(self, request):
        r"""按完整键名删除单条记录，成功时无业务返回字段。已确认键不存在也视为成功；命名空间不存在、无权限或服务出错不视为成功。

        :param request: Request instance for DeleteKVRecord.
        :type request: :class:`tencentcloud.makers.v20261113.models.DeleteKVRecordRequest`
        :rtype: :class:`tencentcloud.makers.v20261113.models.DeleteKVRecordResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DeleteKVRecord", params, headers=headers)
            response = json.loads(body)
            model = models.DeleteKVRecordResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DeletePlatformMiddleware(self, request):
        r"""删除平台请求中间件

        :param request: Request instance for DeletePlatformMiddleware.
        :type request: :class:`tencentcloud.makers.v20261113.models.DeletePlatformMiddlewareRequest`
        :rtype: :class:`tencentcloud.makers.v20261113.models.DeletePlatformMiddlewareResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DeletePlatformMiddleware", params, headers=headers)
            response = json.loads(body)
            model = models.DeletePlatformMiddlewareResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DeleteProject(self, request):
        r"""删除项目。进行中的构建会阻止删除。

        :param request: Request instance for DeleteProject.
        :type request: :class:`tencentcloud.makers.v20261113.models.DeleteProjectRequest`
        :rtype: :class:`tencentcloud.makers.v20261113.models.DeleteProjectResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DeleteProject", params, headers=headers)
            response = json.loads(body)
            model = models.DeleteProjectResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DeleteProjectCustomDomains(self, request):
        r"""按域名解绑项目的自定义域名。

        :param request: Request instance for DeleteProjectCustomDomains.
        :type request: :class:`tencentcloud.makers.v20261113.models.DeleteProjectCustomDomainsRequest`
        :rtype: :class:`tencentcloud.makers.v20261113.models.DeleteProjectCustomDomainsResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DeleteProjectCustomDomains", params, headers=headers)
            response = json.loads(body)
            model = models.DeleteProjectCustomDomainsResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DeleteProjectEnvs(self, request):
        r"""按 EnvVars 删除环境变量。按 Id 或 Key 匹配。Value 必填但不参与匹配，可传任意值。

        :param request: Request instance for DeleteProjectEnvs.
        :type request: :class:`tencentcloud.makers.v20261113.models.DeleteProjectEnvsRequest`
        :rtype: :class:`tencentcloud.makers.v20261113.models.DeleteProjectEnvsResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DeleteProjectEnvs", params, headers=headers)
            response = json.loads(body)
            model = models.DeleteProjectEnvsResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DeleteTokens(self, request):
        r"""按 TokenId 删除 API Token，或按 TenantId 作废该租户下的全部子 Token。TokenIds、TenantId 至少传一个。没有匹配的 Token 时返回 FailedOperation。

        :param request: Request instance for DeleteTokens.
        :type request: :class:`tencentcloud.makers.v20261113.models.DeleteTokensRequest`
        :rtype: :class:`tencentcloud.makers.v20261113.models.DeleteTokensResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DeleteTokens", params, headers=headers)
            response = json.loads(body)
            model = models.DeleteTokensResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeAgentMetricsByZone(self, request):
        r"""查询站点维度 Agent 调用、模型调用、错误率、平均耗时、Token 消耗 KPI 概览、时序图表及按项目分页明细。

        :param request: Request instance for DescribeAgentMetricsByZone.
        :type request: :class:`tencentcloud.makers.v20261113.models.DescribeAgentMetricsByZoneRequest`
        :rtype: :class:`tencentcloud.makers.v20261113.models.DescribeAgentMetricsByZoneResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeAgentMetricsByZone", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeAgentMetricsByZoneResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeBlobStats(self, request):
        r"""查询站点或指定项目下 Blob 的读写请求次数、上下行流量时序以及存储容量快照曲线。

        :param request: Request instance for DescribeBlobStats.
        :type request: :class:`tencentcloud.makers.v20261113.models.DescribeBlobStatsRequest`
        :rtype: :class:`tencentcloud.makers.v20261113.models.DescribeBlobStatsResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeBlobStats", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeBlobStatsResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeCloudFunctionMetrics(self, request):
        r"""查询云函数或 Agent 的调用次数、执行时长、内存占用、资源使用量、状态码分布、错误率与路径 Top 时序数据。

        :param request: Request instance for DescribeCloudFunctionMetrics.
        :type request: :class:`tencentcloud.makers.v20261113.models.DescribeCloudFunctionMetricsRequest`
        :rtype: :class:`tencentcloud.makers.v20261113.models.DescribeCloudFunctionMetricsResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeCloudFunctionMetrics", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeCloudFunctionMetricsResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeCloudFunctionProjectRequestCount(self, request):
        r"""查询指定时间范围内站点下各项目的云函数或 Agent 请求总数，按请求数倒序返回最多 1000 个项目。

        :param request: Request instance for DescribeCloudFunctionProjectRequestCount.
        :type request: :class:`tencentcloud.makers.v20261113.models.DescribeCloudFunctionProjectRequestCountRequest`
        :rtype: :class:`tencentcloud.makers.v20261113.models.DescribeCloudFunctionProjectRequestCountResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeCloudFunctionProjectRequestCount", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeCloudFunctionProjectRequestCountResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeCosTempToken(self, request):
        r"""获取上传制品用的 COS 桶、地域、目标路径和临时密钥。

        :param request: Request instance for DescribeCosTempToken.
        :type request: :class:`tencentcloud.makers.v20261113.models.DescribeCosTempTokenRequest`
        :rtype: :class:`tencentcloud.makers.v20261113.models.DescribeCosTempTokenResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeCosTempToken", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeCosTempTokenResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeDatabaseBindings(self, request):
        r"""列出某库已绑定的项目，按绑定时间降序。

        :param request: Request instance for DescribeDatabaseBindings.
        :type request: :class:`tencentcloud.makers.v20261113.models.DescribeDatabaseBindingsRequest`
        :rtype: :class:`tencentcloud.makers.v20261113.models.DescribeDatabaseBindingsResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeDatabaseBindings", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeDatabaseBindingsResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeDatabaseDetail(self, request):
        r"""查询单个平台托管 PostgreSQL。不存在或不属于当前账号时返回 InvalidParameter。

        :param request: Request instance for DescribeDatabaseDetail.
        :type request: :class:`tencentcloud.makers.v20261113.models.DescribeDatabaseDetailRequest`
        :rtype: :class:`tencentcloud.makers.v20261113.models.DescribeDatabaseDetailResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeDatabaseDetail", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeDatabaseDetailResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeDatabaseObjects(self, request):
        r"""列出 public 下的表和视图。库必须 READY。

        :param request: Request instance for DescribeDatabaseObjects.
        :type request: :class:`tencentcloud.makers.v20261113.models.DescribeDatabaseObjectsRequest`
        :rtype: :class:`tencentcloud.makers.v20261113.models.DescribeDatabaseObjectsResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeDatabaseObjects", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeDatabaseObjectsResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeDatabaseQuota(self, request):
        r"""查询账号库数配额。Used 按 AppId 统计未删除的库。Limit 由入参 Plan 决定，缺省 plan-free。

        :param request: Request instance for DescribeDatabaseQuota.
        :type request: :class:`tencentcloud.makers.v20261113.models.DescribeDatabaseQuotaRequest`
        :rtype: :class:`tencentcloud.makers.v20261113.models.DescribeDatabaseQuotaResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeDatabaseQuota", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeDatabaseQuotaResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeDatabases(self, request):
        r"""列出该 AppId 下未删除的库，按创建时间降序。不传 PageSize 时返回全部。

        :param request: Request instance for DescribeDatabases.
        :type request: :class:`tencentcloud.makers.v20261113.models.DescribeDatabasesRequest`
        :rtype: :class:`tencentcloud.makers.v20261113.models.DescribeDatabasesResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeDatabases", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeDatabasesResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeDeploymentLog(self, request):
        r"""返回构建日志的访问地址。

        :param request: Request instance for DescribeDeploymentLog.
        :type request: :class:`tencentcloud.makers.v20261113.models.DescribeDeploymentLogRequest`
        :rtype: :class:`tencentcloud.makers.v20261113.models.DescribeDeploymentLogResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeDeploymentLog", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeDeploymentLogResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeDeployments(self, request):
        r"""查询项目的部署记录。

        :param request: Request instance for DescribeDeployments.
        :type request: :class:`tencentcloud.makers.v20261113.models.DescribeDeploymentsRequest`
        :rtype: :class:`tencentcloud.makers.v20261113.models.DescribeDeploymentsResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeDeployments", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeDeploymentsResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeEnvironments(self, request):
        r"""查询项目下的环境，含内置 Production、Preview 和自定义环境。

        :param request: Request instance for DescribeEnvironments.
        :type request: :class:`tencentcloud.makers.v20261113.models.DescribeEnvironmentsRequest`
        :rtype: :class:`tencentcloud.makers.v20261113.models.DescribeEnvironmentsResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeEnvironments", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeEnvironmentsResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeEventSubscriptions(self, request):
        r"""分页查询站点下的事件订阅，支持按项目、事件类型、通知方式和启用状态筛选，按订阅 ID 升序返回。

        :param request: Request instance for DescribeEventSubscriptions.
        :type request: :class:`tencentcloud.makers.v20261113.models.DescribeEventSubscriptionsRequest`
        :rtype: :class:`tencentcloud.makers.v20261113.models.DescribeEventSubscriptionsResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeEventSubscriptions", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeEventSubscriptionsResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeKVBindings(self, request):
        r"""查询当前账号在指定站点的新 KV 项目绑定。省略所有过滤条件时列出本站新 KV 的绑定；同时传入 NamespaceId 和 ProjectId 时取交集。按 ProjectId 查询时，项目校验可能返回 ResourceNotFound。

        :param request: Request instance for DescribeKVBindings.
        :type request: :class:`tencentcloud.makers.v20261113.models.DescribeKVBindingsRequest`
        :rtype: :class:`tencentcloud.makers.v20261113.models.DescribeKVBindingsResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeKVBindings", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeKVBindingsResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeKVKeys(self, request):
        r"""在指定命名空间内分页列出键名，可按前缀过滤；不返回值。NextCursor 为空字符串时停止翻页。

        :param request: Request instance for DescribeKVKeys.
        :type request: :class:`tencentcloud.makers.v20261113.models.DescribeKVKeysRequest`
        :rtype: :class:`tencentcloud.makers.v20261113.models.DescribeKVKeysResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeKVKeys", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeKVKeysResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeKVNamespaces(self, request):
        r"""查询当前账号在指定站点的新 KV 命名空间。省略所有过滤条件时列出本站新 KV；同时传入 NamespaceId 和 Name 时取交集，Name 精确相等，不支持 LIKE 模糊匹配。

        :param request: Request instance for DescribeKVNamespaces.
        :type request: :class:`tencentcloud.makers.v20261113.models.DescribeKVNamespacesRequest`
        :rtype: :class:`tencentcloud.makers.v20261113.models.DescribeKVNamespacesResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeKVNamespaces", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeKVNamespacesResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeKVRecord(self, request):
        r"""按完整键名读取单条记录。仅确认键不存在时返回 Found=false、Value=null；无权限、命名空间不存在或服务出错均不算缺键。

        :param request: Request instance for DescribeKVRecord.
        :type request: :class:`tencentcloud.makers.v20261113.models.DescribeKVRecordRequest`
        :rtype: :class:`tencentcloud.makers.v20261113.models.DescribeKVRecordResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeKVRecord", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeKVRecordResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribePlatformMiddleware(self, request):
        r"""查询平台请求中间件。

        :param request: Request instance for DescribePlatformMiddleware.
        :type request: :class:`tencentcloud.makers.v20261113.models.DescribePlatformMiddlewareRequest`
        :rtype: :class:`tencentcloud.makers.v20261113.models.DescribePlatformMiddlewareResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribePlatformMiddleware", params, headers=headers)
            response = json.loads(body)
            model = models.DescribePlatformMiddlewareResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribePlatformMiddlewareEnvs(self, request):
        r"""查询指定工作空间（站点）下平台请求中间件的环境变量列表，按创建时间倒序。加密变量的 Value 固定返回空字符串；环境变量注入到 fetch(request, env, ctx) 的 env 上，最多 64 个。

        :param request: Request instance for DescribePlatformMiddlewareEnvs.
        :type request: :class:`tencentcloud.makers.v20261113.models.DescribePlatformMiddlewareEnvsRequest`
        :rtype: :class:`tencentcloud.makers.v20261113.models.DescribePlatformMiddlewareEnvsResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribePlatformMiddlewareEnvs", params, headers=headers)
            response = json.loads(body)
            model = models.DescribePlatformMiddlewareEnvsResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribePlatformMiddlewareKvBinds(self, request):
        r"""查询指定工作空间（站点）下平台请求中间件的 KV 命名空间绑定列表。绑定变量名会以 js_binding 注入运行时成为全局变量，供中间件脚本调用 KV 方法；NamespaceId 即其它 KV 接口里的 OeKvNsId。

        :param request: Request instance for DescribePlatformMiddlewareKvBinds.
        :type request: :class:`tencentcloud.makers.v20261113.models.DescribePlatformMiddlewareKvBindsRequest`
        :rtype: :class:`tencentcloud.makers.v20261113.models.DescribePlatformMiddlewareKvBindsResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribePlatformMiddlewareKvBinds", params, headers=headers)
            response = json.loads(body)
            model = models.DescribePlatformMiddlewareKvBindsResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribePlatformMiddlewareToken(self, request):
        r"""查询平台中间件上传Token。

        :param request: Request instance for DescribePlatformMiddlewareToken.
        :type request: :class:`tencentcloud.makers.v20261113.models.DescribePlatformMiddlewareTokenRequest`
        :rtype: :class:`tencentcloud.makers.v20261113.models.DescribePlatformMiddlewareTokenResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribePlatformMiddlewareToken", params, headers=headers)
            response = json.loads(body)
            model = models.DescribePlatformMiddlewareTokenResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeProjectDatabases(self, request):
        r"""列出某项目已绑定的库，按绑定时间降序。已删除的库不出现。

        :param request: Request instance for DescribeProjectDatabases.
        :type request: :class:`tencentcloud.makers.v20261113.models.DescribeProjectDatabasesRequest`
        :rtype: :class:`tencentcloud.makers.v20261113.models.DescribeProjectDatabasesResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeProjectDatabases", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeProjectDatabasesResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeProjectEnvs(self, request):
        r"""查询项目环境变量。不传 Env 时返回全部作用域。

        :param request: Request instance for DescribeProjectEnvs.
        :type request: :class:`tencentcloud.makers.v20261113.models.DescribeProjectEnvsRequest`
        :rtype: :class:`tencentcloud.makers.v20261113.models.DescribeProjectEnvsResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeProjectEnvs", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeProjectEnvsResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeProjects(self, request):
        r"""分页查询站点下的项目。Offset 是页码偏移，后端按 Offset * Limit 跳过。

        :param request: Request instance for DescribeProjects.
        :type request: :class:`tencentcloud.makers.v20261113.models.DescribeProjectsRequest`
        :rtype: :class:`tencentcloud.makers.v20261113.models.DescribeProjectsResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeProjects", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeProjectsResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeTimingFunctionAnalysisData(self, request):
        r"""查询站点或项目下边缘函数的执行次数、CPU 耗时、挂钟耗时及分位时序数据。

        :param request: Request instance for DescribeTimingFunctionAnalysisData.
        :type request: :class:`tencentcloud.makers.v20261113.models.DescribeTimingFunctionAnalysisDataRequest`
        :rtype: :class:`tencentcloud.makers.v20261113.models.DescribeTimingFunctionAnalysisDataResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeTimingFunctionAnalysisData", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeTimingFunctionAnalysisDataResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeTimingFunctionRequestCountData(self, request):
        r"""查询站点或项目下边缘函数总请求数、执行成功数与执行异常数三条时序曲线。

        :param request: Request instance for DescribeTimingFunctionRequestCountData.
        :type request: :class:`tencentcloud.makers.v20261113.models.DescribeTimingFunctionRequestCountDataRequest`
        :rtype: :class:`tencentcloud.makers.v20261113.models.DescribeTimingFunctionRequestCountDataResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeTimingFunctionRequestCountData", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeTimingFunctionRequestCountDataResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeTimingL7StatusCategoryData(self, request):
        r"""查询站点或指定项目下 1XX、2XX、3XX、4XX、5XX 五类 L7 状态码请求数时序曲线。

        :param request: Request instance for DescribeTimingL7StatusCategoryData.
        :type request: :class:`tencentcloud.makers.v20261113.models.DescribeTimingL7StatusCategoryDataRequest`
        :rtype: :class:`tencentcloud.makers.v20261113.models.DescribeTimingL7StatusCategoryDataResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeTimingL7StatusCategoryData", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeTimingL7StatusCategoryDataResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeZoneCustomDomains(self, request):
        r"""查询项目在站点下的自定义域名和预设域名。

        :param request: Request instance for DescribeZoneCustomDomains.
        :type request: :class:`tencentcloud.makers.v20261113.models.DescribeZoneCustomDomainsRequest`
        :rtype: :class:`tencentcloud.makers.v20261113.models.DescribeZoneCustomDomainsResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeZoneCustomDomains", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeZoneCustomDomainsResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeZoneL7AnalysisData(self, request):
        r"""查询 Makers 站点级 L7 访问时序数据（流量、请求数、带宽），后台自动合并泛域名与非泛域名用量。

        :param request: Request instance for DescribeZoneL7AnalysisData.
        :type request: :class:`tencentcloud.makers.v20261113.models.DescribeZoneL7AnalysisDataRequest`
        :rtype: :class:`tencentcloud.makers.v20261113.models.DescribeZoneL7AnalysisDataResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeZoneL7AnalysisData", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeZoneL7AnalysisDataResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def ExecuteDatabaseStatement(self, request):
        r"""通过客户本身的 admin 账号来执行 PostgreSQL 数据库的管理操作。

        :param request: Request instance for ExecuteDatabaseStatement.
        :type request: :class:`tencentcloud.makers.v20261113.models.ExecuteDatabaseStatementRequest`
        :rtype: :class:`tencentcloud.makers.v20261113.models.ExecuteDatabaseStatementResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("ExecuteDatabaseStatement", params, headers=headers)
            response = json.loads(body)
            model = models.ExecuteDatabaseStatementResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def ModifyDatabaseBinding(self, request):
        r"""修改已有绑定的别名。别名不变时直接成功。没有这条绑定返回 ResourceNotFound。

        :param request: Request instance for ModifyDatabaseBinding.
        :type request: :class:`tencentcloud.makers.v20261113.models.ModifyDatabaseBindingRequest`
        :rtype: :class:`tencentcloud.makers.v20261113.models.ModifyDatabaseBindingResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("ModifyDatabaseBinding", params, headers=headers)
            response = json.loads(body)
            model = models.ModifyDatabaseBindingResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def ModifyDomainHttpConfig(self, request):
        r"""修改域名的 HTTP 配置，包括 IPv6、HTTP/2、OCSP 装订、强制 HTTPS 跳转与 HSTS。未传的配置项保持原值。

        :param request: Request instance for ModifyDomainHttpConfig.
        :type request: :class:`tencentcloud.makers.v20261113.models.ModifyDomainHttpConfigRequest`
        :rtype: :class:`tencentcloud.makers.v20261113.models.ModifyDomainHttpConfigResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("ModifyDomainHttpConfig", params, headers=headers)
            response = json.loads(body)
            model = models.ModifyDomainHttpConfigResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def ModifyEnvironment(self, request):
        r"""修改项目环境的名称、关联分支、自动部署开关或环境专属环境变量，通过 ProjectId + Slug 定位环境，Slug 不可修改。内置环境（Production、Preview）不允许修改名称；Production 始终自动部署，AutoDeploy 对其不生效。传入 EnvVars 时全量替换该环境下可见的环境变量。

        :param request: Request instance for ModifyEnvironment.
        :type request: :class:`tencentcloud.makers.v20261113.models.ModifyEnvironmentRequest`
        :rtype: :class:`tencentcloud.makers.v20261113.models.ModifyEnvironmentResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("ModifyEnvironment", params, headers=headers)
            response = json.loads(body)
            model = models.ModifyEnvironmentResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def ModifyEventSubscriptions(self, request):
        r"""修改站点下已有事件订阅的项目范围、事件类型、推送地址、鉴权 Token 或启用状态，通过 SubscriptionId 定位订阅，通知方式不可修改。未传入的字段保持不变，ProjectIds、EventTypes 传入即整体替换；至少需要传入一个可修改字段。

        :param request: Request instance for ModifyEventSubscriptions.
        :type request: :class:`tencentcloud.makers.v20261113.models.ModifyEventSubscriptionsRequest`
        :rtype: :class:`tencentcloud.makers.v20261113.models.ModifyEventSubscriptionsResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("ModifyEventSubscriptions", params, headers=headers)
            response = json.loads(body)
            model = models.ModifyEventSubscriptionsResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def ModifyPlatformMiddleware(self, request):
        r"""修改平台请求中间件。
        此接口无法直接上传文件或上传代码内容，正确步骤如下：

        1. 先使用DescribePlatformMiddlewareToken查询腾讯云COS临时秘钥
        2. 使用第一步的临时秘钥将中间件内容传至平台COS桶。
        3. 调用此接口传入DescribePlatformMiddlewareToken返回的SourceKey和FileName。

        否则此接口会报错。

        :param request: Request instance for ModifyPlatformMiddleware.
        :type request: :class:`tencentcloud.makers.v20261113.models.ModifyPlatformMiddlewareRequest`
        :rtype: :class:`tencentcloud.makers.v20261113.models.ModifyPlatformMiddlewareResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("ModifyPlatformMiddleware", params, headers=headers)
            response = json.loads(body)
            model = models.ModifyPlatformMiddlewareResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def ModifyPlatformMiddlewareEnvs(self, request):
        r"""按完整目标列表全量覆盖本站点平台请求中间件的环境变量，最多 64 项；漏传的变量会被删除。保存成功后若中间件已发布，会从 COS 重读原文并重新编译下发 js_mod，不刷新泛域名。成功时返回与查询接口相同的 Envs 结构。

        :param request: Request instance for ModifyPlatformMiddlewareEnvs.
        :type request: :class:`tencentcloud.makers.v20261113.models.ModifyPlatformMiddlewareEnvsRequest`
        :rtype: :class:`tencentcloud.makers.v20261113.models.ModifyPlatformMiddlewareEnvsResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("ModifyPlatformMiddlewareEnvs", params, headers=headers)
            response = json.loads(body)
            model = models.ModifyPlatformMiddlewareEnvsResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def ModifyPlatformMiddlewareKvBinds(self, request):
        r"""按完整目标列表全量覆盖本站点平台请求中间件的 KV 绑定，并刷新本站点全部平台泛域名；传空数组清空全部绑定。一个命名空间在同一站点只能绑定一次，变量名也不能重复。

        :param request: Request instance for ModifyPlatformMiddlewareKvBinds.
        :type request: :class:`tencentcloud.makers.v20261113.models.ModifyPlatformMiddlewareKvBindsRequest`
        :rtype: :class:`tencentcloud.makers.v20261113.models.ModifyPlatformMiddlewareKvBindsResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("ModifyPlatformMiddlewareKvBinds", params, headers=headers)
            response = json.loads(body)
            model = models.ModifyPlatformMiddlewareKvBindsResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def ModifyProject(self, request):
        r"""修改项目名称和构建配置。未传的字段保持原值。

        :param request: Request instance for ModifyProject.
        :type request: :class:`tencentcloud.makers.v20261113.models.ModifyProjectRequest`
        :rtype: :class:`tencentcloud.makers.v20261113.models.ModifyProjectResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("ModifyProject", params, headers=headers)
            response = json.loads(body)
            model = models.ModifyProjectResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def ModifyProjectEnvs(self, request):
        r"""按传入的 EnvVars 写入环境变量。

        :param request: Request instance for ModifyProjectEnvs.
        :type request: :class:`tencentcloud.makers.v20261113.models.ModifyProjectEnvsRequest`
        :rtype: :class:`tencentcloud.makers.v20261113.models.ModifyProjectEnvsResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("ModifyProjectEnvs", params, headers=headers)
            response = json.loads(body)
            model = models.ModifyProjectEnvsResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def ModifyZoneCustomDomainEnv(self, request):
        r"""把已绑定的自定义域名切到另一个环境。

        :param request: Request instance for ModifyZoneCustomDomainEnv.
        :type request: :class:`tencentcloud.makers.v20261113.models.ModifyZoneCustomDomainEnvRequest`
        :rtype: :class:`tencentcloud.makers.v20261113.models.ModifyZoneCustomDomainEnvResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("ModifyZoneCustomDomainEnv", params, headers=headers)
            response = json.loads(body)
            model = models.ModifyZoneCustomDomainEnvResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def PutKVRecord(self, request):
        r"""写入单条文本记录；键已存在时覆盖其值。不支持设置过期时间。存储容量限制只阻止写入；同时达到写操作配额时优先返回 LimitExceeded.CreateKvStorageQuotaExceeded。成功时无业务返回字段。

        :param request: Request instance for PutKVRecord.
        :type request: :class:`tencentcloud.makers.v20261113.models.PutKVRecordRequest`
        :rtype: :class:`tencentcloud.makers.v20261113.models.PutKVRecordResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("PutKVRecord", params, headers=headers)
            response = json.loads(body)
            model = models.PutKVRecordResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def RevealDatabaseCredential(self, request):
        r"""下发 Data API 的 pk_、sk_ 和地址。库必须 READY。Scope 只接受 authenticator。不返回数据库密码。

        :param request: Request instance for RevealDatabaseCredential.
        :type request: :class:`tencentcloud.makers.v20261113.models.RevealDatabaseCredentialRequest`
        :rtype: :class:`tencentcloud.makers.v20261113.models.RevealDatabaseCredentialResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("RevealDatabaseCredential", params, headers=headers)
            response = json.loads(body)
            model = models.RevealDatabaseCredentialResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def RevertDeployment(self, request):
        r"""把生产环境切到指定的历史部署：预设域名和 Production 自定义域名指向它，并设为当前生产版本。只能切到 Env 为 Production 且 Status 为 Success 的部署，否则返回 ResourceNotFound。

        :param request: Request instance for RevertDeployment.
        :type request: :class:`tencentcloud.makers.v20261113.models.RevertDeploymentRequest`
        :rtype: :class:`tencentcloud.makers.v20261113.models.RevertDeploymentResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("RevertDeployment", params, headers=headers)
            response = json.loads(body)
            model = models.RevertDeploymentResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def RotateDatabaseCredential(self, request):
        r"""更新密钥信息 PUBLISHABLE_KEY ，SECRET_KEY，更新后旧密钥立即失效。项目需要重新部署才能更新到新的密钥，过程中访问会中断。

        :param request: Request instance for RotateDatabaseCredential.
        :type request: :class:`tencentcloud.makers.v20261113.models.RotateDatabaseCredentialRequest`
        :rtype: :class:`tencentcloud.makers.v20261113.models.RotateDatabaseCredentialResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("RotateDatabaseCredential", params, headers=headers)
            response = json.loads(body)
            model = models.RotateDatabaseCredentialResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def UnbindDatabase(self, request):
        r"""删除一条数据库和项目的绑定。不删库、不删项目。没有这条绑定返回 ResourceNotFound。

        :param request: Request instance for UnbindDatabase.
        :type request: :class:`tencentcloud.makers.v20261113.models.UnbindDatabaseRequest`
        :rtype: :class:`tencentcloud.makers.v20261113.models.UnbindDatabaseResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("UnbindDatabase", params, headers=headers)
            response = json.loads(body)
            model = models.UnbindDatabaseResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def UnbindKVNamespaceFromProject(self, request):
        r"""解除指定站点内新 KV 命名空间与项目的绑定。两者均仍有效时，即使绑定已不存在，重复解绑也成功；项目校验可能返回 ResourceNotFound。解绑只修改管理面配置，不会实时撤销已部署版本的访问权；原部署需重新部署或刷新相关配置后才生效。成功时无业务返回字段。

        :param request: Request instance for UnbindKVNamespaceFromProject.
        :type request: :class:`tencentcloud.makers.v20261113.models.UnbindKVNamespaceFromProjectRequest`
        :rtype: :class:`tencentcloud.makers.v20261113.models.UnbindKVNamespaceFromProjectResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("UnbindKVNamespaceFromProject", params, headers=headers)
            response = json.loads(body)
            model = models.UnbindKVNamespaceFromProjectResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))