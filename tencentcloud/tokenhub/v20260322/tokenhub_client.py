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
from tencentcloud.tokenhub.v20260322 import models


class TokenhubClient(AbstractClient):
    _apiVersion = '2026-03-22'
    _endpoint = 'tokenhub.tencentcloudapi.com'
    _service = 'tokenhub'


    def CreateApiKey(self, request):
        r"""创建 API 密钥。

        创建一个新的 API 密钥，创建成功后返回 API 密钥 ID。需指定平台类型、绑定方式和初始状态。

        :param request: Request instance for CreateApiKey.
        :type request: :class:`tencentcloud.tokenhub.v20260322.models.CreateApiKeyRequest`
        :rtype: :class:`tencentcloud.tokenhub.v20260322.models.CreateApiKeyResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("CreateApiKey", params, headers=headers)
            response = json.loads(body)
            model = models.CreateApiKeyResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def CreateEndpoint(self, request):
        r"""<p>创建推理服务，并可指定所属企业空间。不传 WorkspaceId 时，推理服务会创建在账号默认空间。</p>

        :param request: Request instance for CreateEndpoint.
        :type request: :class:`tencentcloud.tokenhub.v20260322.models.CreateEndpointRequest`
        :rtype: :class:`tencentcloud.tokenhub.v20260322.models.CreateEndpointResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("CreateEndpoint", params, headers=headers)
            response = json.loads(body)
            model = models.CreateEndpointResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def CreateGlossary(self, request):
        r"""创建术语库。(单个用户默认最多可以创建50个术语库)

        在当前应用下创建一个新的翻译术语库，用于自定义源语言到目标语言的术语映射。创建成功后返回术语库 ID，可通过该 ID 进一步管理术语条目。

        :param request: Request instance for CreateGlossary.
        :type request: :class:`tencentcloud.tokenhub.v20260322.models.CreateGlossaryRequest`
        :rtype: :class:`tencentcloud.tokenhub.v20260322.models.CreateGlossaryResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("CreateGlossary", params, headers=headers)
            response = json.loads(body)
            model = models.CreateGlossaryResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def CreateGlossaryEntries(self, request):
        r"""批量创建术语条目。

        在指定术语库下批量创建术语条目。单次最多创建 100 条。
        单个术语库默认最多总共可以创建10000个术语对

        :param request: Request instance for CreateGlossaryEntries.
        :type request: :class:`tencentcloud.tokenhub.v20260322.models.CreateGlossaryEntriesRequest`
        :rtype: :class:`tencentcloud.tokenhub.v20260322.models.CreateGlossaryEntriesResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("CreateGlossaryEntries", params, headers=headers)
            response = json.loads(body)
            model = models.CreateGlossaryEntriesResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def CreateLogUsageDetailExport(self, request):
        r"""创建 TokenHub / TokenPlan 调用明细的异步导出任务。

        用于将调用明细导出为 CSV 文件，导出内容与 DescribeLogUsageDetail 列表一致（相同的筛选条件），并额外包含 is_postpaid（是否后付费）与 settlement_status（结算状态）两列。

        任务创建成功后返回 ExportId，前端通过 DescribeLogUsageDetailExport 轮询任务状态，状态为 Completed 时返回下载链接（COS 签名地址，1 小时有效）。

        约束说明：
        - 可导出时间跨度上限为主题实际保留期（通过 DescribeLogUsageDetailExport 的 RetentionDays 获知），超出保留期的部分会被自动裁剪，并在响应中通过 Truncated 标记
        - 若请求的时间范围完全早于保留期，返回 InvalidParameter
        - 导出为异步任务，单次数据量较大时耗时为分钟级，请轮询获取结果
        - 结算状态需调用 billing-api 查询，若其不可用则该列留空，不影响导出本身

        :param request: Request instance for CreateLogUsageDetailExport.
        :type request: :class:`tencentcloud.tokenhub.v20260322.models.CreateLogUsageDetailExportRequest`
        :rtype: :class:`tencentcloud.tokenhub.v20260322.models.CreateLogUsageDetailExportResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("CreateLogUsageDetailExport", params, headers=headers)
            response = json.loads(body)
            model = models.CreateLogUsageDetailExportResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def CreateTokenPlanApiKeys(self, request):
        r"""批量创建 TokenPlan APIKey。

        传入名称前缀和数量，自动按 {ApiKeyName}-{序号} 格式生成名称（如 aaa-1, aaa-2）。允许同名。支持部分成功，最多 100 条。

        :param request: Request instance for CreateTokenPlanApiKeys.
        :type request: :class:`tencentcloud.tokenhub.v20260322.models.CreateTokenPlanApiKeysRequest`
        :rtype: :class:`tencentcloud.tokenhub.v20260322.models.CreateTokenPlanApiKeysResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("CreateTokenPlanApiKeys", params, headers=headers)
            response = json.loads(body)
            model = models.CreateTokenPlanApiKeysResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def CreateTokenPlanTeamOrderAndBuy(self, request):
        r"""购买套餐（重新开通过期的套餐续费也通过该接口实现，需要额外传已过期套餐teamId。注：续费成功后套餐包总周期数（TotalCycles）会包含历史周期数，实际套餐包生效周期以生效时间（StartTime）和到期时间（ExpireTime）为准）。

        发起 TokenPlan 套餐下单并完成支付，成功后返回大订单 ID 及关联的子订单、资源信息。

        :param request: Request instance for CreateTokenPlanTeamOrderAndBuy.
        :type request: :class:`tencentcloud.tokenhub.v20260322.models.CreateTokenPlanTeamOrderAndBuyRequest`
        :rtype: :class:`tencentcloud.tokenhub.v20260322.models.CreateTokenPlanTeamOrderAndBuyResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("CreateTokenPlanTeamOrderAndBuy", params, headers=headers)
            response = json.loads(body)
            model = models.CreateTokenPlanTeamOrderAndBuyResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DeleteApiKey(self, request):
        r"""删除指定的 API 密钥，同时清理关联的模型绑定关系。

        :param request: Request instance for DeleteApiKey.
        :type request: :class:`tencentcloud.tokenhub.v20260322.models.DeleteApiKeyRequest`
        :rtype: :class:`tencentcloud.tokenhub.v20260322.models.DeleteApiKeyResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DeleteApiKey", params, headers=headers)
            response = json.loads(body)
            model = models.DeleteApiKeyResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DeleteEndpoint(self, request):
        r"""<p>删除推理服务。 删除指定的推理服务端点，操作不可逆。调用接口后，若通过 DescribeEndpoint 接口查询不到对应的端点，则表示删除成功。</p>

        :param request: Request instance for DeleteEndpoint.
        :type request: :class:`tencentcloud.tokenhub.v20260322.models.DeleteEndpointRequest`
        :rtype: :class:`tencentcloud.tokenhub.v20260322.models.DeleteEndpointResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DeleteEndpoint", params, headers=headers)
            response = json.loads(body)
            model = models.DeleteEndpointResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DeleteGlossary(self, request):
        r"""删除术语库。

        删除指定的术语库及其下所有术语条目。删除操作幂等，对不存在的术语库返回成功。调用接口后，若通过 DescribeGlossaries 接口查询不到对应术语库，则表示删除成功。

        :param request: Request instance for DeleteGlossary.
        :type request: :class:`tencentcloud.tokenhub.v20260322.models.DeleteGlossaryRequest`
        :rtype: :class:`tencentcloud.tokenhub.v20260322.models.DeleteGlossaryResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DeleteGlossary", params, headers=headers)
            response = json.loads(body)
            model = models.DeleteGlossaryResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DeleteGlossaryEntries(self, request):
        r"""批量删除术语条目。

        在指定术语库下批量删除术语条目。单次最多删除 200 条。若术语库不存在或不属于当前应用，返回 ResourceNotFound 错误。

        :param request: Request instance for DeleteGlossaryEntries.
        :type request: :class:`tencentcloud.tokenhub.v20260322.models.DeleteGlossaryEntriesRequest`
        :rtype: :class:`tencentcloud.tokenhub.v20260322.models.DeleteGlossaryEntriesResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DeleteGlossaryEntries", params, headers=headers)
            response = json.loads(body)
            model = models.DeleteGlossaryEntriesResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DeleteTokenPlanApiKey(self, request):
        r"""删除 TokenPlan APIKey。

        同时删除额度中心子额度包并通知网关清除缓存。

        :param request: Request instance for DeleteTokenPlanApiKey.
        :type request: :class:`tencentcloud.tokenhub.v20260322.models.DeleteTokenPlanApiKeyRequest`
        :rtype: :class:`tencentcloud.tokenhub.v20260322.models.DeleteTokenPlanApiKeyResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DeleteTokenPlanApiKey", params, headers=headers)
            response = json.loads(body)
            model = models.DeleteTokenPlanApiKeyResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeApiKey(self, request):
        r"""根据 API 密钥 ID 或密钥值查询 API 密钥详情，返回明文密钥。ApiKeyId 和 ApiKey 至少需传入其一，优先使用 ApiKeyId。

        :param request: Request instance for DescribeApiKey.
        :type request: :class:`tencentcloud.tokenhub.v20260322.models.DescribeApiKeyRequest`
        :rtype: :class:`tencentcloud.tokenhub.v20260322.models.DescribeApiKeyResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeApiKey", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeApiKeyResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeApiKeyList(self, request):
        r"""<p>查询 API 密钥列表。

        查询当前用户的 API 密钥列表，密钥值脱敏展示。支持分页、过滤和排序。</p>

        :param request: Request instance for DescribeApiKeyList.
        :type request: :class:`tencentcloud.tokenhub.v20260322.models.DescribeApiKeyListRequest`
        :rtype: :class:`tencentcloud.tokenhub.v20260322.models.DescribeApiKeyListResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeApiKeyList", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeApiKeyListResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeEndpoint(self, request):
        r"""查询推理服务详情。

        根据推理服务 ID 查询推理服务的详细信息，包括计费信息、免费额度、API 调用地址等。

        :param request: Request instance for DescribeEndpoint.
        :type request: :class:`tencentcloud.tokenhub.v20260322.models.DescribeEndpointRequest`
        :rtype: :class:`tencentcloud.tokenhub.v20260322.models.DescribeEndpointResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeEndpoint", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeEndpointResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeGlossaries(self, request):
        r"""查询术语库列表。

        查询当前应用下的术语库列表。支持分页、过滤和排序。

        :param request: Request instance for DescribeGlossaries.
        :type request: :class:`tencentcloud.tokenhub.v20260322.models.DescribeGlossariesRequest`
        :rtype: :class:`tencentcloud.tokenhub.v20260322.models.DescribeGlossariesResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeGlossaries", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeGlossariesResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeGlossaryEntries(self, request):
        r"""查询术语条目列表。

        查询指定术语库下的术语条目。支持分页。

        :param request: Request instance for DescribeGlossaryEntries.
        :type request: :class:`tencentcloud.tokenhub.v20260322.models.DescribeGlossaryEntriesRequest`
        :rtype: :class:`tencentcloud.tokenhub.v20260322.models.DescribeGlossaryEntriesResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeGlossaryEntries", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeGlossaryEntriesResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeModelCapabilityList(self, request):
        r"""查询模型能力列表。

        支持查询所有能力或指定模型的能力列表，支持分页。

        :param request: Request instance for DescribeModelCapabilityList.
        :type request: :class:`tencentcloud.tokenhub.v20260322.models.DescribeModelCapabilityListRequest`
        :rtype: :class:`tencentcloud.tokenhub.v20260322.models.DescribeModelCapabilityListResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeModelCapabilityList", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeModelCapabilityListResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeModelEndpointList(self, request):
        r"""查询模型接入点列表。

        以模型为基准展示所有在线文本类型模型的接入点概览，支持按状态、计费方式、创建来源等条件筛选，使用 Offset/Limit 分页。支持按 Scope、WorkspaceId 控制查询范围。

        :param request: Request instance for DescribeModelEndpointList.
        :type request: :class:`tencentcloud.tokenhub.v20260322.models.DescribeModelEndpointListRequest`
        :rtype: :class:`tencentcloud.tokenhub.v20260322.models.DescribeModelEndpointListResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeModelEndpointList", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeModelEndpointListResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeModelList(self, request):
        r"""<p>查询模型列表。

        支持按模型 ID、模型名称等条件筛选，支持分页和排序。</p>

        :param request: Request instance for DescribeModelList.
        :type request: :class:`tencentcloud.tokenhub.v20260322.models.DescribeModelListRequest`
        :rtype: :class:`tencentcloud.tokenhub.v20260322.models.DescribeModelListResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeModelList", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeModelListResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeModelQuota(self, request):
        r"""查询指定模型的 TPM 和 QPM 配额上限。

        :param request: Request instance for DescribeModelQuota.
        :type request: :class:`tencentcloud.tokenhub.v20260322.models.DescribeModelQuotaRequest`
        :rtype: :class:`tencentcloud.tokenhub.v20260322.models.DescribeModelQuotaResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeModelQuota", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeModelQuotaResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeTokenPlan(self, request):
        r"""查询 TokenPlan 套餐详情。

        返回套餐基本信息及额度中心主额度包余量。

        :param request: Request instance for DescribeTokenPlan.
        :type request: :class:`tencentcloud.tokenhub.v20260322.models.DescribeTokenPlanRequest`
        :rtype: :class:`tencentcloud.tokenhub.v20260322.models.DescribeTokenPlanResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeTokenPlan", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeTokenPlanResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeTokenPlanApiKey(self, request):
        r"""查询 TokenPlan APIKey 详情。

        返回 APIKey 完整信息（含明文密钥）及子额度包余量。

        :param request: Request instance for DescribeTokenPlanApiKey.
        :type request: :class:`tencentcloud.tokenhub.v20260322.models.DescribeTokenPlanApiKeyRequest`
        :rtype: :class:`tencentcloud.tokenhub.v20260322.models.DescribeTokenPlanApiKeyResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeTokenPlanApiKey", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeTokenPlanApiKeyResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeTokenPlanApiKeyList(self, request):
        r"""查询 TokenPlan APIKey 列表。

        返回指定套餐下的 APIKey 列表，密钥已脱敏。主账号可查看全部，子账号仅可查看自己创建的。

        :param request: Request instance for DescribeTokenPlanApiKeyList.
        :type request: :class:`tencentcloud.tokenhub.v20260322.models.DescribeTokenPlanApiKeyListRequest`
        :rtype: :class:`tencentcloud.tokenhub.v20260322.models.DescribeTokenPlanApiKeyListResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeTokenPlanApiKeyList", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeTokenPlanApiKeyListResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeTokenPlanApiKeySecret(self, request):
        r"""查询 TokenPlan APIKey 密钥（明文）。

        返回指定 APIKey 的明文密钥值，请妥善保管。

        :param request: Request instance for DescribeTokenPlanApiKeySecret.
        :type request: :class:`tencentcloud.tokenhub.v20260322.models.DescribeTokenPlanApiKeySecretRequest`
        :rtype: :class:`tencentcloud.tokenhub.v20260322.models.DescribeTokenPlanApiKeySecretResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeTokenPlanApiKeySecret", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeTokenPlanApiKeySecretResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeTokenPlanApiKeyUsageDetail(self, request):
        r"""查询 TokenPlan APIKey 调用明细。

        从 CLS 日志服务查询套餐下的调用明细，按 team_id 过滤，支持游标分页。

        :param request: Request instance for DescribeTokenPlanApiKeyUsageDetail.
        :type request: :class:`tencentcloud.tokenhub.v20260322.models.DescribeTokenPlanApiKeyUsageDetailRequest`
        :rtype: :class:`tencentcloud.tokenhub.v20260322.models.DescribeTokenPlanApiKeyUsageDetailResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeTokenPlanApiKeyUsageDetail", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeTokenPlanApiKeyUsageDetailResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeTokenPlanList(self, request):
        r"""查询 TokenPlan 套餐列表。

        支持分页、过滤和排序。主账号可查看全部，子账号仅可查看自己创建的。返回结果包含每个套餐关联的额度中心主额度包详情。

        :param request: Request instance for DescribeTokenPlanList.
        :type request: :class:`tencentcloud.tokenhub.v20260322.models.DescribeTokenPlanListRequest`
        :rtype: :class:`tencentcloud.tokenhub.v20260322.models.DescribeTokenPlanListResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeTokenPlanList", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeTokenPlanListResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeTokenPlanPersonalPackage(self, request):
        r"""查询个人版套餐详情。

        查询指定产品类型的个人版 Token Plan 套餐状态、额度及续费信息。

        :param request: Request instance for DescribeTokenPlanPersonalPackage.
        :type request: :class:`tencentcloud.tokenhub.v20260322.models.DescribeTokenPlanPersonalPackageRequest`
        :rtype: :class:`tencentcloud.tokenhub.v20260322.models.DescribeTokenPlanPersonalPackageResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeTokenPlanPersonalPackage", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeTokenPlanPersonalPackageResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeUsageRankList(self, request):
        r"""<p>查询用量排行列表。

        指标族（MetricType）
        - `tokens`（默认）：Token 用量统计。支持 Dimension = apikey / endpoint / model。
          返回指标：TotalToken（总）/ InputTotalToken（输入）/ OutputTotalToken（输出）/ CacheTotalToken（读缓存）。
        - `search`：联网搜索用量统计。支持 Dimension = apikey / endpoint / model。
          返回指标：SearchRequestCount（搜索请求数）/ SearchCount（搜索引擎调用次数）。
        - `apikey_usage`：APIKey 锚定用量统计（某 APIKey 下按模型或接入点展开）。支持 Dimension = endpoint / model。
          返回指标：TotalToken（总 Token）/ InputTotalToken（输入 Token）/ OutputTotalToken（输出 Token）/ CacheTotalToken（读缓存）/ RequestCount（请求次数）/ SuccessCount（成功次数）。

        响应内容
        - MetricType 字段用于切换指标族，响应回显 MetricType 与 MetricKeys。
        - TotalStats：时间窗内全部对象的整段聚合值。
        - PageStats：当前翻页内对象的整段聚合值。
        - TopList：按MetricKeys[0]降序的对象列表，含整段聚合值与逐时间点曲线。</p>

        :param request: Request instance for DescribeUsageRankList.
        :type request: :class:`tencentcloud.tokenhub.v20260322.models.DescribeUsageRankListRequest`
        :rtype: :class:`tencentcloud.tokenhub.v20260322.models.DescribeUsageRankListResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeUsageRankList", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeUsageRankListResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def ModifyApiKeyBindings(self, request):
        r"""更新 API 密钥绑定。

        更新 API 密钥的绑定关系和绑定类型。BindType 为 all 时 Bindings 必须为空，BindType含 custom 时 Bindings 为绑定列表。

        :param request: Request instance for ModifyApiKeyBindings.
        :type request: :class:`tencentcloud.tokenhub.v20260322.models.ModifyApiKeyBindingsRequest`
        :rtype: :class:`tencentcloud.tokenhub.v20260322.models.ModifyApiKeyBindingsResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("ModifyApiKeyBindings", params, headers=headers)
            response = json.loads(body)
            model = models.ModifyApiKeyBindingsResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def ModifyApiKeyInfo(self, request):
        r"""更新 API 密钥信息。

        更新 API 密钥的备注信息、 IP 白名单和 Token 限额（修改限额推荐使用QuotaDesired参数）。所有可选参数不传表示不修改。

        :param request: Request instance for ModifyApiKeyInfo.
        :type request: :class:`tencentcloud.tokenhub.v20260322.models.ModifyApiKeyInfoRequest`
        :rtype: :class:`tencentcloud.tokenhub.v20260322.models.ModifyApiKeyInfoResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("ModifyApiKeyInfo", params, headers=headers)
            response = json.loads(body)
            model = models.ModifyApiKeyInfoResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def ModifyApiKeyStatus(self, request):
        r"""更新 API 密钥的启用或禁用状态。

        :param request: Request instance for ModifyApiKeyStatus.
        :type request: :class:`tencentcloud.tokenhub.v20260322.models.ModifyApiKeyStatusRequest`
        :rtype: :class:`tencentcloud.tokenhub.v20260322.models.ModifyApiKeyStatusResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("ModifyApiKeyStatus", params, headers=headers)
            response = json.loads(body)
            model = models.ModifyApiKeyStatusResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def ModifyEndpoint(self, request):
        r"""<p>修改推理服务。

        修改推理服务的属性，支持修改服务名称、QPM/TPM 限流上限、TPM 包续费设置、智能路由开关和手动重试 TPM 购买。

        注意事项：
        - 不支持通过本接口切换计费类型（ChargeType），计费类型仅可在创建推理服务（CreateEndpoint）时指定。
        - 不支持通过本接口修改 TPM 预付费保障包的 quota（TpmInputLimit/TpmOutputLimit/TimeSpan），这些值仅可在创建推理服务时指定。
        - 当 RetryTPMPurchase 为 true 时，系统会异步重试 TPM 包购买，调用后需轮询推理服务状态确认结果。</p>

        :param request: Request instance for ModifyEndpoint.
        :type request: :class:`tencentcloud.tokenhub.v20260322.models.ModifyEndpointRequest`
        :rtype: :class:`tencentcloud.tokenhub.v20260322.models.ModifyEndpointResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("ModifyEndpoint", params, headers=headers)
            response = json.loads(body)
            model = models.ModifyEndpointResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def ModifyGlossaryEntries(self, request):
        r"""批量修改术语条目。

        在指定术语库下批量修改术语条目。单次最多修改 200 条。

        :param request: Request instance for ModifyGlossaryEntries.
        :type request: :class:`tencentcloud.tokenhub.v20260322.models.ModifyGlossaryEntriesRequest`
        :rtype: :class:`tencentcloud.tokenhub.v20260322.models.ModifyGlossaryEntriesResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("ModifyGlossaryEntries", params, headers=headers)
            response = json.loads(body)
            model = models.ModifyGlossaryEntriesResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def ModifyTokenPlanApiKey(self, request):
        r"""修改 TokenPlan APIKey 配置（网关关注字段）。

        修改后自动通知网关更新缓存并同步额度中心。

        :param request: Request instance for ModifyTokenPlanApiKey.
        :type request: :class:`tencentcloud.tokenhub.v20260322.models.ModifyTokenPlanApiKeyRequest`
        :rtype: :class:`tencentcloud.tokenhub.v20260322.models.ModifyTokenPlanApiKeyResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("ModifyTokenPlanApiKey", params, headers=headers)
            response = json.loads(body)
            model = models.ModifyTokenPlanApiKeyResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def ModifyTokenPlanApiKeySecret(self, request):
        r"""重置 TokenPlan APIKey 密钥。

        重新生成密钥值，密钥版本号递增，旧密钥立即失效。APIKey ID 不变。重置后需通过 DescribeTokenPlanApiKeySecret 查询新密钥。

        :param request: Request instance for ModifyTokenPlanApiKeySecret.
        :type request: :class:`tencentcloud.tokenhub.v20260322.models.ModifyTokenPlanApiKeySecretRequest`
        :rtype: :class:`tencentcloud.tokenhub.v20260322.models.ModifyTokenPlanApiKeySecretResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("ModifyTokenPlanApiKeySecret", params, headers=headers)
            response = json.loads(body)
            model = models.ModifyTokenPlanApiKeySecretResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def RenewTokenPlanTeamOrder(self, request):
        r"""续费套餐。

        对已有的 TokenPlan 套餐发起续费下单并完成支付，成功后返回大订单 ID 及关联的子订单、资源信息。

        :param request: Request instance for RenewTokenPlanTeamOrder.
        :type request: :class:`tencentcloud.tokenhub.v20260322.models.RenewTokenPlanTeamOrderRequest`
        :rtype: :class:`tencentcloud.tokenhub.v20260322.models.RenewTokenPlanTeamOrderResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("RenewTokenPlanTeamOrder", params, headers=headers)
            response = json.loads(body)
            model = models.RenewTokenPlanTeamOrderResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def UpgradeTokenPlanTeamOrder(self, request):
        r"""升配套餐。

        对已有的 TokenPlan 套餐发起升配下单并完成支付，扩容积分或 Token 额度，成功后返回大订单 ID 及关联的子订单、资源信息。新额度必须大于当前额度。

        :param request: Request instance for UpgradeTokenPlanTeamOrder.
        :type request: :class:`tencentcloud.tokenhub.v20260322.models.UpgradeTokenPlanTeamOrderRequest`
        :rtype: :class:`tencentcloud.tokenhub.v20260322.models.UpgradeTokenPlanTeamOrderResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("UpgradeTokenPlanTeamOrder", params, headers=headers)
            response = json.loads(body)
            model = models.UpgradeTokenPlanTeamOrderResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))