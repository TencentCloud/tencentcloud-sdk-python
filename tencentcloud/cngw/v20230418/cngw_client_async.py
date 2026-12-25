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
from tencentcloud.cngw.v20230418 import models
from typing import Dict


class CngwClient(AbstractClient):
    _apiVersion = '2023-04-18'
    _endpoint = 'cngw.tencentcloudapi.com'
    _service = 'cngw'

    async def AddAIGWAuthResourceToConsumer(
            self,
            request: models.AddAIGWAuthResourceToConsumerRequest,
            opts: Dict = None,
    ) -> models.AddAIGWAuthResourceToConsumerResponse:
        """
        批量授权指定消费者可访问的资源列表
        """
        
        kwargs = {}
        kwargs["action"] = "AddAIGWAuthResourceToConsumer"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.AddAIGWAuthResourceToConsumerResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def AddAIGWConsumerAuthToResource(
            self,
            request: models.AddAIGWConsumerAuthToResourceRequest,
            opts: Dict = None,
    ) -> models.AddAIGWConsumerAuthToResourceResponse:
        """
        将消费者（Consumer）授权到指定资源，实现消费者维度认证。
        """
        
        kwargs = {}
        kwargs["action"] = "AddAIGWConsumerAuthToResource"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.AddAIGWConsumerAuthToResourceResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def AddCloudNativeAPIGatewayAuthResourceToConsumerGroup(
            self,
            request: models.AddCloudNativeAPIGatewayAuthResourceToConsumerGroupRequest,
            opts: Dict = None,
    ) -> models.AddCloudNativeAPIGatewayAuthResourceToConsumerGroupResponse:
        """
        消费者组添加授权资源
        """
        
        kwargs = {}
        kwargs["action"] = "AddCloudNativeAPIGatewayAuthResourceToConsumerGroup"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.AddCloudNativeAPIGatewayAuthResourceToConsumerGroupResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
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
        
    async def AddCloudNativeAPIGatewayToolsToMCPToolGroup(
            self,
            request: models.AddCloudNativeAPIGatewayToolsToMCPToolGroupRequest,
            opts: Dict = None,
    ) -> models.AddCloudNativeAPIGatewayToolsToMCPToolGroupResponse:
        """
        添加Tools到MCP Tool分组
        """
        
        kwargs = {}
        kwargs["action"] = "AddCloudNativeAPIGatewayToolsToMCPToolGroup"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.AddCloudNativeAPIGatewayToolsToMCPToolGroupResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ApplyCloudNativeAPIGatewayLLMCache(
            self,
            request: models.ApplyCloudNativeAPIGatewayLLMCacheRequest,
            opts: Dict = None,
    ) -> models.ApplyCloudNativeAPIGatewayLLMCacheResponse:
        """
        创建 模型API 缓存策略
        """
        
        kwargs = {}
        kwargs["action"] = "ApplyCloudNativeAPIGatewayLLMCache"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ApplyCloudNativeAPIGatewayLLMCacheResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def BindCloudNativeAPIGatewaySecretKey(
            self,
            request: models.BindCloudNativeAPIGatewaySecretKeyRequest,
            opts: Dict = None,
    ) -> models.BindCloudNativeAPIGatewaySecretKeyResponse:
        """
        添加密钥与资源的引用关系接口
        【消费者批量自动分配 API Key｜修改：内部并发/配额逻辑，字段不变】ResourceType=Consumer 时与批量预留共用实例写锁，单消费者绑定配额使用当前锁定读。仍按原 SecretKeyId、ResourceIds 绑定；消费者目标最多一个，单密钥不能同时绑定多个消费者，成功仍返回 Result=true。此入口不新增 OperationDenied.BatchKeyPending；该错误属于下述四个变更入口的保护逻辑。
        【消费者 API Key 有效期 v1.0.7】禁止绑定已过期的私有消费者 ApiKey；锁内重读并校验最新期限与权限，凭证创建/重建携带最新截止时间。绑定不重置明文展示机会；KMS 期限支持受服务端同步能力限制。
        """
        
        kwargs = {}
        kwargs["action"] = "BindCloudNativeAPIGatewaySecretKey"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.BindCloudNativeAPIGatewaySecretKeyResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CheckCloudNativeAPIGatewayAIQuotaConflict(
            self,
            request: models.CheckCloudNativeAPIGatewayAIQuotaConflictRequest,
            opts: Dict = None,
    ) -> models.CheckCloudNativeAPIGatewayAIQuotaConflictResponse:
        """
        检查AI网关配额是否冲突

        支持 ConsumerGroup。只检查同网关、同资源、同配额类型和同周期的规则是否已存在，停用规则也占用组合；Result=true 表示冲突，不检查上下级分配预算。
        """
        
        kwargs = {}
        kwargs["action"] = "CheckCloudNativeAPIGatewayAIQuotaConflict"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CheckCloudNativeAPIGatewayAIQuotaConflictResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CheckCloudNativeAPIGatewayMCPRouteMatch(
            self,
            request: models.CheckCloudNativeAPIGatewayMCPRouteMatchRequest,
            opts: Dict = None,
    ) -> models.CheckCloudNativeAPIGatewayMCPRouteMatchResponse:
        """
        上传插件前置操作，获取COS相关信息
        """
        
        kwargs = {}
        kwargs["action"] = "CheckCloudNativeAPIGatewayMCPRouteMatch"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CheckCloudNativeAPIGatewayMCPRouteMatchResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CheckCloudNativeAPIGatewayMCPToolVersionExist(
            self,
            request: models.CheckCloudNativeAPIGatewayMCPToolVersionExistRequest,
            opts: Dict = None,
    ) -> models.CheckCloudNativeAPIGatewayMCPToolVersionExistResponse:
        """
        修改云原生智能网关MCP Tool
        """
        
        kwargs = {}
        kwargs["action"] = "CheckCloudNativeAPIGatewayMCPToolVersionExist"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CheckCloudNativeAPIGatewayMCPToolVersionExistResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CompareCloudNativeAPIGatewayMCPToolVersion(
            self,
            request: models.CompareCloudNativeAPIGatewayMCPToolVersionRequest,
            opts: Dict = None,
    ) -> models.CompareCloudNativeAPIGatewayMCPToolVersionResponse:
        """
        修改云原生智能网关MCP Tool
        """
        
        kwargs = {}
        kwargs["action"] = "CompareCloudNativeAPIGatewayMCPToolVersion"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CompareCloudNativeAPIGatewayMCPToolVersionResponse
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
        
    async def CreateAIGWLLMAutoRouteRecommendation(
            self,
            request: models.CreateAIGWLLMAutoRouteRecommendationRequest,
            opts: Dict = None,
    ) -> models.CreateAIGWLLMAutoRouteRecommendationResponse:
        """
        创建指定网关实例的 AUTO 路由推荐。
        """
        
        kwargs = {}
        kwargs["action"] = "CreateAIGWLLMAutoRouteRecommendation"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CreateAIGWLLMAutoRouteRecommendationResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CreateAIGWMAG(
            self,
            request: models.CreateAIGWMAGRequest,
            opts: Dict = None,
    ) -> models.CreateAIGWMAGResponse:
        """
        创建AI网关模型访问组。
        """
        
        kwargs = {}
        kwargs["action"] = "CreateAIGWMAG"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CreateAIGWMAGResponse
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
        
    async def CreateCloudNativeAPIGatewayAIQuota(
            self,
            request: models.CreateCloudNativeAPIGatewayAIQuotaRequest,
            opts: Dict = None,
    ) -> models.CreateCloudNativeAPIGatewayAIQuotaResponse:
        """
        创建AI网关配额

        支持消费者和消费者组配额。组配额要求网关版本不低于 3.9.8、组处于 active 且不是系统未分组节点；允许超过上下级预算建议保存。
        """
        
        kwargs = {}
        kwargs["action"] = "CreateCloudNativeAPIGatewayAIQuota"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CreateCloudNativeAPIGatewayAIQuotaResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CreateCloudNativeAPIGatewayAIServiceSource(
            self,
            request: models.CreateCloudNativeAPIGatewayAIServiceSourceRequest,
            opts: Dict = None,
    ) -> models.CreateCloudNativeAPIGatewayAIServiceSourceResponse:
        """
        创建云原生网关AI服务来源
        """
        
        kwargs = {}
        kwargs["action"] = "CreateCloudNativeAPIGatewayAIServiceSource"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CreateCloudNativeAPIGatewayAIServiceSourceResponse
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
        创建AI 网关消费者组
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
        
    async def CreateCloudNativeAPIGatewayLLMModelAPIBindModelService(
            self,
            request: models.CreateCloudNativeAPIGatewayLLMModelAPIBindModelServiceRequest,
            opts: Dict = None,
    ) -> models.CreateCloudNativeAPIGatewayLLMModelAPIBindModelServiceResponse:
        """
        创建模型 API 和模型服务的关联关系
        """
        
        kwargs = {}
        kwargs["action"] = "CreateCloudNativeAPIGatewayLLMModelAPIBindModelService"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CreateCloudNativeAPIGatewayLLMModelAPIBindModelServiceResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CreateCloudNativeAPIGatewayLLMModelPrice(
            self,
            request: models.CreateCloudNativeAPIGatewayLLMModelPriceRequest,
            opts: Dict = None,
    ) -> models.CreateCloudNativeAPIGatewayLLMModelPriceResponse:
        """
        创建AI网关模型单价配置
        """
        
        kwargs = {}
        kwargs["action"] = "CreateCloudNativeAPIGatewayLLMModelPrice"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CreateCloudNativeAPIGatewayLLMModelPriceResponse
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
        
    async def CreateCloudNativeAPIGatewayMCPRoute(
            self,
            request: models.CreateCloudNativeAPIGatewayMCPRouteRequest,
            opts: Dict = None,
    ) -> models.CreateCloudNativeAPIGatewayMCPRouteResponse:
        """
        上传插件前置操作，获取COS相关信息
        """
        
        kwargs = {}
        kwargs["action"] = "CreateCloudNativeAPIGatewayMCPRoute"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CreateCloudNativeAPIGatewayMCPRouteResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CreateCloudNativeAPIGatewayMCPServer(
            self,
            request: models.CreateCloudNativeAPIGatewayMCPServerRequest,
            opts: Dict = None,
    ) -> models.CreateCloudNativeAPIGatewayMCPServerResponse:
        """
        创建AI网关MCP Server
        """
        
        kwargs = {}
        kwargs["action"] = "CreateCloudNativeAPIGatewayMCPServer"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CreateCloudNativeAPIGatewayMCPServerResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CreateCloudNativeAPIGatewayMCPTool(
            self,
            request: models.CreateCloudNativeAPIGatewayMCPToolRequest,
            opts: Dict = None,
    ) -> models.CreateCloudNativeAPIGatewayMCPToolResponse:
        """
        创建AI网关MCP Tool
        """
        
        kwargs = {}
        kwargs["action"] = "CreateCloudNativeAPIGatewayMCPTool"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CreateCloudNativeAPIGatewayMCPToolResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CreateCloudNativeAPIGatewayMCPToolGroup(
            self,
            request: models.CreateCloudNativeAPIGatewayMCPToolGroupRequest,
            opts: Dict = None,
    ) -> models.CreateCloudNativeAPIGatewayMCPToolGroupResponse:
        """
        创建MCP Tool分组
        """
        
        kwargs = {}
        kwargs["action"] = "CreateCloudNativeAPIGatewayMCPToolGroup"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CreateCloudNativeAPIGatewayMCPToolGroupResponse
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
        
    async def DeleteAIGWCustomGuardrailPolicy(
            self,
            request: models.DeleteAIGWCustomGuardrailPolicyRequest,
            opts: Dict = None,
    ) -> models.DeleteAIGWCustomGuardrailPolicyResponse:
        """
        先清理该策略的 Route 插件投影，再删除策略和绑定。清理失败返回 Result.Success=false，保留策略供排障后重试；不删除绑定的模型、MCP、Agent 或审核引擎服务。网关需满足最低版本 3.9.6，且已安装、启用并加载 cngw-ai-custom-guardrail。创建、修改、删除要求网关处于稳定 Running 状态，升级/回滚/撤销升级期间不能修改策略。

        本产品为 cngw，版本为 2023-04-18。公共参数及签名按云 API 规范配置；在 API Explorer 选择目标环境，示例正文仅为业务参数，中文诊断示例以公共参数 Language=zh-CN 为前提。响应业务字段统一位于 Response.Result，Response.RequestId 为云 API 请求 ID；HTTP 成功不代表 Result.Success=true。示例 ID、域名和鉴权值均为占位内容，须替换为实际值。
        """
        
        kwargs = {}
        kwargs["action"] = "DeleteAIGWCustomGuardrailPolicy"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DeleteAIGWCustomGuardrailPolicyResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DeleteAIGWLLMCustomModel(
            self,
            request: models.DeleteAIGWLLMCustomModelRequest,
            opts: Dict = None,
    ) -> models.DeleteAIGWLLMCustomModelResponse:
        """
        删除指定网关实例下的自定义模型。
        """
        
        kwargs = {}
        kwargs["action"] = "DeleteAIGWLLMCustomModel"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DeleteAIGWLLMCustomModelResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DeleteAIGWMAG(
            self,
            request: models.DeleteAIGWMAGRequest,
            opts: Dict = None,
    ) -> models.DeleteAIGWMAGResponse:
        """
        删除AI网关模型访问组。
        """
        
        kwargs = {}
        kwargs["action"] = "DeleteAIGWMAG"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DeleteAIGWMAGResponse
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
        
    async def DeleteCloudNativeAPIGatewayAIQuota(
            self,
            request: models.DeleteCloudNativeAPIGatewayAIQuotaRequest,
            opts: Dict = None,
    ) -> models.DeleteCloudNativeAPIGatewayAIQuotaResponse:
        """
        删除AI网关配额

        按规则 Id 删除 Consumer 或 ConsumerGroup 配额；组织失效后仍可删除其规则。成功无业务 Result 字段。
        """
        
        kwargs = {}
        kwargs["action"] = "DeleteCloudNativeAPIGatewayAIQuota"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DeleteCloudNativeAPIGatewayAIQuotaResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DeleteCloudNativeAPIGatewayAIServiceSource(
            self,
            request: models.DeleteCloudNativeAPIGatewayAIServiceSourceRequest,
            opts: Dict = None,
    ) -> models.DeleteCloudNativeAPIGatewayAIServiceSourceResponse:
        """
        删除云原生网关AI服务来源
        """
        
        kwargs = {}
        kwargs["action"] = "DeleteCloudNativeAPIGatewayAIServiceSource"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DeleteCloudNativeAPIGatewayAIServiceSourceResponse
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
        删除AI 网关消费者（被绑定到消费者组/密钥时需先解绑）。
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
        删除AI网关消费者组

        同步组仅在 soft_deleted 状态且全部依赖已清理后允许手动硬删除；ConsumerGroupId 使用组织 UUID。存在配额规则时须先删除规则，单纯停用不能解除依赖。硬删除时重新校验，依赖变化可能导致删除失败。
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
        
    async def DeleteCloudNativeAPIGatewayLLMCache(
            self,
            request: models.DeleteCloudNativeAPIGatewayLLMCacheRequest,
            opts: Dict = None,
    ) -> models.DeleteCloudNativeAPIGatewayLLMCacheResponse:
        """
        删除模型API 缓存策略
        """
        
        kwargs = {}
        kwargs["action"] = "DeleteCloudNativeAPIGatewayLLMCache"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DeleteCloudNativeAPIGatewayLLMCacheResponse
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
        
    async def DeleteCloudNativeAPIGatewayLLMModelAPIBindModelService(
            self,
            request: models.DeleteCloudNativeAPIGatewayLLMModelAPIBindModelServiceRequest,
            opts: Dict = None,
    ) -> models.DeleteCloudNativeAPIGatewayLLMModelAPIBindModelServiceResponse:
        """
        删除模型 API 和模型服务的关联关系
        """
        
        kwargs = {}
        kwargs["action"] = "DeleteCloudNativeAPIGatewayLLMModelAPIBindModelService"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DeleteCloudNativeAPIGatewayLLMModelAPIBindModelServiceResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DeleteCloudNativeAPIGatewayLLMModelPrice(
            self,
            request: models.DeleteCloudNativeAPIGatewayLLMModelPriceRequest,
            opts: Dict = None,
    ) -> models.DeleteCloudNativeAPIGatewayLLMModelPriceResponse:
        """
        删除AI网关LLM模型单价配置
        """
        
        kwargs = {}
        kwargs["action"] = "DeleteCloudNativeAPIGatewayLLMModelPrice"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DeleteCloudNativeAPIGatewayLLMModelPriceResponse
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
        
    async def DeleteCloudNativeAPIGatewayMCPRoute(
            self,
            request: models.DeleteCloudNativeAPIGatewayMCPRouteRequest,
            opts: Dict = None,
    ) -> models.DeleteCloudNativeAPIGatewayMCPRouteResponse:
        """
        上传插件前置操作，获取COS相关信息
        """
        
        kwargs = {}
        kwargs["action"] = "DeleteCloudNativeAPIGatewayMCPRoute"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DeleteCloudNativeAPIGatewayMCPRouteResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DeleteCloudNativeAPIGatewayMCPServer(
            self,
            request: models.DeleteCloudNativeAPIGatewayMCPServerRequest,
            opts: Dict = None,
    ) -> models.DeleteCloudNativeAPIGatewayMCPServerResponse:
        """
        删除AI网关MCP服务
        """
        
        kwargs = {}
        kwargs["action"] = "DeleteCloudNativeAPIGatewayMCPServer"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DeleteCloudNativeAPIGatewayMCPServerResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DeleteCloudNativeAPIGatewayMCPTool(
            self,
            request: models.DeleteCloudNativeAPIGatewayMCPToolRequest,
            opts: Dict = None,
    ) -> models.DeleteCloudNativeAPIGatewayMCPToolResponse:
        """
        删除AI网关MCP Tool
        """
        
        kwargs = {}
        kwargs["action"] = "DeleteCloudNativeAPIGatewayMCPTool"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DeleteCloudNativeAPIGatewayMCPToolResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DeleteCloudNativeAPIGatewayMCPToolGroup(
            self,
            request: models.DeleteCloudNativeAPIGatewayMCPToolGroupRequest,
            opts: Dict = None,
    ) -> models.DeleteCloudNativeAPIGatewayMCPToolGroupResponse:
        """
        删除MCP Tool 分组
        """
        
        kwargs = {}
        kwargs["action"] = "DeleteCloudNativeAPIGatewayMCPToolGroup"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DeleteCloudNativeAPIGatewayMCPToolGroupResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DeleteCloudNativeAPIGatewayMCPToolVersion(
            self,
            request: models.DeleteCloudNativeAPIGatewayMCPToolVersionRequest,
            opts: Dict = None,
    ) -> models.DeleteCloudNativeAPIGatewayMCPToolVersionResponse:
        """
        修改云原生智能网关MCP Tool
        """
        
        kwargs = {}
        kwargs["action"] = "DeleteCloudNativeAPIGatewayMCPToolVersion"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DeleteCloudNativeAPIGatewayMCPToolVersionResponse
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
        
    async def DescribeAIGWConsumerGroupAIQuotaAllocation(
            self,
            request: models.DescribeAIGWConsumerGroupAIQuotaAllocationRequest,
            opts: Dict = None,
    ) -> models.DescribeAIGWConsumerGroupAIQuotaAllocationResponse:
        """
        查询创建或修改消费者组配额时的配置参考。按同配额类型和同周期返回 AllocatedQuota 及可选 SuggestedQuotaLimit，不读取实际用量、不预占额度、不阻止保存。无有效配额祖先时省略 SuggestedQuotaLimit，表示无上级限额约束。要求网关不低于 3.9.8、目标组 active 且非系统未分组节点。
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeAIGWConsumerGroupAIQuotaAllocation"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeAIGWConsumerGroupAIQuotaAllocationResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeAIGWConsumerGroupAIQuotaList(
            self,
            request: models.DescribeAIGWConsumerGroupAIQuotaListRequest,
            opts: Dict = None,
    ) -> models.DescribeAIGWConsumerGroupAIQuotaListResponse:
        """
        按当前组与祖先或下级组与直属成员的关系查询实际配额规则、用量和告警。返回启用及停用规则，不为无规则资源补零，不返回 DefaultPolicy。先筛选再分页，告警统计覆盖完整关系范围。自定义和同步组织均按全部父边及全部成员归属确定范围，不按 IsPrimary 筛选，重复资源去重。网关版本不低于 3.9.8，失效组可读取规则。
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeAIGWConsumerGroupAIQuotaList"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeAIGWConsumerGroupAIQuotaListResponse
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

        本产品为 cngw，版本为 2023-04-18。公共参数及签名按云 API 规范配置；在 API Explorer 选择目标环境，示例正文仅为业务参数，中文诊断示例以公共参数 Language=zh-CN 为前提。响应业务字段统一位于 Response.Result，Response.RequestId 为云 API 请求 ID；HTTP 成功不代表 Result.Success=true。示例 ID、域名和鉴权值均为占位内容，须替换为实际值。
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

        本产品为 cngw，版本为 2023-04-18。公共参数及签名按云 API 规范配置；在 API Explorer 选择目标环境，示例正文仅为业务参数，中文诊断示例以公共参数 Language=zh-CN 为前提。响应业务字段统一位于 Response.Result，Response.RequestId 为云 API 请求 ID；HTTP 成功不代表 Result.Success=true。示例 ID、域名和鉴权值均为占位内容，须替换为实际值。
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

        本产品为 cngw，版本为 2023-04-18。公共参数及签名按云 API 规范配置；在 API Explorer 选择目标环境，示例正文仅为业务参数，中文诊断示例以公共参数 Language=zh-CN 为前提。响应业务字段统一位于 Response.Result，Response.RequestId 为云 API 请求 ID；HTTP 成功不代表 Result.Success=true。示例 ID、域名和鉴权值均为占位内容，须替换为实际值。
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

        本产品为 cngw，版本为 2023-04-18。公共参数及签名按云 API 规范配置；在 API Explorer 选择目标环境，示例正文仅为业务参数，中文诊断示例以公共参数 Language=zh-CN 为前提。响应业务字段统一位于 Response.Result，Response.RequestId 为云 API 请求 ID；HTTP 成功不代表 Result.Success=true。示例 ID、域名和鉴权值均为占位内容，须替换为实际值。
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

        本产品为 cngw，版本为 2023-04-18。公共参数及签名按云 API 规范配置；在 API Explorer 选择目标环境，示例正文仅为业务参数，中文诊断示例以公共参数 Language=zh-CN 为前提。响应业务字段统一位于 Response.Result，Response.RequestId 为云 API 请求 ID；HTTP 成功不代表 Result.Success=true。示例 ID、域名和鉴权值均为占位内容，须替换为实际值。
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeAIGWCustomGuardrailPolicyList"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeAIGWCustomGuardrailPolicyListResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeAIGWLLMModelAPIIPRestriction(
            self,
            request: models.DescribeAIGWLLMModelAPIIPRestrictionRequest,
            opts: Dict = None,
    ) -> models.DescribeAIGWLLMModelAPIIPRestrictionResponse:
        """
        查询指定模型 API 的 IP 黑白名单配置。已配置时返回启用状态、名单类型和地址列表。

        在支持空名单回包的管控版本中，未配置 IP 黑白名单或网关不支持该能力时，返回 Enable=false、AddressList=[]，并省略 RestrictionType。
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeAIGWLLMModelAPIIPRestriction"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeAIGWLLMModelAPIIPRestrictionResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeAIGWLLMModelBillingCatalogs(
            self,
            request: models.DescribeAIGWLLMModelBillingCatalogsRequest,
            opts: Dict = None,
    ) -> models.DescribeAIGWLLMModelBillingCatalogsResponse:
        """
        查询已启用且当前引擎兼容的多模态模型计费目录，用于选择模型、计价单位及固定计费项。
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeAIGWLLMModelBillingCatalogs"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeAIGWLLMModelBillingCatalogsResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeAIGWMAG(
            self,
            request: models.DescribeAIGWMAGRequest,
            opts: Dict = None,
    ) -> models.DescribeAIGWMAGResponse:
        """
        查询模型访问组详情。
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeAIGWMAG"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeAIGWMAGResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeAIGWMAGList(
            self,
            request: models.DescribeAIGWMAGListRequest,
            opts: Dict = None,
    ) -> models.DescribeAIGWMAGListResponse:
        """
        查询模型访问组列表。
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeAIGWMAGList"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeAIGWMAGListResponse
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
        
    async def DescribeCloudNativeAPIGatewayAIQuota(
            self,
            request: models.DescribeCloudNativeAPIGatewayAIQuotaRequest,
            opts: Dict = None,
    ) -> models.DescribeCloudNativeAPIGatewayAIQuotaResponse:
        """
        查询AI网关配额

        支持 ConsumerGroup 配额，返回 ConsumerGroupPath、ConsumerGroupActive 及实际用量；失效组的规则仍可查询。
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeCloudNativeAPIGatewayAIQuota"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeCloudNativeAPIGatewayAIQuotaResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeCloudNativeAPIGatewayAIQuotaList(
            self,
            request: models.DescribeCloudNativeAPIGatewayAIQuotaListRequest,
            opts: Dict = None,
    ) -> models.DescribeCloudNativeAPIGatewayAIQuotaListResponse:
        """
        查询AI配额配置列表

        支持按 ConsumerGroup 查询组自身配额，默认仍只查询 Consumer；返回组路径、有效状态及实际用量。上下级关联配额请使用 DescribeAIGWConsumerGroupAIQuotaList。
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeCloudNativeAPIGatewayAIQuotaList"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeCloudNativeAPIGatewayAIQuotaListResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeCloudNativeAPIGatewayAIServiceSourceList(
            self,
            request: models.DescribeCloudNativeAPIGatewayAIServiceSourceListRequest,
            opts: Dict = None,
    ) -> models.DescribeCloudNativeAPIGatewayAIServiceSourceListResponse:
        """
        查询云原生网关AI服务来源
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeCloudNativeAPIGatewayAIServiceSourceList"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeCloudNativeAPIGatewayAIServiceSourceListResponse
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
        
    async def DescribeCloudNativeAPIGatewayConsumer(
            self,
            request: models.DescribeCloudNativeAPIGatewayConsumerRequest,
            opts: Dict = None,
    ) -> models.DescribeCloudNativeAPIGatewayConsumerResponse:
        """
        查询云原生消费者详情

        组织架构扩展：保留原消费者详情与完整字段，ConsumerGroups 补齐对应组织成员关系；同步成员保持目录归属隔离。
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

        组织架构扩展：ConsumerGroupId 同时支持原 cg-* 和组织部门 UUID；保留状态、数量、时间和描述逻辑。原普通组状态为 Enable/Disable，目录部门状态为 active/disabled/soft_deleted。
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
        
    async def DescribeCloudNativeAPIGatewayLLMCache(
            self,
            request: models.DescribeCloudNativeAPIGatewayLLMCacheRequest,
            opts: Dict = None,
    ) -> models.DescribeCloudNativeAPIGatewayLLMCacheResponse:
        """
        查询 模型API 缓存策略
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeCloudNativeAPIGatewayLLMCache"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeCloudNativeAPIGatewayLLMCacheResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeCloudNativeAPIGatewayLLMCacheList(
            self,
            request: models.DescribeCloudNativeAPIGatewayLLMCacheListRequest,
            opts: Dict = None,
    ) -> models.DescribeCloudNativeAPIGatewayLLMCacheListResponse:
        """
        分页查询模型API缓存策略列表
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeCloudNativeAPIGatewayLLMCacheList"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeCloudNativeAPIGatewayLLMCacheListResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeCloudNativeAPIGatewayLLMCacheOverview(
            self,
            request: models.DescribeCloudNativeAPIGatewayLLMCacheOverviewRequest,
            opts: Dict = None,
    ) -> models.DescribeCloudNativeAPIGatewayLLMCacheOverviewResponse:
        """
        查询模型API缓存策略配置汇总信息
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeCloudNativeAPIGatewayLLMCacheOverview"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeCloudNativeAPIGatewayLLMCacheOverviewResponse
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
        
    async def DescribeCloudNativeAPIGatewayLLMModelPriceList(
            self,
            request: models.DescribeCloudNativeAPIGatewayLLMModelPriceListRequest,
            opts: Dict = None,
    ) -> models.DescribeCloudNativeAPIGatewayLLMModelPriceListResponse:
        """
        查询 AI 网关LLM模型单价列表
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeCloudNativeAPIGatewayLLMModelPriceList"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeCloudNativeAPIGatewayLLMModelPriceListResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeCloudNativeAPIGatewayLLMModelService(
            self,
            request: models.DescribeCloudNativeAPIGatewayLLMModelServiceRequest,
            opts: Dict = None,
    ) -> models.DescribeCloudNativeAPIGatewayLLMModelServiceResponse:
        """
        查询单个 LLM 模型服务详情。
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
        
    async def DescribeCloudNativeAPIGatewayLLMParamRewritesV2(
            self,
            request: models.DescribeCloudNativeAPIGatewayLLMParamRewritesV2Request,
            opts: Dict = None,
    ) -> models.DescribeCloudNativeAPIGatewayLLMParamRewritesV2Response:
        """
        查询指定模型 API 或模型服务的有序参数改写规则。

        资源上仍是旧结构时，本次响应转换成有序规则返回，不会改写已保存的配置。未配置或配置不可读时不返回 Result。Schema 为 v2。Legacy 为 true 表示该配置或动作来自旧结构。
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeCloudNativeAPIGatewayLLMParamRewritesV2"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeCloudNativeAPIGatewayLLMParamRewritesV2Response
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeCloudNativeAPIGatewayLLMTokenUsageList(
            self,
            request: models.DescribeCloudNativeAPIGatewayLLMTokenUsageListRequest,
            opts: Dict = None,
    ) -> models.DescribeCloudNativeAPIGatewayLLMTokenUsageListResponse:
        """
        查询 AI 网关 Token 用量列表。网关版本不低于 3.9.8 且 Dimension=ConsumerGroup 时，未指定节点筛选则列出 Kong CP 当前目录的全部真实节点，包含同步、自定义、禁用及保留中的软删节点，排除合成展示节点。按当前名称、节点 UUID 升序，先分页节点再查询历史指标；无调用节点仍返回，Token 与请求数补零。节点指标包含历史下属，同一请求可计入多个组行，不能逐行相加作为网关总量。 网关版本不低于 3.9.8 时，所有支持维度的消费者组筛选统一为 ConsumerGroupId / ConsumerGroupName，均按历史归属查询；旧 OrganizationNodeId / OrganizationNodeName 筛选不再接受。
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeCloudNativeAPIGatewayLLMTokenUsageList"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeCloudNativeAPIGatewayLLMTokenUsageListResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeCloudNativeAPIGatewayLLMTokenUsageStatistics(
            self,
            request: models.DescribeCloudNativeAPIGatewayLLMTokenUsageStatisticsRequest,
            opts: Dict = None,
    ) -> models.DescribeCloudNativeAPIGatewayLLMTokenUsageStatisticsResponse:
        """
        查询 AI 网关 Token 用量汇总。网关版本不低于 3.9.8 且 Dimension=ConsumerGroup 时，按历史归属对日志并集去重统计；无节点筛选则查询全部成功归属且祖先集合非空的日志，不依赖当前组织目录候选。返回一份汇总，TopConsumers 为空数组。 网关版本不低于 3.9.8 时，所有支持维度的消费者组筛选统一为 ConsumerGroupId / ConsumerGroupName，均按历史归属查询；旧 OrganizationNodeId / OrganizationNodeName 筛选不再接受。
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeCloudNativeAPIGatewayLLMTokenUsageStatistics"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeCloudNativeAPIGatewayLLMTokenUsageStatisticsResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeCloudNativeAPIGatewayMCPRouteList(
            self,
            request: models.DescribeCloudNativeAPIGatewayMCPRouteListRequest,
            opts: Dict = None,
    ) -> models.DescribeCloudNativeAPIGatewayMCPRouteListResponse:
        """
        上传插件前置操作，获取COS相关信息
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeCloudNativeAPIGatewayMCPRouteList"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeCloudNativeAPIGatewayMCPRouteListResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeCloudNativeAPIGatewayMCPServer(
            self,
            request: models.DescribeCloudNativeAPIGatewayMCPServerRequest,
            opts: Dict = None,
    ) -> models.DescribeCloudNativeAPIGatewayMCPServerResponse:
        """
        查询AI 网关MCP服务信息
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeCloudNativeAPIGatewayMCPServer"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeCloudNativeAPIGatewayMCPServerResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeCloudNativeAPIGatewayMCPServerACL(
            self,
            request: models.DescribeCloudNativeAPIGatewayMCPServerACLRequest,
            opts: Dict = None,
    ) -> models.DescribeCloudNativeAPIGatewayMCPServerACLResponse:
        """
        查看 MCP Server ACL
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeCloudNativeAPIGatewayMCPServerACL"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeCloudNativeAPIGatewayMCPServerACLResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeCloudNativeAPIGatewayMCPServerAuth(
            self,
            request: models.DescribeCloudNativeAPIGatewayMCPServerAuthRequest,
            opts: Dict = None,
    ) -> models.DescribeCloudNativeAPIGatewayMCPServerAuthResponse:
        """
        查询 MCP Server 的认证配置
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeCloudNativeAPIGatewayMCPServerAuth"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeCloudNativeAPIGatewayMCPServerAuthResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeCloudNativeAPIGatewayMCPServerList(
            self,
            request: models.DescribeCloudNativeAPIGatewayMCPServerListRequest,
            opts: Dict = None,
    ) -> models.DescribeCloudNativeAPIGatewayMCPServerListResponse:
        """
        AI网关查询MCP服务列表
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeCloudNativeAPIGatewayMCPServerList"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeCloudNativeAPIGatewayMCPServerListResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeCloudNativeAPIGatewayMCPTool(
            self,
            request: models.DescribeCloudNativeAPIGatewayMCPToolRequest,
            opts: Dict = None,
    ) -> models.DescribeCloudNativeAPIGatewayMCPToolResponse:
        """
        查看AI网关MCP Tool
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeCloudNativeAPIGatewayMCPTool"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeCloudNativeAPIGatewayMCPToolResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeCloudNativeAPIGatewayMCPToolACLList(
            self,
            request: models.DescribeCloudNativeAPIGatewayMCPToolACLListRequest,
            opts: Dict = None,
    ) -> models.DescribeCloudNativeAPIGatewayMCPToolACLListResponse:
        """
        查询云原生网关 MCP Server 下所有 Tool 的 ACL 状态一览（含 Server ACLType 回显）。
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeCloudNativeAPIGatewayMCPToolACLList"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeCloudNativeAPIGatewayMCPToolACLListResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeCloudNativeAPIGatewayMCPToolGroup(
            self,
            request: models.DescribeCloudNativeAPIGatewayMCPToolGroupRequest,
            opts: Dict = None,
    ) -> models.DescribeCloudNativeAPIGatewayMCPToolGroupResponse:
        """
        查询MCP Tool分组的详情
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeCloudNativeAPIGatewayMCPToolGroup"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeCloudNativeAPIGatewayMCPToolGroupResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeCloudNativeAPIGatewayMCPToolGroupToolList(
            self,
            request: models.DescribeCloudNativeAPIGatewayMCPToolGroupToolListRequest,
            opts: Dict = None,
    ) -> models.DescribeCloudNativeAPIGatewayMCPToolGroupToolListResponse:
        """
        查询MCP Tool分组内 Tool 列表（分页）
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeCloudNativeAPIGatewayMCPToolGroupToolList"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeCloudNativeAPIGatewayMCPToolGroupToolListResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeCloudNativeAPIGatewayMCPToolImportTask(
            self,
            request: models.DescribeCloudNativeAPIGatewayMCPToolImportTaskRequest,
            opts: Dict = None,
    ) -> models.DescribeCloudNativeAPIGatewayMCPToolImportTaskResponse:
        """
        查询批量导入MCP Tools的任务进度
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeCloudNativeAPIGatewayMCPToolImportTask"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeCloudNativeAPIGatewayMCPToolImportTaskResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeCloudNativeAPIGatewayMCPToolList(
            self,
            request: models.DescribeCloudNativeAPIGatewayMCPToolListRequest,
            opts: Dict = None,
    ) -> models.DescribeCloudNativeAPIGatewayMCPToolListResponse:
        """
        查询 AI 网关MCP Tool 列表
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeCloudNativeAPIGatewayMCPToolList"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeCloudNativeAPIGatewayMCPToolListResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeCloudNativeAPIGatewayMCPToolVersion(
            self,
            request: models.DescribeCloudNativeAPIGatewayMCPToolVersionRequest,
            opts: Dict = None,
    ) -> models.DescribeCloudNativeAPIGatewayMCPToolVersionResponse:
        """
        修改云原生智能网关MCP Tool
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeCloudNativeAPIGatewayMCPToolVersion"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeCloudNativeAPIGatewayMCPToolVersionResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeCloudNativeAPIGatewayMCPToolVersionList(
            self,
            request: models.DescribeCloudNativeAPIGatewayMCPToolVersionListRequest,
            opts: Dict = None,
    ) -> models.DescribeCloudNativeAPIGatewayMCPToolVersionListResponse:
        """
        修改云原生智能网关MCP Tool
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeCloudNativeAPIGatewayMCPToolVersionList"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeCloudNativeAPIGatewayMCPToolVersionListResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeCloudNativeAPIGatewayMCPToolsFromFile(
            self,
            request: models.DescribeCloudNativeAPIGatewayMCPToolsFromFileRequest,
            opts: Dict = None,
    ) -> models.DescribeCloudNativeAPIGatewayMCPToolsFromFileResponse:
        """
        从OpenAPI文件中解析出可导入的MCP tools
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeCloudNativeAPIGatewayMCPToolsFromFile"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeCloudNativeAPIGatewayMCPToolsFromFileResponse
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
        
    async def ExportAIGWCustomGuardrailHits(
            self,
            request: models.ExportAIGWCustomGuardrailHitsRequest,
            opts: Dict = None,
    ) -> models.ExportAIGWCustomGuardrailHitsResponse:
        """
        从 RuntimeEventLog 对应 CLS 主题同步导出审核记录，需先开启投递。单次最多 1000 条，可选择 csv（默认）或 json；Result.Content 是 Base64 编码文件内容，不是下载链接。Truncated=true 时可能还有更多记录，请缩小时间范围分别导出。

        本产品为 cngw，版本为 2023-04-18。公共参数及签名按云 API 规范配置；在 API Explorer 选择目标环境，示例正文仅为业务参数，中文诊断示例以公共参数 Language=zh-CN 为前提。响应业务字段统一位于 Response.Result，Response.RequestId 为云 API 请求 ID；HTTP 成功不代表 Result.Success=true。示例 ID、域名和鉴权值均为占位内容，须替换为实际值。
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
        
    async def ModifyAIGWLLMModelAPIIPRestriction(
            self,
            request: models.ModifyAIGWLLMModelAPIIPRestrictionRequest,
            opts: Dict = None,
    ) -> models.ModifyAIGWLLMModelAPIIPRestrictionResponse:
        """
        为指定模型 API 启用、更新或关闭 IP 黑白名单。启用时须提供名单类型和 IP 地址列表。每次请求整体覆盖原配置。
        """
        
        kwargs = {}
        kwargs["action"] = "ModifyAIGWLLMModelAPIIPRestriction"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ModifyAIGWLLMModelAPIIPRestrictionResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ModifyAIGWMAG(
            self,
            request: models.ModifyAIGWMAGRequest,
            opts: Dict = None,
    ) -> models.ModifyAIGWMAGResponse:
        """
        修改AI网关模型访问组。
        """
        
        kwargs = {}
        kwargs["action"] = "ModifyAIGWMAG"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ModifyAIGWMAGResponse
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
        
    async def ModifyCloudNativeAPIGatewayAIQuota(
            self,
            request: models.ModifyCloudNativeAPIGatewayAIQuotaRequest,
            opts: Dict = None,
    ) -> models.ModifyCloudNativeAPIGatewayAIQuotaResponse:
        """
        修改AI网关配额

        根据规则 Id 修改，不能更换资源绑定。除 GatewayId、Id 外均可选；仅停用时可清理失效组规则。ConsumerGroup 只支持 Reject，修改规则不强校验上下级分配预算。
        """
        
        kwargs = {}
        kwargs["action"] = "ModifyCloudNativeAPIGatewayAIQuota"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ModifyCloudNativeAPIGatewayAIQuotaResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ModifyCloudNativeAPIGatewayAIServiceSource(
            self,
            request: models.ModifyCloudNativeAPIGatewayAIServiceSourceRequest,
            opts: Dict = None,
    ) -> models.ModifyCloudNativeAPIGatewayAIServiceSourceResponse:
        """
        修改云原生网关AI服务来源
        """
        
        kwargs = {}
        kwargs["action"] = "ModifyCloudNativeAPIGatewayAIServiceSource"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ModifyCloudNativeAPIGatewayAIServiceSourceResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ModifyCloudNativeAPIGatewayCertificate(
            self,
            request: models.ModifyCloudNativeAPIGatewayCertificateRequest,
            opts: Dict = None,
    ) -> models.ModifyCloudNativeAPIGatewayCertificateResponse:
        """
        本接口用于更新云原生API网关中的SSL/TLS证书。支持两种证书来源：
        - SSL平台证书（ssl）：通过指定CertId更新，证书由SSL证书平台统一管理
        - 自定义证书（native）：通过直接上传证书私钥（Key）和证书PEM内容（Crt）进行更新

        更新证书后，网关会自动加载新证书配置，已有路由的HTTPS配置不受影响。如需修改证书的绑定域名或名称，请使用UpdateCloudNativeAPIGatewayCertificateInfo接口。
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
        修改AI网关消费者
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
        
    async def ModifyCloudNativeAPIGatewayLLMModelPrice(
            self,
            request: models.ModifyCloudNativeAPIGatewayLLMModelPriceRequest,
            opts: Dict = None,
    ) -> models.ModifyCloudNativeAPIGatewayLLMModelPriceResponse:
        """
        修改 LLM 模型单价配置
        """
        
        kwargs = {}
        kwargs["action"] = "ModifyCloudNativeAPIGatewayLLMModelPrice"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ModifyCloudNativeAPIGatewayLLMModelPriceResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ModifyCloudNativeAPIGatewayLLMModelService(
            self,
            request: models.ModifyCloudNativeAPIGatewayLLMModelServiceRequest,
            opts: Dict = None,
    ) -> models.ModifyCloudNativeAPIGatewayLLMModelServiceResponse:
        """
        更新指定网关实例内的 LLM 模型服务，可调整该服务向上游请求压缩响应的协商方式。
        """
        
        kwargs = {}
        kwargs["action"] = "ModifyCloudNativeAPIGatewayLLMModelService"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ModifyCloudNativeAPIGatewayLLMModelServiceResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ModifyCloudNativeAPIGatewayLLMParamRewritesV2(
            self,
            request: models.ModifyCloudNativeAPIGatewayLLMParamRewritesV2Request,
            opts: Dict = None,
    ) -> models.ModifyCloudNativeAPIGatewayLLMParamRewritesV2Response:
        """
        编辑配置参数改写规则
        """
        
        kwargs = {}
        kwargs["action"] = "ModifyCloudNativeAPIGatewayLLMParamRewritesV2"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ModifyCloudNativeAPIGatewayLLMParamRewritesV2Response
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ModifyCloudNativeAPIGatewayMCPRoute(
            self,
            request: models.ModifyCloudNativeAPIGatewayMCPRouteRequest,
            opts: Dict = None,
    ) -> models.ModifyCloudNativeAPIGatewayMCPRouteResponse:
        """
        上传插件前置操作，获取COS相关信息
        """
        
        kwargs = {}
        kwargs["action"] = "ModifyCloudNativeAPIGatewayMCPRoute"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ModifyCloudNativeAPIGatewayMCPRouteResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ModifyCloudNativeAPIGatewayMCPRouteStatus(
            self,
            request: models.ModifyCloudNativeAPIGatewayMCPRouteStatusRequest,
            opts: Dict = None,
    ) -> models.ModifyCloudNativeAPIGatewayMCPRouteStatusResponse:
        """
        上传插件前置操作，获取COS相关信息
        """
        
        kwargs = {}
        kwargs["action"] = "ModifyCloudNativeAPIGatewayMCPRouteStatus"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ModifyCloudNativeAPIGatewayMCPRouteStatusResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ModifyCloudNativeAPIGatewayMCPServer(
            self,
            request: models.ModifyCloudNativeAPIGatewayMCPServerRequest,
            opts: Dict = None,
    ) -> models.ModifyCloudNativeAPIGatewayMCPServerResponse:
        """
        修改MCP服务配置
        """
        
        kwargs = {}
        kwargs["action"] = "ModifyCloudNativeAPIGatewayMCPServer"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ModifyCloudNativeAPIGatewayMCPServerResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ModifyCloudNativeAPIGatewayMCPServerACL(
            self,
            request: models.ModifyCloudNativeAPIGatewayMCPServerACLRequest,
            opts: Dict = None,
    ) -> models.ModifyCloudNativeAPIGatewayMCPServerACLResponse:
        """
        修改 MCP Server ACL
        """
        
        kwargs = {}
        kwargs["action"] = "ModifyCloudNativeAPIGatewayMCPServerACL"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ModifyCloudNativeAPIGatewayMCPServerACLResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ModifyCloudNativeAPIGatewayMCPServerAuth(
            self,
            request: models.ModifyCloudNativeAPIGatewayMCPServerAuthRequest,
            opts: Dict = None,
    ) -> models.ModifyCloudNativeAPIGatewayMCPServerAuthResponse:
        """
        修改 MCP Server 的认证配置
        """
        
        kwargs = {}
        kwargs["action"] = "ModifyCloudNativeAPIGatewayMCPServerAuth"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ModifyCloudNativeAPIGatewayMCPServerAuthResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ModifyCloudNativeAPIGatewayMCPServerStatus(
            self,
            request: models.ModifyCloudNativeAPIGatewayMCPServerStatusRequest,
            opts: Dict = None,
    ) -> models.ModifyCloudNativeAPIGatewayMCPServerStatusResponse:
        """
        创建AI 网关MCP Server
        """
        
        kwargs = {}
        kwargs["action"] = "ModifyCloudNativeAPIGatewayMCPServerStatus"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ModifyCloudNativeAPIGatewayMCPServerStatusResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ModifyCloudNativeAPIGatewayMCPTool(
            self,
            request: models.ModifyCloudNativeAPIGatewayMCPToolRequest,
            opts: Dict = None,
    ) -> models.ModifyCloudNativeAPIGatewayMCPToolResponse:
        """
        修改AI网关MCP Tool
        """
        
        kwargs = {}
        kwargs["action"] = "ModifyCloudNativeAPIGatewayMCPTool"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ModifyCloudNativeAPIGatewayMCPToolResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ModifyCloudNativeAPIGatewayMCPToolACL(
            self,
            request: models.ModifyCloudNativeAPIGatewayMCPToolACLRequest,
            opts: Dict = None,
    ) -> models.ModifyCloudNativeAPIGatewayMCPToolACLResponse:
        """
        修改 MCP Server Tool ACL
        """
        
        kwargs = {}
        kwargs["action"] = "ModifyCloudNativeAPIGatewayMCPToolACL"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ModifyCloudNativeAPIGatewayMCPToolACLResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ModifyCloudNativeAPIGatewayMCPToolGroup(
            self,
            request: models.ModifyCloudNativeAPIGatewayMCPToolGroupRequest,
            opts: Dict = None,
    ) -> models.ModifyCloudNativeAPIGatewayMCPToolGroupResponse:
        """
        修改MCP Tool分组的信息
        """
        
        kwargs = {}
        kwargs["action"] = "ModifyCloudNativeAPIGatewayMCPToolGroup"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ModifyCloudNativeAPIGatewayMCPToolGroupResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ModifyCloudNativeAPIGatewayMCPToolStatus(
            self,
            request: models.ModifyCloudNativeAPIGatewayMCPToolStatusRequest,
            opts: Dict = None,
    ) -> models.ModifyCloudNativeAPIGatewayMCPToolStatusResponse:
        """
        AI网关修改MCP Tool上下线状态
        """
        
        kwargs = {}
        kwargs["action"] = "ModifyCloudNativeAPIGatewayMCPToolStatus"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ModifyCloudNativeAPIGatewayMCPToolStatusResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ModifyCloudNativeAPIGatewaySecretKey(
            self,
            request: models.ModifyCloudNativeAPIGatewaySecretKeyRequest,
            opts: Dict = None,
    ) -> models.ModifyCloudNativeAPIGatewaySecretKeyResponse:
        """
        修改AI网关密钥
        【消费者批量自动分配 API Key｜修改：新增未完成批次保护，字段不变】目标密钥属于批次且对应项处于 Pending/Running/Reconciling 时，编辑返回 OperationDenied.BatchKeyPending，提示等待批次完成。其他情况继续原编辑校验和行为；原 GatewayId/SecretKeyId/Name/Description 不变，成功不新增业务 Result。
        【消费者 API Key 有效期 v1.0.7】本接口仅修改名称/描述，Name 仍必填；不接受任意 Validity 字段（含 null），修改有效期请调用 ModifyAIGWConsumerSecretKeyValidity。
        """
        
        kwargs = {}
        kwargs["action"] = "ModifyCloudNativeAPIGatewaySecretKey"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ModifyCloudNativeAPIGatewaySecretKeyResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def RemoveAIGWAuthResourceFromConsumer(
            self,
            request: models.RemoveAIGWAuthResourceFromConsumerRequest,
            opts: Dict = None,
    ) -> models.RemoveAIGWAuthResourceFromConsumerResponse:
        """
        批量解除消费者与资源的授权关系
        """
        
        kwargs = {}
        kwargs["action"] = "RemoveAIGWAuthResourceFromConsumer"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.RemoveAIGWAuthResourceFromConsumerResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def RemoveAIGWConsumerAuthFromResource(
            self,
            request: models.RemoveAIGWConsumerAuthFromResourceRequest,
            opts: Dict = None,
    ) -> models.RemoveAIGWConsumerAuthFromResourceResponse:
        """
        解除消费者与指定资源的认证授权关系。
        """
        
        kwargs = {}
        kwargs["action"] = "RemoveAIGWConsumerAuthFromResource"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.RemoveAIGWConsumerAuthFromResourceResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def RemoveCloudNativeAPIGatewayAuthResourceFromConsumerGroup(
            self,
            request: models.RemoveCloudNativeAPIGatewayAuthResourceFromConsumerGroupRequest,
            opts: Dict = None,
    ) -> models.RemoveCloudNativeAPIGatewayAuthResourceFromConsumerGroupResponse:
        """
        消费者组移除授权资源
        """
        
        kwargs = {}
        kwargs["action"] = "RemoveCloudNativeAPIGatewayAuthResourceFromConsumerGroup"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.RemoveCloudNativeAPIGatewayAuthResourceFromConsumerGroupResponse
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
        
    async def RemoveCloudNativeAPIGatewayToolsFromMCPToolGroup(
            self,
            request: models.RemoveCloudNativeAPIGatewayToolsFromMCPToolGroupRequest,
            opts: Dict = None,
    ) -> models.RemoveCloudNativeAPIGatewayToolsFromMCPToolGroupResponse:
        """
        移除MCP Tool分组的Tools
        """
        
        kwargs = {}
        kwargs["action"] = "RemoveCloudNativeAPIGatewayToolsFromMCPToolGroup"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.RemoveCloudNativeAPIGatewayToolsFromMCPToolGroupResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def RollbackCloudNativeAPIGatewayMCPToolVersion(
            self,
            request: models.RollbackCloudNativeAPIGatewayMCPToolVersionRequest,
            opts: Dict = None,
    ) -> models.RollbackCloudNativeAPIGatewayMCPToolVersionResponse:
        """
        修改云原生智能网关MCP Tool
        """
        
        kwargs = {}
        kwargs["action"] = "RollbackCloudNativeAPIGatewayMCPToolVersion"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.RollbackCloudNativeAPIGatewayMCPToolVersionResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def UnbindCloudNativeAPIGatewaySecretKey(
            self,
            request: models.UnbindCloudNativeAPIGatewaySecretKeyRequest,
            opts: Dict = None,
    ) -> models.UnbindCloudNativeAPIGatewaySecretKeyResponse:
        """
        解绑密钥
        【消费者批量自动分配 API Key｜修改：新增未完成批次保护，字段不变】目标密钥属于批次且对应项处于 Pending/Running/Reconciling 时，解绑返回 OperationDenied.BatchKeyPending。完成后继续原解绑；原 GatewayId/SecretKeyId/ResourceType/ResourceIds 不变，成功不新增业务 Result。解绑不改写批次历史成功，
        【消费者 API Key 有效期 v1.0.7】解绑保留 Key 的有效期和提醒配置，不重置一次性明文展示状态。批次历史成功不改写；批次查询仅脱敏，IncludeSecretValues=true 已停用。
        """
        
        kwargs = {}
        kwargs["action"] = "UnbindCloudNativeAPIGatewaySecretKey"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.UnbindCloudNativeAPIGatewaySecretKeyResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def UpdateCloudNativeAPIGatewayMCPTools(
            self,
            request: models.UpdateCloudNativeAPIGatewayMCPToolsRequest,
            opts: Dict = None,
    ) -> models.UpdateCloudNativeAPIGatewayMCPToolsResponse:
        """
        批量导入从OpenAPI文件中解析的MCP Tools
        """
        
        kwargs = {}
        kwargs["action"] = "UpdateCloudNativeAPIGatewayMCPTools"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.UpdateCloudNativeAPIGatewayMCPToolsResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)