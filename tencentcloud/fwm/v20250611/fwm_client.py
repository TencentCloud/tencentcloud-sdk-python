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
from tencentcloud.fwm.v20250611 import models


class FwmClient(AbstractClient):
    _apiVersion = '2025-06-11'
    _endpoint = 'fwm.tencentcloudapi.com'
    _service = 'fwm'


    def CancelIgnorePolicyRisk(self, request):
        r"""取消忽略策略风险

        :param request: Request instance for CancelIgnorePolicyRisk.
        :type request: :class:`tencentcloud.fwm.v20250611.models.CancelIgnorePolicyRiskRequest`
        :rtype: :class:`tencentcloud.fwm.v20250611.models.CancelIgnorePolicyRiskResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("CancelIgnorePolicyRisk", params, headers=headers)
            response = json.loads(body)
            model = models.CancelIgnorePolicyRiskResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def CreateAccountGroup(self, request):
        r"""创建账户组

        :param request: Request instance for CreateAccountGroup.
        :type request: :class:`tencentcloud.fwm.v20250611.models.CreateAccountGroupRequest`
        :rtype: :class:`tencentcloud.fwm.v20250611.models.CreateAccountGroupResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("CreateAccountGroup", params, headers=headers)
            response = json.loads(body)
            model = models.CreateAccountGroupResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def CreateAclTemplate(self, request):
        r"""创建一条共享地址模板。集团场景下由管理员创建，成功后模板持有于 admin_appid；创建时会同步在所有已开通 CFW 能力的成员账号(CfwCapable=1)上创建 CFW 副本用于规则引用；任一成员副本创建失败将回滚整个创建流程。类型受 Scope 约束：企业安全组(Scope=2)不支持域名模板(TmplType=5)。返回新模板 ID(fwmipt-/fwmdnt-/fwmpt- 前缀)。

        :param request: Request instance for CreateAclTemplate.
        :type request: :class:`tencentcloud.fwm.v20250611.models.CreateAclTemplateRequest`
        :rtype: :class:`tencentcloud.fwm.v20250611.models.CreateAclTemplateResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("CreateAclTemplate", params, headers=headers)
            response = json.loads(body)
            model = models.CreateAclTemplateResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def CreateAnalyzePolicyTask(self, request):
        r"""创建策略风险分析任务

        :param request: Request instance for CreateAnalyzePolicyTask.
        :type request: :class:`tencentcloud.fwm.v20250611.models.CreateAnalyzePolicyTaskRequest`
        :rtype: :class:`tencentcloud.fwm.v20250611.models.CreateAnalyzePolicyTaskResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("CreateAnalyzePolicyTask", params, headers=headers)
            response = json.loads(body)
            model = models.CreateAnalyzePolicyTaskResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def CreateEdgeAclRule(self, request):
        r"""向已有的互联网边界ACL规则组中添加规则。需要先创建规则组，然后通过此接口添加规则。

        :param request: Request instance for CreateEdgeAclRule.
        :type request: :class:`tencentcloud.fwm.v20250611.models.CreateEdgeAclRuleRequest`
        :rtype: :class:`tencentcloud.fwm.v20250611.models.CreateEdgeAclRuleResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("CreateEdgeAclRule", params, headers=headers)
            response = json.loads(body)
            model = models.CreateEdgeAclRuleResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def CreateEdgeAclRuleGroup(self, request):
        r"""创建互联网边界ACL规则组，支持同时创建多条规则。Product 必须为 cfw_edge_acl。规则支持 IP、域名、参数模板、实例、标签等多种源/目标类型。

        :param request: Request instance for CreateEdgeAclRuleGroup.
        :type request: :class:`tencentcloud.fwm.v20250611.models.CreateEdgeAclRuleGroupRequest`
        :rtype: :class:`tencentcloud.fwm.v20250611.models.CreateEdgeAclRuleGroupResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("CreateEdgeAclRuleGroup", params, headers=headers)
            response = json.loads(body)
            model = models.CreateEdgeAclRuleGroupResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def CreateNatAclRule(self, request):
        r"""在已有规则组中添加NAT ACL规则

        :param request: Request instance for CreateNatAclRule.
        :type request: :class:`tencentcloud.fwm.v20250611.models.CreateNatAclRuleRequest`
        :rtype: :class:`tencentcloud.fwm.v20250611.models.CreateNatAclRuleResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("CreateNatAclRule", params, headers=headers)
            response = json.loads(body)
            model = models.CreateNatAclRuleResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def CreateNatAclRuleGroup(self, request):
        r"""创建NAT ACL规则组（NAT边界防火墙规则组管理）

        :param request: Request instance for CreateNatAclRuleGroup.
        :type request: :class:`tencentcloud.fwm.v20250611.models.CreateNatAclRuleGroupRequest`
        :rtype: :class:`tencentcloud.fwm.v20250611.models.CreateNatAclRuleGroupResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("CreateNatAclRuleGroup", params, headers=headers)
            response = json.loads(body)
            model = models.CreateNatAclRuleGroupResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def CreateRuleGroup(self, request):
        r"""创建一个不含规则的规则组，归属产品由 Product 指定。规则组是四类防火墙产品共用的资源，落库于 fwm_rule_group 并以 product 字段区分归属；规则需另行通过 CreateSecurityGroupRule / CreateVpcAclRule / CreateNatAclRule / CreateEdgeAclRule 追加。规则组的查询/修改/删除已由 DescribeRuleGroup / DescribeRuleGroups / ModifyRuleGroup / DeleteRuleGroup 统一承载，本接口补齐创建侧，供 Terraform 等需要「建组」与「建规则」分离的资源模型使用。返回新规则组 ID（fwmrg- 前缀），初始 RuleCount 为 0。注意：创建空规则组同样计入规则组配额，且三墙（VPC/NAT/Edge）受预付费写门禁约束，企业安全组不受该门禁约束。

        :param request: Request instance for CreateRuleGroup.
        :type request: :class:`tencentcloud.fwm.v20250611.models.CreateRuleGroupRequest`
        :rtype: :class:`tencentcloud.fwm.v20250611.models.CreateRuleGroupResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("CreateRuleGroup", params, headers=headers)
            response = json.loads(body)
            model = models.CreateRuleGroupResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def CreateSecurityGroupRule(self, request):
        r"""规则组编辑时添加规则（规则组管理）

        :param request: Request instance for CreateSecurityGroupRule.
        :type request: :class:`tencentcloud.fwm.v20250611.models.CreateSecurityGroupRuleRequest`
        :rtype: :class:`tencentcloud.fwm.v20250611.models.CreateSecurityGroupRuleResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("CreateSecurityGroupRule", params, headers=headers)
            response = json.loads(body)
            model = models.CreateSecurityGroupRuleResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def CreateSecurityGroupRuleGroup(self, request):
        r"""创建规则组（规则组管理）

        :param request: Request instance for CreateSecurityGroupRuleGroup.
        :type request: :class:`tencentcloud.fwm.v20250611.models.CreateSecurityGroupRuleGroupRequest`
        :rtype: :class:`tencentcloud.fwm.v20250611.models.CreateSecurityGroupRuleGroupResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("CreateSecurityGroupRuleGroup", params, headers=headers)
            response = json.loads(body)
            model = models.CreateSecurityGroupRuleGroupResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def CreateStrategy(self, request):
        r"""创建策略

        :param request: Request instance for CreateStrategy.
        :type request: :class:`tencentcloud.fwm.v20250611.models.CreateStrategyRequest`
        :rtype: :class:`tencentcloud.fwm.v20250611.models.CreateStrategyResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("CreateStrategy", params, headers=headers)
            response = json.loads(body)
            model = models.CreateStrategyResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def CreateVpcAclRule(self, request):
        r"""在已有规则组中添加VPC ACL规则

        :param request: Request instance for CreateVpcAclRule.
        :type request: :class:`tencentcloud.fwm.v20250611.models.CreateVpcAclRuleRequest`
        :rtype: :class:`tencentcloud.fwm.v20250611.models.CreateVpcAclRuleResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("CreateVpcAclRule", params, headers=headers)
            response = json.loads(body)
            model = models.CreateVpcAclRuleResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def CreateVpcAclRuleGroup(self, request):
        r"""创建VPC ACL规则组（VPC间防火墙规则组管理）

        :param request: Request instance for CreateVpcAclRuleGroup.
        :type request: :class:`tencentcloud.fwm.v20250611.models.CreateVpcAclRuleGroupRequest`
        :rtype: :class:`tencentcloud.fwm.v20250611.models.CreateVpcAclRuleGroupResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("CreateVpcAclRuleGroup", params, headers=headers)
            response = json.loads(body)
            model = models.CreateVpcAclRuleGroupResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DeleteAccountGroup(self, request):
        r"""删除账户组，账户组下有成员时不可删除

        :param request: Request instance for DeleteAccountGroup.
        :type request: :class:`tencentcloud.fwm.v20250611.models.DeleteAccountGroupRequest`
        :rtype: :class:`tencentcloud.fwm.v20250611.models.DeleteAccountGroupResponse`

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


    def DeleteAclTemplate(self, request):
        r"""删除一条共享地址模板。删除前会校验规则引用：若还有 ACL 规则或安全组规则引用该模板则拒绝删除，需先解除引用。删除成功后会同步清理所有成员账号侧的副本(边界防火墙场景直接删 CFW 副本；企业安全组场景标记关联策略 rule_status=3 待用户下发时同步)。

        :param request: Request instance for DeleteAclTemplate.
        :type request: :class:`tencentcloud.fwm.v20250611.models.DeleteAclTemplateRequest`
        :rtype: :class:`tencentcloud.fwm.v20250611.models.DeleteAclTemplateResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DeleteAclTemplate", params, headers=headers)
            response = json.loads(body)
            model = models.DeleteAclTemplateResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DeleteEdgeAclRule(self, request):
        r"""批量删除互联网边界ACL规则。支持一次删除多条规则。

        :param request: Request instance for DeleteEdgeAclRule.
        :type request: :class:`tencentcloud.fwm.v20250611.models.DeleteEdgeAclRuleRequest`
        :rtype: :class:`tencentcloud.fwm.v20250611.models.DeleteEdgeAclRuleResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DeleteEdgeAclRule", params, headers=headers)
            response = json.loads(body)
            model = models.DeleteEdgeAclRuleResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DeleteNatAclRule(self, request):
        r"""删除NAT ACL规则

        :param request: Request instance for DeleteNatAclRule.
        :type request: :class:`tencentcloud.fwm.v20250611.models.DeleteNatAclRuleRequest`
        :rtype: :class:`tencentcloud.fwm.v20250611.models.DeleteNatAclRuleResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DeleteNatAclRule", params, headers=headers)
            response = json.loads(body)
            model = models.DeleteNatAclRuleResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DeleteRuleGroup(self, request):
        r"""删除规则组

        :param request: Request instance for DeleteRuleGroup.
        :type request: :class:`tencentcloud.fwm.v20250611.models.DeleteRuleGroupRequest`
        :rtype: :class:`tencentcloud.fwm.v20250611.models.DeleteRuleGroupResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DeleteRuleGroup", params, headers=headers)
            response = json.loads(body)
            model = models.DeleteRuleGroupResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DeleteSecurityGroupRule(self, request):
        r"""删除规则（规则组管理）

        :param request: Request instance for DeleteSecurityGroupRule.
        :type request: :class:`tencentcloud.fwm.v20250611.models.DeleteSecurityGroupRuleRequest`
        :rtype: :class:`tencentcloud.fwm.v20250611.models.DeleteSecurityGroupRuleResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DeleteSecurityGroupRule", params, headers=headers)
            response = json.loads(body)
            model = models.DeleteSecurityGroupRuleResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DeleteStrategy(self, request):
        r"""删除策略

        :param request: Request instance for DeleteStrategy.
        :type request: :class:`tencentcloud.fwm.v20250611.models.DeleteStrategyRequest`
        :rtype: :class:`tencentcloud.fwm.v20250611.models.DeleteStrategyResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DeleteStrategy", params, headers=headers)
            response = json.loads(body)
            model = models.DeleteStrategyResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DeleteVpcAclRule(self, request):
        r"""删除VPC ACL规则

        :param request: Request instance for DeleteVpcAclRule.
        :type request: :class:`tencentcloud.fwm.v20250611.models.DeleteVpcAclRuleRequest`
        :rtype: :class:`tencentcloud.fwm.v20250611.models.DeleteVpcAclRuleResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DeleteVpcAclRule", params, headers=headers)
            response = json.loads(body)
            model = models.DeleteVpcAclRuleResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeAccountGroups(self, request):
        r"""获取账户组列表，支持分页和关键词搜索

        :param request: Request instance for DescribeAccountGroups.
        :type request: :class:`tencentcloud.fwm.v20250611.models.DescribeAccountGroupsRequest`
        :rtype: :class:`tencentcloud.fwm.v20250611.models.DescribeAccountGroupsResponse`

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


    def DescribeAclPriorityConfig(self, request):
        r"""查询当前账号的规则优先级生成方式。该配置为全账号级，同时作用于互联网边界、NAT 边界、VPC 边界与企业安全组四类规则组。从未配置过的账号返回默认值 auto，此时不落库；只有调用修改接口才会真正写入配置。

        :param request: Request instance for DescribeAclPriorityConfig.
        :type request: :class:`tencentcloud.fwm.v20250611.models.DescribeAclPriorityConfigRequest`
        :rtype: :class:`tencentcloud.fwm.v20250611.models.DescribeAclPriorityConfigResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeAclPriorityConfig", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeAclPriorityConfigResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeAclTemplates(self, request):
        r"""分页查询共享地址模板列表，支持按可使用范围 Scope、模板类型 TmplType、名称/ID 关键字过滤。返回列表元素包含条目数与引用统计。

        :param request: Request instance for DescribeAclTemplates.
        :type request: :class:`tencentcloud.fwm.v20250611.models.DescribeAclTemplatesRequest`
        :rtype: :class:`tencentcloud.fwm.v20250611.models.DescribeAclTemplatesResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeAclTemplates", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeAclTemplatesResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeEdgeAclRules(self, request):
        r"""查询指定规则组下的互联网边界ACL规则列表。支持分页和多种过滤条件。

        :param request: Request instance for DescribeEdgeAclRules.
        :type request: :class:`tencentcloud.fwm.v20250611.models.DescribeEdgeAclRulesRequest`
        :rtype: :class:`tencentcloud.fwm.v20250611.models.DescribeEdgeAclRulesResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeEdgeAclRules", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeEdgeAclRulesResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeNatAclRules(self, request):
        r"""查询NAT ACL规则列表

        :param request: Request instance for DescribeNatAclRules.
        :type request: :class:`tencentcloud.fwm.v20250611.models.DescribeNatAclRulesRequest`
        :rtype: :class:`tencentcloud.fwm.v20250611.models.DescribeNatAclRulesResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeNatAclRules", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeNatAclRulesResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeOrganMembers(self, request):
        r"""查询集团下所有纳管成员账号列表，支持分页、排序和多条件筛选，仅管理员可调用

        :param request: Request instance for DescribeOrganMembers.
        :type request: :class:`tencentcloud.fwm.v20250611.models.DescribeOrganMembersRequest`
        :rtype: :class:`tencentcloud.fwm.v20250611.models.DescribeOrganMembersResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeOrganMembers", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeOrganMembersResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeOrganSummary(self, request):
        r"""获取集团概览信息，包括集团名称、管理员信息、成员数量等

        :param request: Request instance for DescribeOrganSummary.
        :type request: :class:`tencentcloud.fwm.v20250611.models.DescribeOrganSummaryRequest`
        :rtype: :class:`tencentcloud.fwm.v20250611.models.DescribeOrganSummaryResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeOrganSummary", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeOrganSummaryResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribePolicyRiskAccountProductStats(self, request):
        r"""查询账号+产品维度风险统计，按账号分组返回各产品的体检策略数、待整改风险数、整改率、最近体检时间等信息，支持按账号名称/ID搜索以及仅看待整改、仅超时未体检筛选

        :param request: Request instance for DescribePolicyRiskAccountProductStats.
        :type request: :class:`tencentcloud.fwm.v20250611.models.DescribePolicyRiskAccountProductStatsRequest`
        :rtype: :class:`tencentcloud.fwm.v20250611.models.DescribePolicyRiskAccountProductStatsResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribePolicyRiskAccountProductStats", params, headers=headers)
            response = json.loads(body)
            model = models.DescribePolicyRiskAccountProductStatsResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeRiskAnalysisDetails(self, request):
        r"""获取实时分析风险详情

        :param request: Request instance for DescribeRiskAnalysisDetails.
        :type request: :class:`tencentcloud.fwm.v20250611.models.DescribeRiskAnalysisDetailsRequest`
        :rtype: :class:`tencentcloud.fwm.v20250611.models.DescribeRiskAnalysisDetailsResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeRiskAnalysisDetails", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeRiskAnalysisDetailsResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeRiskCategoryStats(self, request):
        r"""查询策略体检风险分类统计数据,包含各类风险的规则数量、处置状态、整改率等信息

        :param request: Request instance for DescribeRiskCategoryStats.
        :type request: :class:`tencentcloud.fwm.v20250611.models.DescribeRiskCategoryStatsRequest`
        :rtype: :class:`tencentcloud.fwm.v20250611.models.DescribeRiskCategoryStatsResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeRiskCategoryStats", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeRiskCategoryStatsResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeRiskList(self, request):
        r"""查询用户所有规则的策略问题

        :param request: Request instance for DescribeRiskList.
        :type request: :class:`tencentcloud.fwm.v20250611.models.DescribeRiskListRequest`
        :rtype: :class:`tencentcloud.fwm.v20250611.models.DescribeRiskListResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeRiskList", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeRiskListResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeRuleGroups(self, request):
        r"""查询规则组列表

        :param request: Request instance for DescribeRuleGroups.
        :type request: :class:`tencentcloud.fwm.v20250611.models.DescribeRuleGroupsRequest`
        :rtype: :class:`tencentcloud.fwm.v20250611.models.DescribeRuleGroupsResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeRuleGroups", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeRuleGroupsResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeSecurityGroupRule(self, request):
        r"""查询规则详情（规则组管理）

        :param request: Request instance for DescribeSecurityGroupRule.
        :type request: :class:`tencentcloud.fwm.v20250611.models.DescribeSecurityGroupRuleRequest`
        :rtype: :class:`tencentcloud.fwm.v20250611.models.DescribeSecurityGroupRuleResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeSecurityGroupRule", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeSecurityGroupRuleResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeSecurityGroupRules(self, request):
        r"""查询规则组中规则列表接口

        :param request: Request instance for DescribeSecurityGroupRules.
        :type request: :class:`tencentcloud.fwm.v20250611.models.DescribeSecurityGroupRulesRequest`
        :rtype: :class:`tencentcloud.fwm.v20250611.models.DescribeSecurityGroupRulesResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeSecurityGroupRules", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeSecurityGroupRulesResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeStrategies(self, request):
        r"""查询策略列表

        :param request: Request instance for DescribeStrategies.
        :type request: :class:`tencentcloud.fwm.v20250611.models.DescribeStrategiesRequest`
        :rtype: :class:`tencentcloud.fwm.v20250611.models.DescribeStrategiesResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeStrategies", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeStrategiesResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeStrategy(self, request):
        r"""查询策略详情

        :param request: Request instance for DescribeStrategy.
        :type request: :class:`tencentcloud.fwm.v20250611.models.DescribeStrategyRequest`
        :rtype: :class:`tencentcloud.fwm.v20250611.models.DescribeStrategyResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeStrategy", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeStrategyResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeStrategyAccounts(self, request):
        r"""查看防火墙管理规则下发账号列表

        :param request: Request instance for DescribeStrategyAccounts.
        :type request: :class:`tencentcloud.fwm.v20250611.models.DescribeStrategyAccountsRequest`
        :rtype: :class:`tencentcloud.fwm.v20250611.models.DescribeStrategyAccountsResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeStrategyAccounts", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeStrategyAccountsResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeStrategyDispatchStatus(self, request):
        r"""查询策略下发状态

        :param request: Request instance for DescribeStrategyDispatchStatus.
        :type request: :class:`tencentcloud.fwm.v20250611.models.DescribeStrategyDispatchStatusRequest`
        :rtype: :class:`tencentcloud.fwm.v20250611.models.DescribeStrategyDispatchStatusResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeStrategyDispatchStatus", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeStrategyDispatchStatusResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeVpcAclRules(self, request):
        r"""查询VPC ACL规则列表

        :param request: Request instance for DescribeVpcAclRules.
        :type request: :class:`tencentcloud.fwm.v20250611.models.DescribeVpcAclRulesRequest`
        :rtype: :class:`tencentcloud.fwm.v20250611.models.DescribeVpcAclRulesResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeVpcAclRules", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeVpcAclRulesResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DispatchStrategy(self, request):
        r"""下发策略

        :param request: Request instance for DispatchStrategy.
        :type request: :class:`tencentcloud.fwm.v20250611.models.DispatchStrategyRequest`
        :rtype: :class:`tencentcloud.fwm.v20250611.models.DispatchStrategyResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DispatchStrategy", params, headers=headers)
            response = json.loads(body)
            model = models.DispatchStrategyResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def IgnorePolicyRisk(self, request):
        r"""忽略策略问题

        :param request: Request instance for IgnorePolicyRisk.
        :type request: :class:`tencentcloud.fwm.v20250611.models.IgnorePolicyRiskRequest`
        :rtype: :class:`tencentcloud.fwm.v20250611.models.IgnorePolicyRiskResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("IgnorePolicyRisk", params, headers=headers)
            response = json.loads(body)
            model = models.IgnorePolicyRiskResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def ModifyAccountGroup(self, request):
        r"""修改账户组名称

        :param request: Request instance for ModifyAccountGroup.
        :type request: :class:`tencentcloud.fwm.v20250611.models.ModifyAccountGroupRequest`
        :rtype: :class:`tencentcloud.fwm.v20250611.models.ModifyAccountGroupResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("ModifyAccountGroup", params, headers=headers)
            response = json.loads(body)
            model = models.ModifyAccountGroupResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def ModifyAclPriorityConfig(self, request):
        r"""修改当前账号的规则优先级生成方式。该配置为全账号级，同时作用于互联网边界、NAT 边界、VPC 边界与企业安全组四类规则组。切换为 auto 时，若存量序号不连续，系统会异步把全部规则组的序号重排为 1..N（顺序不变、数字改变），重排期间禁止修改规则；切换为 manual 不改写任何存量数据。仅集团管理员与委派管理员可调用。

        :param request: Request instance for ModifyAclPriorityConfig.
        :type request: :class:`tencentcloud.fwm.v20250611.models.ModifyAclPriorityConfigRequest`
        :rtype: :class:`tencentcloud.fwm.v20250611.models.ModifyAclPriorityConfigResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("ModifyAclPriorityConfig", params, headers=headers)
            response = json.loads(body)
            model = models.ModifyAclPriorityConfigResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def ModifyAclTemplate(self, request):
        r"""修改一条共享地址模板的名称、描述、内容等。内容变更会同步刷新所有已下发的成员账号副本(边界防火墙场景通过 CFW 内部接口 ModifyAddressTemplate；企业安全组场景标记关联策略 rule_status=3 待用户下发时同步)。修改不允许变更 TmplType 和 Scope。

        :param request: Request instance for ModifyAclTemplate.
        :type request: :class:`tencentcloud.fwm.v20250611.models.ModifyAclTemplateRequest`
        :rtype: :class:`tencentcloud.fwm.v20250611.models.ModifyAclTemplateResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("ModifyAclTemplate", params, headers=headers)
            response = json.loads(body)
            model = models.ModifyAclTemplateResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def ModifyCfwManaged(self, request):
        r"""设置成员账号的云防火墙纳管状态

        :param request: Request instance for ModifyCfwManaged.
        :type request: :class:`tencentcloud.fwm.v20250611.models.ModifyCfwManagedRequest`
        :rtype: :class:`tencentcloud.fwm.v20250611.models.ModifyCfwManagedResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("ModifyCfwManaged", params, headers=headers)
            response = json.loads(body)
            model = models.ModifyCfwManagedResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def ModifyCfwShareRole(self, request):
        r"""设置集团成员的云防火墙共享角色（sharer/user/none）。共享者全集团唯一；共享者→使用者禁止直接变更，需先将角色改为 none；设为使用者时必须指定共享者 SharerAppId。仅管理员可操作。

        :param request: Request instance for ModifyCfwShareRole.
        :type request: :class:`tencentcloud.fwm.v20250611.models.ModifyCfwShareRoleRequest`
        :rtype: :class:`tencentcloud.fwm.v20250611.models.ModifyCfwShareRoleResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("ModifyCfwShareRole", params, headers=headers)
            response = json.loads(body)
            model = models.ModifyCfwShareRoleResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def ModifyEdgeAclRule(self, request):
        r"""修改互联网边界ACL规则。Rule 参数中必须包含 RuleId 用于指定要修改的规则。

        :param request: Request instance for ModifyEdgeAclRule.
        :type request: :class:`tencentcloud.fwm.v20250611.models.ModifyEdgeAclRuleRequest`
        :rtype: :class:`tencentcloud.fwm.v20250611.models.ModifyEdgeAclRuleResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("ModifyEdgeAclRule", params, headers=headers)
            response = json.loads(body)
            model = models.ModifyEdgeAclRuleResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def ModifyEdgeAclRuleSequence(self, request):
        r"""批量调整互联网边界ACL规则的执行顺序。Sequences 参数必须包含所有受影响的规则序号映射关系。

        :param request: Request instance for ModifyEdgeAclRuleSequence.
        :type request: :class:`tencentcloud.fwm.v20250611.models.ModifyEdgeAclRuleSequenceRequest`
        :rtype: :class:`tencentcloud.fwm.v20250611.models.ModifyEdgeAclRuleSequenceResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("ModifyEdgeAclRuleSequence", params, headers=headers)
            response = json.loads(body)
            model = models.ModifyEdgeAclRuleSequenceResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def ModifyMemberGroup(self, request):
        r"""设置成员所属账户组，GroupId为空字符串表示移出账户组

        :param request: Request instance for ModifyMemberGroup.
        :type request: :class:`tencentcloud.fwm.v20250611.models.ModifyMemberGroupRequest`
        :rtype: :class:`tencentcloud.fwm.v20250611.models.ModifyMemberGroupResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("ModifyMemberGroup", params, headers=headers)
            response = json.loads(body)
            model = models.ModifyMemberGroupResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def ModifyNatAclRule(self, request):
        r"""修改NAT ACL规则

        :param request: Request instance for ModifyNatAclRule.
        :type request: :class:`tencentcloud.fwm.v20250611.models.ModifyNatAclRuleRequest`
        :rtype: :class:`tencentcloud.fwm.v20250611.models.ModifyNatAclRuleResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("ModifyNatAclRule", params, headers=headers)
            response = json.loads(body)
            model = models.ModifyNatAclRuleResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def ModifyNatAclRuleSequence(self, request):
        r"""调整NAT ACL规则优先级顺序

        :param request: Request instance for ModifyNatAclRuleSequence.
        :type request: :class:`tencentcloud.fwm.v20250611.models.ModifyNatAclRuleSequenceRequest`
        :rtype: :class:`tencentcloud.fwm.v20250611.models.ModifyNatAclRuleSequenceResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("ModifyNatAclRuleSequence", params, headers=headers)
            response = json.loads(body)
            model = models.ModifyNatAclRuleSequenceResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def ModifyRuleGroup(self, request):
        r"""修改规则组信息（规则组管理）

        :param request: Request instance for ModifyRuleGroup.
        :type request: :class:`tencentcloud.fwm.v20250611.models.ModifyRuleGroupRequest`
        :rtype: :class:`tencentcloud.fwm.v20250611.models.ModifyRuleGroupResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("ModifyRuleGroup", params, headers=headers)
            response = json.loads(body)
            model = models.ModifyRuleGroupResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def ModifySecurityGroupRule(self, request):
        r"""修改规则（规则组管理）

        :param request: Request instance for ModifySecurityGroupRule.
        :type request: :class:`tencentcloud.fwm.v20250611.models.ModifySecurityGroupRuleRequest`
        :rtype: :class:`tencentcloud.fwm.v20250611.models.ModifySecurityGroupRuleResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("ModifySecurityGroupRule", params, headers=headers)
            response = json.loads(body)
            model = models.ModifySecurityGroupRuleResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def ModifySecurityGroupRuleSequence(self, request):
        r"""快速排序修改优先级

        :param request: Request instance for ModifySecurityGroupRuleSequence.
        :type request: :class:`tencentcloud.fwm.v20250611.models.ModifySecurityGroupRuleSequenceRequest`
        :rtype: :class:`tencentcloud.fwm.v20250611.models.ModifySecurityGroupRuleSequenceResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("ModifySecurityGroupRuleSequence", params, headers=headers)
            response = json.loads(body)
            model = models.ModifySecurityGroupRuleSequenceResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def ModifyStrategy(self, request):
        r"""修改策略信息

        :param request: Request instance for ModifyStrategy.
        :type request: :class:`tencentcloud.fwm.v20250611.models.ModifyStrategyRequest`
        :rtype: :class:`tencentcloud.fwm.v20250611.models.ModifyStrategyResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("ModifyStrategy", params, headers=headers)
            response = json.loads(body)
            model = models.ModifyStrategyResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def ModifyStrategySequence(self, request):
        r"""快速排序修改策略优先级

        :param request: Request instance for ModifyStrategySequence.
        :type request: :class:`tencentcloud.fwm.v20250611.models.ModifyStrategySequenceRequest`
        :rtype: :class:`tencentcloud.fwm.v20250611.models.ModifyStrategySequenceResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("ModifyStrategySequence", params, headers=headers)
            response = json.loads(body)
            model = models.ModifyStrategySequenceResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def ModifyVpcAclRule(self, request):
        r"""修改VPC ACL规则

        :param request: Request instance for ModifyVpcAclRule.
        :type request: :class:`tencentcloud.fwm.v20250611.models.ModifyVpcAclRuleRequest`
        :rtype: :class:`tencentcloud.fwm.v20250611.models.ModifyVpcAclRuleResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("ModifyVpcAclRule", params, headers=headers)
            response = json.loads(body)
            model = models.ModifyVpcAclRuleResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def ModifyVpcAclRuleSequence(self, request):
        r"""调整VPC ACL规则优先级顺序

        :param request: Request instance for ModifyVpcAclRuleSequence.
        :type request: :class:`tencentcloud.fwm.v20250611.models.ModifyVpcAclRuleSequenceRequest`
        :rtype: :class:`tencentcloud.fwm.v20250611.models.ModifyVpcAclRuleSequenceResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("ModifyVpcAclRuleSequence", params, headers=headers)
            response = json.loads(body)
            model = models.ModifyVpcAclRuleSequenceResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))