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
from tencentcloud.tse.v20201207 import models
from typing import Dict


class TseClient(AbstractClient):
    _apiVersion = '2020-12-07'
    _endpoint = 'tse.tencentcloudapi.com'
    _service = 'tse'

    async def AddCloudNativeAPIGatewayConsumerGroupAuth(
            self,
            request: models.AddCloudNativeAPIGatewayConsumerGroupAuthRequest,
            opts: Dict = None,
    ) -> models.AddCloudNativeAPIGatewayConsumerGroupAuthResponse:
        """
        为资源（模型 API / MCP Server）添加消费者组授权。
        """
        
        kwargs = {}
        kwargs["action"] = "AddCloudNativeAPIGatewayConsumerGroupAuth"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.AddCloudNativeAPIGatewayConsumerGroupAuthResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def AddCloudNativeAPIGatewayConsumerInGroup(
            self,
            request: models.AddCloudNativeAPIGatewayConsumerInGroupRequest,
            opts: Dict = None,
    ) -> models.AddCloudNativeAPIGatewayConsumerInGroupResponse:
        """
        将消费者添加到消费者组。
        """
        
        kwargs = {}
        kwargs["action"] = "AddCloudNativeAPIGatewayConsumerInGroup"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.AddCloudNativeAPIGatewayConsumerInGroupResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def BindAutoScalerResourceStrategyToGroups(
            self,
            request: models.BindAutoScalerResourceStrategyToGroupsRequest,
            opts: Dict = None,
    ) -> models.BindAutoScalerResourceStrategyToGroupsResponse:
        """
        弹性伸缩策略批量绑定网关分组
        """
        
        kwargs = {}
        kwargs["action"] = "BindAutoScalerResourceStrategyToGroups"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.BindAutoScalerResourceStrategyToGroupsResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CloseWafProtection(
            self,
            request: models.CloseWafProtectionRequest,
            opts: Dict = None,
    ) -> models.CloseWafProtectionResponse:
        """
        关闭 WAF 防护
        """
        
        kwargs = {}
        kwargs["action"] = "CloseWafProtection"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CloseWafProtectionResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CreateAIGWCustomGuardrailPolicy(
            self,
            request: models.CreateAIGWCustomGuardrailPolicyRequest,
            opts: Dict = None,
    ) -> models.CreateAIGWCustomGuardrailPolicyResponse:
        """
        创建自定义安全服务策略。支持按方向审核、外部鉴权、送审窗口与优先级。3.9.9 起每个资源每项能力合计最多绑定 50 条策略，PII 按日志和转发分别计数。相同资源与策略重复绑定不重复占用。超过上限返回 LimitExceeded.LimitExceeded。
        """
        
        kwargs = {}
        kwargs["action"] = "CreateAIGWCustomGuardrailPolicy"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CreateAIGWCustomGuardrailPolicyResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CreateAutoScalerResourceStrategy(
            self,
            request: models.CreateAutoScalerResourceStrategyRequest,
            opts: Dict = None,
    ) -> models.CreateAutoScalerResourceStrategyResponse:
        """
        创建弹性伸缩策略
        """
        
        kwargs = {}
        kwargs["action"] = "CreateAutoScalerResourceStrategy"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CreateAutoScalerResourceStrategyResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CreateCloudNativeAPIGateway(
            self,
            request: models.CreateCloudNativeAPIGatewayRequest,
            opts: Dict = None,
    ) -> models.CreateCloudNativeAPIGatewayResponse:
        """
        创建云原生API网关实例
        """
        
        kwargs = {}
        kwargs["action"] = "CreateCloudNativeAPIGateway"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CreateCloudNativeAPIGatewayResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CreateCloudNativeAPIGatewayCanaryRule(
            self,
            request: models.CreateCloudNativeAPIGatewayCanaryRuleRequest,
            opts: Dict = None,
    ) -> models.CreateCloudNativeAPIGatewayCanaryRuleResponse:
        """
        创建云原生网关的灰度规则
        """
        
        kwargs = {}
        kwargs["action"] = "CreateCloudNativeAPIGatewayCanaryRule"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CreateCloudNativeAPIGatewayCanaryRuleResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CreateCloudNativeAPIGatewayCertificate(
            self,
            request: models.CreateCloudNativeAPIGatewayCertificateRequest,
            opts: Dict = None,
    ) -> models.CreateCloudNativeAPIGatewayCertificateResponse:
        """
        创建云原生网关证书
        """
        
        kwargs = {}
        kwargs["action"] = "CreateCloudNativeAPIGatewayCertificate"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CreateCloudNativeAPIGatewayCertificateResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CreateCloudNativeAPIGatewayConsumer(
            self,
            request: models.CreateCloudNativeAPIGatewayConsumerRequest,
            opts: Dict = None,
    ) -> models.CreateCloudNativeAPIGatewayConsumerResponse:
        """
        创建AI网关消费者。
        【消费者 API Key 有效期 v1.0.7】SecretBindType=AutoGenerate 时 AutoSecretKey 支持可选 Validity，期限规则与单条创建一致。Explicit Existing/None 禁止传 AutoSecretKey；省略 SecretBindType 沿用旧绑定推断，不处理 AutoSecretKey。返回 ID 为消费者 ID，不是密钥 ID。
        """
        
        kwargs = {}
        kwargs["action"] = "CreateCloudNativeAPIGatewayConsumer"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CreateCloudNativeAPIGatewayConsumerResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CreateCloudNativeAPIGatewayConsumerGroup(
            self,
            request: models.CreateCloudNativeAPIGatewayConsumerGroupRequest,
            opts: Dict = None,
    ) -> models.CreateCloudNativeAPIGatewayConsumerGroupResponse:
        """
        创建消费者组。
        """
        
        kwargs = {}
        kwargs["action"] = "CreateCloudNativeAPIGatewayConsumerGroup"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CreateCloudNativeAPIGatewayConsumerGroupResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CreateCloudNativeAPIGatewayLLMModelAPI(
            self,
            request: models.CreateCloudNativeAPIGatewayLLMModelAPIRequest,
            opts: Dict = None,
    ) -> models.CreateCloudNativeAPIGatewayLLMModelAPIResponse:
        """
        创建 LLM 模型 API。AUTO 智能路由可通过 ModelServiceRoute.AutoRouteConfig.CompressionEnabled 开启智能压缩，要求 Chat 场景、网关不低于 3.9.9 且具备上下文压缩能力。CompressionStatus、CompressionError 为只读查询字段，提交时忽略。敏感信息路由可通过 SensitiveWordRoute.PolicyIds 引用已启用且覆盖该模型 API 的内容安全策略。
        """
        
        kwargs = {}
        kwargs["action"] = "CreateCloudNativeAPIGatewayLLMModelAPI"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CreateCloudNativeAPIGatewayLLMModelAPIResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CreateCloudNativeAPIGatewayLLMModelService(
            self,
            request: models.CreateCloudNativeAPIGatewayLLMModelServiceRequest,
            opts: Dict = None,
    ) -> models.CreateCloudNativeAPIGatewayLLMModelServiceResponse:
        """
        创建指定网关实例内的 LLM 模型服务。同一网关下 Name 唯一。可为明确请求 gzip 的供应商选择是否关闭上游压缩协商。
        """
        
        kwargs = {}
        kwargs["action"] = "CreateCloudNativeAPIGatewayLLMModelService"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CreateCloudNativeAPIGatewayLLMModelServiceResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CreateCloudNativeAPIGatewayPublicNetwork(
            self,
            request: models.CreateCloudNativeAPIGatewayPublicNetworkRequest,
            opts: Dict = None,
    ) -> models.CreateCloudNativeAPIGatewayPublicNetworkResponse:
        """
        创建公网网络配置
        """
        
        kwargs = {}
        kwargs["action"] = "CreateCloudNativeAPIGatewayPublicNetwork"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CreateCloudNativeAPIGatewayPublicNetworkResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CreateCloudNativeAPIGatewayRoute(
            self,
            request: models.CreateCloudNativeAPIGatewayRouteRequest,
            opts: Dict = None,
    ) -> models.CreateCloudNativeAPIGatewayRouteResponse:
        """
        创建云原生网关路由
        """
        
        kwargs = {}
        kwargs["action"] = "CreateCloudNativeAPIGatewayRoute"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CreateCloudNativeAPIGatewayRouteResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CreateCloudNativeAPIGatewayRouteRateLimit(
            self,
            request: models.CreateCloudNativeAPIGatewayRouteRateLimitRequest,
            opts: Dict = None,
    ) -> models.CreateCloudNativeAPIGatewayRouteRateLimitResponse:
        """
        创建云原生网关限流插件(路由)
        """
        
        kwargs = {}
        kwargs["action"] = "CreateCloudNativeAPIGatewayRouteRateLimit"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CreateCloudNativeAPIGatewayRouteRateLimitResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CreateCloudNativeAPIGatewaySecretKey(
            self,
            request: models.CreateCloudNativeAPIGatewaySecretKeyRequest,
            opts: Dict = None,
    ) -> models.CreateCloudNativeAPIGatewaySecretKeyResponse:
        """
        创建消费者密钥。
        【消费者批量自动分配 API Key｜修改：内部并发/配额逻辑，字段不变】消费者密钥单条创建在事务中使用与批量预留相同的实例写锁，配额检查使用当前锁定读，避免单条与批量并发绕过配额。仍是单条创建；原 GenerateType、请求字段、既有配额错误语义及 Result.Success/ID 不变，不增加 ConsumerIds/ClientToken。
        【消费者 API Key 有效期 v1.0.7】私有消费者 ApiKey 新增可选 Validity。网关版本 >=3.9.9 省略时默认 90 个自然日、Asia/Shanghai；显式 Permanent 表示永久，旧版本省略保持永久、显式传入拒绝。System 新 Key 初始化一次性明文展示机会；Custom/KMS 不授予展示机会。有限期 KMS 依赖服务端同步能力。
        """
        
        kwargs = {}
        kwargs["action"] = "CreateCloudNativeAPIGatewaySecretKey"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CreateCloudNativeAPIGatewaySecretKeyResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CreateCloudNativeAPIGatewayService(
            self,
            request: models.CreateCloudNativeAPIGatewayServiceRequest,
            opts: Dict = None,
    ) -> models.CreateCloudNativeAPIGatewayServiceResponse:
        """
        创建云原生网关服务
        """
        
        kwargs = {}
        kwargs["action"] = "CreateCloudNativeAPIGatewayService"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CreateCloudNativeAPIGatewayServiceResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CreateCloudNativeAPIGatewayServiceRateLimit(
            self,
            request: models.CreateCloudNativeAPIGatewayServiceRateLimitRequest,
            opts: Dict = None,
    ) -> models.CreateCloudNativeAPIGatewayServiceRateLimitResponse:
        """
        创建云原生网关限流插件(服务)
        """
        
        kwargs = {}
        kwargs["action"] = "CreateCloudNativeAPIGatewayServiceRateLimit"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CreateCloudNativeAPIGatewayServiceRateLimitResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CreateConfigFile(
            self,
            request: models.CreateConfigFileRequest,
            opts: Dict = None,
    ) -> models.CreateConfigFileResponse:
        """
        创建配置文件
        """
        
        kwargs = {}
        kwargs["action"] = "CreateConfigFile"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CreateConfigFileResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CreateConfigFileGroup(
            self,
            request: models.CreateConfigFileGroupRequest,
            opts: Dict = None,
    ) -> models.CreateConfigFileGroupResponse:
        """
        创建服务治理中心配置文件组
        """
        
        kwargs = {}
        kwargs["action"] = "CreateConfigFileGroup"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CreateConfigFileGroupResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CreateEngine(
            self,
            request: models.CreateEngineRequest,
            opts: Dict = None,
    ) -> models.CreateEngineResponse:
        """
        创建引擎实例
        """
        
        kwargs = {}
        kwargs["action"] = "CreateEngine"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CreateEngineResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CreateGovernanceAlias(
            self,
            request: models.CreateGovernanceAliasRequest,
            opts: Dict = None,
    ) -> models.CreateGovernanceAliasResponse:
        """
        创建治理中心服务别名
        """
        
        kwargs = {}
        kwargs["action"] = "CreateGovernanceAlias"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CreateGovernanceAliasResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CreateGovernanceInstances(
            self,
            request: models.CreateGovernanceInstancesRequest,
            opts: Dict = None,
    ) -> models.CreateGovernanceInstancesResponse:
        """
        创建服务实例
        """
        
        kwargs = {}
        kwargs["action"] = "CreateGovernanceInstances"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CreateGovernanceInstancesResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CreateGovernanceLaneGroups(
            self,
            request: models.CreateGovernanceLaneGroupsRequest,
            opts: Dict = None,
    ) -> models.CreateGovernanceLaneGroupsResponse:
        """
        创建泳道组
        """
        
        kwargs = {}
        kwargs["action"] = "CreateGovernanceLaneGroups"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CreateGovernanceLaneGroupsResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CreateGovernanceNamespaces(
            self,
            request: models.CreateGovernanceNamespacesRequest,
            opts: Dict = None,
    ) -> models.CreateGovernanceNamespacesResponse:
        """
        创建治理中心命名空间
        """
        
        kwargs = {}
        kwargs["action"] = "CreateGovernanceNamespaces"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CreateGovernanceNamespacesResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CreateGovernanceServices(
            self,
            request: models.CreateGovernanceServicesRequest,
            opts: Dict = None,
    ) -> models.CreateGovernanceServicesResponse:
        """
        创建治理中心服务
        """
        
        kwargs = {}
        kwargs["action"] = "CreateGovernanceServices"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CreateGovernanceServicesResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CreateNativeGatewayServerGroup(
            self,
            request: models.CreateNativeGatewayServerGroupRequest,
            opts: Dict = None,
    ) -> models.CreateNativeGatewayServerGroupResponse:
        """
        创建云原生网关引擎分组
        """
        
        kwargs = {}
        kwargs["action"] = "CreateNativeGatewayServerGroup"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CreateNativeGatewayServerGroupResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CreateNativeGatewayServiceSource(
            self,
            request: models.CreateNativeGatewayServiceSourceRequest,
            opts: Dict = None,
    ) -> models.CreateNativeGatewayServiceSourceResponse:
        """
        创建网关服务来源
        """
        
        kwargs = {}
        kwargs["action"] = "CreateNativeGatewayServiceSource"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CreateNativeGatewayServiceSourceResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CreateOrModifyCloudNativeAPIGatewayCORS(
            self,
            request: models.CreateOrModifyCloudNativeAPIGatewayCORSRequest,
            opts: Dict = None,
    ) -> models.CreateOrModifyCloudNativeAPIGatewayCORSResponse:
        """
        创建或编辑云原生网关跨域配置
        """
        
        kwargs = {}
        kwargs["action"] = "CreateOrModifyCloudNativeAPIGatewayCORS"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CreateOrModifyCloudNativeAPIGatewayCORSResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CreateOrModifyCloudNativeAPIGatewayIPRestriction(
            self,
            request: models.CreateOrModifyCloudNativeAPIGatewayIPRestrictionRequest,
            opts: Dict = None,
    ) -> models.CreateOrModifyCloudNativeAPIGatewayIPRestrictionResponse:
        """
        创建或编辑云原生网关访问控制
        """
        
        kwargs = {}
        kwargs["action"] = "CreateOrModifyCloudNativeAPIGatewayIPRestriction"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CreateOrModifyCloudNativeAPIGatewayIPRestrictionResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CreateOrUpdateConfigFileAndRelease(
            self,
            request: models.CreateOrUpdateConfigFileAndReleaseRequest,
            opts: Dict = None,
    ) -> models.CreateOrUpdateConfigFileAndReleaseResponse:
        """
        创建或更新配置文件并发布配置
        """
        
        kwargs = {}
        kwargs["action"] = "CreateOrUpdateConfigFileAndRelease"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CreateOrUpdateConfigFileAndReleaseResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CreateWafDomains(
            self,
            request: models.CreateWafDomainsRequest,
            opts: Dict = None,
    ) -> models.CreateWafDomainsResponse:
        """
        新建 WAF 防护域名
        """
        
        kwargs = {}
        kwargs["action"] = "CreateWafDomains"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CreateWafDomainsResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DeleteAIGWCustomGuardrailPolicy(
            self,
            request: models.DeleteAIGWCustomGuardrailPolicyRequest,
            opts: Dict = None,
    ) -> models.DeleteAIGWCustomGuardrailPolicyResponse:
        """
        先清理该策略的 Route 插件投影，再删除策略和绑定。清理失败返回 Result.Success=false，保留策略供排障后重试；不删除绑定的模型、MCP、Agent 或审核引擎服务。网关需满足最低版本 3.9.6，且已安装、启用并加载 cngw-ai-custom-guardrail。创建、修改、删除要求网关处于稳定 Running 状态，升级/回滚/撤销升级期间不能修改策略。

        本产品为 tse，版本为 2020-12-07。公共参数及签名按云 API 规范配置；在 API Explorer 选择目标环境，示例正文仅为业务参数，中文诊断示例以公共参数 Language=zh-CN 为前提。响应业务字段统一位于 Response.Result，Response.RequestId 为云 API 请求 ID；HTTP 成功不代表 Result.Success=true。示例 ID、域名和鉴权值均为占位内容，须替换为实际值。
        """
        
        kwargs = {}
        kwargs["action"] = "DeleteAIGWCustomGuardrailPolicy"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DeleteAIGWCustomGuardrailPolicyResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DeleteAutoScalerResourceStrategy(
            self,
            request: models.DeleteAutoScalerResourceStrategyRequest,
            opts: Dict = None,
    ) -> models.DeleteAutoScalerResourceStrategyResponse:
        """
        删除弹性伸缩策略
        """
        
        kwargs = {}
        kwargs["action"] = "DeleteAutoScalerResourceStrategy"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DeleteAutoScalerResourceStrategyResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DeleteCloudNativeAPIGateway(
            self,
            request: models.DeleteCloudNativeAPIGatewayRequest,
            opts: Dict = None,
    ) -> models.DeleteCloudNativeAPIGatewayResponse:
        """
        删除云原生API网关实例
        """
        
        kwargs = {}
        kwargs["action"] = "DeleteCloudNativeAPIGateway"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DeleteCloudNativeAPIGatewayResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DeleteCloudNativeAPIGatewayCORS(
            self,
            request: models.DeleteCloudNativeAPIGatewayCORSRequest,
            opts: Dict = None,
    ) -> models.DeleteCloudNativeAPIGatewayCORSResponse:
        """
        删除云原生网关跨域插件
        """
        
        kwargs = {}
        kwargs["action"] = "DeleteCloudNativeAPIGatewayCORS"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DeleteCloudNativeAPIGatewayCORSResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DeleteCloudNativeAPIGatewayCanaryRule(
            self,
            request: models.DeleteCloudNativeAPIGatewayCanaryRuleRequest,
            opts: Dict = None,
    ) -> models.DeleteCloudNativeAPIGatewayCanaryRuleResponse:
        """
        删除云原生网关的灰度规则
        """
        
        kwargs = {}
        kwargs["action"] = "DeleteCloudNativeAPIGatewayCanaryRule"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DeleteCloudNativeAPIGatewayCanaryRuleResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DeleteCloudNativeAPIGatewayCertificate(
            self,
            request: models.DeleteCloudNativeAPIGatewayCertificateRequest,
            opts: Dict = None,
    ) -> models.DeleteCloudNativeAPIGatewayCertificateResponse:
        """
        删除云原生网关证书
        """
        
        kwargs = {}
        kwargs["action"] = "DeleteCloudNativeAPIGatewayCertificate"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DeleteCloudNativeAPIGatewayCertificateResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DeleteCloudNativeAPIGatewayConsumer(
            self,
            request: models.DeleteCloudNativeAPIGatewayConsumerRequest,
            opts: Dict = None,
    ) -> models.DeleteCloudNativeAPIGatewayConsumerResponse:
        """
        删除消费者（被绑定到消费者组/密钥时需先解绑）。
        """
        
        kwargs = {}
        kwargs["action"] = "DeleteCloudNativeAPIGatewayConsumer"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DeleteCloudNativeAPIGatewayConsumerResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DeleteCloudNativeAPIGatewayConsumerGroup(
            self,
            request: models.DeleteCloudNativeAPIGatewayConsumerGroupRequest,
            opts: Dict = None,
    ) -> models.DeleteCloudNativeAPIGatewayConsumerGroupResponse:
        """
        删除消费者组（被授权资源占用时返回 CheckItems）。
        """
        
        kwargs = {}
        kwargs["action"] = "DeleteCloudNativeAPIGatewayConsumerGroup"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DeleteCloudNativeAPIGatewayConsumerGroupResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DeleteCloudNativeAPIGatewayIPRestriction(
            self,
            request: models.DeleteCloudNativeAPIGatewayIPRestrictionRequest,
            opts: Dict = None,
    ) -> models.DeleteCloudNativeAPIGatewayIPRestrictionResponse:
        """
        删除云原生网关访问控制
        """
        
        kwargs = {}
        kwargs["action"] = "DeleteCloudNativeAPIGatewayIPRestriction"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DeleteCloudNativeAPIGatewayIPRestrictionResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DeleteCloudNativeAPIGatewayLLMModelAPI(
            self,
            request: models.DeleteCloudNativeAPIGatewayLLMModelAPIRequest,
            opts: Dict = None,
    ) -> models.DeleteCloudNativeAPIGatewayLLMModelAPIResponse:
        """
        删除 LLM 模型 API。
        """
        
        kwargs = {}
        kwargs["action"] = "DeleteCloudNativeAPIGatewayLLMModelAPI"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DeleteCloudNativeAPIGatewayLLMModelAPIResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DeleteCloudNativeAPIGatewayLLMModelService(
            self,
            request: models.DeleteCloudNativeAPIGatewayLLMModelServiceRequest,
            opts: Dict = None,
    ) -> models.DeleteCloudNativeAPIGatewayLLMModelServiceResponse:
        """
        删除 LLM 模型服务（被模型 API 绑定时需先解绑）。
        """
        
        kwargs = {}
        kwargs["action"] = "DeleteCloudNativeAPIGatewayLLMModelService"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DeleteCloudNativeAPIGatewayLLMModelServiceResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DeleteCloudNativeAPIGatewayPublicNetwork(
            self,
            request: models.DeleteCloudNativeAPIGatewayPublicNetworkRequest,
            opts: Dict = None,
    ) -> models.DeleteCloudNativeAPIGatewayPublicNetworkResponse:
        """
        删除公网网络配置
        """
        
        kwargs = {}
        kwargs["action"] = "DeleteCloudNativeAPIGatewayPublicNetwork"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DeleteCloudNativeAPIGatewayPublicNetworkResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DeleteCloudNativeAPIGatewayRoute(
            self,
            request: models.DeleteCloudNativeAPIGatewayRouteRequest,
            opts: Dict = None,
    ) -> models.DeleteCloudNativeAPIGatewayRouteResponse:
        """
        删除云原生网关路由
        """
        
        kwargs = {}
        kwargs["action"] = "DeleteCloudNativeAPIGatewayRoute"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DeleteCloudNativeAPIGatewayRouteResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DeleteCloudNativeAPIGatewayRouteRateLimit(
            self,
            request: models.DeleteCloudNativeAPIGatewayRouteRateLimitRequest,
            opts: Dict = None,
    ) -> models.DeleteCloudNativeAPIGatewayRouteRateLimitResponse:
        """
        删除云原生网关的限流插件(路由)
        """
        
        kwargs = {}
        kwargs["action"] = "DeleteCloudNativeAPIGatewayRouteRateLimit"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DeleteCloudNativeAPIGatewayRouteRateLimitResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DeleteCloudNativeAPIGatewaySecretKey(
            self,
            request: models.DeleteCloudNativeAPIGatewaySecretKeyRequest,
            opts: Dict = None,
    ) -> models.DeleteCloudNativeAPIGatewaySecretKeyResponse:
        """
        删除消费者密钥（被绑定时需先解绑）。
        【消费者批量自动分配 API Key｜修改：新增未完成批次保护，字段不变】目标密钥属于批次且对应项处于 Pending/Running/Reconciling 时，删除返回 OperationDenied.BatchKeyPending。完成后仍执行原绑定/依赖删除检查；原 GatewayId/SecretKeyId 不变，成功不新增业务 Result。删除已生成密钥不改写批次历史成功，
        【消费者 API Key 有效期 v1.0.7】删除私有消费者 ApiKey 后取消尚未发布的临期提醒；不重置一次性明文展示状态。批次历史成功不改写；批次查询仅脱敏，IncludeSecretValues=true 已停用。
        """
        
        kwargs = {}
        kwargs["action"] = "DeleteCloudNativeAPIGatewaySecretKey"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DeleteCloudNativeAPIGatewaySecretKeyResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DeleteCloudNativeAPIGatewayService(
            self,
            request: models.DeleteCloudNativeAPIGatewayServiceRequest,
            opts: Dict = None,
    ) -> models.DeleteCloudNativeAPIGatewayServiceResponse:
        """
        删除云原生网关服务
        """
        
        kwargs = {}
        kwargs["action"] = "DeleteCloudNativeAPIGatewayService"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DeleteCloudNativeAPIGatewayServiceResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DeleteCloudNativeAPIGatewayServiceRateLimit(
            self,
            request: models.DeleteCloudNativeAPIGatewayServiceRateLimitRequest,
            opts: Dict = None,
    ) -> models.DeleteCloudNativeAPIGatewayServiceRateLimitResponse:
        """
        删除云原生网关的限流插件(服务)
        """
        
        kwargs = {}
        kwargs["action"] = "DeleteCloudNativeAPIGatewayServiceRateLimit"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DeleteCloudNativeAPIGatewayServiceRateLimitResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DeleteConfigFileGroup(
            self,
            request: models.DeleteConfigFileGroupRequest,
            opts: Dict = None,
    ) -> models.DeleteConfigFileGroupResponse:
        """
        删除配置文件分组
        """
        
        kwargs = {}
        kwargs["action"] = "DeleteConfigFileGroup"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DeleteConfigFileGroupResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DeleteConfigFileReleases(
            self,
            request: models.DeleteConfigFileReleasesRequest,
            opts: Dict = None,
    ) -> models.DeleteConfigFileReleasesResponse:
        """
        删除配置发布
        """
        
        kwargs = {}
        kwargs["action"] = "DeleteConfigFileReleases"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DeleteConfigFileReleasesResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DeleteConfigFiles(
            self,
            request: models.DeleteConfigFilesRequest,
            opts: Dict = None,
    ) -> models.DeleteConfigFilesResponse:
        """
        删除配置文件
        """
        
        kwargs = {}
        kwargs["action"] = "DeleteConfigFiles"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DeleteConfigFilesResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DeleteEngine(
            self,
            request: models.DeleteEngineRequest,
            opts: Dict = None,
    ) -> models.DeleteEngineResponse:
        """
        删除引擎实例
        """
        
        kwargs = {}
        kwargs["action"] = "DeleteEngine"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DeleteEngineResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DeleteGovernanceAliases(
            self,
            request: models.DeleteGovernanceAliasesRequest,
            opts: Dict = None,
    ) -> models.DeleteGovernanceAliasesResponse:
        """
        删除治理中心服务别名
        """
        
        kwargs = {}
        kwargs["action"] = "DeleteGovernanceAliases"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DeleteGovernanceAliasesResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DeleteGovernanceInstances(
            self,
            request: models.DeleteGovernanceInstancesRequest,
            opts: Dict = None,
    ) -> models.DeleteGovernanceInstancesResponse:
        """
        删除服务实例
        """
        
        kwargs = {}
        kwargs["action"] = "DeleteGovernanceInstances"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DeleteGovernanceInstancesResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DeleteGovernanceInstancesByHost(
            self,
            request: models.DeleteGovernanceInstancesByHostRequest,
            opts: Dict = None,
    ) -> models.DeleteGovernanceInstancesByHostResponse:
        """
        删除治理中心服务实例
        """
        
        kwargs = {}
        kwargs["action"] = "DeleteGovernanceInstancesByHost"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DeleteGovernanceInstancesByHostResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DeleteGovernanceLaneGroups(
            self,
            request: models.DeleteGovernanceLaneGroupsRequest,
            opts: Dict = None,
    ) -> models.DeleteGovernanceLaneGroupsResponse:
        """
        删除泳道组
        """
        
        kwargs = {}
        kwargs["action"] = "DeleteGovernanceLaneGroups"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DeleteGovernanceLaneGroupsResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DeleteGovernanceNamespaces(
            self,
            request: models.DeleteGovernanceNamespacesRequest,
            opts: Dict = None,
    ) -> models.DeleteGovernanceNamespacesResponse:
        """
        删除治理中心命名空间
        """
        
        kwargs = {}
        kwargs["action"] = "DeleteGovernanceNamespaces"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DeleteGovernanceNamespacesResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DeleteGovernanceServices(
            self,
            request: models.DeleteGovernanceServicesRequest,
            opts: Dict = None,
    ) -> models.DeleteGovernanceServicesResponse:
        """
        删除治理中心服务
        """
        
        kwargs = {}
        kwargs["action"] = "DeleteGovernanceServices"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DeleteGovernanceServicesResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DeleteNativeGatewayServerGroup(
            self,
            request: models.DeleteNativeGatewayServerGroupRequest,
            opts: Dict = None,
    ) -> models.DeleteNativeGatewayServerGroupResponse:
        """
        删除网关实例分组
        """
        
        kwargs = {}
        kwargs["action"] = "DeleteNativeGatewayServerGroup"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DeleteNativeGatewayServerGroupResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DeleteNativeGatewayServiceSource(
            self,
            request: models.DeleteNativeGatewayServiceSourceRequest,
            opts: Dict = None,
    ) -> models.DeleteNativeGatewayServiceSourceResponse:
        """
        删除网关服务来源实例
        """
        
        kwargs = {}
        kwargs["action"] = "DeleteNativeGatewayServiceSource"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DeleteNativeGatewayServiceSourceResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DeleteWafDomains(
            self,
            request: models.DeleteWafDomainsRequest,
            opts: Dict = None,
    ) -> models.DeleteWafDomainsResponse:
        """
        删除 WAF 防护域名
        """
        
        kwargs = {}
        kwargs["action"] = "DeleteWafDomains"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DeleteWafDomainsResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeAIGWCustomGuardrailBindableResources(
            self,
            request: models.DescribeAIGWCustomGuardrailBindableResourcesRequest,
            opts: Dict = None,
    ) -> models.DescribeAIGWCustomGuardrailBindableResourcesResponse:
        """
        按一种业务资源类型分页查询绑定候选及 Route 占用情况。编辑策略时传 PolicyId 排除自身占用，选择时同时检查 Supported 和 Occupied。当前屏蔽的 Dify/Custom Agent、Legacy SSE MCP 不进入可绑定列表。创建策略时使用 ResourceId，不使用 RouteIds。

        本产品为 tse，版本为 2020-12-07。公共参数及签名按云 API 规范配置；在 API Explorer 选择目标环境，示例正文仅为业务参数，中文诊断示例以公共参数 Language=zh-CN 为前提。响应业务字段统一位于 Response.Result，Response.RequestId 为云 API 请求 ID；HTTP 成功不代表 Result.Success=true。示例 ID、域名和鉴权值均为占位内容，须替换为实际值。
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeAIGWCustomGuardrailBindableResources"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeAIGWCustomGuardrailBindableResourcesResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeAIGWCustomGuardrailCapabilities(
            self,
            request: models.DescribeAIGWCustomGuardrailCapabilitiesRequest,
            opts: Dict = None,
    ) -> models.DescribeAIGWCustomGuardrailCapabilitiesResponse:
        """
        查询当前控制面支持的协议分类、业务资源类型、审核方向及限制。会校验网关版本和插件可用性。Limits 是能力说明，不等于创建/修改策略可配置的字段，也不是逐个数据面实例的实时状态。

        本产品为 tse，版本为 2020-12-07。公共参数及签名按云 API 规范配置；在 API Explorer 选择目标环境，示例正文仅为业务参数，中文诊断示例以公共参数 Language=zh-CN 为前提。响应业务字段统一位于 Response.Result，Response.RequestId 为云 API 请求 ID；HTTP 成功不代表 Result.Success=true。示例 ID、域名和鉴权值均为占位内容，须替换为实际值。
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeAIGWCustomGuardrailCapabilities"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeAIGWCustomGuardrailCapabilitiesResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeAIGWCustomGuardrailHits(
            self,
            request: models.DescribeAIGWCustomGuardrailHitsRequest,
            opts: Dict = None,
    ) -> models.DescribeAIGWCustomGuardrailHitsResponse:
        """
        从网关 RuntimeEventLog 对应 CLS 主题分页查询审核记录，调用前需开启日志投递。按时间倒序返回，查询时间入参为 Unix 秒，记录 Timestamp 为 Unix 毫秒；同一流式业务请求可有多次审核记录。当前查询无导出接口的 1000 条截断限制，使用 Offset/Limit 翻页。

        本产品为 tse，版本为 2020-12-07。公共参数及签名按云 API 规范配置；在 API Explorer 选择目标环境，示例正文仅为业务参数，中文诊断示例以公共参数 Language=zh-CN 为前提。响应业务字段统一位于 Response.Result，Response.RequestId 为云 API 请求 ID；HTTP 成功不代表 Result.Success=true。示例 ID、域名和鉴权值均为占位内容，须替换为实际值。
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeAIGWCustomGuardrailHits"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeAIGWCustomGuardrailHitsResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeAIGWCustomGuardrailPolicy(
            self,
            request: models.DescribeAIGWCustomGuardrailPolicyRequest,
            opts: Dict = None,
    ) -> models.DescribeAIGWCustomGuardrailPolicyResponse:
        """
        查询已有策略、脱敏鉴权配置、资源绑定与配置同步状态。Result 本身就是策略对象，不是 Result.Policy。密钥不返回明文，编辑时省略 ApiKey 即可保留。

        本产品为 tse，版本为 2020-12-07。公共参数及签名按云 API 规范配置；在 API Explorer 选择目标环境，示例正文仅为业务参数，中文诊断示例以公共参数 Language=zh-CN 为前提。响应业务字段统一位于 Response.Result，Response.RequestId 为云 API 请求 ID；HTTP 成功不代表 Result.Success=true。示例 ID、域名和鉴权值均为占位内容，须替换为实际值。
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeAIGWCustomGuardrailPolicy"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeAIGWCustomGuardrailPolicyResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeAIGWCustomGuardrailPolicyList(
            self,
            request: models.DescribeAIGWCustomGuardrailPolicyListRequest,
            opts: Dict = None,
    ) -> models.DescribeAIGWCustomGuardrailPolicyListResponse:
        """
        按网关分页查询策略；Limit 必填，范围 1～100，Offset 默认 0。支持名称/描述搜索及配置过滤；同项多值 OR，不同过滤项 AND。Result.DataList 为策略数组。

        本产品为 tse，版本为 2020-12-07。公共参数及签名按云 API 规范配置；在 API Explorer 选择目标环境，示例正文仅为业务参数，中文诊断示例以公共参数 Language=zh-CN 为前提。响应业务字段统一位于 Response.Result，Response.RequestId 为云 API 请求 ID；HTTP 成功不代表 Result.Success=true。示例 ID、域名和鉴权值均为占位内容，须替换为实际值。
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeAIGWCustomGuardrailPolicyList"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeAIGWCustomGuardrailPolicyListResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeAllConfigFileTemplates(
            self,
            request: models.DescribeAllConfigFileTemplatesRequest,
            opts: Dict = None,
    ) -> models.DescribeAllConfigFileTemplatesResponse:
        """
        获取全量配置文件模板列表
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeAllConfigFileTemplates"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeAllConfigFileTemplatesResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeAutoScalerResourceStrategies(
            self,
            request: models.DescribeAutoScalerResourceStrategiesRequest,
            opts: Dict = None,
    ) -> models.DescribeAutoScalerResourceStrategiesResponse:
        """
        查看弹性伸缩策略列表
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeAutoScalerResourceStrategies"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeAutoScalerResourceStrategiesResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeAutoScalerResourceStrategyBindingGroups(
            self,
            request: models.DescribeAutoScalerResourceStrategyBindingGroupsRequest,
            opts: Dict = None,
    ) -> models.DescribeAutoScalerResourceStrategyBindingGroupsResponse:
        """
        查看弹性伸缩策略绑定的网关分组
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeAutoScalerResourceStrategyBindingGroups"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeAutoScalerResourceStrategyBindingGroupsResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeCNGWServicesWithRoutes(
            self,
            request: models.DescribeCNGWServicesWithRoutesRequest,
            opts: Dict = None,
    ) -> models.DescribeCNGWServicesWithRoutesResponse:
        """
        查询云原生网关服务和路由列表
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeCNGWServicesWithRoutes"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeCNGWServicesWithRoutesResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeCloudNativeAPIGateway(
            self,
            request: models.DescribeCloudNativeAPIGatewayRequest,
            opts: Dict = None,
    ) -> models.DescribeCloudNativeAPIGatewayResponse:
        """
        获取云原生API网关实例信息
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeCloudNativeAPIGateway"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeCloudNativeAPIGatewayResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeCloudNativeAPIGatewayCORS(
            self,
            request: models.DescribeCloudNativeAPIGatewayCORSRequest,
            opts: Dict = None,
    ) -> models.DescribeCloudNativeAPIGatewayCORSResponse:
        """
        查询云原生网关跨域配置
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeCloudNativeAPIGatewayCORS"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeCloudNativeAPIGatewayCORSResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeCloudNativeAPIGatewayCanaryRules(
            self,
            request: models.DescribeCloudNativeAPIGatewayCanaryRulesRequest,
            opts: Dict = None,
    ) -> models.DescribeCloudNativeAPIGatewayCanaryRulesResponse:
        """
        查询云原生网关灰度规则列表
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeCloudNativeAPIGatewayCanaryRules"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeCloudNativeAPIGatewayCanaryRulesResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeCloudNativeAPIGatewayCertificateDetails(
            self,
            request: models.DescribeCloudNativeAPIGatewayCertificateDetailsRequest,
            opts: Dict = None,
    ) -> models.DescribeCloudNativeAPIGatewayCertificateDetailsResponse:
        """
        查询云原生网关单个证书详情
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeCloudNativeAPIGatewayCertificateDetails"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeCloudNativeAPIGatewayCertificateDetailsResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeCloudNativeAPIGatewayCertificates(
            self,
            request: models.DescribeCloudNativeAPIGatewayCertificatesRequest,
            opts: Dict = None,
    ) -> models.DescribeCloudNativeAPIGatewayCertificatesResponse:
        """
        查询云原生网关证书列表
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeCloudNativeAPIGatewayCertificates"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeCloudNativeAPIGatewayCertificatesResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeCloudNativeAPIGatewayConfig(
            self,
            request: models.DescribeCloudNativeAPIGatewayConfigRequest,
            opts: Dict = None,
    ) -> models.DescribeCloudNativeAPIGatewayConfigResponse:
        """
        获取云原生API网关实例网络配置信息
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeCloudNativeAPIGatewayConfig"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeCloudNativeAPIGatewayConfigResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeCloudNativeAPIGatewayConsumer(
            self,
            request: models.DescribeCloudNativeAPIGatewayConsumerRequest,
            opts: Dict = None,
    ) -> models.DescribeCloudNativeAPIGatewayConsumerResponse:
        """
        查询消费者详情。
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeCloudNativeAPIGatewayConsumer"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeCloudNativeAPIGatewayConsumerResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeCloudNativeAPIGatewayConsumerGroup(
            self,
            request: models.DescribeCloudNativeAPIGatewayConsumerGroupRequest,
            opts: Dict = None,
    ) -> models.DescribeCloudNativeAPIGatewayConsumerGroupResponse:
        """
        查询消费者组详情。
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeCloudNativeAPIGatewayConsumerGroup"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeCloudNativeAPIGatewayConsumerGroupResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeCloudNativeAPIGatewayConsumerGroupList(
            self,
            request: models.DescribeCloudNativeAPIGatewayConsumerGroupListRequest,
            opts: Dict = None,
    ) -> models.DescribeCloudNativeAPIGatewayConsumerGroupListResponse:
        """
        查询消费者组平铺列表。普通查询在 GatewayVersion≥3.9.8 的 AI 网关中合并存量组、自定义部门和已配置同步源的部门（含暂停源）；其他网关保留原查询。默认排除系统根、未归属、软删除及旧组的重复投影，Status=soft_deleted 可显式查询暂留部门。UseToBind=true 或指定 ResourceId 时仍只查询原授权消费者组。统一分页顺序：存量组原 id 倒序、自定义部门、按 SourceId 字典序的同步部门；各来源内按 Name、ExternalId、ID 升序。组织变化导致本次查询无法一致读取时返回 OperationDenied（OrganizationSnapshotChanged），应重试本次请求。不新增 Revision 或跨请求快照保证。新行为需配套发布管控及 Kong common 插件。
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeCloudNativeAPIGatewayConsumerGroupList"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeCloudNativeAPIGatewayConsumerGroupListResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeCloudNativeAPIGatewayConsumerList(
            self,
            request: models.DescribeCloudNativeAPIGatewayConsumerListRequest,
            opts: Dict = None,
    ) -> models.DescribeCloudNativeAPIGatewayConsumerListResponse:
        """
        查询消费者列表。

        组织架构扩展：支持 SyncSourceId、WithoutSyncSource、Origin、Status；Origin 使用 manual/sync，Status 使用 active/disabled/soft_deleted。保留原筛选、分页、返回模型及字段。
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeCloudNativeAPIGatewayConsumerList"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeCloudNativeAPIGatewayConsumerListResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeCloudNativeAPIGatewayIPRestriction(
            self,
            request: models.DescribeCloudNativeAPIGatewayIPRestrictionRequest,
            opts: Dict = None,
    ) -> models.DescribeCloudNativeAPIGatewayIPRestrictionResponse:
        """
        查询云原生网关访问控制
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeCloudNativeAPIGatewayIPRestriction"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeCloudNativeAPIGatewayIPRestrictionResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeCloudNativeAPIGatewayInfoByIp(
            self,
            request: models.DescribeCloudNativeAPIGatewayInfoByIpRequest,
            opts: Dict = None,
    ) -> models.DescribeCloudNativeAPIGatewayInfoByIpResponse:
        """
        根据公网IP查询云原生网关实例信息
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeCloudNativeAPIGatewayInfoByIp"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeCloudNativeAPIGatewayInfoByIpResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeCloudNativeAPIGatewayLLMModelAPI(
            self,
            request: models.DescribeCloudNativeAPIGatewayLLMModelAPIRequest,
            opts: Dict = None,
    ) -> models.DescribeCloudNativeAPIGatewayLLMModelAPIResponse:
        """
        查询单个 LLM 模型 API 详情。
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeCloudNativeAPIGatewayLLMModelAPI"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeCloudNativeAPIGatewayLLMModelAPIResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeCloudNativeAPIGatewayLLMModelAPIs(
            self,
            request: models.DescribeCloudNativeAPIGatewayLLMModelAPIsRequest,
            opts: Dict = None,
    ) -> models.DescribeCloudNativeAPIGatewayLLMModelAPIsResponse:
        """
        查询指定网关实例下的所有 LLM 模型 API 列表。支持按名称关键词模糊搜索、按过滤器筛选，以及分页查询。用于绑定场景时，可通过 ConsumerGroupId 和 UseToBind 参数筛选可绑定的模型 API。
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeCloudNativeAPIGatewayLLMModelAPIs"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeCloudNativeAPIGatewayLLMModelAPIsResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeCloudNativeAPIGatewayLLMModelService(
            self,
            request: models.DescribeCloudNativeAPIGatewayLLMModelServiceRequest,
            opts: Dict = None,
    ) -> models.DescribeCloudNativeAPIGatewayLLMModelServiceResponse:
        """
        查询单个 LLM 模型服务详情
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeCloudNativeAPIGatewayLLMModelService"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeCloudNativeAPIGatewayLLMModelServiceResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeCloudNativeAPIGatewayLLMModelServices(
            self,
            request: models.DescribeCloudNativeAPIGatewayLLMModelServicesRequest,
            opts: Dict = None,
    ) -> models.DescribeCloudNativeAPIGatewayLLMModelServicesResponse:
        """
        查询 LLM 模型服务列表。
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeCloudNativeAPIGatewayLLMModelServices"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeCloudNativeAPIGatewayLLMModelServicesResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeCloudNativeAPIGatewayNodes(
            self,
            request: models.DescribeCloudNativeAPIGatewayNodesRequest,
            opts: Dict = None,
    ) -> models.DescribeCloudNativeAPIGatewayNodesResponse:
        """
        获取云原生网关节点列表
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeCloudNativeAPIGatewayNodes"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeCloudNativeAPIGatewayNodesResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeCloudNativeAPIGatewayPorts(
            self,
            request: models.DescribeCloudNativeAPIGatewayPortsRequest,
            opts: Dict = None,
    ) -> models.DescribeCloudNativeAPIGatewayPortsResponse:
        """
        获取云原生API网关实例端口信息
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeCloudNativeAPIGatewayPorts"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeCloudNativeAPIGatewayPortsResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeCloudNativeAPIGatewayRouteRateLimit(
            self,
            request: models.DescribeCloudNativeAPIGatewayRouteRateLimitRequest,
            opts: Dict = None,
    ) -> models.DescribeCloudNativeAPIGatewayRouteRateLimitResponse:
        """
        查询云原生网关的限流插件(路由)
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeCloudNativeAPIGatewayRouteRateLimit"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeCloudNativeAPIGatewayRouteRateLimitResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeCloudNativeAPIGatewayRoutes(
            self,
            request: models.DescribeCloudNativeAPIGatewayRoutesRequest,
            opts: Dict = None,
    ) -> models.DescribeCloudNativeAPIGatewayRoutesResponse:
        """
        查询云原生网关路由列表
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeCloudNativeAPIGatewayRoutes"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeCloudNativeAPIGatewayRoutesResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeCloudNativeAPIGatewaySecretKey(
            self,
            request: models.DescribeCloudNativeAPIGatewaySecretKeyRequest,
            opts: Dict = None,
    ) -> models.DescribeCloudNativeAPIGatewaySecretKeyResponse:
        """
        查询密钥详情（SecretValue 字段会被掩码）。
        普通版批量新建密钥的生成来源扩展：新页面按需 IncludeCreationInfo=true，省略/false 保持原响应字段。原 GenerateType 不新增 Batch；批量记录仍为 System。
        【消费者批量自动分配 API Key｜修改：可选参数及可选出参】增加可选 IncludeCreationInfo（默认 false）。仅 true 且 ResourceType=Consumer 时在原 Result 增加 CredentialGenerateType、CreationSource、BatchId 三个非必返字段；省略/false 保持旧响应。原字段、SecretValue 脱敏和单条详情结构不变。
        【消费者 API Key 有效期 v1.0.7】消费者私有 ApiKey 返回 ExpireTime、ExpireDate、ExpireTimeZone、ReminderDays、ExpireVersion、ExpirationStatus、ExpirationSyncStatus、DisableReason、RecoveryTime，以及 CanRevealSecretValue。ExpireTime 为 UTC RFC3339 最后有效秒；原 Status 仍为 Enable/Disable，过期由 ExpirationStatus 表示。非适用类型不启用有效期能力。CanRevealSecretValue 仅为提示，明文读取时原子复核。
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeCloudNativeAPIGatewaySecretKey"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeCloudNativeAPIGatewaySecretKeyResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeCloudNativeAPIGatewaySecretKeyList(
            self,
            request: models.DescribeCloudNativeAPIGatewaySecretKeyListRequest,
            opts: Dict = None,
    ) -> models.DescribeCloudNativeAPIGatewaySecretKeyListResponse:
        """
        查询密钥列表。
        普通版批量新建密钥的生成来源扩展：新页面按需 IncludeCreationInfo=true，省略/false 保持原响应字段。原 GenerateType 不新增 Batch；批量记录仍为 System。
        【消费者批量自动分配 API Key｜修改：可选参数、可选出参及筛选】增加可选 IncludeCreationInfo（默认 false）。仅 true 且 ResourceType=Consumer 时在原 Result.SecretKeys[] 增加 CredentialGenerateType、CreationSource、BatchId 三个非必返字段；Result.TotalCount/SecretKeys 结构不变。Filters 新增 CredentialGenerateType、CreationSource，先过滤后计数分页，与是否返回来源字段独立；保留原 GenerateType 枚举和原分页上限。
        【消费者 API Key 有效期 v1.0.7】消费者私有 ApiKey 支持 ExpirationStatus=Permanent/Valid/ExpiringSoon/Expired 筛选；与其它筛选 AND，同字段多值 OR。Result.ExpiringSoonCount 统计可见、启用、未过期且 7 天内到期的 Key，应用其它筛选但忽略 ExpirationStatus 和分页；TotalCount 应用全部筛选。UseToBind=true 排除已过期 Key。新增详情同源的有效期及一次性展示提示字段。
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeCloudNativeAPIGatewaySecretKeyList"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeCloudNativeAPIGatewaySecretKeyListResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeCloudNativeAPIGatewaySecretKeyValue(
            self,
            request: models.DescribeCloudNativeAPIGatewaySecretKeyValueRequest,
            opts: Dict = None,
    ) -> models.DescribeCloudNativeAPIGatewaySecretKeyValueResponse:
        """
        查询密钥明文值（KMS 类型密钥不可获取）。
        【消费者 API Key 有效期 v1.0.7】消费者 ApiKey 明文仅一次性读取：本期新建的私有 System/AutoWithConsumer（含批量 System）可由有权用户原子消费一次；Custom、KMS、升级前存量、Public/SourceDeleted 副本或已展示的 Key 拒绝。解密失败不消费，响应丢失不恢复机会。响应仍为 Result:string，禁止持久化、日志记录及自动重试。其它类型沿用原契约。
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeCloudNativeAPIGatewaySecretKeyValue"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeCloudNativeAPIGatewaySecretKeyValueResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeCloudNativeAPIGatewayServiceRateLimit(
            self,
            request: models.DescribeCloudNativeAPIGatewayServiceRateLimitRequest,
            opts: Dict = None,
    ) -> models.DescribeCloudNativeAPIGatewayServiceRateLimitResponse:
        """
        查询云原生网关的限流插件(服务)
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeCloudNativeAPIGatewayServiceRateLimit"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeCloudNativeAPIGatewayServiceRateLimitResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeCloudNativeAPIGatewayServices(
            self,
            request: models.DescribeCloudNativeAPIGatewayServicesRequest,
            opts: Dict = None,
    ) -> models.DescribeCloudNativeAPIGatewayServicesResponse:
        """
        查询云原生网关服务列表
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeCloudNativeAPIGatewayServices"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeCloudNativeAPIGatewayServicesResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeCloudNativeAPIGatewayServicesLight(
            self,
            request: models.DescribeCloudNativeAPIGatewayServicesLightRequest,
            opts: Dict = None,
    ) -> models.DescribeCloudNativeAPIGatewayServicesLightResponse:
        """
        轻量查询云原生网关服务列表
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeCloudNativeAPIGatewayServicesLight"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeCloudNativeAPIGatewayServicesLightResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeCloudNativeAPIGatewayUpstream(
            self,
            request: models.DescribeCloudNativeAPIGatewayUpstreamRequest,
            opts: Dict = None,
    ) -> models.DescribeCloudNativeAPIGatewayUpstreamResponse:
        """
        获取云原生网关服务详情下的Upstream列表
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeCloudNativeAPIGatewayUpstream"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeCloudNativeAPIGatewayUpstreamResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeCloudNativeAPIGateways(
            self,
            request: models.DescribeCloudNativeAPIGatewaysRequest,
            opts: Dict = None,
    ) -> models.DescribeCloudNativeAPIGatewaysResponse:
        """
        获取云原生API网关实例列表
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeCloudNativeAPIGateways"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeCloudNativeAPIGatewaysResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeConfigFile(
            self,
            request: models.DescribeConfigFileRequest,
            opts: Dict = None,
    ) -> models.DescribeConfigFileResponse:
        """
        根据命名空间、组、名字查找配置文件
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeConfigFile"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeConfigFileResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeConfigFileGroups(
            self,
            request: models.DescribeConfigFileGroupsRequest,
            opts: Dict = None,
    ) -> models.DescribeConfigFileGroupsResponse:
        """
        根据条件分页查询配置文件组
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeConfigFileGroups"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeConfigFileGroupsResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeConfigFileRelease(
            self,
            request: models.DescribeConfigFileReleaseRequest,
            opts: Dict = None,
    ) -> models.DescribeConfigFileReleaseResponse:
        """
        获取配置文件发布
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeConfigFileRelease"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeConfigFileReleaseResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeConfigFileReleaseHistories(
            self,
            request: models.DescribeConfigFileReleaseHistoriesRequest,
            opts: Dict = None,
    ) -> models.DescribeConfigFileReleaseHistoriesResponse:
        """
        获取配置文件发布历史列表
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeConfigFileReleaseHistories"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeConfigFileReleaseHistoriesResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeConfigFileReleaseVersions(
            self,
            request: models.DescribeConfigFileReleaseVersionsRequest,
            opts: Dict = None,
    ) -> models.DescribeConfigFileReleaseVersionsResponse:
        """
        查询某个配置所有版本信息
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeConfigFileReleaseVersions"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeConfigFileReleaseVersionsResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeConfigFileReleases(
            self,
            request: models.DescribeConfigFileReleasesRequest,
            opts: Dict = None,
    ) -> models.DescribeConfigFileReleasesResponse:
        """
        查询配置版本列表
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeConfigFileReleases"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeConfigFileReleasesResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeConfigFiles(
            self,
            request: models.DescribeConfigFilesRequest,
            opts: Dict = None,
    ) -> models.DescribeConfigFilesResponse:
        """
        根据命名空间、组名、名称、标签查询配置文件列表
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeConfigFiles"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeConfigFilesResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeConfigFilesByGroup(
            self,
            request: models.DescribeConfigFilesByGroupRequest,
            opts: Dict = None,
    ) -> models.DescribeConfigFilesByGroupResponse:
        """
        根据group查询配置文件列表
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeConfigFilesByGroup"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeConfigFilesByGroupResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeGovernanceAliases(
            self,
            request: models.DescribeGovernanceAliasesRequest,
            opts: Dict = None,
    ) -> models.DescribeGovernanceAliasesResponse:
        """
        查询治理中心服务别名列表
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeGovernanceAliases"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeGovernanceAliasesResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeGovernanceInstances(
            self,
            request: models.DescribeGovernanceInstancesRequest,
            opts: Dict = None,
    ) -> models.DescribeGovernanceInstancesResponse:
        """
        查询服务实例
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeGovernanceInstances"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeGovernanceInstancesResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeGovernanceLaneGroups(
            self,
            request: models.DescribeGovernanceLaneGroupsRequest,
            opts: Dict = None,
    ) -> models.DescribeGovernanceLaneGroupsResponse:
        """
        查询泳道组列表
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeGovernanceLaneGroups"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeGovernanceLaneGroupsResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeGovernanceNamespaces(
            self,
            request: models.DescribeGovernanceNamespacesRequest,
            opts: Dict = None,
    ) -> models.DescribeGovernanceNamespacesResponse:
        """
        查询服务治理中心命名空间列表
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeGovernanceNamespaces"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeGovernanceNamespacesResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeGovernanceServiceContractVersions(
            self,
            request: models.DescribeGovernanceServiceContractVersionsRequest,
            opts: Dict = None,
    ) -> models.DescribeGovernanceServiceContractVersionsResponse:
        """
        查询服务下契约版本列表
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeGovernanceServiceContractVersions"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeGovernanceServiceContractVersionsResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeGovernanceServiceContracts(
            self,
            request: models.DescribeGovernanceServiceContractsRequest,
            opts: Dict = None,
    ) -> models.DescribeGovernanceServiceContractsResponse:
        """
        查询服务契约定义列表
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeGovernanceServiceContracts"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeGovernanceServiceContractsResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeGovernanceServices(
            self,
            request: models.DescribeGovernanceServicesRequest,
            opts: Dict = None,
    ) -> models.DescribeGovernanceServicesResponse:
        """
        查询治理中心服务列表
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeGovernanceServices"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeGovernanceServicesResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeInstanceTagInfos(
            self,
            request: models.DescribeInstanceTagInfosRequest,
            opts: Dict = None,
    ) -> models.DescribeInstanceTagInfosResponse:
        """
        查看实例的标签信息
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeInstanceTagInfos"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeInstanceTagInfosResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeNacosReplicas(
            self,
            request: models.DescribeNacosReplicasRequest,
            opts: Dict = None,
    ) -> models.DescribeNacosReplicasResponse:
        """
        查询Nacos类型引擎实例副本信息
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeNacosReplicas"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeNacosReplicasResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeNacosServerInterfaces(
            self,
            request: models.DescribeNacosServerInterfacesRequest,
            opts: Dict = None,
    ) -> models.DescribeNacosServerInterfacesResponse:
        """
        查询nacos服务接口列表
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeNacosServerInterfaces"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeNacosServerInterfacesResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeNativeGatewayServerGroups(
            self,
            request: models.DescribeNativeGatewayServerGroupsRequest,
            opts: Dict = None,
    ) -> models.DescribeNativeGatewayServerGroupsResponse:
        """
        查询云原生网关分组信息
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeNativeGatewayServerGroups"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeNativeGatewayServerGroupsResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeNativeGatewayServiceSources(
            self,
            request: models.DescribeNativeGatewayServiceSourcesRequest,
            opts: Dict = None,
    ) -> models.DescribeNativeGatewayServiceSourcesResponse:
        """
        查询网关服务来源实例列表
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeNativeGatewayServiceSources"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeNativeGatewayServiceSourcesResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeOneCloudNativeAPIGatewayService(
            self,
            request: models.DescribeOneCloudNativeAPIGatewayServiceRequest,
            opts: Dict = None,
    ) -> models.DescribeOneCloudNativeAPIGatewayServiceResponse:
        """
        获取云原生网关服务详情
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeOneCloudNativeAPIGatewayService"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeOneCloudNativeAPIGatewayServiceResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribePublicAddressConfig(
            self,
            request: models.DescribePublicAddressConfigRequest,
            opts: Dict = None,
    ) -> models.DescribePublicAddressConfigResponse:
        """
        查询公网地址信息
        """
        
        kwargs = {}
        kwargs["action"] = "DescribePublicAddressConfig"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribePublicAddressConfigResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribePublicNetwork(
            self,
            request: models.DescribePublicNetworkRequest,
            opts: Dict = None,
    ) -> models.DescribePublicNetworkResponse:
        """
        查询云原生API网关实例公网详情
        """
        
        kwargs = {}
        kwargs["action"] = "DescribePublicNetwork"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribePublicNetworkResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeSREInstanceAccessAddress(
            self,
            request: models.DescribeSREInstanceAccessAddressRequest,
            opts: Dict = None,
    ) -> models.DescribeSREInstanceAccessAddressResponse:
        """
        查询引擎实例访问地址
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeSREInstanceAccessAddress"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeSREInstanceAccessAddressResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeSREInstances(
            self,
            request: models.DescribeSREInstancesRequest,
            opts: Dict = None,
    ) -> models.DescribeSREInstancesResponse:
        """
        用于查询引擎实例列表
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeSREInstances"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeSREInstancesResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeUpstreamHealthCheckConfig(
            self,
            request: models.DescribeUpstreamHealthCheckConfigRequest,
            opts: Dict = None,
    ) -> models.DescribeUpstreamHealthCheckConfigResponse:
        """
        获取云原生网关服务健康检查配置
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeUpstreamHealthCheckConfig"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeUpstreamHealthCheckConfigResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeWafDomains(
            self,
            request: models.DescribeWafDomainsRequest,
            opts: Dict = None,
    ) -> models.DescribeWafDomainsResponse:
        """
        获取 WAF 防护域名
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeWafDomains"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeWafDomainsResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeWafProtection(
            self,
            request: models.DescribeWafProtectionRequest,
            opts: Dict = None,
    ) -> models.DescribeWafProtectionResponse:
        """
        获取 WAF 防护状态
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeWafProtection"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeWafProtectionResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeZookeeperReplicas(
            self,
            request: models.DescribeZookeeperReplicasRequest,
            opts: Dict = None,
    ) -> models.DescribeZookeeperReplicasResponse:
        """
        查询Zookeeper类型注册引擎实例副本信息
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeZookeeperReplicas"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeZookeeperReplicasResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeZookeeperServerInterfaces(
            self,
            request: models.DescribeZookeeperServerInterfacesRequest,
            opts: Dict = None,
    ) -> models.DescribeZookeeperServerInterfacesResponse:
        """
        查询zookeeper服务接口列表
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeZookeeperServerInterfaces"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeZookeeperServerInterfacesResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ExportAIGWCustomGuardrailHits(
            self,
            request: models.ExportAIGWCustomGuardrailHitsRequest,
            opts: Dict = None,
    ) -> models.ExportAIGWCustomGuardrailHitsResponse:
        """
        从 RuntimeEventLog 对应 CLS 主题同步导出审核记录，需先开启投递。单次最多 1000 条，可选择 csv（默认）或 json；Result.Content 是 Base64 编码文件内容，不是下载链接。Truncated=true 时可能还有更多记录，请缩小时间范围分别导出。

        本产品为 tse，版本为 2020-12-07。公共参数及签名按云 API 规范配置；在 API Explorer 选择目标环境，示例正文仅为业务参数，中文诊断示例以公共参数 Language=zh-CN 为前提。响应业务字段统一位于 Response.Result，Response.RequestId 为云 API 请求 ID；HTTP 成功不代表 Result.Success=true。示例 ID、域名和鉴权值均为占位内容，须替换为实际值。
        """
        
        kwargs = {}
        kwargs["action"] = "ExportAIGWCustomGuardrailHits"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ExportAIGWCustomGuardrailHitsResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ModifyAIGWCustomGuardrailPolicy(
            self,
            request: models.ModifyAIGWCustomGuardrailPolicyRequest,
            opts: Dict = None,
    ) -> models.ModifyAIGWCustomGuardrailPolicyResponse:
        """
        修改自定义安全服务策略。支持按方向审核、外部鉴权、送审窗口与优先级。3.9.9 起每个资源每项能力合计最多绑定 50 条策略，PII 按日志和转发分别计数。相同资源与策略重复绑定不重复占用。超过上限返回 LimitExceeded.LimitExceeded。
        """
        
        kwargs = {}
        kwargs["action"] = "ModifyAIGWCustomGuardrailPolicy"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ModifyAIGWCustomGuardrailPolicyResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ModifyAutoScalerResourceStrategy(
            self,
            request: models.ModifyAutoScalerResourceStrategyRequest,
            opts: Dict = None,
    ) -> models.ModifyAutoScalerResourceStrategyResponse:
        """
        更新弹性伸缩策略
        """
        
        kwargs = {}
        kwargs["action"] = "ModifyAutoScalerResourceStrategy"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ModifyAutoScalerResourceStrategyResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ModifyCloudNativeAPIGateway(
            self,
            request: models.ModifyCloudNativeAPIGatewayRequest,
            opts: Dict = None,
    ) -> models.ModifyCloudNativeAPIGatewayResponse:
        """
        修改云原生API网关实例基础信息
        """
        
        kwargs = {}
        kwargs["action"] = "ModifyCloudNativeAPIGateway"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ModifyCloudNativeAPIGatewayResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ModifyCloudNativeAPIGatewayCanaryRule(
            self,
            request: models.ModifyCloudNativeAPIGatewayCanaryRuleRequest,
            opts: Dict = None,
    ) -> models.ModifyCloudNativeAPIGatewayCanaryRuleResponse:
        """
        修改云原生网关的灰度规则
        """
        
        kwargs = {}
        kwargs["action"] = "ModifyCloudNativeAPIGatewayCanaryRule"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ModifyCloudNativeAPIGatewayCanaryRuleResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ModifyCloudNativeAPIGatewayCertificate(
            self,
            request: models.ModifyCloudNativeAPIGatewayCertificateRequest,
            opts: Dict = None,
    ) -> models.ModifyCloudNativeAPIGatewayCertificateResponse:
        """
        更新云原生网关证书
        """
        
        kwargs = {}
        kwargs["action"] = "ModifyCloudNativeAPIGatewayCertificate"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ModifyCloudNativeAPIGatewayCertificateResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ModifyCloudNativeAPIGatewayConsumer(
            self,
            request: models.ModifyCloudNativeAPIGatewayConsumerRequest,
            opts: Dict = None,
    ) -> models.ModifyCloudNativeAPIGatewayConsumerResponse:
        """
        修改消费者。
        """
        
        kwargs = {}
        kwargs["action"] = "ModifyCloudNativeAPIGatewayConsumer"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ModifyCloudNativeAPIGatewayConsumerResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ModifyCloudNativeAPIGatewayConsumerGroup(
            self,
            request: models.ModifyCloudNativeAPIGatewayConsumerGroupRequest,
            opts: Dict = None,
    ) -> models.ModifyCloudNativeAPIGatewayConsumerGroupResponse:
        """
        修改消费者组。
        """
        
        kwargs = {}
        kwargs["action"] = "ModifyCloudNativeAPIGatewayConsumerGroup"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ModifyCloudNativeAPIGatewayConsumerGroupResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ModifyCloudNativeAPIGatewayLLMModelAPI(
            self,
            request: models.ModifyCloudNativeAPIGatewayLLMModelAPIRequest,
            opts: Dict = None,
    ) -> models.ModifyCloudNativeAPIGatewayLLMModelAPIResponse:
        """
        修改 LLM 模型 API。AUTO 智能路由可通过 ModelServiceRoute.AutoRouteConfig.CompressionEnabled 开启智能压缩，要求 Chat 场景、网关不低于 3.9.9 且具备上下文压缩能力。CompressionStatus、CompressionError 为只读查询字段，提交时忽略。敏感信息路由可通过 SensitiveWordRoute.PolicyIds 引用已启用且覆盖该模型 API 的内容安全策略。
        """
        
        kwargs = {}
        kwargs["action"] = "ModifyCloudNativeAPIGatewayLLMModelAPI"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ModifyCloudNativeAPIGatewayLLMModelAPIResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ModifyCloudNativeAPIGatewayLLMModelService(
            self,
            request: models.ModifyCloudNativeAPIGatewayLLMModelServiceRequest,
            opts: Dict = None,
    ) -> models.ModifyCloudNativeAPIGatewayLLMModelServiceResponse:
        """
        修改 LLM 模型服务。
        """
        
        kwargs = {}
        kwargs["action"] = "ModifyCloudNativeAPIGatewayLLMModelService"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ModifyCloudNativeAPIGatewayLLMModelServiceResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ModifyCloudNativeAPIGatewayRoute(
            self,
            request: models.ModifyCloudNativeAPIGatewayRouteRequest,
            opts: Dict = None,
    ) -> models.ModifyCloudNativeAPIGatewayRouteResponse:
        """
        修改云原生网关路由
        """
        
        kwargs = {}
        kwargs["action"] = "ModifyCloudNativeAPIGatewayRoute"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ModifyCloudNativeAPIGatewayRouteResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ModifyCloudNativeAPIGatewayRouteRateLimit(
            self,
            request: models.ModifyCloudNativeAPIGatewayRouteRateLimitRequest,
            opts: Dict = None,
    ) -> models.ModifyCloudNativeAPIGatewayRouteRateLimitResponse:
        """
        修改云原生网关限流插件(路由)
        """
        
        kwargs = {}
        kwargs["action"] = "ModifyCloudNativeAPIGatewayRouteRateLimit"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ModifyCloudNativeAPIGatewayRouteRateLimitResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ModifyCloudNativeAPIGatewaySecretKeyStatus(
            self,
            request: models.ModifyCloudNativeAPIGatewaySecretKeyStatusRequest,
            opts: Dict = None,
    ) -> models.ModifyCloudNativeAPIGatewaySecretKeyStatusResponse:
        """
        修改密钥启用状态。
        【消费者批量自动分配 API Key｜修改：新增未完成批次保护，字段不变】目标密钥属于批次且对应项处于 Pending/Running/Reconciling 时，启用/禁用返回 OperationDenied.BatchKeyPending。完成后继续原状态修改；原 GatewayId/SecretKeyId/Status 与 Enable/Disable 枚举不变，成功不新增业务 Result。
        【消费者 API Key 有效期 v1.0.7】私有消费者 ApiKey 启用时在事务内复核最新期限，已过期即使当前 Status=Enable 也拒绝。过期 Key 续期到未来或永久后仍须显式 Enable；恢复成功清除禁用原因、记录 RecoveryTime，状态变更持久化下发任务。人工 Disable 写入 Manual；状态未改变不重复产生事件。
        """
        
        kwargs = {}
        kwargs["action"] = "ModifyCloudNativeAPIGatewaySecretKeyStatus"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ModifyCloudNativeAPIGatewaySecretKeyStatusResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ModifyCloudNativeAPIGatewayService(
            self,
            request: models.ModifyCloudNativeAPIGatewayServiceRequest,
            opts: Dict = None,
    ) -> models.ModifyCloudNativeAPIGatewayServiceResponse:
        """
        修改云原生网关服务
        """
        
        kwargs = {}
        kwargs["action"] = "ModifyCloudNativeAPIGatewayService"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ModifyCloudNativeAPIGatewayServiceResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ModifyCloudNativeAPIGatewayServiceRateLimit(
            self,
            request: models.ModifyCloudNativeAPIGatewayServiceRateLimitRequest,
            opts: Dict = None,
    ) -> models.ModifyCloudNativeAPIGatewayServiceRateLimitResponse:
        """
        修改云原生网关限流插件(服务)
        """
        
        kwargs = {}
        kwargs["action"] = "ModifyCloudNativeAPIGatewayServiceRateLimit"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ModifyCloudNativeAPIGatewayServiceRateLimitResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ModifyConfigFileGroup(
            self,
            request: models.ModifyConfigFileGroupRequest,
            opts: Dict = None,
    ) -> models.ModifyConfigFileGroupResponse:
        """
        批量修改配置文件组
        """
        
        kwargs = {}
        kwargs["action"] = "ModifyConfigFileGroup"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ModifyConfigFileGroupResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ModifyConfigFiles(
            self,
            request: models.ModifyConfigFilesRequest,
            opts: Dict = None,
    ) -> models.ModifyConfigFilesResponse:
        """
        修改配置文件
        """
        
        kwargs = {}
        kwargs["action"] = "ModifyConfigFiles"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ModifyConfigFilesResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ModifyConsoleNetwork(
            self,
            request: models.ModifyConsoleNetworkRequest,
            opts: Dict = None,
    ) -> models.ModifyConsoleNetworkResponse:
        """
        修改网关实例Konga网络配置
        """
        
        kwargs = {}
        kwargs["action"] = "ModifyConsoleNetwork"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ModifyConsoleNetworkResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ModifyGovernanceAlias(
            self,
            request: models.ModifyGovernanceAliasRequest,
            opts: Dict = None,
    ) -> models.ModifyGovernanceAliasResponse:
        """
        修改治理中心服务别名
        """
        
        kwargs = {}
        kwargs["action"] = "ModifyGovernanceAlias"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ModifyGovernanceAliasResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ModifyGovernanceInstances(
            self,
            request: models.ModifyGovernanceInstancesRequest,
            opts: Dict = None,
    ) -> models.ModifyGovernanceInstancesResponse:
        """
        修改治理中心服务实例
        """
        
        kwargs = {}
        kwargs["action"] = "ModifyGovernanceInstances"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ModifyGovernanceInstancesResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ModifyGovernanceLaneGroups(
            self,
            request: models.ModifyGovernanceLaneGroupsRequest,
            opts: Dict = None,
    ) -> models.ModifyGovernanceLaneGroupsResponse:
        """
        创建泳道组
        """
        
        kwargs = {}
        kwargs["action"] = "ModifyGovernanceLaneGroups"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ModifyGovernanceLaneGroupsResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ModifyGovernanceNamespaces(
            self,
            request: models.ModifyGovernanceNamespacesRequest,
            opts: Dict = None,
    ) -> models.ModifyGovernanceNamespacesResponse:
        """
        修改治理中心命名空间
        """
        
        kwargs = {}
        kwargs["action"] = "ModifyGovernanceNamespaces"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ModifyGovernanceNamespacesResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ModifyGovernanceServices(
            self,
            request: models.ModifyGovernanceServicesRequest,
            opts: Dict = None,
    ) -> models.ModifyGovernanceServicesResponse:
        """
        修改治理中心服务
        """
        
        kwargs = {}
        kwargs["action"] = "ModifyGovernanceServices"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ModifyGovernanceServicesResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ModifyNativeGatewayServerGroup(
            self,
            request: models.ModifyNativeGatewayServerGroupRequest,
            opts: Dict = None,
    ) -> models.ModifyNativeGatewayServerGroupResponse:
        """
        修改云原生API网关实例分组基础信息
        """
        
        kwargs = {}
        kwargs["action"] = "ModifyNativeGatewayServerGroup"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ModifyNativeGatewayServerGroupResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ModifyNativeGatewayServiceSource(
            self,
            request: models.ModifyNativeGatewayServiceSourceRequest,
            opts: Dict = None,
    ) -> models.ModifyNativeGatewayServiceSourceResponse:
        """
        修改网关服务来源
        """
        
        kwargs = {}
        kwargs["action"] = "ModifyNativeGatewayServiceSource"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ModifyNativeGatewayServiceSourceResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ModifyNetworkAccessStrategy(
            self,
            request: models.ModifyNetworkAccessStrategyRequest,
            opts: Dict = None,
    ) -> models.ModifyNetworkAccessStrategyResponse:
        """
        修改云原生API网关实例Kong访问策略，支持白名单或者黑名单。 支持 AccessControlSource=reference 引用实例基础配置，与自定义 CIDR 互斥。
        """
        
        kwargs = {}
        kwargs["action"] = "ModifyNetworkAccessStrategy"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ModifyNetworkAccessStrategyResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ModifyNetworkBasicInfo(
            self,
            request: models.ModifyNetworkBasicInfoRequest,
            opts: Dict = None,
    ) -> models.ModifyNetworkBasicInfoResponse:
        """
        修改云原生API网关实例网络基本信息，例如带宽以及描述、规格升级，只支持修改客户端公网/内网的信息。
        """
        
        kwargs = {}
        kwargs["action"] = "ModifyNetworkBasicInfo"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ModifyNetworkBasicInfoResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ModifyUpstreamNodeStatus(
            self,
            request: models.ModifyUpstreamNodeStatusRequest,
            opts: Dict = None,
    ) -> models.ModifyUpstreamNodeStatusResponse:
        """
        修改云原生网关上游实例节点健康状态
        """
        
        kwargs = {}
        kwargs["action"] = "ModifyUpstreamNodeStatus"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ModifyUpstreamNodeStatusResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def OpenWafProtection(
            self,
            request: models.OpenWafProtectionRequest,
            opts: Dict = None,
    ) -> models.OpenWafProtectionResponse:
        """
        开启 WAF 防护
        """
        
        kwargs = {}
        kwargs["action"] = "OpenWafProtection"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.OpenWafProtectionResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def PublishConfigFiles(
            self,
            request: models.PublishConfigFilesRequest,
            opts: Dict = None,
    ) -> models.PublishConfigFilesResponse:
        """
        发布配置文件
        """
        
        kwargs = {}
        kwargs["action"] = "PublishConfigFiles"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.PublishConfigFilesResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def RemoveCloudNativeAPIGatewayConsumerGroupAuth(
            self,
            request: models.RemoveCloudNativeAPIGatewayConsumerGroupAuthRequest,
            opts: Dict = None,
    ) -> models.RemoveCloudNativeAPIGatewayConsumerGroupAuthResponse:
        """
        从资源（模型 API / MCP Server）移除消费者组授权。
        """
        
        kwargs = {}
        kwargs["action"] = "RemoveCloudNativeAPIGatewayConsumerGroupAuth"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.RemoveCloudNativeAPIGatewayConsumerGroupAuthResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def RemoveCloudNativeAPIGatewayConsumerInGroup(
            self,
            request: models.RemoveCloudNativeAPIGatewayConsumerInGroupRequest,
            opts: Dict = None,
    ) -> models.RemoveCloudNativeAPIGatewayConsumerInGroupResponse:
        """
        将消费者从消费者组移除。
        """
        
        kwargs = {}
        kwargs["action"] = "RemoveCloudNativeAPIGatewayConsumerInGroup"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.RemoveCloudNativeAPIGatewayConsumerInGroupResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def RestartSREInstance(
            self,
            request: models.RestartSREInstanceRequest,
            opts: Dict = None,
    ) -> models.RestartSREInstanceResponse:
        """
        重启微服务引擎实例
        """
        
        kwargs = {}
        kwargs["action"] = "RestartSREInstance"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.RestartSREInstanceResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def RollbackConfigFileReleases(
            self,
            request: models.RollbackConfigFileReleasesRequest,
            opts: Dict = None,
    ) -> models.RollbackConfigFileReleasesResponse:
        """
        回滚配置发布
        """
        
        kwargs = {}
        kwargs["action"] = "RollbackConfigFileReleases"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.RollbackConfigFileReleasesResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def UnbindAutoScalerResourceStrategyFromGroups(
            self,
            request: models.UnbindAutoScalerResourceStrategyFromGroupsRequest,
            opts: Dict = None,
    ) -> models.UnbindAutoScalerResourceStrategyFromGroupsResponse:
        """
        弹性伸缩策略批量解绑网关分组
        """
        
        kwargs = {}
        kwargs["action"] = "UnbindAutoScalerResourceStrategyFromGroups"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.UnbindAutoScalerResourceStrategyFromGroupsResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def UpdateCloudNativeAPIGatewayCertificateInfo(
            self,
            request: models.UpdateCloudNativeAPIGatewayCertificateInfoRequest,
            opts: Dict = None,
    ) -> models.UpdateCloudNativeAPIGatewayCertificateInfoResponse:
        """
        修改云原生网关证书信息
        """
        
        kwargs = {}
        kwargs["action"] = "UpdateCloudNativeAPIGatewayCertificateInfo"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.UpdateCloudNativeAPIGatewayCertificateInfoResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def UpdateCloudNativeAPIGatewaySpec(
            self,
            request: models.UpdateCloudNativeAPIGatewaySpecRequest,
            opts: Dict = None,
    ) -> models.UpdateCloudNativeAPIGatewaySpecResponse:
        """
        修改云原生API网关实例的节点规格信息，例如节点扩缩容或者升降配
        """
        
        kwargs = {}
        kwargs["action"] = "UpdateCloudNativeAPIGatewaySpec"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.UpdateCloudNativeAPIGatewaySpecResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def UpdateEngineInternetAccess(
            self,
            request: models.UpdateEngineInternetAccessRequest,
            opts: Dict = None,
    ) -> models.UpdateEngineInternetAccessResponse:
        """
        修改引擎公网访问配置
        """
        
        kwargs = {}
        kwargs["action"] = "UpdateEngineInternetAccess"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.UpdateEngineInternetAccessResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def UpdateUpstreamHealthCheckConfig(
            self,
            request: models.UpdateUpstreamHealthCheckConfigRequest,
            opts: Dict = None,
    ) -> models.UpdateUpstreamHealthCheckConfigResponse:
        """
        更新云原生网关健康检查配置
        """
        
        kwargs = {}
        kwargs["action"] = "UpdateUpstreamHealthCheckConfig"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.UpdateUpstreamHealthCheckConfigResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def UpdateUpstreamTargets(
            self,
            request: models.UpdateUpstreamTargetsRequest,
            opts: Dict = None,
    ) -> models.UpdateUpstreamTargetsResponse:
        """
        更新网关上游实例列表，仅支持IPList服务类型
        """
        
        kwargs = {}
        kwargs["action"] = "UpdateUpstreamTargets"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.UpdateUpstreamTargetsResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)