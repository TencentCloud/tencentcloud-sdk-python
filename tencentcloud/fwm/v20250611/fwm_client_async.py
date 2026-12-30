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
from tencentcloud.fwm.v20250611 import models
from typing import Dict


class FwmClient(AbstractClient):
    _apiVersion = '2025-06-11'
    _endpoint = 'fwm.tencentcloudapi.com'
    _service = 'fwm'

    async def CancelIgnorePolicyRisk(
            self,
            request: models.CancelIgnorePolicyRiskRequest,
            opts: Dict = None,
    ) -> models.CancelIgnorePolicyRiskResponse:
        """
        取消忽略策略风险
        """
        
        kwargs = {}
        kwargs["action"] = "CancelIgnorePolicyRisk"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CancelIgnorePolicyRiskResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CreateAccountGroup(
            self,
            request: models.CreateAccountGroupRequest,
            opts: Dict = None,
    ) -> models.CreateAccountGroupResponse:
        """
        创建账户组
        """
        
        kwargs = {}
        kwargs["action"] = "CreateAccountGroup"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CreateAccountGroupResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CreateAclTemplate(
            self,
            request: models.CreateAclTemplateRequest,
            opts: Dict = None,
    ) -> models.CreateAclTemplateResponse:
        """
        创建一条共享地址模板。集团场景下由管理员创建，成功后模板持有于 admin_appid；创建时会同步在所有已开通 CFW 能力的成员账号(CfwCapable=1)上创建 CFW 副本用于规则引用；任一成员副本创建失败将回滚整个创建流程。类型受 Scope 约束：企业安全组(Scope=2)不支持域名模板(TmplType=5)。返回新模板 ID(fwmipt-/fwmdnt-/fwmpt- 前缀)。
        """
        
        kwargs = {}
        kwargs["action"] = "CreateAclTemplate"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CreateAclTemplateResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CreateAnalyzePolicyTask(
            self,
            request: models.CreateAnalyzePolicyTaskRequest,
            opts: Dict = None,
    ) -> models.CreateAnalyzePolicyTaskResponse:
        """
        创建策略风险分析任务
        """
        
        kwargs = {}
        kwargs["action"] = "CreateAnalyzePolicyTask"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CreateAnalyzePolicyTaskResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CreateEdgeAclRule(
            self,
            request: models.CreateEdgeAclRuleRequest,
            opts: Dict = None,
    ) -> models.CreateEdgeAclRuleResponse:
        """
        向已有的互联网边界ACL规则组中添加规则。需要先创建规则组，然后通过此接口添加规则。
        """
        
        kwargs = {}
        kwargs["action"] = "CreateEdgeAclRule"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CreateEdgeAclRuleResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CreateEdgeAclRuleGroup(
            self,
            request: models.CreateEdgeAclRuleGroupRequest,
            opts: Dict = None,
    ) -> models.CreateEdgeAclRuleGroupResponse:
        """
        创建互联网边界ACL规则组，支持同时创建多条规则。Product 必须为 cfw_edge_acl。规则支持 IP、域名、参数模板、实例、标签等多种源/目标类型。
        """
        
        kwargs = {}
        kwargs["action"] = "CreateEdgeAclRuleGroup"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CreateEdgeAclRuleGroupResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CreateNatAclRule(
            self,
            request: models.CreateNatAclRuleRequest,
            opts: Dict = None,
    ) -> models.CreateNatAclRuleResponse:
        """
        在已有规则组中添加NAT ACL规则
        """
        
        kwargs = {}
        kwargs["action"] = "CreateNatAclRule"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CreateNatAclRuleResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CreateNatAclRuleGroup(
            self,
            request: models.CreateNatAclRuleGroupRequest,
            opts: Dict = None,
    ) -> models.CreateNatAclRuleGroupResponse:
        """
        创建NAT ACL规则组（NAT边界防火墙规则组管理）
        """
        
        kwargs = {}
        kwargs["action"] = "CreateNatAclRuleGroup"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CreateNatAclRuleGroupResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CreateRuleGroup(
            self,
            request: models.CreateRuleGroupRequest,
            opts: Dict = None,
    ) -> models.CreateRuleGroupResponse:
        """
        创建一个不含规则的规则组，归属产品由 Product 指定。规则组是四类防火墙产品共用的资源，落库于 fwm_rule_group 并以 product 字段区分归属；规则需另行通过 CreateSecurityGroupRule / CreateVpcAclRule / CreateNatAclRule / CreateEdgeAclRule 追加。规则组的查询/修改/删除已由 DescribeRuleGroup / DescribeRuleGroups / ModifyRuleGroup / DeleteRuleGroup 统一承载，本接口补齐创建侧，供 Terraform 等需要「建组」与「建规则」分离的资源模型使用。返回新规则组 ID（fwmrg- 前缀），初始 RuleCount 为 0。注意：创建空规则组同样计入规则组配额，且三墙（VPC/NAT/Edge）受预付费写门禁约束，企业安全组不受该门禁约束。
        """
        
        kwargs = {}
        kwargs["action"] = "CreateRuleGroup"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CreateRuleGroupResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CreateSecurityGroupRule(
            self,
            request: models.CreateSecurityGroupRuleRequest,
            opts: Dict = None,
    ) -> models.CreateSecurityGroupRuleResponse:
        """
        规则组编辑时添加规则（规则组管理）
        """
        
        kwargs = {}
        kwargs["action"] = "CreateSecurityGroupRule"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CreateSecurityGroupRuleResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CreateSecurityGroupRuleGroup(
            self,
            request: models.CreateSecurityGroupRuleGroupRequest,
            opts: Dict = None,
    ) -> models.CreateSecurityGroupRuleGroupResponse:
        """
        创建规则组（规则组管理）
        """
        
        kwargs = {}
        kwargs["action"] = "CreateSecurityGroupRuleGroup"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CreateSecurityGroupRuleGroupResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CreateStrategy(
            self,
            request: models.CreateStrategyRequest,
            opts: Dict = None,
    ) -> models.CreateStrategyResponse:
        """
        创建策略
        """
        
        kwargs = {}
        kwargs["action"] = "CreateStrategy"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CreateStrategyResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CreateVpcAclRule(
            self,
            request: models.CreateVpcAclRuleRequest,
            opts: Dict = None,
    ) -> models.CreateVpcAclRuleResponse:
        """
        在已有规则组中添加VPC ACL规则
        """
        
        kwargs = {}
        kwargs["action"] = "CreateVpcAclRule"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CreateVpcAclRuleResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CreateVpcAclRuleGroup(
            self,
            request: models.CreateVpcAclRuleGroupRequest,
            opts: Dict = None,
    ) -> models.CreateVpcAclRuleGroupResponse:
        """
        创建VPC ACL规则组（VPC间防火墙规则组管理）
        """
        
        kwargs = {}
        kwargs["action"] = "CreateVpcAclRuleGroup"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CreateVpcAclRuleGroupResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DeleteAccountGroup(
            self,
            request: models.DeleteAccountGroupRequest,
            opts: Dict = None,
    ) -> models.DeleteAccountGroupResponse:
        """
        删除账户组，账户组下有成员时不可删除
        """
        
        kwargs = {}
        kwargs["action"] = "DeleteAccountGroup"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DeleteAccountGroupResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DeleteAclTemplate(
            self,
            request: models.DeleteAclTemplateRequest,
            opts: Dict = None,
    ) -> models.DeleteAclTemplateResponse:
        """
        删除一条共享地址模板。删除前会校验规则引用：若还有 ACL 规则或安全组规则引用该模板则拒绝删除，需先解除引用。删除成功后会同步清理所有成员账号侧的副本(边界防火墙场景直接删 CFW 副本；企业安全组场景标记关联策略 rule_status=3 待用户下发时同步)。
        """
        
        kwargs = {}
        kwargs["action"] = "DeleteAclTemplate"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DeleteAclTemplateResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DeleteEdgeAclRule(
            self,
            request: models.DeleteEdgeAclRuleRequest,
            opts: Dict = None,
    ) -> models.DeleteEdgeAclRuleResponse:
        """
        批量删除互联网边界ACL规则。支持一次删除多条规则。
        """
        
        kwargs = {}
        kwargs["action"] = "DeleteEdgeAclRule"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DeleteEdgeAclRuleResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DeleteNatAclRule(
            self,
            request: models.DeleteNatAclRuleRequest,
            opts: Dict = None,
    ) -> models.DeleteNatAclRuleResponse:
        """
        删除NAT ACL规则
        """
        
        kwargs = {}
        kwargs["action"] = "DeleteNatAclRule"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DeleteNatAclRuleResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DeleteRuleGroup(
            self,
            request: models.DeleteRuleGroupRequest,
            opts: Dict = None,
    ) -> models.DeleteRuleGroupResponse:
        """
        删除规则组
        """
        
        kwargs = {}
        kwargs["action"] = "DeleteRuleGroup"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DeleteRuleGroupResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DeleteSecurityGroupRule(
            self,
            request: models.DeleteSecurityGroupRuleRequest,
            opts: Dict = None,
    ) -> models.DeleteSecurityGroupRuleResponse:
        """
        删除规则（规则组管理）
        """
        
        kwargs = {}
        kwargs["action"] = "DeleteSecurityGroupRule"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DeleteSecurityGroupRuleResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DeleteStrategy(
            self,
            request: models.DeleteStrategyRequest,
            opts: Dict = None,
    ) -> models.DeleteStrategyResponse:
        """
        删除策略
        """
        
        kwargs = {}
        kwargs["action"] = "DeleteStrategy"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DeleteStrategyResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DeleteVpcAclRule(
            self,
            request: models.DeleteVpcAclRuleRequest,
            opts: Dict = None,
    ) -> models.DeleteVpcAclRuleResponse:
        """
        删除VPC ACL规则
        """
        
        kwargs = {}
        kwargs["action"] = "DeleteVpcAclRule"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DeleteVpcAclRuleResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeAccountGroups(
            self,
            request: models.DescribeAccountGroupsRequest,
            opts: Dict = None,
    ) -> models.DescribeAccountGroupsResponse:
        """
        获取账户组列表，支持分页和关键词搜索
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeAccountGroups"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeAccountGroupsResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeAclPriorityConfig(
            self,
            request: models.DescribeAclPriorityConfigRequest,
            opts: Dict = None,
    ) -> models.DescribeAclPriorityConfigResponse:
        """
        查询当前账号的规则优先级生成方式。该配置为全账号级，同时作用于互联网边界、NAT 边界、VPC 边界与企业安全组四类规则组。从未配置过的账号返回默认值 auto，此时不落库；只有调用修改接口才会真正写入配置。
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeAclPriorityConfig"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeAclPriorityConfigResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeAclTemplates(
            self,
            request: models.DescribeAclTemplatesRequest,
            opts: Dict = None,
    ) -> models.DescribeAclTemplatesResponse:
        """
        分页查询共享地址模板列表，支持按可使用范围 Scope、模板类型 TmplType、名称/ID 关键字过滤。返回列表元素包含条目数与引用统计。
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeAclTemplates"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeAclTemplatesResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeEdgeAclRules(
            self,
            request: models.DescribeEdgeAclRulesRequest,
            opts: Dict = None,
    ) -> models.DescribeEdgeAclRulesResponse:
        """
        查询指定规则组下的互联网边界ACL规则列表。支持分页和多种过滤条件。
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeEdgeAclRules"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeEdgeAclRulesResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeNatAclRules(
            self,
            request: models.DescribeNatAclRulesRequest,
            opts: Dict = None,
    ) -> models.DescribeNatAclRulesResponse:
        """
        查询NAT ACL规则列表
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeNatAclRules"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeNatAclRulesResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeOrganMembers(
            self,
            request: models.DescribeOrganMembersRequest,
            opts: Dict = None,
    ) -> models.DescribeOrganMembersResponse:
        """
        查询集团下所有纳管成员账号列表，支持分页、排序和多条件筛选，仅管理员可调用
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeOrganMembers"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeOrganMembersResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeOrganSummary(
            self,
            request: models.DescribeOrganSummaryRequest,
            opts: Dict = None,
    ) -> models.DescribeOrganSummaryResponse:
        """
        获取集团概览信息，包括集团名称、管理员信息、成员数量等
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeOrganSummary"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeOrganSummaryResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribePolicyRiskAccountProductStats(
            self,
            request: models.DescribePolicyRiskAccountProductStatsRequest,
            opts: Dict = None,
    ) -> models.DescribePolicyRiskAccountProductStatsResponse:
        """
        查询账号+产品维度风险统计，按账号分组返回各产品的体检策略数、待整改风险数、整改率、最近体检时间等信息，支持按账号名称/ID搜索以及仅看待整改、仅超时未体检筛选
        """
        
        kwargs = {}
        kwargs["action"] = "DescribePolicyRiskAccountProductStats"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribePolicyRiskAccountProductStatsResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeRiskAnalysisDetails(
            self,
            request: models.DescribeRiskAnalysisDetailsRequest,
            opts: Dict = None,
    ) -> models.DescribeRiskAnalysisDetailsResponse:
        """
        获取实时分析风险详情
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeRiskAnalysisDetails"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeRiskAnalysisDetailsResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeRiskCategoryStats(
            self,
            request: models.DescribeRiskCategoryStatsRequest,
            opts: Dict = None,
    ) -> models.DescribeRiskCategoryStatsResponse:
        """
        查询策略体检风险分类统计数据,包含各类风险的规则数量、处置状态、整改率等信息
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeRiskCategoryStats"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeRiskCategoryStatsResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeRiskList(
            self,
            request: models.DescribeRiskListRequest,
            opts: Dict = None,
    ) -> models.DescribeRiskListResponse:
        """
        查询用户所有规则的策略问题
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeRiskList"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeRiskListResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeRuleGroups(
            self,
            request: models.DescribeRuleGroupsRequest,
            opts: Dict = None,
    ) -> models.DescribeRuleGroupsResponse:
        """
        查询规则组列表
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeRuleGroups"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeRuleGroupsResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeSecurityGroupRule(
            self,
            request: models.DescribeSecurityGroupRuleRequest,
            opts: Dict = None,
    ) -> models.DescribeSecurityGroupRuleResponse:
        """
        查询规则详情（规则组管理）
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeSecurityGroupRule"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeSecurityGroupRuleResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeSecurityGroupRules(
            self,
            request: models.DescribeSecurityGroupRulesRequest,
            opts: Dict = None,
    ) -> models.DescribeSecurityGroupRulesResponse:
        """
        查询规则组中规则列表接口
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeSecurityGroupRules"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeSecurityGroupRulesResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeStrategies(
            self,
            request: models.DescribeStrategiesRequest,
            opts: Dict = None,
    ) -> models.DescribeStrategiesResponse:
        """
        查询策略列表
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeStrategies"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeStrategiesResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeStrategy(
            self,
            request: models.DescribeStrategyRequest,
            opts: Dict = None,
    ) -> models.DescribeStrategyResponse:
        """
        查询策略详情
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeStrategy"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeStrategyResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeStrategyAccounts(
            self,
            request: models.DescribeStrategyAccountsRequest,
            opts: Dict = None,
    ) -> models.DescribeStrategyAccountsResponse:
        """
        查看防火墙管理规则下发账号列表
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeStrategyAccounts"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeStrategyAccountsResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeStrategyDispatchStatus(
            self,
            request: models.DescribeStrategyDispatchStatusRequest,
            opts: Dict = None,
    ) -> models.DescribeStrategyDispatchStatusResponse:
        """
        查询策略下发状态
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeStrategyDispatchStatus"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeStrategyDispatchStatusResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeVpcAclRules(
            self,
            request: models.DescribeVpcAclRulesRequest,
            opts: Dict = None,
    ) -> models.DescribeVpcAclRulesResponse:
        """
        查询VPC ACL规则列表
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeVpcAclRules"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeVpcAclRulesResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DispatchStrategy(
            self,
            request: models.DispatchStrategyRequest,
            opts: Dict = None,
    ) -> models.DispatchStrategyResponse:
        """
        下发策略
        """
        
        kwargs = {}
        kwargs["action"] = "DispatchStrategy"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DispatchStrategyResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def IgnorePolicyRisk(
            self,
            request: models.IgnorePolicyRiskRequest,
            opts: Dict = None,
    ) -> models.IgnorePolicyRiskResponse:
        """
        忽略策略问题
        """
        
        kwargs = {}
        kwargs["action"] = "IgnorePolicyRisk"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.IgnorePolicyRiskResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ModifyAccountGroup(
            self,
            request: models.ModifyAccountGroupRequest,
            opts: Dict = None,
    ) -> models.ModifyAccountGroupResponse:
        """
        修改账户组名称
        """
        
        kwargs = {}
        kwargs["action"] = "ModifyAccountGroup"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ModifyAccountGroupResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ModifyAclPriorityConfig(
            self,
            request: models.ModifyAclPriorityConfigRequest,
            opts: Dict = None,
    ) -> models.ModifyAclPriorityConfigResponse:
        """
        修改当前账号的规则优先级生成方式。该配置为全账号级，同时作用于互联网边界、NAT 边界、VPC 边界与企业安全组四类规则组。切换为 auto 时，若存量序号不连续，系统会异步把全部规则组的序号重排为 1..N（顺序不变、数字改变），重排期间禁止修改规则；切换为 manual 不改写任何存量数据。仅集团管理员与委派管理员可调用。
        """
        
        kwargs = {}
        kwargs["action"] = "ModifyAclPriorityConfig"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ModifyAclPriorityConfigResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ModifyAclTemplate(
            self,
            request: models.ModifyAclTemplateRequest,
            opts: Dict = None,
    ) -> models.ModifyAclTemplateResponse:
        """
        修改一条共享地址模板的名称、描述、内容等。内容变更会同步刷新所有已下发的成员账号副本(边界防火墙场景通过 CFW 内部接口 ModifyAddressTemplate；企业安全组场景标记关联策略 rule_status=3 待用户下发时同步)。修改不允许变更 TmplType 和 Scope。
        """
        
        kwargs = {}
        kwargs["action"] = "ModifyAclTemplate"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ModifyAclTemplateResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ModifyCfwManaged(
            self,
            request: models.ModifyCfwManagedRequest,
            opts: Dict = None,
    ) -> models.ModifyCfwManagedResponse:
        """
        设置成员账号的云防火墙纳管状态
        """
        
        kwargs = {}
        kwargs["action"] = "ModifyCfwManaged"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ModifyCfwManagedResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ModifyCfwShareRole(
            self,
            request: models.ModifyCfwShareRoleRequest,
            opts: Dict = None,
    ) -> models.ModifyCfwShareRoleResponse:
        """
        设置集团成员的云防火墙共享角色（sharer/user/none）。共享者全集团唯一；共享者→使用者禁止直接变更，需先将角色改为 none；设为使用者时必须指定共享者 SharerAppId。仅管理员可操作。
        """
        
        kwargs = {}
        kwargs["action"] = "ModifyCfwShareRole"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ModifyCfwShareRoleResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ModifyEdgeAclRule(
            self,
            request: models.ModifyEdgeAclRuleRequest,
            opts: Dict = None,
    ) -> models.ModifyEdgeAclRuleResponse:
        """
        修改互联网边界ACL规则。Rule 参数中必须包含 RuleId 用于指定要修改的规则。
        """
        
        kwargs = {}
        kwargs["action"] = "ModifyEdgeAclRule"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ModifyEdgeAclRuleResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ModifyEdgeAclRuleSequence(
            self,
            request: models.ModifyEdgeAclRuleSequenceRequest,
            opts: Dict = None,
    ) -> models.ModifyEdgeAclRuleSequenceResponse:
        """
        批量调整互联网边界ACL规则的执行顺序。Sequences 参数必须包含所有受影响的规则序号映射关系。
        """
        
        kwargs = {}
        kwargs["action"] = "ModifyEdgeAclRuleSequence"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ModifyEdgeAclRuleSequenceResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ModifyMemberGroup(
            self,
            request: models.ModifyMemberGroupRequest,
            opts: Dict = None,
    ) -> models.ModifyMemberGroupResponse:
        """
        设置成员所属账户组，GroupId为空字符串表示移出账户组
        """
        
        kwargs = {}
        kwargs["action"] = "ModifyMemberGroup"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ModifyMemberGroupResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ModifyNatAclRule(
            self,
            request: models.ModifyNatAclRuleRequest,
            opts: Dict = None,
    ) -> models.ModifyNatAclRuleResponse:
        """
        修改NAT ACL规则
        """
        
        kwargs = {}
        kwargs["action"] = "ModifyNatAclRule"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ModifyNatAclRuleResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ModifyNatAclRuleSequence(
            self,
            request: models.ModifyNatAclRuleSequenceRequest,
            opts: Dict = None,
    ) -> models.ModifyNatAclRuleSequenceResponse:
        """
        调整NAT ACL规则优先级顺序
        """
        
        kwargs = {}
        kwargs["action"] = "ModifyNatAclRuleSequence"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ModifyNatAclRuleSequenceResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ModifyRuleGroup(
            self,
            request: models.ModifyRuleGroupRequest,
            opts: Dict = None,
    ) -> models.ModifyRuleGroupResponse:
        """
        修改规则组信息（规则组管理）
        """
        
        kwargs = {}
        kwargs["action"] = "ModifyRuleGroup"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ModifyRuleGroupResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ModifySecurityGroupRule(
            self,
            request: models.ModifySecurityGroupRuleRequest,
            opts: Dict = None,
    ) -> models.ModifySecurityGroupRuleResponse:
        """
        修改规则（规则组管理）
        """
        
        kwargs = {}
        kwargs["action"] = "ModifySecurityGroupRule"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ModifySecurityGroupRuleResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ModifySecurityGroupRuleSequence(
            self,
            request: models.ModifySecurityGroupRuleSequenceRequest,
            opts: Dict = None,
    ) -> models.ModifySecurityGroupRuleSequenceResponse:
        """
        快速排序修改优先级
        """
        
        kwargs = {}
        kwargs["action"] = "ModifySecurityGroupRuleSequence"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ModifySecurityGroupRuleSequenceResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ModifyStrategy(
            self,
            request: models.ModifyStrategyRequest,
            opts: Dict = None,
    ) -> models.ModifyStrategyResponse:
        """
        修改策略信息
        """
        
        kwargs = {}
        kwargs["action"] = "ModifyStrategy"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ModifyStrategyResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ModifyStrategySequence(
            self,
            request: models.ModifyStrategySequenceRequest,
            opts: Dict = None,
    ) -> models.ModifyStrategySequenceResponse:
        """
        快速排序修改策略优先级
        """
        
        kwargs = {}
        kwargs["action"] = "ModifyStrategySequence"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ModifyStrategySequenceResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ModifyVpcAclRule(
            self,
            request: models.ModifyVpcAclRuleRequest,
            opts: Dict = None,
    ) -> models.ModifyVpcAclRuleResponse:
        """
        修改VPC ACL规则
        """
        
        kwargs = {}
        kwargs["action"] = "ModifyVpcAclRule"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ModifyVpcAclRuleResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ModifyVpcAclRuleSequence(
            self,
            request: models.ModifyVpcAclRuleSequenceRequest,
            opts: Dict = None,
    ) -> models.ModifyVpcAclRuleSequenceResponse:
        """
        调整VPC ACL规则优先级顺序
        """
        
        kwargs = {}
        kwargs["action"] = "ModifyVpcAclRuleSequence"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ModifyVpcAclRuleSequenceResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)