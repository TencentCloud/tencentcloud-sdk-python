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
from tencentcloud.makers.v20261113 import models
from typing import Dict


class MakersClient(AbstractClient):
    _apiVersion = '2026-11-13'
    _endpoint = 'makers.tencentcloudapi.com'
    _service = 'makers'

    async def BindDatabase(
            self,
            request: models.BindDatabaseRequest,
            opts: Dict = None,
    ) -> models.BindDatabaseResponse:
        """
        把 READY 的库绑到同站点项目。下次部署按别名注入 {Alias}_URL、{Alias}_PUBLISHABLE_KEY、{Alias}_SECRET_KEY。别名缺省 MY_PG。
        """
        
        kwargs = {}
        kwargs["action"] = "BindDatabase"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.BindDatabaseResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def BindKVNamespaceToProject(
            self,
            request: models.BindKVNamespaceToProjectRequest,
            opts: Dict = None,
    ) -> models.BindKVNamespaceToProjectResponse:
        """
        将当前账号和站点下的新 KV 命名空间按变量名绑定到同站点的存活项目；不接受旧 KV 命名空间。成功时无业务返回字段。
        """
        
        kwargs = {}
        kwargs["action"] = "BindKVNamespaceToProject"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.BindKVNamespaceToProjectResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def BlockProject(
            self,
            request: models.BlockProjectRequest,
            opts: Dict = None,
    ) -> models.BlockProjectResponse:
        """
        封禁或解封当前账号指定站点下的项目及域名。Status 支持 Ban或Normal。
        """
        
        kwargs = {}
        kwargs["action"] = "BlockProject"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.BlockProjectResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CancelDeployment(
            self,
            request: models.CancelDeploymentRequest,
            opts: Dict = None,
    ) -> models.CancelDeploymentResponse:
        """
        取消 Pending 或 Process 状态的部署。
        """
        
        kwargs = {}
        kwargs["action"] = "CancelDeployment"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CancelDeploymentResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CreateDatabase(
            self,
            request: models.CreateDatabaseRequest,
            opts: Dict = None,
    ) -> models.CreateDatabaseResponse:
        """
        创建平台托管 PostgreSQL。同步完成，成功时 Status 为 READY。库地域用 DatabaseRegion，不能用公共参数 Region。可选在就绪后绑定到项目。
        """
        
        kwargs = {}
        kwargs["action"] = "CreateDatabase"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CreateDatabaseResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CreateDeployment(
            self,
            request: models.CreateDeploymentRequest,
            opts: Dict = None,
    ) -> models.CreateDeploymentResponse:
        """
        创建部署。上传制品时 ViaMeta 和 Provider 传 Upload，TempBucketPath 传已上传对象的路径。
        """
        
        kwargs = {}
        kwargs["action"] = "CreateDeployment"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CreateDeploymentResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CreateEnvironment(
            self,
            request: models.CreateEnvironmentRequest,
            opts: Dict = None,
    ) -> models.CreateEnvironmentResponse:
        """
        为项目创建自定义环境（Custom 类型）。可指定环境标识 Slug、关联 Git 分支、自动部署开关及环境专属环境变量。自定义环境数量受站点套餐限制，免费版不支持；分支规则不能与项目内其他环境重叠。
        """
        
        kwargs = {}
        kwargs["action"] = "CreateEnvironment"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CreateEnvironmentResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CreateEventSubscriptions(
            self,
            request: models.CreateEventSubscriptionsRequest,
            opts: Dict = None,
    ) -> models.CreateEventSubscriptionsResponse:
        """
        在站点下创建事件订阅，项目部署、项目变更、域名变更等事件发生时按通知方式推送。每个站点每种通知方式只能创建一个订阅。Webhook 方式需提供推送地址，推送时通过 WebhookToken 供接收方校验来源，未指定时自动生成。
        """
        
        kwargs = {}
        kwargs["action"] = "CreateEventSubscriptions"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CreateEventSubscriptionsResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CreateKVNamespace(
            self,
            request: models.CreateKVNamespaceRequest,
            opts: Dict = None,
    ) -> models.CreateKVNamespaceResponse:
        """
        在显式指定的站点创建新 KV 命名空间，返回其 NamespaceId；创建时不可传入 NamespaceId。
        """
        
        kwargs = {}
        kwargs["action"] = "CreateKVNamespace"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CreateKVNamespaceResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CreateProject(
            self,
            request: models.CreateProjectRequest,
            opts: Dict = None,
    ) -> models.CreateProjectResponse:
        """
        创建项目。上传制品时 Provider 传 Upload，Channel 传 Custom。
        """
        
        kwargs = {}
        kwargs["action"] = "CreateProject"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CreateProjectResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CreateTenantToken(
            self,
            request: models.CreateTenantTokenRequest,
            opts: Dict = None,
    ) -> models.CreateTenantTokenResponse:
        """
        为租户签发子 API Token（Type 为 tenant）。子 Token 只能访问 TenantId 相同的项目。同一租户只有一个子 Token，再次签发会按新的 Expired 续期并返回同一个 Token。可用 DeleteTokens 接口按 TenantId 删除。
        """
        
        kwargs = {}
        kwargs["action"] = "CreateTenantToken"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CreateTenantTokenResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CreateZoneCustomDomain(
            self,
            request: models.CreateZoneCustomDomainRequest,
            opts: Dict = None,
    ) -> models.CreateZoneCustomDomainResponse:
        """
        把一个自定义域名绑到项目的指定环境。
        """
        
        kwargs = {}
        kwargs["action"] = "CreateZoneCustomDomain"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CreateZoneCustomDomainResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DeleteDatabase(
            self,
            request: models.DeleteDatabaseRequest,
            opts: Dict = None,
    ) -> models.DeleteDatabaseResponse:
        """
        删除平台托管 PostgreSQL。已经是 DELETED 时直接成功。MIGRATING 时拒绝。
        """
        
        kwargs = {}
        kwargs["action"] = "DeleteDatabase"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DeleteDatabaseResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DeleteEnvironment(
            self,
            request: models.DeleteEnvironmentRequest,
            opts: Dict = None,
    ) -> models.DeleteEnvironmentResponse:
        """
        删除项目的自定义环境，内置环境（Production、Preview）不可删除。删除后该环境下的部署记录归入 Preview 环境；仅作用于该环境的环境变量被删除，多环境共享的变量仅移除该环境作用域。
        """
        
        kwargs = {}
        kwargs["action"] = "DeleteEnvironment"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DeleteEnvironmentResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DeleteEventSubscriptions(
            self,
            request: models.DeleteEventSubscriptionsRequest,
            opts: Dict = None,
    ) -> models.DeleteEventSubscriptionsResponse:
        """
        批量删除站点下的事件订阅，单次最多 100 个，重复 ID 自动去重。任一订阅不存在或不属于该站点时整批不删除并返回错误。
        """
        
        kwargs = {}
        kwargs["action"] = "DeleteEventSubscriptions"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DeleteEventSubscriptionsResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DeleteKVNamespace(
            self,
            request: models.DeleteKVNamespaceRequest,
            opts: Dict = None,
    ) -> models.DeleteKVNamespaceResponse:
        """
        删除指定站点内已无项目绑定的新 KV 命名空间。仍被任何项目绑定时返回 ResourceInUse.KVNamespaceBound，须先解除全部绑定；不支持 Force 参数，不级联解绑。命名空间不存在时返回错误，不按删除成功处理。成功时无业务返回字段。
        """
        
        kwargs = {}
        kwargs["action"] = "DeleteKVNamespace"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DeleteKVNamespaceResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DeleteKVRecord(
            self,
            request: models.DeleteKVRecordRequest,
            opts: Dict = None,
    ) -> models.DeleteKVRecordResponse:
        """
        按完整键名删除单条记录，成功时无业务返回字段。已确认键不存在也视为成功；命名空间不存在、无权限或服务出错不视为成功。
        """
        
        kwargs = {}
        kwargs["action"] = "DeleteKVRecord"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DeleteKVRecordResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DeletePlatformMiddleware(
            self,
            request: models.DeletePlatformMiddlewareRequest,
            opts: Dict = None,
    ) -> models.DeletePlatformMiddlewareResponse:
        """
        删除平台请求中间件
        """
        
        kwargs = {}
        kwargs["action"] = "DeletePlatformMiddleware"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DeletePlatformMiddlewareResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DeleteProject(
            self,
            request: models.DeleteProjectRequest,
            opts: Dict = None,
    ) -> models.DeleteProjectResponse:
        """
        删除项目。进行中的构建会阻止删除。
        """
        
        kwargs = {}
        kwargs["action"] = "DeleteProject"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DeleteProjectResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DeleteProjectCustomDomains(
            self,
            request: models.DeleteProjectCustomDomainsRequest,
            opts: Dict = None,
    ) -> models.DeleteProjectCustomDomainsResponse:
        """
        按域名解绑项目的自定义域名。
        """
        
        kwargs = {}
        kwargs["action"] = "DeleteProjectCustomDomains"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DeleteProjectCustomDomainsResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DeleteProjectEnvs(
            self,
            request: models.DeleteProjectEnvsRequest,
            opts: Dict = None,
    ) -> models.DeleteProjectEnvsResponse:
        """
        按 EnvVars 删除环境变量。按 Id 或 Key 匹配。Value 必填但不参与匹配，可传任意值。
        """
        
        kwargs = {}
        kwargs["action"] = "DeleteProjectEnvs"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DeleteProjectEnvsResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DeleteTokens(
            self,
            request: models.DeleteTokensRequest,
            opts: Dict = None,
    ) -> models.DeleteTokensResponse:
        """
        按 TokenId 删除 API Token，或按 TenantId 作废该租户下的全部子 Token。TokenIds、TenantId 至少传一个。没有匹配的 Token 时返回 FailedOperation。
        """
        
        kwargs = {}
        kwargs["action"] = "DeleteTokens"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DeleteTokensResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeAgentMetricsByZone(
            self,
            request: models.DescribeAgentMetricsByZoneRequest,
            opts: Dict = None,
    ) -> models.DescribeAgentMetricsByZoneResponse:
        """
        查询站点维度 Agent 调用、模型调用、错误率、平均耗时、Token 消耗 KPI 概览、时序图表及按项目分页明细。
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeAgentMetricsByZone"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeAgentMetricsByZoneResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeBlobStats(
            self,
            request: models.DescribeBlobStatsRequest,
            opts: Dict = None,
    ) -> models.DescribeBlobStatsResponse:
        """
        查询站点或指定项目下 Blob 的读写请求次数、上下行流量时序以及存储容量快照曲线。
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeBlobStats"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeBlobStatsResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeCloudFunctionMetrics(
            self,
            request: models.DescribeCloudFunctionMetricsRequest,
            opts: Dict = None,
    ) -> models.DescribeCloudFunctionMetricsResponse:
        """
        查询云函数或 Agent 的调用次数、执行时长、内存占用、资源使用量、状态码分布、错误率与路径 Top 时序数据。
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeCloudFunctionMetrics"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeCloudFunctionMetricsResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeCloudFunctionProjectRequestCount(
            self,
            request: models.DescribeCloudFunctionProjectRequestCountRequest,
            opts: Dict = None,
    ) -> models.DescribeCloudFunctionProjectRequestCountResponse:
        """
        查询指定时间范围内站点下各项目的云函数或 Agent 请求总数，按请求数倒序返回最多 1000 个项目。
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeCloudFunctionProjectRequestCount"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeCloudFunctionProjectRequestCountResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeCosTempToken(
            self,
            request: models.DescribeCosTempTokenRequest,
            opts: Dict = None,
    ) -> models.DescribeCosTempTokenResponse:
        """
        获取上传制品用的 COS 桶、地域、目标路径和临时密钥。
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeCosTempToken"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeCosTempTokenResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeDatabaseBindings(
            self,
            request: models.DescribeDatabaseBindingsRequest,
            opts: Dict = None,
    ) -> models.DescribeDatabaseBindingsResponse:
        """
        列出某库已绑定的项目，按绑定时间降序。
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeDatabaseBindings"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeDatabaseBindingsResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeDatabaseDetail(
            self,
            request: models.DescribeDatabaseDetailRequest,
            opts: Dict = None,
    ) -> models.DescribeDatabaseDetailResponse:
        """
        查询单个平台托管 PostgreSQL。不存在或不属于当前账号时返回 InvalidParameter。
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeDatabaseDetail"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeDatabaseDetailResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeDatabaseObjects(
            self,
            request: models.DescribeDatabaseObjectsRequest,
            opts: Dict = None,
    ) -> models.DescribeDatabaseObjectsResponse:
        """
        列出 public 下的表和视图。库必须 READY。
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeDatabaseObjects"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeDatabaseObjectsResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeDatabaseQuota(
            self,
            request: models.DescribeDatabaseQuotaRequest,
            opts: Dict = None,
    ) -> models.DescribeDatabaseQuotaResponse:
        """
        查询账号库数配额。Used 按 AppId 统计未删除的库。Limit 由入参 Plan 决定，缺省 plan-free。
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeDatabaseQuota"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeDatabaseQuotaResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeDatabases(
            self,
            request: models.DescribeDatabasesRequest,
            opts: Dict = None,
    ) -> models.DescribeDatabasesResponse:
        """
        列出该 AppId 下未删除的库，按创建时间降序。不传 PageSize 时返回全部。
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeDatabases"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeDatabasesResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeDeploymentLog(
            self,
            request: models.DescribeDeploymentLogRequest,
            opts: Dict = None,
    ) -> models.DescribeDeploymentLogResponse:
        """
        返回构建日志的访问地址。
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeDeploymentLog"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeDeploymentLogResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeDeployments(
            self,
            request: models.DescribeDeploymentsRequest,
            opts: Dict = None,
    ) -> models.DescribeDeploymentsResponse:
        """
        查询项目的部署记录。
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeDeployments"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeDeploymentsResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeEnvironments(
            self,
            request: models.DescribeEnvironmentsRequest,
            opts: Dict = None,
    ) -> models.DescribeEnvironmentsResponse:
        """
        查询项目下的环境，含内置 Production、Preview 和自定义环境。
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeEnvironments"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeEnvironmentsResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeEventSubscriptions(
            self,
            request: models.DescribeEventSubscriptionsRequest,
            opts: Dict = None,
    ) -> models.DescribeEventSubscriptionsResponse:
        """
        分页查询站点下的事件订阅，支持按项目、事件类型、通知方式和启用状态筛选，按订阅 ID 升序返回。
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeEventSubscriptions"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeEventSubscriptionsResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeKVBindings(
            self,
            request: models.DescribeKVBindingsRequest,
            opts: Dict = None,
    ) -> models.DescribeKVBindingsResponse:
        """
        查询当前账号在指定站点的新 KV 项目绑定。省略所有过滤条件时列出本站新 KV 的绑定；同时传入 NamespaceId 和 ProjectId 时取交集。按 ProjectId 查询时，项目校验可能返回 ResourceNotFound。
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeKVBindings"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeKVBindingsResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeKVKeys(
            self,
            request: models.DescribeKVKeysRequest,
            opts: Dict = None,
    ) -> models.DescribeKVKeysResponse:
        """
        在指定命名空间内分页列出键名，可按前缀过滤；不返回值。NextCursor 为空字符串时停止翻页。
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeKVKeys"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeKVKeysResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeKVNamespaces(
            self,
            request: models.DescribeKVNamespacesRequest,
            opts: Dict = None,
    ) -> models.DescribeKVNamespacesResponse:
        """
        查询当前账号在指定站点的新 KV 命名空间。省略所有过滤条件时列出本站新 KV；同时传入 NamespaceId 和 Name 时取交集，Name 精确相等，不支持 LIKE 模糊匹配。
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeKVNamespaces"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeKVNamespacesResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeKVRecord(
            self,
            request: models.DescribeKVRecordRequest,
            opts: Dict = None,
    ) -> models.DescribeKVRecordResponse:
        """
        按完整键名读取单条记录。仅确认键不存在时返回 Found=false、Value=null；无权限、命名空间不存在或服务出错均不算缺键。
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeKVRecord"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeKVRecordResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribePlatformMiddleware(
            self,
            request: models.DescribePlatformMiddlewareRequest,
            opts: Dict = None,
    ) -> models.DescribePlatformMiddlewareResponse:
        """
        查询平台请求中间件。
        """
        
        kwargs = {}
        kwargs["action"] = "DescribePlatformMiddleware"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribePlatformMiddlewareResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribePlatformMiddlewareEnvs(
            self,
            request: models.DescribePlatformMiddlewareEnvsRequest,
            opts: Dict = None,
    ) -> models.DescribePlatformMiddlewareEnvsResponse:
        """
        查询指定工作空间（站点）下平台请求中间件的环境变量列表，按创建时间倒序。加密变量的 Value 固定返回空字符串；环境变量注入到 fetch(request, env, ctx) 的 env 上，最多 64 个。
        """
        
        kwargs = {}
        kwargs["action"] = "DescribePlatformMiddlewareEnvs"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribePlatformMiddlewareEnvsResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribePlatformMiddlewareKvBinds(
            self,
            request: models.DescribePlatformMiddlewareKvBindsRequest,
            opts: Dict = None,
    ) -> models.DescribePlatformMiddlewareKvBindsResponse:
        """
        查询指定工作空间（站点）下平台请求中间件的 KV 命名空间绑定列表。绑定变量名会以 js_binding 注入运行时成为全局变量，供中间件脚本调用 KV 方法；NamespaceId 即其它 KV 接口里的 OeKvNsId。
        """
        
        kwargs = {}
        kwargs["action"] = "DescribePlatformMiddlewareKvBinds"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribePlatformMiddlewareKvBindsResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribePlatformMiddlewareToken(
            self,
            request: models.DescribePlatformMiddlewareTokenRequest,
            opts: Dict = None,
    ) -> models.DescribePlatformMiddlewareTokenResponse:
        """
        查询平台中间件上传Token。
        """
        
        kwargs = {}
        kwargs["action"] = "DescribePlatformMiddlewareToken"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribePlatformMiddlewareTokenResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeProjectDatabases(
            self,
            request: models.DescribeProjectDatabasesRequest,
            opts: Dict = None,
    ) -> models.DescribeProjectDatabasesResponse:
        """
        列出某项目已绑定的库，按绑定时间降序。已删除的库不出现。
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeProjectDatabases"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeProjectDatabasesResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeProjectEnvs(
            self,
            request: models.DescribeProjectEnvsRequest,
            opts: Dict = None,
    ) -> models.DescribeProjectEnvsResponse:
        """
        查询项目环境变量。不传 Env 时返回全部作用域。
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeProjectEnvs"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeProjectEnvsResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeProjects(
            self,
            request: models.DescribeProjectsRequest,
            opts: Dict = None,
    ) -> models.DescribeProjectsResponse:
        """
        分页查询站点下的项目。Offset 是页码偏移，后端按 Offset * Limit 跳过。
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeProjects"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeProjectsResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeTimingFunctionAnalysisData(
            self,
            request: models.DescribeTimingFunctionAnalysisDataRequest,
            opts: Dict = None,
    ) -> models.DescribeTimingFunctionAnalysisDataResponse:
        """
        查询站点或项目下边缘函数的执行次数、CPU 耗时、挂钟耗时及分位时序数据。
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeTimingFunctionAnalysisData"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeTimingFunctionAnalysisDataResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeTimingFunctionRequestCountData(
            self,
            request: models.DescribeTimingFunctionRequestCountDataRequest,
            opts: Dict = None,
    ) -> models.DescribeTimingFunctionRequestCountDataResponse:
        """
        查询站点或项目下边缘函数总请求数、执行成功数与执行异常数三条时序曲线。
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeTimingFunctionRequestCountData"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeTimingFunctionRequestCountDataResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeTimingL7StatusCategoryData(
            self,
            request: models.DescribeTimingL7StatusCategoryDataRequest,
            opts: Dict = None,
    ) -> models.DescribeTimingL7StatusCategoryDataResponse:
        """
        查询站点或指定项目下 1XX、2XX、3XX、4XX、5XX 五类 L7 状态码请求数时序曲线。
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeTimingL7StatusCategoryData"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeTimingL7StatusCategoryDataResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeZoneCustomDomains(
            self,
            request: models.DescribeZoneCustomDomainsRequest,
            opts: Dict = None,
    ) -> models.DescribeZoneCustomDomainsResponse:
        """
        查询项目在站点下的自定义域名和预设域名。
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeZoneCustomDomains"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeZoneCustomDomainsResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeZoneL7AnalysisData(
            self,
            request: models.DescribeZoneL7AnalysisDataRequest,
            opts: Dict = None,
    ) -> models.DescribeZoneL7AnalysisDataResponse:
        """
        查询 Makers 站点级 L7 访问时序数据（流量、请求数、带宽），后台自动合并泛域名与非泛域名用量。
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeZoneL7AnalysisData"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeZoneL7AnalysisDataResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ExecuteDatabaseStatement(
            self,
            request: models.ExecuteDatabaseStatementRequest,
            opts: Dict = None,
    ) -> models.ExecuteDatabaseStatementResponse:
        """
        通过客户本身的 admin 账号来执行 PostgreSQL 数据库的管理操作。
        """
        
        kwargs = {}
        kwargs["action"] = "ExecuteDatabaseStatement"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ExecuteDatabaseStatementResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ModifyDatabaseBinding(
            self,
            request: models.ModifyDatabaseBindingRequest,
            opts: Dict = None,
    ) -> models.ModifyDatabaseBindingResponse:
        """
        修改已有绑定的别名。别名不变时直接成功。没有这条绑定返回 ResourceNotFound。
        """
        
        kwargs = {}
        kwargs["action"] = "ModifyDatabaseBinding"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ModifyDatabaseBindingResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ModifyDomainHttpConfig(
            self,
            request: models.ModifyDomainHttpConfigRequest,
            opts: Dict = None,
    ) -> models.ModifyDomainHttpConfigResponse:
        """
        修改域名的 HTTP 配置，包括 IPv6、HTTP/2、OCSP 装订、强制 HTTPS 跳转与 HSTS。未传的配置项保持原值。
        """
        
        kwargs = {}
        kwargs["action"] = "ModifyDomainHttpConfig"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ModifyDomainHttpConfigResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ModifyEnvironment(
            self,
            request: models.ModifyEnvironmentRequest,
            opts: Dict = None,
    ) -> models.ModifyEnvironmentResponse:
        """
        修改项目环境的名称、关联分支、自动部署开关或环境专属环境变量，通过 ProjectId + Slug 定位环境，Slug 不可修改。内置环境（Production、Preview）不允许修改名称；Production 始终自动部署，AutoDeploy 对其不生效。传入 EnvVars 时全量替换该环境下可见的环境变量。
        """
        
        kwargs = {}
        kwargs["action"] = "ModifyEnvironment"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ModifyEnvironmentResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ModifyEventSubscriptions(
            self,
            request: models.ModifyEventSubscriptionsRequest,
            opts: Dict = None,
    ) -> models.ModifyEventSubscriptionsResponse:
        """
        修改站点下已有事件订阅的项目范围、事件类型、推送地址、鉴权 Token 或启用状态，通过 SubscriptionId 定位订阅，通知方式不可修改。未传入的字段保持不变，ProjectIds、EventTypes 传入即整体替换；至少需要传入一个可修改字段。
        """
        
        kwargs = {}
        kwargs["action"] = "ModifyEventSubscriptions"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ModifyEventSubscriptionsResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ModifyPlatformMiddleware(
            self,
            request: models.ModifyPlatformMiddlewareRequest,
            opts: Dict = None,
    ) -> models.ModifyPlatformMiddlewareResponse:
        """
        修改平台请求中间件。
        此接口无法直接上传文件或上传代码内容，正确步骤如下：

        1. 先使用DescribePlatformMiddlewareToken查询腾讯云COS临时秘钥
        2. 使用第一步的临时秘钥将中间件内容传至平台COS桶。
        3. 调用此接口传入DescribePlatformMiddlewareToken返回的SourceKey和FileName。

        否则此接口会报错。
        """
        
        kwargs = {}
        kwargs["action"] = "ModifyPlatformMiddleware"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ModifyPlatformMiddlewareResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ModifyPlatformMiddlewareEnvs(
            self,
            request: models.ModifyPlatformMiddlewareEnvsRequest,
            opts: Dict = None,
    ) -> models.ModifyPlatformMiddlewareEnvsResponse:
        """
        按完整目标列表全量覆盖本站点平台请求中间件的环境变量，最多 64 项；漏传的变量会被删除。保存成功后若中间件已发布，会从 COS 重读原文并重新编译下发 js_mod，不刷新泛域名。成功时返回与查询接口相同的 Envs 结构。
        """
        
        kwargs = {}
        kwargs["action"] = "ModifyPlatformMiddlewareEnvs"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ModifyPlatformMiddlewareEnvsResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ModifyPlatformMiddlewareKvBinds(
            self,
            request: models.ModifyPlatformMiddlewareKvBindsRequest,
            opts: Dict = None,
    ) -> models.ModifyPlatformMiddlewareKvBindsResponse:
        """
        按完整目标列表全量覆盖本站点平台请求中间件的 KV 绑定，并刷新本站点全部平台泛域名；传空数组清空全部绑定。一个命名空间在同一站点只能绑定一次，变量名也不能重复。
        """
        
        kwargs = {}
        kwargs["action"] = "ModifyPlatformMiddlewareKvBinds"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ModifyPlatformMiddlewareKvBindsResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ModifyProject(
            self,
            request: models.ModifyProjectRequest,
            opts: Dict = None,
    ) -> models.ModifyProjectResponse:
        """
        修改项目名称和构建配置。未传的字段保持原值。
        """
        
        kwargs = {}
        kwargs["action"] = "ModifyProject"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ModifyProjectResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ModifyProjectEnvs(
            self,
            request: models.ModifyProjectEnvsRequest,
            opts: Dict = None,
    ) -> models.ModifyProjectEnvsResponse:
        """
        按传入的 EnvVars 写入环境变量。
        """
        
        kwargs = {}
        kwargs["action"] = "ModifyProjectEnvs"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ModifyProjectEnvsResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ModifyZoneCustomDomainEnv(
            self,
            request: models.ModifyZoneCustomDomainEnvRequest,
            opts: Dict = None,
    ) -> models.ModifyZoneCustomDomainEnvResponse:
        """
        把已绑定的自定义域名切到另一个环境。
        """
        
        kwargs = {}
        kwargs["action"] = "ModifyZoneCustomDomainEnv"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ModifyZoneCustomDomainEnvResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def PutKVRecord(
            self,
            request: models.PutKVRecordRequest,
            opts: Dict = None,
    ) -> models.PutKVRecordResponse:
        """
        写入单条文本记录；键已存在时覆盖其值。不支持设置过期时间。存储容量限制只阻止写入；同时达到写操作配额时优先返回 LimitExceeded.CreateKvStorageQuotaExceeded。成功时无业务返回字段。
        """
        
        kwargs = {}
        kwargs["action"] = "PutKVRecord"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.PutKVRecordResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def RevealDatabaseCredential(
            self,
            request: models.RevealDatabaseCredentialRequest,
            opts: Dict = None,
    ) -> models.RevealDatabaseCredentialResponse:
        """
        下发 Data API 的 pk_、sk_ 和地址。库必须 READY。Scope 只接受 authenticator。不返回数据库密码。
        """
        
        kwargs = {}
        kwargs["action"] = "RevealDatabaseCredential"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.RevealDatabaseCredentialResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def RevertDeployment(
            self,
            request: models.RevertDeploymentRequest,
            opts: Dict = None,
    ) -> models.RevertDeploymentResponse:
        """
        把生产环境切到指定的历史部署：预设域名和 Production 自定义域名指向它，并设为当前生产版本。只能切到 Env 为 Production 且 Status 为 Success 的部署，否则返回 ResourceNotFound。
        """
        
        kwargs = {}
        kwargs["action"] = "RevertDeployment"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.RevertDeploymentResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def RotateDatabaseCredential(
            self,
            request: models.RotateDatabaseCredentialRequest,
            opts: Dict = None,
    ) -> models.RotateDatabaseCredentialResponse:
        """
        更新密钥信息 PUBLISHABLE_KEY ，SECRET_KEY，更新后旧密钥立即失效。项目需要重新部署才能更新到新的密钥，过程中访问会中断。
        """
        
        kwargs = {}
        kwargs["action"] = "RotateDatabaseCredential"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.RotateDatabaseCredentialResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def UnbindDatabase(
            self,
            request: models.UnbindDatabaseRequest,
            opts: Dict = None,
    ) -> models.UnbindDatabaseResponse:
        """
        删除一条数据库和项目的绑定。不删库、不删项目。没有这条绑定返回 ResourceNotFound。
        """
        
        kwargs = {}
        kwargs["action"] = "UnbindDatabase"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.UnbindDatabaseResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def UnbindKVNamespaceFromProject(
            self,
            request: models.UnbindKVNamespaceFromProjectRequest,
            opts: Dict = None,
    ) -> models.UnbindKVNamespaceFromProjectResponse:
        """
        解除指定站点内新 KV 命名空间与项目的绑定。两者均仍有效时，即使绑定已不存在，重复解绑也成功；项目校验可能返回 ResourceNotFound。解绑只修改管理面配置，不会实时撤销已部署版本的访问权；原部署需重新部署或刷新相关配置后才生效。成功时无业务返回字段。
        """
        
        kwargs = {}
        kwargs["action"] = "UnbindKVNamespaceFromProject"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.UnbindKVNamespaceFromProjectResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)