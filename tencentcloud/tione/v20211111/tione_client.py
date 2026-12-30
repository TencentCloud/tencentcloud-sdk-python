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
from tencentcloud.tione.v20211111 import models


class TioneClient(AbstractClient):
    _apiVersion = '2021-11-11'
    _endpoint = 'tione.tencentcloudapi.com'
    _service = 'tione'


    def ChatCompletion(self, request):
        r"""该接口支持与自行部署的大模型的聊天。

        使用该接口调用时需要携带腾讯云的密钥信息用于身份信息鉴权，建议通过腾讯云的云 API SDK调用，具体可以参考
        https://cloud.tencent.com/document/product/1278/85305

        :param request: Request instance for ChatCompletion.
        :type request: :class:`tencentcloud.tione.v20211111.models.ChatCompletionRequest`
        :rtype: :class:`tencentcloud.tione.v20211111.models.ChatCompletionResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("ChatCompletion", params, headers=headers)
            response = json.loads(body)
            model = models.ChatCompletionResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def CreateAggregatedMetricConfig(self, request):
        r"""创建聚合指标配置

        :param request: Request instance for CreateAggregatedMetricConfig.
        :type request: :class:`tencentcloud.tione.v20211111.models.CreateAggregatedMetricConfigRequest`
        :rtype: :class:`tencentcloud.tione.v20211111.models.CreateAggregatedMetricConfigResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("CreateAggregatedMetricConfig", params, headers=headers)
            response = json.loads(body)
            model = models.CreateAggregatedMetricConfigResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def CreateBaseline(self, request):
        r"""创建基线标准

        :param request: Request instance for CreateBaseline.
        :type request: :class:`tencentcloud.tione.v20211111.models.CreateBaselineRequest`
        :rtype: :class:`tencentcloud.tione.v20211111.models.CreateBaselineResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("CreateBaseline", params, headers=headers)
            response = json.loads(body)
            model = models.CreateBaselineResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def CreateBillingInstanceSemiCheckTask(self, request):
        r"""创建纳管预检查任务

        :param request: Request instance for CreateBillingInstanceSemiCheckTask.
        :type request: :class:`tencentcloud.tione.v20211111.models.CreateBillingInstanceSemiCheckTaskRequest`
        :rtype: :class:`tencentcloud.tione.v20211111.models.CreateBillingInstanceSemiCheckTaskResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("CreateBillingInstanceSemiCheckTask", params, headers=headers)
            response = json.loads(body)
            model = models.CreateBillingInstanceSemiCheckTaskResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def CreateBillingPostpaidSWInstances(self, request):
        r"""创建按量计费的资源组纳管节点

        :param request: Request instance for CreateBillingPostpaidSWInstances.
        :type request: :class:`tencentcloud.tione.v20211111.models.CreateBillingPostpaidSWInstancesRequest`
        :rtype: :class:`tencentcloud.tione.v20211111.models.CreateBillingPostpaidSWInstancesResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("CreateBillingPostpaidSWInstances", params, headers=headers)
            response = json.loads(body)
            model = models.CreateBillingPostpaidSWInstancesResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def CreateBillingResourceGroup(self, request):
        r"""创建资源组

        :param request: Request instance for CreateBillingResourceGroup.
        :type request: :class:`tencentcloud.tione.v20211111.models.CreateBillingResourceGroupRequest`
        :rtype: :class:`tencentcloud.tione.v20211111.models.CreateBillingResourceGroupResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("CreateBillingResourceGroup", params, headers=headers)
            response = json.loads(body)
            model = models.CreateBillingResourceGroupResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def CreateBillingResourceInstance(self, request):
        r"""真实下单购买节点请至控制台！
        此接口仅用于校验子账号添加资源组节点资格(CAM鉴权)；
        支持场景(资源组添加节点);

        :param request: Request instance for CreateBillingResourceInstance.
        :type request: :class:`tencentcloud.tione.v20211111.models.CreateBillingResourceInstanceRequest`
        :rtype: :class:`tencentcloud.tione.v20211111.models.CreateBillingResourceInstanceResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("CreateBillingResourceInstance", params, headers=headers)
            response = json.loads(body)
            model = models.CreateBillingResourceInstanceResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def CreateBillingResourceInstanceHealthCheckTask(self, request):
        r"""创建资源组节点健康检测任务

        :param request: Request instance for CreateBillingResourceInstanceHealthCheckTask.
        :type request: :class:`tencentcloud.tione.v20211111.models.CreateBillingResourceInstanceHealthCheckTaskRequest`
        :rtype: :class:`tencentcloud.tione.v20211111.models.CreateBillingResourceInstanceHealthCheckTaskResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("CreateBillingResourceInstanceHealthCheckTask", params, headers=headers)
            response = json.loads(body)
            model = models.CreateBillingResourceInstanceHealthCheckTaskResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def CreateDataSource(self, request):
        r"""创建数据源

        :param request: Request instance for CreateDataSource.
        :type request: :class:`tencentcloud.tione.v20211111.models.CreateDataSourceRequest`
        :rtype: :class:`tencentcloud.tione.v20211111.models.CreateDataSourceResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("CreateDataSource", params, headers=headers)
            response = json.loads(body)
            model = models.CreateDataSourceResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def CreateDataset(self, request):
        r"""创建数据集

        :param request: Request instance for CreateDataset.
        :type request: :class:`tencentcloud.tione.v20211111.models.CreateDatasetRequest`
        :rtype: :class:`tencentcloud.tione.v20211111.models.CreateDatasetResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("CreateDataset", params, headers=headers)
            response = json.loads(body)
            model = models.CreateDatasetResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def CreateEvaluationCustomSpec(self, request):
        r"""创建评测任务配置

        :param request: Request instance for CreateEvaluationCustomSpec.
        :type request: :class:`tencentcloud.tione.v20211111.models.CreateEvaluationCustomSpecRequest`
        :rtype: :class:`tencentcloud.tione.v20211111.models.CreateEvaluationCustomSpecResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("CreateEvaluationCustomSpec", params, headers=headers)
            response = json.loads(body)
            model = models.CreateEvaluationCustomSpecResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def CreateEvaluationDatasetMetrics(self, request):
        r"""创建评测的数据集指标配置
        备注：因为数据集可能含有15个指标，每个指标可能含有10个步骤，每个步骤可能最长可配置400000字符的脚本/打分模板。
        因此需要单独创建每个数据集的配置，否则一个请求体可能装不下

        :param request: Request instance for CreateEvaluationDatasetMetrics.
        :type request: :class:`tencentcloud.tione.v20211111.models.CreateEvaluationDatasetMetricsRequest`
        :rtype: :class:`tencentcloud.tione.v20211111.models.CreateEvaluationDatasetMetricsResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("CreateEvaluationDatasetMetrics", params, headers=headers)
            response = json.loads(body)
            model = models.CreateEvaluationDatasetMetricsResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def CreateEvaluationJudgeTemplate(self, request):
        r"""创建评测打分模板

        :param request: Request instance for CreateEvaluationJudgeTemplate.
        :type request: :class:`tencentcloud.tione.v20211111.models.CreateEvaluationJudgeTemplateRequest`
        :rtype: :class:`tencentcloud.tione.v20211111.models.CreateEvaluationJudgeTemplateResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("CreateEvaluationJudgeTemplate", params, headers=headers)
            response = json.loads(body)
            model = models.CreateEvaluationJudgeTemplateResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def CreateEvaluationModelInfo(self, request):
        r"""创建一个供应商及其下至少一个模型配置，返回供应商 ID 和模型 ID 列表

        :param request: Request instance for CreateEvaluationModelInfo.
        :type request: :class:`tencentcloud.tione.v20211111.models.CreateEvaluationModelInfoRequest`
        :rtype: :class:`tencentcloud.tione.v20211111.models.CreateEvaluationModelInfoResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("CreateEvaluationModelInfo", params, headers=headers)
            response = json.loads(body)
            model = models.CreateEvaluationModelInfoResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def CreateEvaluationSet(self, request):
        r"""创建评测项

        :param request: Request instance for CreateEvaluationSet.
        :type request: :class:`tencentcloud.tione.v20211111.models.CreateEvaluationSetRequest`
        :rtype: :class:`tencentcloud.tione.v20211111.models.CreateEvaluationSetResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("CreateEvaluationSet", params, headers=headers)
            response = json.loads(body)
            model = models.CreateEvaluationSetResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def CreateEvaluationTemplate(self, request):
        r"""创建评测模板

        :param request: Request instance for CreateEvaluationTemplate.
        :type request: :class:`tencentcloud.tione.v20211111.models.CreateEvaluationTemplateRequest`
        :rtype: :class:`tencentcloud.tione.v20211111.models.CreateEvaluationTemplateResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("CreateEvaluationTemplate", params, headers=headers)
            response = json.loads(body)
            model = models.CreateEvaluationTemplateResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def CreateExport(self, request):
        r"""创建任务式建模训练任务，Notebook，在线服务和批量预测任务日志下载任务API

        :param request: Request instance for CreateExport.
        :type request: :class:`tencentcloud.tione.v20211111.models.CreateExportRequest`
        :rtype: :class:`tencentcloud.tione.v20211111.models.CreateExportResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("CreateExport", params, headers=headers)
            response = json.loads(body)
            model = models.CreateExportResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def CreateModelService(self, request):
        r"""用于创建、发布一个新的模型服务

        :param request: Request instance for CreateModelService.
        :type request: :class:`tencentcloud.tione.v20211111.models.CreateModelServiceRequest`
        :rtype: :class:`tencentcloud.tione.v20211111.models.CreateModelServiceResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("CreateModelService", params, headers=headers)
            response = json.loads(body)
            model = models.CreateModelServiceResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def CreateModelServiceAuthToken(self, request):
        r"""创建一个 AuthToken

        :param request: Request instance for CreateModelServiceAuthToken.
        :type request: :class:`tencentcloud.tione.v20211111.models.CreateModelServiceAuthTokenRequest`
        :rtype: :class:`tencentcloud.tione.v20211111.models.CreateModelServiceAuthTokenResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("CreateModelServiceAuthToken", params, headers=headers)
            response = json.loads(body)
            model = models.CreateModelServiceAuthTokenResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def CreateMountLimit(self, request):
        r"""创建挂载限制

        :param request: Request instance for CreateMountLimit.
        :type request: :class:`tencentcloud.tione.v20211111.models.CreateMountLimitRequest`
        :rtype: :class:`tencentcloud.tione.v20211111.models.CreateMountLimitResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("CreateMountLimit", params, headers=headers)
            response = json.loads(body)
            model = models.CreateMountLimitResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def CreateNotebook(self, request):
        r"""创建Notebook

        :param request: Request instance for CreateNotebook.
        :type request: :class:`tencentcloud.tione.v20211111.models.CreateNotebookRequest`
        :rtype: :class:`tencentcloud.tione.v20211111.models.CreateNotebookResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("CreateNotebook", params, headers=headers)
            response = json.loads(body)
            model = models.CreateNotebookResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def CreateNotebookImage(self, request):
        r"""保存镜像

        :param request: Request instance for CreateNotebookImage.
        :type request: :class:`tencentcloud.tione.v20211111.models.CreateNotebookImageRequest`
        :rtype: :class:`tencentcloud.tione.v20211111.models.CreateNotebookImageResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("CreateNotebookImage", params, headers=headers)
            response = json.loads(body)
            model = models.CreateNotebookImageResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def CreateObjectiveEvaluation(self, request):
        r"""创建客观评测接口

        :param request: Request instance for CreateObjectiveEvaluation.
        :type request: :class:`tencentcloud.tione.v20211111.models.CreateObjectiveEvaluationRequest`
        :rtype: :class:`tencentcloud.tione.v20211111.models.CreateObjectiveEvaluationResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("CreateObjectiveEvaluation", params, headers=headers)
            response = json.loads(body)
            model = models.CreateObjectiveEvaluationResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def CreateObjectiveEvaluationDraft(self, request):
        r"""创建客观评测草稿

        :param request: Request instance for CreateObjectiveEvaluationDraft.
        :type request: :class:`tencentcloud.tione.v20211111.models.CreateObjectiveEvaluationDraftRequest`
        :rtype: :class:`tencentcloud.tione.v20211111.models.CreateObjectiveEvaluationDraftResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("CreateObjectiveEvaluationDraft", params, headers=headers)
            response = json.loads(body)
            model = models.CreateObjectiveEvaluationDraftResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def CreatePerformanceEvaluation(self, request):
        r"""创建性能评测接口

        :param request: Request instance for CreatePerformanceEvaluation.
        :type request: :class:`tencentcloud.tione.v20211111.models.CreatePerformanceEvaluationRequest`
        :rtype: :class:`tencentcloud.tione.v20211111.models.CreatePerformanceEvaluationResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("CreatePerformanceEvaluation", params, headers=headers)
            response = json.loads(body)
            model = models.CreatePerformanceEvaluationResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def CreatePresignedNotebookUrl(self, request):
        r"""生成Notebook访问链接

        :param request: Request instance for CreatePresignedNotebookUrl.
        :type request: :class:`tencentcloud.tione.v20211111.models.CreatePresignedNotebookUrlRequest`
        :rtype: :class:`tencentcloud.tione.v20211111.models.CreatePresignedNotebookUrlResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("CreatePresignedNotebookUrl", params, headers=headers)
            response = json.loads(body)
            model = models.CreatePresignedNotebookUrlResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def CreateRole(self, request):
        r"""创建自定义角色

        :param request: Request instance for CreateRole.
        :type request: :class:`tencentcloud.tione.v20211111.models.CreateRoleRequest`
        :rtype: :class:`tencentcloud.tione.v20211111.models.CreateRoleResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("CreateRole", params, headers=headers)
            response = json.loads(body)
            model = models.CreateRoleResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def CreateSubjectiveEvaluation(self, request):
        r"""创建主观评测接口

        :param request: Request instance for CreateSubjectiveEvaluation.
        :type request: :class:`tencentcloud.tione.v20211111.models.CreateSubjectiveEvaluationRequest`
        :rtype: :class:`tencentcloud.tione.v20211111.models.CreateSubjectiveEvaluationResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("CreateSubjectiveEvaluation", params, headers=headers)
            response = json.loads(body)
            model = models.CreateSubjectiveEvaluationResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def CreateTrainingModel(self, request):
        r"""导入模型

        :param request: Request instance for CreateTrainingModel.
        :type request: :class:`tencentcloud.tione.v20211111.models.CreateTrainingModelRequest`
        :rtype: :class:`tencentcloud.tione.v20211111.models.CreateTrainingModelResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("CreateTrainingModel", params, headers=headers)
            response = json.loads(body)
            model = models.CreateTrainingModelResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def CreateTrainingTask(self, request):
        r"""创建模型训练任务

        :param request: Request instance for CreateTrainingTask.
        :type request: :class:`tencentcloud.tione.v20211111.models.CreateTrainingTaskRequest`
        :rtype: :class:`tencentcloud.tione.v20211111.models.CreateTrainingTaskResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("CreateTrainingTask", params, headers=headers)
            response = json.loads(body)
            model = models.CreateTrainingTaskResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DeleteAggregatedMetricConfig(self, request):
        r"""删除聚合指标配置

        :param request: Request instance for DeleteAggregatedMetricConfig.
        :type request: :class:`tencentcloud.tione.v20211111.models.DeleteAggregatedMetricConfigRequest`
        :rtype: :class:`tencentcloud.tione.v20211111.models.DeleteAggregatedMetricConfigResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DeleteAggregatedMetricConfig", params, headers=headers)
            response = json.loads(body)
            model = models.DeleteAggregatedMetricConfigResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DeleteBaseline(self, request):
        r"""删除基线标准

        :param request: Request instance for DeleteBaseline.
        :type request: :class:`tencentcloud.tione.v20211111.models.DeleteBaselineRequest`
        :rtype: :class:`tencentcloud.tione.v20211111.models.DeleteBaselineResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DeleteBaseline", params, headers=headers)
            response = json.loads(body)
            model = models.DeleteBaselineResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DeleteBillingResourceGroup(self, request):
        r"""删除资源组，支持场景：资源组下节点不存在部署中，运行中，释放中状态

        :param request: Request instance for DeleteBillingResourceGroup.
        :type request: :class:`tencentcloud.tione.v20211111.models.DeleteBillingResourceGroupRequest`
        :rtype: :class:`tencentcloud.tione.v20211111.models.DeleteBillingResourceGroupResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DeleteBillingResourceGroup", params, headers=headers)
            response = json.loads(body)
            model = models.DeleteBillingResourceGroupResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DeleteDataSource(self, request):
        r"""删除数据源

        :param request: Request instance for DeleteDataSource.
        :type request: :class:`tencentcloud.tione.v20211111.models.DeleteDataSourceRequest`
        :rtype: :class:`tencentcloud.tione.v20211111.models.DeleteDataSourceResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DeleteDataSource", params, headers=headers)
            response = json.loads(body)
            model = models.DeleteDataSourceResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DeleteDataset(self, request):
        r"""删除数据集

        :param request: Request instance for DeleteDataset.
        :type request: :class:`tencentcloud.tione.v20211111.models.DeleteDatasetRequest`
        :rtype: :class:`tencentcloud.tione.v20211111.models.DeleteDatasetResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DeleteDataset", params, headers=headers)
            response = json.loads(body)
            model = models.DeleteDatasetResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DeleteEvaluationCustomSpec(self, request):
        r"""删除评测任务配置

        :param request: Request instance for DeleteEvaluationCustomSpec.
        :type request: :class:`tencentcloud.tione.v20211111.models.DeleteEvaluationCustomSpecRequest`
        :rtype: :class:`tencentcloud.tione.v20211111.models.DeleteEvaluationCustomSpecResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DeleteEvaluationCustomSpec", params, headers=headers)
            response = json.loads(body)
            model = models.DeleteEvaluationCustomSpecResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DeleteEvaluationJudgeTemplate(self, request):
        r"""删除评测打分模板

        :param request: Request instance for DeleteEvaluationJudgeTemplate.
        :type request: :class:`tencentcloud.tione.v20211111.models.DeleteEvaluationJudgeTemplateRequest`
        :rtype: :class:`tencentcloud.tione.v20211111.models.DeleteEvaluationJudgeTemplateResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DeleteEvaluationJudgeTemplate", params, headers=headers)
            response = json.loads(body)
            model = models.DeleteEvaluationJudgeTemplateResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DeleteEvaluationModelInfo(self, request):
        r"""按供应商删除待评测模型服务配置，并同步删除其下所属模型

        :param request: Request instance for DeleteEvaluationModelInfo.
        :type request: :class:`tencentcloud.tione.v20211111.models.DeleteEvaluationModelInfoRequest`
        :rtype: :class:`tencentcloud.tione.v20211111.models.DeleteEvaluationModelInfoResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DeleteEvaluationModelInfo", params, headers=headers)
            response = json.loads(body)
            model = models.DeleteEvaluationModelInfoResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DeleteEvaluationSet(self, request):
        r"""删除评测项

        :param request: Request instance for DeleteEvaluationSet.
        :type request: :class:`tencentcloud.tione.v20211111.models.DeleteEvaluationSetRequest`
        :rtype: :class:`tencentcloud.tione.v20211111.models.DeleteEvaluationSetResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DeleteEvaluationSet", params, headers=headers)
            response = json.loads(body)
            model = models.DeleteEvaluationSetResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DeleteEvaluationTemplate(self, request):
        r"""删除评测模板

        :param request: Request instance for DeleteEvaluationTemplate.
        :type request: :class:`tencentcloud.tione.v20211111.models.DeleteEvaluationTemplateRequest`
        :rtype: :class:`tencentcloud.tione.v20211111.models.DeleteEvaluationTemplateResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DeleteEvaluationTemplate", params, headers=headers)
            response = json.loads(body)
            model = models.DeleteEvaluationTemplateResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DeleteExport(self, request):
        r"""删除任务式建模训练任务，Notebook，在线服务和批量预测任务日志导出任务API

        :param request: Request instance for DeleteExport.
        :type request: :class:`tencentcloud.tione.v20211111.models.DeleteExportRequest`
        :rtype: :class:`tencentcloud.tione.v20211111.models.DeleteExportResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DeleteExport", params, headers=headers)
            response = json.loads(body)
            model = models.DeleteExportResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DeleteModelService(self, request):
        r"""根据服务id删除模型服务

        :param request: Request instance for DeleteModelService.
        :type request: :class:`tencentcloud.tione.v20211111.models.DeleteModelServiceRequest`
        :rtype: :class:`tencentcloud.tione.v20211111.models.DeleteModelServiceResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DeleteModelService", params, headers=headers)
            response = json.loads(body)
            model = models.DeleteModelServiceResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DeleteModelServiceAuthToken(self, request):
        r"""删除一个 AuthToken

        :param request: Request instance for DeleteModelServiceAuthToken.
        :type request: :class:`tencentcloud.tione.v20211111.models.DeleteModelServiceAuthTokenRequest`
        :rtype: :class:`tencentcloud.tione.v20211111.models.DeleteModelServiceAuthTokenResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DeleteModelServiceAuthToken", params, headers=headers)
            response = json.loads(body)
            model = models.DeleteModelServiceAuthTokenResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DeleteModelServiceGroup(self, request):
        r"""根据服务组id删除服务组下所有模型服务

        :param request: Request instance for DeleteModelServiceGroup.
        :type request: :class:`tencentcloud.tione.v20211111.models.DeleteModelServiceGroupRequest`
        :rtype: :class:`tencentcloud.tione.v20211111.models.DeleteModelServiceGroupResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DeleteModelServiceGroup", params, headers=headers)
            response = json.loads(body)
            model = models.DeleteModelServiceGroupResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DeleteMountLimit(self, request):
        r"""删除挂载限制。注意：删除挂载限制后，该存储对应的所有数据源也会被删除

        :param request: Request instance for DeleteMountLimit.
        :type request: :class:`tencentcloud.tione.v20211111.models.DeleteMountLimitRequest`
        :rtype: :class:`tencentcloud.tione.v20211111.models.DeleteMountLimitResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DeleteMountLimit", params, headers=headers)
            response = json.loads(body)
            model = models.DeleteMountLimitResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DeleteNotebook(self, request):
        r"""删除Notebook

        :param request: Request instance for DeleteNotebook.
        :type request: :class:`tencentcloud.tione.v20211111.models.DeleteNotebookRequest`
        :rtype: :class:`tencentcloud.tione.v20211111.models.DeleteNotebookResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DeleteNotebook", params, headers=headers)
            response = json.loads(body)
            model = models.DeleteNotebookResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DeleteObjectiveEvaluation(self, request):
        r"""删除客观评测接口

        :param request: Request instance for DeleteObjectiveEvaluation.
        :type request: :class:`tencentcloud.tione.v20211111.models.DeleteObjectiveEvaluationRequest`
        :rtype: :class:`tencentcloud.tione.v20211111.models.DeleteObjectiveEvaluationResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DeleteObjectiveEvaluation", params, headers=headers)
            response = json.loads(body)
            model = models.DeleteObjectiveEvaluationResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DeletePerformanceEvaluation(self, request):
        r"""删除性能评测接口

        :param request: Request instance for DeletePerformanceEvaluation.
        :type request: :class:`tencentcloud.tione.v20211111.models.DeletePerformanceEvaluationRequest`
        :rtype: :class:`tencentcloud.tione.v20211111.models.DeletePerformanceEvaluationResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DeletePerformanceEvaluation", params, headers=headers)
            response = json.loads(body)
            model = models.DeletePerformanceEvaluationResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DeleteRole(self, request):
        r"""删除权限角色

        :param request: Request instance for DeleteRole.
        :type request: :class:`tencentcloud.tione.v20211111.models.DeleteRoleRequest`
        :rtype: :class:`tencentcloud.tione.v20211111.models.DeleteRoleResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DeleteRole", params, headers=headers)
            response = json.loads(body)
            model = models.DeleteRoleResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DeleteSubjectiveEvaluation(self, request):
        r"""删除主观评测接口

        :param request: Request instance for DeleteSubjectiveEvaluation.
        :type request: :class:`tencentcloud.tione.v20211111.models.DeleteSubjectiveEvaluationRequest`
        :rtype: :class:`tencentcloud.tione.v20211111.models.DeleteSubjectiveEvaluationResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DeleteSubjectiveEvaluation", params, headers=headers)
            response = json.loads(body)
            model = models.DeleteSubjectiveEvaluationResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DeleteTrainingModel(self, request):
        r"""删除模型

        :param request: Request instance for DeleteTrainingModel.
        :type request: :class:`tencentcloud.tione.v20211111.models.DeleteTrainingModelRequest`
        :rtype: :class:`tencentcloud.tione.v20211111.models.DeleteTrainingModelResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DeleteTrainingModel", params, headers=headers)
            response = json.loads(body)
            model = models.DeleteTrainingModelResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DeleteTrainingModelVersion(self, request):
        r"""删除模型版本

        :param request: Request instance for DeleteTrainingModelVersion.
        :type request: :class:`tencentcloud.tione.v20211111.models.DeleteTrainingModelVersionRequest`
        :rtype: :class:`tencentcloud.tione.v20211111.models.DeleteTrainingModelVersionResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DeleteTrainingModelVersion", params, headers=headers)
            response = json.loads(body)
            model = models.DeleteTrainingModelVersionResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DeleteTrainingTask(self, request):
        r"""删除训练任务

        :param request: Request instance for DeleteTrainingTask.
        :type request: :class:`tencentcloud.tione.v20211111.models.DeleteTrainingTaskRequest`
        :rtype: :class:`tencentcloud.tione.v20211111.models.DeleteTrainingTaskResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DeleteTrainingTask", params, headers=headers)
            response = json.loads(body)
            model = models.DeleteTrainingTaskResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DeleteUploadedAggregatedMetricsFile(self, request):
        r"""删除已上传的聚合指标配置文件

        :param request: Request instance for DeleteUploadedAggregatedMetricsFile.
        :type request: :class:`tencentcloud.tione.v20211111.models.DeleteUploadedAggregatedMetricsFileRequest`
        :rtype: :class:`tencentcloud.tione.v20211111.models.DeleteUploadedAggregatedMetricsFileResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DeleteUploadedAggregatedMetricsFile", params, headers=headers)
            response = json.loads(body)
            model = models.DeleteUploadedAggregatedMetricsFileResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DeleteUploadedDatasetMetricsFile(self, request):
        r"""删除已上传的指标配置文件

        :param request: Request instance for DeleteUploadedDatasetMetricsFile.
        :type request: :class:`tencentcloud.tione.v20211111.models.DeleteUploadedDatasetMetricsFileRequest`
        :rtype: :class:`tencentcloud.tione.v20211111.models.DeleteUploadedDatasetMetricsFileResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DeleteUploadedDatasetMetricsFile", params, headers=headers)
            response = json.loads(body)
            model = models.DeleteUploadedDatasetMetricsFileResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeAccessRules(self, request):
        r"""列取访问权限规则列表

        :param request: Request instance for DescribeAccessRules.
        :type request: :class:`tencentcloud.tione.v20211111.models.DescribeAccessRulesRequest`
        :rtype: :class:`tencentcloud.tione.v20211111.models.DescribeAccessRulesResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeAccessRules", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeAccessRulesResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeAggregatedMetricConfigs(self, request):
        r"""获取聚合指标配置

        :param request: Request instance for DescribeAggregatedMetricConfigs.
        :type request: :class:`tencentcloud.tione.v20211111.models.DescribeAggregatedMetricConfigsRequest`
        :rtype: :class:`tencentcloud.tione.v20211111.models.DescribeAggregatedMetricConfigsResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeAggregatedMetricConfigs", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeAggregatedMetricConfigsResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeAggregatedMetricsFilesCredential(self, request):
        r"""获取聚合指标配置文件上传密钥

        :param request: Request instance for DescribeAggregatedMetricsFilesCredential.
        :type request: :class:`tencentcloud.tione.v20211111.models.DescribeAggregatedMetricsFilesCredentialRequest`
        :rtype: :class:`tencentcloud.tione.v20211111.models.DescribeAggregatedMetricsFilesCredentialResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeAggregatedMetricsFilesCredential", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeAggregatedMetricsFilesCredentialResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeAggregatedMetricsOutputFile(self, request):
        r"""获取聚合指标对比结果

        :param request: Request instance for DescribeAggregatedMetricsOutputFile.
        :type request: :class:`tencentcloud.tione.v20211111.models.DescribeAggregatedMetricsOutputFileRequest`
        :rtype: :class:`tencentcloud.tione.v20211111.models.DescribeAggregatedMetricsOutputFileResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeAggregatedMetricsOutputFile", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeAggregatedMetricsOutputFileResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeAnnotatedTaskList(self, request):
        r"""本接口（DescribeAnnotatedTaskList）用于查询用户标注任务详细信息列表；支持各种过滤条件；

        :param request: Request instance for DescribeAnnotatedTaskList.
        :type request: :class:`tencentcloud.tione.v20211111.models.DescribeAnnotatedTaskListRequest`
        :rtype: :class:`tencentcloud.tione.v20211111.models.DescribeAnnotatedTaskListResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeAnnotatedTaskList", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeAnnotatedTaskListResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeAvailableSWInstances(self, request):
        r"""获取可纳管实例

        :param request: Request instance for DescribeAvailableSWInstances.
        :type request: :class:`tencentcloud.tione.v20211111.models.DescribeAvailableSWInstancesRequest`
        :rtype: :class:`tencentcloud.tione.v20211111.models.DescribeAvailableSWInstancesResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeAvailableSWInstances", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeAvailableSWInstancesResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeBaselineComparisonData(self, request):
        r"""按已选基线查询可对比的评测项、指标选项和基线指标值；任一基线不存在、无权限或类别为 CAPABILITY 时整体失败，不返回部分结果

        :param request: Request instance for DescribeBaselineComparisonData.
        :type request: :class:`tencentcloud.tione.v20211111.models.DescribeBaselineComparisonDataRequest`
        :rtype: :class:`tencentcloud.tione.v20211111.models.DescribeBaselineComparisonDataResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeBaselineComparisonData", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeBaselineComparisonDataResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeBaselineComparisonOverview(self, request):
        r"""查询基线标准模型能力对比的入口概览；不分页，统计和模型摘要覆盖调用方有读取权限的全部可对比基线，只统计类别为 QUALITY 或 EFFICIENCY 的基线

        :param request: Request instance for DescribeBaselineComparisonOverview.
        :type request: :class:`tencentcloud.tione.v20211111.models.DescribeBaselineComparisonOverviewRequest`
        :rtype: :class:`tencentcloud.tione.v20211111.models.DescribeBaselineComparisonOverviewResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeBaselineComparisonOverview", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeBaselineComparisonOverviewResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeBaselineList(self, request):
        r"""获取基线标准列表

        :param request: Request instance for DescribeBaselineList.
        :type request: :class:`tencentcloud.tione.v20211111.models.DescribeBaselineListRequest`
        :rtype: :class:`tencentcloud.tione.v20211111.models.DescribeBaselineListResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeBaselineList", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeBaselineListResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeBillingPermissionResourceGroups(self, request):
        r"""获取有权限的资源组

        :param request: Request instance for DescribeBillingPermissionResourceGroups.
        :type request: :class:`tencentcloud.tione.v20211111.models.DescribeBillingPermissionResourceGroupsRequest`
        :rtype: :class:`tencentcloud.tione.v20211111.models.DescribeBillingPermissionResourceGroupsResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeBillingPermissionResourceGroups", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeBillingPermissionResourceGroupsResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeBillingResourceGroup(self, request):
        r"""查询资源组节点列表

        :param request: Request instance for DescribeBillingResourceGroup.
        :type request: :class:`tencentcloud.tione.v20211111.models.DescribeBillingResourceGroupRequest`
        :rtype: :class:`tencentcloud.tione.v20211111.models.DescribeBillingResourceGroupResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeBillingResourceGroup", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeBillingResourceGroupResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeBillingResourceGroupAttachedWorkspaces(self, request):
        r"""查询资源组关联的工作空间列表

        :param request: Request instance for DescribeBillingResourceGroupAttachedWorkspaces.
        :type request: :class:`tencentcloud.tione.v20211111.models.DescribeBillingResourceGroupAttachedWorkspacesRequest`
        :rtype: :class:`tencentcloud.tione.v20211111.models.DescribeBillingResourceGroupAttachedWorkspacesResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeBillingResourceGroupAttachedWorkspaces", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeBillingResourceGroupAttachedWorkspacesResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeBillingResourceGroupRunningJobs(self, request):
        r"""查询资源组运行中的任务

        :param request: Request instance for DescribeBillingResourceGroupRunningJobs.
        :type request: :class:`tencentcloud.tione.v20211111.models.DescribeBillingResourceGroupRunningJobsRequest`
        :rtype: :class:`tencentcloud.tione.v20211111.models.DescribeBillingResourceGroupRunningJobsResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeBillingResourceGroupRunningJobs", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeBillingResourceGroupRunningJobsResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeBillingResourceGroups(self, request):
        r"""查询资源组列表

        :param request: Request instance for DescribeBillingResourceGroups.
        :type request: :class:`tencentcloud.tione.v20211111.models.DescribeBillingResourceGroupsRequest`
        :rtype: :class:`tencentcloud.tione.v20211111.models.DescribeBillingResourceGroupsResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeBillingResourceGroups", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeBillingResourceGroupsResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeBillingResourceInstanceRunningJobs(self, request):
        r"""查询资源组节点运行中的任务

        :param request: Request instance for DescribeBillingResourceInstanceRunningJobs.
        :type request: :class:`tencentcloud.tione.v20211111.models.DescribeBillingResourceInstanceRunningJobsRequest`
        :rtype: :class:`tencentcloud.tione.v20211111.models.DescribeBillingResourceInstanceRunningJobsResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeBillingResourceInstanceRunningJobs", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeBillingResourceInstanceRunningJobsResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeBillingResourceInstanceStatusStatistic(self, request):
        r"""查询资源组节点状态统计

        :param request: Request instance for DescribeBillingResourceInstanceStatusStatistic.
        :type request: :class:`tencentcloud.tione.v20211111.models.DescribeBillingResourceInstanceStatusStatisticRequest`
        :rtype: :class:`tencentcloud.tione.v20211111.models.DescribeBillingResourceInstanceStatusStatisticResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeBillingResourceInstanceStatusStatistic", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeBillingResourceInstanceStatusStatisticResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeBillingSpecs(self, request):
        r"""本接口(DescribeBillingSpecs) 提供查询计费项列表

        :param request: Request instance for DescribeBillingSpecs.
        :type request: :class:`tencentcloud.tione.v20211111.models.DescribeBillingSpecsRequest`
        :rtype: :class:`tencentcloud.tione.v20211111.models.DescribeBillingSpecsResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeBillingSpecs", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeBillingSpecsResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeBillingSpecsPrice(self, request):
        r"""本接口(DescribeBillingSpecsPrice)用于查询按量计费计费项价格。

        :param request: Request instance for DescribeBillingSpecsPrice.
        :type request: :class:`tencentcloud.tione.v20211111.models.DescribeBillingSpecsPriceRequest`
        :rtype: :class:`tencentcloud.tione.v20211111.models.DescribeBillingSpecsPriceResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeBillingSpecsPrice", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeBillingSpecsPriceResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeBuildInImages(self, request):
        r"""获取内置镜像列表

        :param request: Request instance for DescribeBuildInImages.
        :type request: :class:`tencentcloud.tione.v20211111.models.DescribeBuildInImagesRequest`
        :rtype: :class:`tencentcloud.tione.v20211111.models.DescribeBuildInImagesResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeBuildInImages", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeBuildInImagesResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeCVMSemiPrecheck(self, request):
        r"""在纳管CVM节点前，检查CVM节点的配置是否符合纳管要求

        :param request: Request instance for DescribeCVMSemiPrecheck.
        :type request: :class:`tencentcloud.tione.v20211111.models.DescribeCVMSemiPrecheckRequest`
        :rtype: :class:`tencentcloud.tione.v20211111.models.DescribeCVMSemiPrecheckResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeCVMSemiPrecheck", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeCVMSemiPrecheckResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeComparisonResults(self, request):
        r"""对比大模型评测

        :param request: Request instance for DescribeComparisonResults.
        :type request: :class:`tencentcloud.tione.v20211111.models.DescribeComparisonResultsRequest`
        :rtype: :class:`tencentcloud.tione.v20211111.models.DescribeComparisonResultsResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeComparisonResults", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeComparisonResultsResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeComparisonsOutputs(self, request):
        r"""下载对比结果

        :param request: Request instance for DescribeComparisonsOutputs.
        :type request: :class:`tencentcloud.tione.v20211111.models.DescribeComparisonsOutputsRequest`
        :rtype: :class:`tencentcloud.tione.v20211111.models.DescribeComparisonsOutputsResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeComparisonsOutputs", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeComparisonsOutputsResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeCrossAccountLogHistogram(self, request):
        r"""获取跨账号日志数量直方图

        :param request: Request instance for DescribeCrossAccountLogHistogram.
        :type request: :class:`tencentcloud.tione.v20211111.models.DescribeCrossAccountLogHistogramRequest`
        :rtype: :class:`tencentcloud.tione.v20211111.models.DescribeCrossAccountLogHistogramResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeCrossAccountLogHistogram", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeCrossAccountLogHistogramResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeCrossAccountLogs(self, request):
        r"""跨账号检索分析日志

        :param request: Request instance for DescribeCrossAccountLogs.
        :type request: :class:`tencentcloud.tione.v20211111.models.DescribeCrossAccountLogsRequest`
        :rtype: :class:`tencentcloud.tione.v20211111.models.DescribeCrossAccountLogsResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeCrossAccountLogs", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeCrossAccountLogsResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeCrossAccountLogsets(self, request):
        r"""获取跨账号日志集列表

        :param request: Request instance for DescribeCrossAccountLogsets.
        :type request: :class:`tencentcloud.tione.v20211111.models.DescribeCrossAccountLogsetsRequest`
        :rtype: :class:`tencentcloud.tione.v20211111.models.DescribeCrossAccountLogsetsResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeCrossAccountLogsets", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeCrossAccountLogsetsResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeCrossAccountTopics(self, request):
        r"""获取跨账号日志主题列表

        :param request: Request instance for DescribeCrossAccountTopics.
        :type request: :class:`tencentcloud.tione.v20211111.models.DescribeCrossAccountTopicsRequest`
        :rtype: :class:`tencentcloud.tione.v20211111.models.DescribeCrossAccountTopicsResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeCrossAccountTopics", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeCrossAccountTopicsResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeDataSource(self, request):
        r"""获取数据源详情

        :param request: Request instance for DescribeDataSource.
        :type request: :class:`tencentcloud.tione.v20211111.models.DescribeDataSourceRequest`
        :rtype: :class:`tencentcloud.tione.v20211111.models.DescribeDataSourceResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeDataSource", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeDataSourceResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeDataSources(self, request):
        r"""获取数据源列表

        :param request: Request instance for DescribeDataSources.
        :type request: :class:`tencentcloud.tione.v20211111.models.DescribeDataSourcesRequest`
        :rtype: :class:`tencentcloud.tione.v20211111.models.DescribeDataSourcesResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeDataSources", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeDataSourcesResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeDatasetMetricsFilesCredential(self, request):
        r"""获取上传指标配置COS临时目录凭证

        :param request: Request instance for DescribeDatasetMetricsFilesCredential.
        :type request: :class:`tencentcloud.tione.v20211111.models.DescribeDatasetMetricsFilesCredentialRequest`
        :rtype: :class:`tencentcloud.tione.v20211111.models.DescribeDatasetMetricsFilesCredentialResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeDatasetMetricsFilesCredential", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeDatasetMetricsFilesCredentialResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeDatasets(self, request):
        r"""查询数据集列表

        :param request: Request instance for DescribeDatasets.
        :type request: :class:`tencentcloud.tione.v20211111.models.DescribeDatasetsRequest`
        :rtype: :class:`tencentcloud.tione.v20211111.models.DescribeDatasetsResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeDatasets", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeDatasetsResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeEvaluationBuiltInDatasets(self, request):
        r"""获取内置评测集

        :param request: Request instance for DescribeEvaluationBuiltInDatasets.
        :type request: :class:`tencentcloud.tione.v20211111.models.DescribeEvaluationBuiltInDatasetsRequest`
        :rtype: :class:`tencentcloud.tione.v20211111.models.DescribeEvaluationBuiltInDatasetsResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeEvaluationBuiltInDatasets", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeEvaluationBuiltInDatasetsResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeEvaluationComparisonContext(self, request):
        r"""按已选模型返回模板清单、对比分组的执行记录候选与评测项指标选项；Models 与 ModelTemplateSelections 必须且只能填写一个

        :param request: Request instance for DescribeEvaluationComparisonContext.
        :type request: :class:`tencentcloud.tione.v20211111.models.DescribeEvaluationComparisonContextRequest`
        :rtype: :class:`tencentcloud.tione.v20211111.models.DescribeEvaluationComparisonContextResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeEvaluationComparisonContext", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeEvaluationComparisonContextResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeEvaluationComparisonModelList(self, request):
        r"""按模型身份聚合评测模板任务，返回可参与任务报告对比的模型列表；筛选在服务端聚合与分页之前生效

        :param request: Request instance for DescribeEvaluationComparisonModelList.
        :type request: :class:`tencentcloud.tione.v20211111.models.DescribeEvaluationComparisonModelListRequest`
        :rtype: :class:`tencentcloud.tione.v20211111.models.DescribeEvaluationComparisonModelListResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeEvaluationComparisonModelList", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeEvaluationComparisonModelListResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeEvaluationComparisonResults(self, request):
        r"""按执行记录、模型下标和评测项指标范围查询对比取值；任一执行记录不存在、无权限或模型下标越界时整体失败，不返回部分结果

        :param request: Request instance for DescribeEvaluationComparisonResults.
        :type request: :class:`tencentcloud.tione.v20211111.models.DescribeEvaluationComparisonResultsRequest`
        :rtype: :class:`tencentcloud.tione.v20211111.models.DescribeEvaluationComparisonResultsResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeEvaluationComparisonResults", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeEvaluationComparisonResultsResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeEvaluationCustomSpecList(self, request):
        r"""获取评测任务配置

        :param request: Request instance for DescribeEvaluationCustomSpecList.
        :type request: :class:`tencentcloud.tione.v20211111.models.DescribeEvaluationCustomSpecListRequest`
        :rtype: :class:`tencentcloud.tione.v20211111.models.DescribeEvaluationCustomSpecListResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeEvaluationCustomSpecList", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeEvaluationCustomSpecListResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeEvaluationDatasetMetrics(self, request):
        r"""获取指标配置详情（根据指标配置ID）

        :param request: Request instance for DescribeEvaluationDatasetMetrics.
        :type request: :class:`tencentcloud.tione.v20211111.models.DescribeEvaluationDatasetMetricsRequest`
        :rtype: :class:`tencentcloud.tione.v20211111.models.DescribeEvaluationDatasetMetricsResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeEvaluationDatasetMetrics", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeEvaluationDatasetMetricsResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeEvaluationJudgeAdjustmentAsyncResponse(self, request):
        r"""获取指标调试待评测服务响应：获取异步结果

        :param request: Request instance for DescribeEvaluationJudgeAdjustmentAsyncResponse.
        :type request: :class:`tencentcloud.tione.v20211111.models.DescribeEvaluationJudgeAdjustmentAsyncResponseRequest`
        :rtype: :class:`tencentcloud.tione.v20211111.models.DescribeEvaluationJudgeAdjustmentAsyncResponseResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeEvaluationJudgeAdjustmentAsyncResponse", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeEvaluationJudgeAdjustmentAsyncResponseResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeEvaluationJudgeAdjustmentAsyncScore(self, request):
        r"""获取指标调试的异步打分：获取异步结果

        :param request: Request instance for DescribeEvaluationJudgeAdjustmentAsyncScore.
        :type request: :class:`tencentcloud.tione.v20211111.models.DescribeEvaluationJudgeAdjustmentAsyncScoreRequest`
        :rtype: :class:`tencentcloud.tione.v20211111.models.DescribeEvaluationJudgeAdjustmentAsyncScoreResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeEvaluationJudgeAdjustmentAsyncScore", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeEvaluationJudgeAdjustmentAsyncScoreResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeEvaluationJudgeAdjustmentResponse(self, request):
        r"""获取指标调试待评测服务响应：创建异步请求

        :param request: Request instance for DescribeEvaluationJudgeAdjustmentResponse.
        :type request: :class:`tencentcloud.tione.v20211111.models.DescribeEvaluationJudgeAdjustmentResponseRequest`
        :rtype: :class:`tencentcloud.tione.v20211111.models.DescribeEvaluationJudgeAdjustmentResponseResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeEvaluationJudgeAdjustmentResponse", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeEvaluationJudgeAdjustmentResponseResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeEvaluationJudgeAdjustmentScore(self, request):
        r"""获取指标调试的异步打分：创建异步请求

        :param request: Request instance for DescribeEvaluationJudgeAdjustmentScore.
        :type request: :class:`tencentcloud.tione.v20211111.models.DescribeEvaluationJudgeAdjustmentScoreRequest`
        :rtype: :class:`tencentcloud.tione.v20211111.models.DescribeEvaluationJudgeAdjustmentScoreResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeEvaluationJudgeAdjustmentScore", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeEvaluationJudgeAdjustmentScoreResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeEvaluationJudgeTemplateContent(self, request):
        r"""获取评测打分模板内容

        :param request: Request instance for DescribeEvaluationJudgeTemplateContent.
        :type request: :class:`tencentcloud.tione.v20211111.models.DescribeEvaluationJudgeTemplateContentRequest`
        :rtype: :class:`tencentcloud.tione.v20211111.models.DescribeEvaluationJudgeTemplateContentResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeEvaluationJudgeTemplateContent", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeEvaluationJudgeTemplateContentResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeEvaluationJudgeTemplateList(self, request):
        r"""获取评测打分模板名称列表

        :param request: Request instance for DescribeEvaluationJudgeTemplateList.
        :type request: :class:`tencentcloud.tione.v20211111.models.DescribeEvaluationJudgeTemplateListRequest`
        :rtype: :class:`tencentcloud.tione.v20211111.models.DescribeEvaluationJudgeTemplateListResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeEvaluationJudgeTemplateList", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeEvaluationJudgeTemplateListResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeEvaluationModelInfoList(self, request):
        r"""按 BY_SUPPLIER 或 BY_MODEL 查询待评测模型服务配置；响应不返回鉴权值

        :param request: Request instance for DescribeEvaluationModelInfoList.
        :type request: :class:`tencentcloud.tione.v20211111.models.DescribeEvaluationModelInfoListRequest`
        :rtype: :class:`tencentcloud.tione.v20211111.models.DescribeEvaluationModelInfoListResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeEvaluationModelInfoList", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeEvaluationModelInfoListResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeEvaluationPathName(self, request):
        r"""查询评测路径名称

        :param request: Request instance for DescribeEvaluationPathName.
        :type request: :class:`tencentcloud.tione.v20211111.models.DescribeEvaluationPathNameRequest`
        :rtype: :class:`tencentcloud.tione.v20211111.models.DescribeEvaluationPathNameResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeEvaluationPathName", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeEvaluationPathNameResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeEvaluationSetList(self, request):
        r"""获取评测项

        :param request: Request instance for DescribeEvaluationSetList.
        :type request: :class:`tencentcloud.tione.v20211111.models.DescribeEvaluationSetListRequest`
        :rtype: :class:`tencentcloud.tione.v20211111.models.DescribeEvaluationSetListResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeEvaluationSetList", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeEvaluationSetListResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeEvaluationSummaries(self, request):
        r"""获取评测结果

        :param request: Request instance for DescribeEvaluationSummaries.
        :type request: :class:`tencentcloud.tione.v20211111.models.DescribeEvaluationSummariesRequest`
        :rtype: :class:`tencentcloud.tione.v20211111.models.DescribeEvaluationSummariesResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeEvaluationSummaries", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeEvaluationSummariesResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeEvaluationTemplateList(self, request):
        r"""获取评测模板

        :param request: Request instance for DescribeEvaluationTemplateList.
        :type request: :class:`tencentcloud.tione.v20211111.models.DescribeEvaluationTemplateListRequest`
        :rtype: :class:`tencentcloud.tione.v20211111.models.DescribeEvaluationTemplateListResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeEvaluationTemplateList", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeEvaluationTemplateListResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeEvaluationsMetrics(self, request):
        r"""获取评测任务对应的所有评测指标

        :param request: Request instance for DescribeEvaluationsMetrics.
        :type request: :class:`tencentcloud.tione.v20211111.models.DescribeEvaluationsMetricsRequest`
        :rtype: :class:`tencentcloud.tione.v20211111.models.DescribeEvaluationsMetricsResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeEvaluationsMetrics", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeEvaluationsMetricsResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeEvents(self, request):
        r"""获取任务式建模训练任务，Notebook，在线服务和批量预测任务的事件API

        :param request: Request instance for DescribeEvents.
        :type request: :class:`tencentcloud.tione.v20211111.models.DescribeEventsRequest`
        :rtype: :class:`tencentcloud.tione.v20211111.models.DescribeEventsResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeEvents", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeEventsResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeExport(self, request):
        r"""查看任务式建模训练任务，Notebook，在线服务和批量预测任务日志下载任务状态API

        :param request: Request instance for DescribeExport.
        :type request: :class:`tencentcloud.tione.v20211111.models.DescribeExportRequest`
        :rtype: :class:`tencentcloud.tione.v20211111.models.DescribeExportResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeExport", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeExportResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeInferTemplates(self, request):
        r"""已废弃，收敛到统一接口

        查询推理镜像模板

        :param request: Request instance for DescribeInferTemplates.
        :type request: :class:`tencentcloud.tione.v20211111.models.DescribeInferTemplatesRequest`
        :rtype: :class:`tencentcloud.tione.v20211111.models.DescribeInferTemplatesResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeInferTemplates", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeInferTemplatesResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeJudgeTemplateHints(self, request):
        r"""获取打分模板输入提示

        :param request: Request instance for DescribeJudgeTemplateHints.
        :type request: :class:`tencentcloud.tione.v20211111.models.DescribeJudgeTemplateHintsRequest`
        :rtype: :class:`tencentcloud.tione.v20211111.models.DescribeJudgeTemplateHintsResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeJudgeTemplateHints", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeJudgeTemplateHintsResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeJudgedDatum(self, request):
        r"""获取评测后单条评测数据集内容

        :param request: Request instance for DescribeJudgedDatum.
        :type request: :class:`tencentcloud.tione.v20211111.models.DescribeJudgedDatumRequest`
        :rtype: :class:`tencentcloud.tione.v20211111.models.DescribeJudgedDatumResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeJudgedDatum", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeJudgedDatumResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeJudgedDatumScoringDetail(self, request):
        r"""获取单条评测结果详情

        :param request: Request instance for DescribeJudgedDatumScoringDetail.
        :type request: :class:`tencentcloud.tione.v20211111.models.DescribeJudgedDatumScoringDetailRequest`
        :rtype: :class:`tencentcloud.tione.v20211111.models.DescribeJudgedDatumScoringDetailResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeJudgedDatumScoringDetail", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeJudgedDatumScoringDetailResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeLLMAPIConnectivity(self, request):
        r"""模型评测第三方API连通性测试

        :param request: Request instance for DescribeLLMAPIConnectivity.
        :type request: :class:`tencentcloud.tione.v20211111.models.DescribeLLMAPIConnectivityRequest`
        :rtype: :class:`tencentcloud.tione.v20211111.models.DescribeLLMAPIConnectivityResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeLLMAPIConnectivity", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeLLMAPIConnectivityResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeLatestComparisonEvaluations(self, request):
        r"""获取该子用户上一次的模型对比情况，包括所选的任务，以及对应任务包含的模型、CFS评测集/开源数据集

        :param request: Request instance for DescribeLatestComparisonEvaluations.
        :type request: :class:`tencentcloud.tione.v20211111.models.DescribeLatestComparisonEvaluationsRequest`
        :rtype: :class:`tencentcloud.tione.v20211111.models.DescribeLatestComparisonEvaluationsResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeLatestComparisonEvaluations", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeLatestComparisonEvaluationsResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeLogs(self, request):
        r"""获取任务式建模训练任务，Notebook，在线服务和批量预测任务的日志API

        :param request: Request instance for DescribeLogs.
        :type request: :class:`tencentcloud.tione.v20211111.models.DescribeLogsRequest`
        :rtype: :class:`tencentcloud.tione.v20211111.models.DescribeLogsResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeLogs", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeLogsResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeModelAccelerateTask(self, request):
        r"""查询模型优化任务详情

        :param request: Request instance for DescribeModelAccelerateTask.
        :type request: :class:`tencentcloud.tione.v20211111.models.DescribeModelAccelerateTaskRequest`
        :rtype: :class:`tencentcloud.tione.v20211111.models.DescribeModelAccelerateTaskResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeModelAccelerateTask", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeModelAccelerateTaskResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeModelAccelerateVersions(self, request):
        r"""模型加速之后的模型版本列表

        :param request: Request instance for DescribeModelAccelerateVersions.
        :type request: :class:`tencentcloud.tione.v20211111.models.DescribeModelAccelerateVersionsRequest`
        :rtype: :class:`tencentcloud.tione.v20211111.models.DescribeModelAccelerateVersionsResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeModelAccelerateVersions", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeModelAccelerateVersionsResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeModelService(self, request):
        r"""查询单个服务

        :param request: Request instance for DescribeModelService.
        :type request: :class:`tencentcloud.tione.v20211111.models.DescribeModelServiceRequest`
        :rtype: :class:`tencentcloud.tione.v20211111.models.DescribeModelServiceResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeModelService", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeModelServiceResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeModelServiceCallInfo(self, request):
        r"""展示服务的调用信息

        :param request: Request instance for DescribeModelServiceCallInfo.
        :type request: :class:`tencentcloud.tione.v20211111.models.DescribeModelServiceCallInfoRequest`
        :rtype: :class:`tencentcloud.tione.v20211111.models.DescribeModelServiceCallInfoResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeModelServiceCallInfo", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeModelServiceCallInfoResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeModelServiceGroup(self, request):
        r"""查询单个服务组

        :param request: Request instance for DescribeModelServiceGroup.
        :type request: :class:`tencentcloud.tione.v20211111.models.DescribeModelServiceGroupRequest`
        :rtype: :class:`tencentcloud.tione.v20211111.models.DescribeModelServiceGroupResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeModelServiceGroup", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeModelServiceGroupResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeModelServiceGroups(self, request):
        r"""列举在线推理服务组

        :param request: Request instance for DescribeModelServiceGroups.
        :type request: :class:`tencentcloud.tione.v20211111.models.DescribeModelServiceGroupsRequest`
        :rtype: :class:`tencentcloud.tione.v20211111.models.DescribeModelServiceGroupsResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeModelServiceGroups", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeModelServiceGroupsResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeModelServiceHotUpdated(self, request):
        r"""用于查询模型服务能否开启热更新

        :param request: Request instance for DescribeModelServiceHotUpdated.
        :type request: :class:`tencentcloud.tione.v20211111.models.DescribeModelServiceHotUpdatedRequest`
        :rtype: :class:`tencentcloud.tione.v20211111.models.DescribeModelServiceHotUpdatedResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeModelServiceHotUpdated", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeModelServiceHotUpdatedResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeMountInstance(self, request):
        r"""DescribeMountInstance

        :param request: Request instance for DescribeMountInstance.
        :type request: :class:`tencentcloud.tione.v20211111.models.DescribeMountInstanceRequest`
        :rtype: :class:`tencentcloud.tione.v20211111.models.DescribeMountInstanceResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeMountInstance", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeMountInstanceResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeMountInstances(self, request):
        r"""非数据源挂载时获取实例列表

        :param request: Request instance for DescribeMountInstances.
        :type request: :class:`tencentcloud.tione.v20211111.models.DescribeMountInstancesRequest`
        :rtype: :class:`tencentcloud.tione.v20211111.models.DescribeMountInstancesResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeMountInstances", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeMountInstancesResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeMountLimits(self, request):
        r"""获取挂载限制列表

        :param request: Request instance for DescribeMountLimits.
        :type request: :class:`tencentcloud.tione.v20211111.models.DescribeMountLimitsRequest`
        :rtype: :class:`tencentcloud.tione.v20211111.models.DescribeMountLimitsResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeMountLimits", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeMountLimitsResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeNotebook(self, request):
        r"""Notebook详情

        :param request: Request instance for DescribeNotebook.
        :type request: :class:`tencentcloud.tione.v20211111.models.DescribeNotebookRequest`
        :rtype: :class:`tencentcloud.tione.v20211111.models.DescribeNotebookResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeNotebook", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeNotebookResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeNotebooks(self, request):
        r"""Notebook列表

        :param request: Request instance for DescribeNotebooks.
        :type request: :class:`tencentcloud.tione.v20211111.models.DescribeNotebooksRequest`
        :rtype: :class:`tencentcloud.tione.v20211111.models.DescribeNotebooksResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeNotebooks", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeNotebooksResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeObjectiveEvaluation(self, request):
        r"""获取客观评测详情

        :param request: Request instance for DescribeObjectiveEvaluation.
        :type request: :class:`tencentcloud.tione.v20211111.models.DescribeObjectiveEvaluationRequest`
        :rtype: :class:`tencentcloud.tione.v20211111.models.DescribeObjectiveEvaluationResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeObjectiveEvaluation", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeObjectiveEvaluationResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeObjectiveEvaluationDraft(self, request):
        r"""获取客观评测草稿

        :param request: Request instance for DescribeObjectiveEvaluationDraft.
        :type request: :class:`tencentcloud.tione.v20211111.models.DescribeObjectiveEvaluationDraftRequest`
        :rtype: :class:`tencentcloud.tione.v20211111.models.DescribeObjectiveEvaluationDraftResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeObjectiveEvaluationDraft", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeObjectiveEvaluationDraftResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeObjectiveEvaluationMetrics(self, request):
        r"""获取自动评测整体指标

        :param request: Request instance for DescribeObjectiveEvaluationMetrics.
        :type request: :class:`tencentcloud.tione.v20211111.models.DescribeObjectiveEvaluationMetricsRequest`
        :rtype: :class:`tencentcloud.tione.v20211111.models.DescribeObjectiveEvaluationMetricsResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeObjectiveEvaluationMetrics", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeObjectiveEvaluationMetricsResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeObjectiveEvaluationOutputs(self, request):
        r"""获取客观评测模型推理输出

        :param request: Request instance for DescribeObjectiveEvaluationOutputs.
        :type request: :class:`tencentcloud.tione.v20211111.models.DescribeObjectiveEvaluationOutputsRequest`
        :rtype: :class:`tencentcloud.tione.v20211111.models.DescribeObjectiveEvaluationOutputsResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeObjectiveEvaluationOutputs", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeObjectiveEvaluationOutputsResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeObjectiveEvaluationProgress(self, request):
        r"""获取客观评测推理进度

        :param request: Request instance for DescribeObjectiveEvaluationProgress.
        :type request: :class:`tencentcloud.tione.v20211111.models.DescribeObjectiveEvaluationProgressRequest`
        :rtype: :class:`tencentcloud.tione.v20211111.models.DescribeObjectiveEvaluationProgressResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeObjectiveEvaluationProgress", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeObjectiveEvaluationProgressResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeObjectiveEvaluationReuseCandidates(self, request):
        r"""获取自动评测复用已有结果的 execution 候选

        :param request: Request instance for DescribeObjectiveEvaluationReuseCandidates.
        :type request: :class:`tencentcloud.tione.v20211111.models.DescribeObjectiveEvaluationReuseCandidatesRequest`
        :rtype: :class:`tencentcloud.tione.v20211111.models.DescribeObjectiveEvaluationReuseCandidatesResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeObjectiveEvaluationReuseCandidates", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeObjectiveEvaluationReuseCandidatesResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeObjectiveEvaluations(self, request):
        r"""获取客观评测任务列表

        :param request: Request instance for DescribeObjectiveEvaluations.
        :type request: :class:`tencentcloud.tione.v20211111.models.DescribeObjectiveEvaluationsRequest`
        :rtype: :class:`tencentcloud.tione.v20211111.models.DescribeObjectiveEvaluationsResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeObjectiveEvaluations", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeObjectiveEvaluationsResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribePerformanceEvaluation(self, request):
        r"""获取性能评测详情

        :param request: Request instance for DescribePerformanceEvaluation.
        :type request: :class:`tencentcloud.tione.v20211111.models.DescribePerformanceEvaluationRequest`
        :rtype: :class:`tencentcloud.tione.v20211111.models.DescribePerformanceEvaluationResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribePerformanceEvaluation", params, headers=headers)
            response = json.loads(body)
            model = models.DescribePerformanceEvaluationResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribePerformanceEvaluationList(self, request):
        r"""获取性能评测任务列表

        :param request: Request instance for DescribePerformanceEvaluationList.
        :type request: :class:`tencentcloud.tione.v20211111.models.DescribePerformanceEvaluationListRequest`
        :rtype: :class:`tencentcloud.tione.v20211111.models.DescribePerformanceEvaluationListResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribePerformanceEvaluationList", params, headers=headers)
            response = json.loads(body)
            model = models.DescribePerformanceEvaluationListResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribePerformanceEvaluationMetrics(self, request):
        r"""获取性能评测整体结果

        :param request: Request instance for DescribePerformanceEvaluationMetrics.
        :type request: :class:`tencentcloud.tione.v20211111.models.DescribePerformanceEvaluationMetricsRequest`
        :rtype: :class:`tencentcloud.tione.v20211111.models.DescribePerformanceEvaluationMetricsResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribePerformanceEvaluationMetrics", params, headers=headers)
            response = json.loads(body)
            model = models.DescribePerformanceEvaluationMetricsResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribePerformanceEvaluationOutputs(self, request):
        r"""获取性能评测结果下载链接

        :param request: Request instance for DescribePerformanceEvaluationOutputs.
        :type request: :class:`tencentcloud.tione.v20211111.models.DescribePerformanceEvaluationOutputsRequest`
        :rtype: :class:`tencentcloud.tione.v20211111.models.DescribePerformanceEvaluationOutputsResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribePerformanceEvaluationOutputs", params, headers=headers)
            response = json.loads(body)
            model = models.DescribePerformanceEvaluationOutputsResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribePerformanceEvaluationReuseCandidates(self, request):
        r"""获取性能评测复用已有结果的执行记录候选结果

        :param request: Request instance for DescribePerformanceEvaluationReuseCandidates.
        :type request: :class:`tencentcloud.tione.v20211111.models.DescribePerformanceEvaluationReuseCandidatesRequest`
        :rtype: :class:`tencentcloud.tione.v20211111.models.DescribePerformanceEvaluationReuseCandidatesResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribePerformanceEvaluationReuseCandidates", params, headers=headers)
            response = json.loads(body)
            model = models.DescribePerformanceEvaluationReuseCandidatesResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribePlatformImages(self, request):
        r"""查询平台镜像信息

        :param request: Request instance for DescribePlatformImages.
        :type request: :class:`tencentcloud.tione.v20211111.models.DescribePlatformImagesRequest`
        :rtype: :class:`tencentcloud.tione.v20211111.models.DescribePlatformImagesResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribePlatformImages", params, headers=headers)
            response = json.loads(body)
            model = models.DescribePlatformImagesResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribePresetImageList(self, request):
        r"""该接口用于查询内置镜像列表

        :param request: Request instance for DescribePresetImageList.
        :type request: :class:`tencentcloud.tione.v20211111.models.DescribePresetImageListRequest`
        :rtype: :class:`tencentcloud.tione.v20211111.models.DescribePresetImageListResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribePresetImageList", params, headers=headers)
            response = json.loads(body)
            model = models.DescribePresetImageListResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribePublicAlgoVersionList(self, request):
        r"""公共算法版本列表

        :param request: Request instance for DescribePublicAlgoVersionList.
        :type request: :class:`tencentcloud.tione.v20211111.models.DescribePublicAlgoVersionListRequest`
        :rtype: :class:`tencentcloud.tione.v20211111.models.DescribePublicAlgoVersionListResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribePublicAlgoVersionList", params, headers=headers)
            response = json.loads(body)
            model = models.DescribePublicAlgoVersionListResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeRole(self, request):
        r"""获取角色详情

        :param request: Request instance for DescribeRole.
        :type request: :class:`tencentcloud.tione.v20211111.models.DescribeRoleRequest`
        :rtype: :class:`tencentcloud.tione.v20211111.models.DescribeRoleResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeRole", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeRoleResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeRoleUsers(self, request):
        r"""获取角色下已授权的用户列表

        :param request: Request instance for DescribeRoleUsers.
        :type request: :class:`tencentcloud.tione.v20211111.models.DescribeRoleUsersRequest`
        :rtype: :class:`tencentcloud.tione.v20211111.models.DescribeRoleUsersResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeRoleUsers", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeRoleUsersResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeRoles(self, request):
        r"""获取角色列表

        :param request: Request instance for DescribeRoles.
        :type request: :class:`tencentcloud.tione.v20211111.models.DescribeRolesRequest`
        :rtype: :class:`tencentcloud.tione.v20211111.models.DescribeRolesResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeRoles", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeRolesResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeScoringDetail(self, request):
        r"""获取打分页面的信息

        :param request: Request instance for DescribeScoringDetail.
        :type request: :class:`tencentcloud.tione.v20211111.models.DescribeScoringDetailRequest`
        :rtype: :class:`tencentcloud.tione.v20211111.models.DescribeScoringDetailResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeScoringDetail", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeScoringDetailResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeSubAccountLinuxUserInfos(self, request):
        r"""批量查询子账号Linux用户信息

        :param request: Request instance for DescribeSubAccountLinuxUserInfos.
        :type request: :class:`tencentcloud.tione.v20211111.models.DescribeSubAccountLinuxUserInfosRequest`
        :rtype: :class:`tencentcloud.tione.v20211111.models.DescribeSubAccountLinuxUserInfosResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeSubAccountLinuxUserInfos", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeSubAccountLinuxUserInfosResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeSubjectiveEvaluation(self, request):
        r"""获取主观评测详情

        :param request: Request instance for DescribeSubjectiveEvaluation.
        :type request: :class:`tencentcloud.tione.v20211111.models.DescribeSubjectiveEvaluationRequest`
        :rtype: :class:`tencentcloud.tione.v20211111.models.DescribeSubjectiveEvaluationResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeSubjectiveEvaluation", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeSubjectiveEvaluationResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeSubjectiveEvaluationOutputs(self, request):
        r"""获取主观评测模型推理输出

        :param request: Request instance for DescribeSubjectiveEvaluationOutputs.
        :type request: :class:`tencentcloud.tione.v20211111.models.DescribeSubjectiveEvaluationOutputsRequest`
        :rtype: :class:`tencentcloud.tione.v20211111.models.DescribeSubjectiveEvaluationOutputsResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeSubjectiveEvaluationOutputs", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeSubjectiveEvaluationOutputsResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeSubjectiveEvaluationProgress(self, request):
        r"""获取主观评测推理进度接口

        :param request: Request instance for DescribeSubjectiveEvaluationProgress.
        :type request: :class:`tencentcloud.tione.v20211111.models.DescribeSubjectiveEvaluationProgressRequest`
        :rtype: :class:`tencentcloud.tione.v20211111.models.DescribeSubjectiveEvaluationProgressResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeSubjectiveEvaluationProgress", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeSubjectiveEvaluationProgressResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeSubjectiveEvaluations(self, request):
        r"""获取主观评测任务列表

        :param request: Request instance for DescribeSubjectiveEvaluations.
        :type request: :class:`tencentcloud.tione.v20211111.models.DescribeSubjectiveEvaluationsRequest`
        :rtype: :class:`tencentcloud.tione.v20211111.models.DescribeSubjectiveEvaluationsResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeSubjectiveEvaluations", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeSubjectiveEvaluationsResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeTrainingModelVersion(self, request):
        r"""查询模型版本

        :param request: Request instance for DescribeTrainingModelVersion.
        :type request: :class:`tencentcloud.tione.v20211111.models.DescribeTrainingModelVersionRequest`
        :rtype: :class:`tencentcloud.tione.v20211111.models.DescribeTrainingModelVersionResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeTrainingModelVersion", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeTrainingModelVersionResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeTrainingModelVersions(self, request):
        r"""模型版本列表

        :param request: Request instance for DescribeTrainingModelVersions.
        :type request: :class:`tencentcloud.tione.v20211111.models.DescribeTrainingModelVersionsRequest`
        :rtype: :class:`tencentcloud.tione.v20211111.models.DescribeTrainingModelVersionsResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeTrainingModelVersions", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeTrainingModelVersionsResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeTrainingTask(self, request):
        r"""训练任务详情

        :param request: Request instance for DescribeTrainingTask.
        :type request: :class:`tencentcloud.tione.v20211111.models.DescribeTrainingTaskRequest`
        :rtype: :class:`tencentcloud.tione.v20211111.models.DescribeTrainingTaskResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeTrainingTask", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeTrainingTaskResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeTrainingTaskPodUrl(self, request):
        r"""获取单个训练任务实例的登录链接

        :param request: Request instance for DescribeTrainingTaskPodUrl.
        :type request: :class:`tencentcloud.tione.v20211111.models.DescribeTrainingTaskPodUrlRequest`
        :rtype: :class:`tencentcloud.tione.v20211111.models.DescribeTrainingTaskPodUrlResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeTrainingTaskPodUrl", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeTrainingTaskPodUrlResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeTrainingTaskPods(self, request):
        r"""训练任务pod列表

        :param request: Request instance for DescribeTrainingTaskPods.
        :type request: :class:`tencentcloud.tione.v20211111.models.DescribeTrainingTaskPodsRequest`
        :rtype: :class:`tencentcloud.tione.v20211111.models.DescribeTrainingTaskPodsResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeTrainingTaskPods", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeTrainingTaskPodsResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeTrainingTasks(self, request):
        r"""训练任务列表

        :param request: Request instance for DescribeTrainingTasks.
        :type request: :class:`tencentcloud.tione.v20211111.models.DescribeTrainingTasksRequest`
        :rtype: :class:`tencentcloud.tione.v20211111.models.DescribeTrainingTasksResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeTrainingTasks", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeTrainingTasksResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeUploadedAggregatedMetricsConfig(self, request):
        r"""获取已上传文件解析后的指标配置

        :param request: Request instance for DescribeUploadedAggregatedMetricsConfig.
        :type request: :class:`tencentcloud.tione.v20211111.models.DescribeUploadedAggregatedMetricsConfigRequest`
        :rtype: :class:`tencentcloud.tione.v20211111.models.DescribeUploadedAggregatedMetricsConfigResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeUploadedAggregatedMetricsConfig", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeUploadedAggregatedMetricsConfigResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeUploadedAggregatedMetricsFiles(self, request):
        r"""获取已上传的聚合指标配置文件

        :param request: Request instance for DescribeUploadedAggregatedMetricsFiles.
        :type request: :class:`tencentcloud.tione.v20211111.models.DescribeUploadedAggregatedMetricsFilesRequest`
        :rtype: :class:`tencentcloud.tione.v20211111.models.DescribeUploadedAggregatedMetricsFilesResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeUploadedAggregatedMetricsFiles", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeUploadedAggregatedMetricsFilesResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeUploadedDatasetMetricsConfig(self, request):
        r"""获取已上传文件解析后的指标配置

        :param request: Request instance for DescribeUploadedDatasetMetricsConfig.
        :type request: :class:`tencentcloud.tione.v20211111.models.DescribeUploadedDatasetMetricsConfigRequest`
        :rtype: :class:`tencentcloud.tione.v20211111.models.DescribeUploadedDatasetMetricsConfigResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeUploadedDatasetMetricsConfig", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeUploadedDatasetMetricsConfigResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeUploadedDatasetMetricsFiles(self, request):
        r"""获取已上传的指标配置文件

        :param request: Request instance for DescribeUploadedDatasetMetricsFiles.
        :type request: :class:`tencentcloud.tione.v20211111.models.DescribeUploadedDatasetMetricsFilesRequest`
        :rtype: :class:`tencentcloud.tione.v20211111.models.DescribeUploadedDatasetMetricsFilesResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeUploadedDatasetMetricsFiles", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeUploadedDatasetMetricsFilesResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeWorkspace(self, request):
        r"""查询工作空间详情

        :param request: Request instance for DescribeWorkspace.
        :type request: :class:`tencentcloud.tione.v20211111.models.DescribeWorkspaceRequest`
        :rtype: :class:`tencentcloud.tione.v20211111.models.DescribeWorkspaceResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeWorkspace", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeWorkspaceResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeWorkspaceMembers(self, request):
        r"""查询空间成员列表

        :param request: Request instance for DescribeWorkspaceMembers.
        :type request: :class:`tencentcloud.tione.v20211111.models.DescribeWorkspaceMembersRequest`
        :rtype: :class:`tencentcloud.tione.v20211111.models.DescribeWorkspaceMembersResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeWorkspaceMembers", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeWorkspaceMembersResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeWorkspaceQuotaUsage(self, request):
        r"""## DescribeWorkspaceQuotaUsage 接口文档

        ### 接口描述
        查询工作空间配额用量信息。该接口用于查询指定工作空间下某个子账号的配额使用情况，支持多种配额类型（CBS存储配额、Notebook开发机数量配额、托管按量资源规格限制）。

        ### 错误码

        | 错误码 | 说明 |
        |--------|------|
        | InvalidParameterValue | 参数值无效（如必填参数为空、QuotaType不在枚举范围内） |
        | FailedOperation.QueryDatabaseFail | 数据库查询失败 |

        ### 示例

        **请求示例**：
        ```json
        {
          "QuotaType": "Notebook",
          "SupervisorUin": "100012345678",
          "SupervisorSubUin": "100012345679",
          "TiProjectId": "ti-proj-123456"
        }
        ```

        **响应示例**：
        ```json
        {
          "QuotaType": "Notebook",
          "QuotaEnabled": true,
          "TotalQuota": 10,
          "UsedQuota": 3,
        }
        ```

        :param request: Request instance for DescribeWorkspaceQuotaUsage.
        :type request: :class:`tencentcloud.tione.v20211111.models.DescribeWorkspaceQuotaUsageRequest`
        :rtype: :class:`tencentcloud.tione.v20211111.models.DescribeWorkspaceQuotaUsageResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeWorkspaceQuotaUsage", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeWorkspaceQuotaUsageResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeWorkspaceQuotas(self, request):
        r"""# DescribeWorkspaceQuotas 接口文档

        ## 接口描述

        查询指定工作空间下的配额配置和配额列表。该接口用于获取主账号在某个工作空间下的配额管理配置，包括是否启用配额管理、默认配额值以及针对子账号或用户组的具体配额分配情况。

        支持三种配额类型：
        - **CBS**：CBS存储配额管理
        - **Notebook**：开发机数量配额管理
        - **PostPaySpec**：托管按量资源规格限制



        ## 请求参数

        ### 公共参数（HTTP Header）
        | 参数名 | 类型 | 必填 | 描述 |
        |--------|------|------|------|
        | X-TC-Uin | string | 是 | 主账号Uin |
        | X-TC-ProjectId | uint32 | 是 | 工作空间ID |

        ### 请求体参数
        | 参数名 | 类型 | 必填 | 描述 |
        |--------|------|------|------|
        | QuotaType | string | 是 | 配额类型，可选值：<br>- `CBS`：CBS存储配额<br>- `Notebook`：开发机数量配额<br>- `PostPaySpec`：托管按量资源规格限制 |

        ## 响应参数

        | 参数名 | 类型 | 描述 |
        |--------|------|------|
        | QuotaType | string | 配额类型 |
        | QuotaEnabled | bool | 是否启用配额管理功能 |
        | DefaultQuota | WorkspaceQuota | 默认配额配置（当QuotaEnabled为false时为空对象） |
        | Quotas | ][WorkspaceQuota | 配额列表，包含所有子账号或用户组的配额配置（仅当QuotaEnabled为true时返回） |

        ### WorkspaceQuota

        | 参数名 | 类型 | 描述 |
        |--------|------|------|
        | Id | string | 配额ID，格式：<br>- 用户配额：`{quota_type}-{uin}-{subuin}-{TiProjectId}`<br>- 用户组配额：`{quota_type}-{uin}-{groupid}-{TiProjectId}`<br>- 默认配额：`{quota_type}-{uin}-default-{TiProjectId}` |
        | QuotaType | string | 配额类型 |
        | Uin | string | 主账号Uin |
        | SubUin | string | 子账号Uin（当TargetType为USER时有值） |
        | SubUinName | string | 子账号名称（当TargetType为USER时有值） |
        | QuotaValue | uint32 | 配额值：<br>- CBS：容量（GiB），默认100，范围10-10000<br>- Notebook：数量（个），默认1，范围1-999<br>- PostPaySpec：无意义，关注QuotaData字段 |
        | QuotaData | []string | 配额数据（JSON数组格式）：<br>- 当QuotaType为PostPaySpec时，存储允许使用的规格ID列表 |
        | TargetType | string | 配额目标类型：<br>- `USER`：用户配额<br>- `USER_GROUP`：用户组配额 |
        | GroupId | string | 用户组ID（当TargetType为USER_GROUP时有值） |
        | GroupName | string | 用户组名称（当TargetType为USER_GROUP时有值） |
        | TiProjectId | string | 工作空间ID |

        ## 业务逻辑

        1. **参数校验**：验证QuotaType参数是否合法
        2. **查询配额配置**：根据主账号Uin、工作空间ID和配额类型查询配额配置
        3. **配置不存在**：
           - 返回系统默认的配额启用状态和默认配额值
           - CBS默认启用，默认值100GiB
           - Notebook默认启用，默认值1个
           - PostPaySpec默认不启用
        4. **配置存在但未启用**：
           - QuotaEnabled返回false
           - DefaultQuota返回空对象
           - Quotas不返回
        5. **配置存在且已启用**：
           - QuotaEnabled返回true
           - DefaultQuota返回配置的默认配额值
           - Quotas返回所有子账号或用户组的配额列表
           - 自动反序列化QuotaData字段（JSON数组）

        ## 使用场景

        1. **配额管理页面初始化**：获取当前工作空间的配额配置状态
        2. **配额列表展示**：展示所有子账号或用户组的配额分配情况
        3. **配额编辑前查询**：在修改配额前获取当前配置
        4. **权限控制判断**：判断是否启用了配额管理功能

        ## 错误码

        | 错误码 | 描述 | 解决方案 |
        |--------|------|----------|
        | InvalidParameterValue | 参数值错误 | 检查QuotaType参数是否为合法值（CBS/Notebook/PostPaySpec） |
        | FailedOperation.QueryDatabaseFail | 数据库查询失败 | 稍后重试或联系管理员 |

        ## 请求示例

        ```json
        {
          "QuotaType": "CBS"
        }
        ```

        **HTTP Header:**
        ```
        X-TC-Uin: 100012345678
        X-TC-ProjectId: 123456
        ```

        ## 响应示例

        ### 示例1：配额已启用且有配额列表

        ```json
        {
          "QuotaType": "CBS",
          "QuotaEnabled": true,
          "DefaultQuota": {
            "Id": "CBS-100012345678-default-123456",
            "QuotaType": "CBS",
            "Uin": "100012345678",
            "SubUin": "",
            "SubUinName": "",
            "QuotaValue": 100,
            "QuotaData": [],
            "TargetType": "",
            "GroupId": "",
            "GroupName": "",
            "TiProjectId": "123456"
          },
          "Quotas": [
            {
              "Id": "CBS-100012345678-100012345679-123456",
              "QuotaType": "CBS",
              "Uin": "100012345678",
              "SubUin": "100012345679",
              "SubUinName": "张三",
              "QuotaValue": 200,
              "QuotaData": [],
              "TargetType": "USER",
              "GroupId": "",
              "GroupName": "",
              "TiProjectId": "123456"
            },
            {
              "Id": "CBS-100012345678-group001-123456",
              "QuotaType": "CBS",
              "Uin": "100012345678",
              "SubUin": "",
              "SubUinName": "",
              "QuotaValue": 500,
              "QuotaData": [],
              "TargetType": "USER_GROUP",
              "GroupId": "group001",
              "GroupName": "开发组",
              "TiProjectId": "123456"
            }
          ]
        }
        ```

        ### 示例2：配额未启用

        ```json
        {
          "QuotaType": "PostPaySpec",
          "QuotaEnabled": false,
          "DefaultQuota": {},
          "Quotas": []
        }
        ```

        ### 示例3：PostPaySpec类型配额（带QuotaData）

        ```json
        {
          "QuotaType": "PostPaySpec",
          "QuotaEnabled": true,
          "DefaultQuota": {
            "Id": "PostPaySpec-100012345678-default-123456",
            "QuotaType": "PostPaySpec",
            "Uin": "100012345678",
            "SubUin": "",
            "SubUinName": "",
            "QuotaValue": 0,
            "QuotaData": ["spec-001", "spec-002", "spec-003"],
            "TargetType": "",
            "GroupId": "",
            "GroupName": "",
            "TiProjectId": "123456"
          },
          "Quotas": [
            {
              "Id": "PostPaySpec-100012345678-100012345679-123456",
              "QuotaType": "PostPaySpec",
              "Uin": "100012345678",
              "SubUin": "100012345679",
              "SubUinName": "李四",
              "QuotaValue": 0,
              "QuotaData": ["spec-001", "spec-002"],
              "TargetType": "USER",
              "GroupId": "",
              "GroupName": "",
              "TiProjectId": "123456"
            }
          ]
        }
        ```

        ## 注意事项

        1. **配额继承规则**：
           - 如果子账号或用户组没有单独配置配额，则使用DefaultQuota的值
           - 用户组配额优先级高于默认配额，用户配额优先级最高

        2. **QuotaData字段**：
           - 仅在QuotaType为PostPaySpec时有实际意义
           - 存储的是允许使用的规格ID列表
           - 其他类型的配额该字段为空数组

        3. **TargetType字段**：
           - DefaultQuota的TargetType为空字符串
           - Quotas列表中的每个配额都有明确的TargetType

        4. **配额值单位**：
           - CBS配额：GiB（1 GiB = 1024 MiB）
           - Notebook配额：个数

        5. **性能优化**：
           - 接口会一次性返回所有配额列表，避免多次查询
           - 建议前端做好缓存，减少重复请求

        :param request: Request instance for DescribeWorkspaceQuotas.
        :type request: :class:`tencentcloud.tione.v20211111.models.DescribeWorkspaceQuotasRequest`
        :rtype: :class:`tencentcloud.tione.v20211111.models.DescribeWorkspaceQuotasResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeWorkspaceQuotas", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeWorkspaceQuotasResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeWorkspaces(self, request):
        r"""查询工作空间列表

        :param request: Request instance for DescribeWorkspaces.
        :type request: :class:`tencentcloud.tione.v20211111.models.DescribeWorkspacesRequest`
        :rtype: :class:`tencentcloud.tione.v20211111.models.DescribeWorkspacesResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeWorkspaces", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeWorkspacesResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DestroyBillingResource(self, request):
        r"""释放资源组节点; 适用场景：运行中和异常状态的节点

        :param request: Request instance for DestroyBillingResource.
        :type request: :class:`tencentcloud.tione.v20211111.models.DestroyBillingResourceRequest`
        :rtype: :class:`tencentcloud.tione.v20211111.models.DestroyBillingResourceResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DestroyBillingResource", params, headers=headers)
            response = json.loads(body)
            model = models.DestroyBillingResourceResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def EnableTrainingTaskClsConfig(self, request):
        r"""开启CLS日志投递

        :param request: Request instance for EnableTrainingTaskClsConfig.
        :type request: :class:`tencentcloud.tione.v20211111.models.EnableTrainingTaskClsConfigRequest`
        :rtype: :class:`tencentcloud.tione.v20211111.models.EnableTrainingTaskClsConfigResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("EnableTrainingTaskClsConfig", params, headers=headers)
            response = json.loads(body)
            model = models.EnableTrainingTaskClsConfigResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def ModifyBaseline(self, request):
        r"""编辑基线标准

        :param request: Request instance for ModifyBaseline.
        :type request: :class:`tencentcloud.tione.v20211111.models.ModifyBaselineRequest`
        :rtype: :class:`tencentcloud.tione.v20211111.models.ModifyBaselineResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("ModifyBaseline", params, headers=headers)
            response = json.loads(body)
            model = models.ModifyBaselineResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def ModifyBillingResourceGroup(self, request):
        r"""更新资源组名称以及标签绑定

        :param request: Request instance for ModifyBillingResourceGroup.
        :type request: :class:`tencentcloud.tione.v20211111.models.ModifyBillingResourceGroupRequest`
        :rtype: :class:`tencentcloud.tione.v20211111.models.ModifyBillingResourceGroupResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("ModifyBillingResourceGroup", params, headers=headers)
            response = json.loads(body)
            model = models.ModifyBillingResourceGroupResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def ModifyBillingResourceGroupAttachedWorkspaces(self, request):
        r"""修改资源组关联的工作空间列表

        :param request: Request instance for ModifyBillingResourceGroupAttachedWorkspaces.
        :type request: :class:`tencentcloud.tione.v20211111.models.ModifyBillingResourceGroupAttachedWorkspacesRequest`
        :rtype: :class:`tencentcloud.tione.v20211111.models.ModifyBillingResourceGroupAttachedWorkspacesResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("ModifyBillingResourceGroupAttachedWorkspaces", params, headers=headers)
            response = json.loads(body)
            model = models.ModifyBillingResourceGroupAttachedWorkspacesResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def ModifyBillingResourceGroupContainerNetwork(self, request):
        r"""更新第三方资源组独立容器网络配置

        :param request: Request instance for ModifyBillingResourceGroupContainerNetwork.
        :type request: :class:`tencentcloud.tione.v20211111.models.ModifyBillingResourceGroupContainerNetworkRequest`
        :rtype: :class:`tencentcloud.tione.v20211111.models.ModifyBillingResourceGroupContainerNetworkResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("ModifyBillingResourceGroupContainerNetwork", params, headers=headers)
            response = json.loads(body)
            model = models.ModifyBillingResourceGroupContainerNetworkResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def ModifyBillingResourceGroupEnableModels(self, request):
        r"""更新资源组可用模块

        :param request: Request instance for ModifyBillingResourceGroupEnableModels.
        :type request: :class:`tencentcloud.tione.v20211111.models.ModifyBillingResourceGroupEnableModelsRequest`
        :rtype: :class:`tencentcloud.tione.v20211111.models.ModifyBillingResourceGroupEnableModelsResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("ModifyBillingResourceGroupEnableModels", params, headers=headers)
            response = json.loads(body)
            model = models.ModifyBillingResourceGroupEnableModelsResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def ModifyBillingResourceGroupHotBackup(self, request):
        r"""更新是否热备资源组

        :param request: Request instance for ModifyBillingResourceGroupHotBackup.
        :type request: :class:`tencentcloud.tione.v20211111.models.ModifyBillingResourceGroupHotBackupRequest`
        :rtype: :class:`tencentcloud.tione.v20211111.models.ModifyBillingResourceGroupHotBackupResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("ModifyBillingResourceGroupHotBackup", params, headers=headers)
            response = json.loads(body)
            model = models.ModifyBillingResourceGroupHotBackupResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def ModifyBillingResourceGroupPresetResource(self, request):
        r"""更新资源组预设资源

        :param request: Request instance for ModifyBillingResourceGroupPresetResource.
        :type request: :class:`tencentcloud.tione.v20211111.models.ModifyBillingResourceGroupPresetResourceRequest`
        :rtype: :class:`tencentcloud.tione.v20211111.models.ModifyBillingResourceGroupPresetResourceResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("ModifyBillingResourceGroupPresetResource", params, headers=headers)
            response = json.loads(body)
            model = models.ModifyBillingResourceGroupPresetResourceResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def ModifyBillingResourceGroupQuota(self, request):
        r"""修改资源组配额

        :param request: Request instance for ModifyBillingResourceGroupQuota.
        :type request: :class:`tencentcloud.tione.v20211111.models.ModifyBillingResourceGroupQuotaRequest`
        :rtype: :class:`tencentcloud.tione.v20211111.models.ModifyBillingResourceGroupQuotaResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("ModifyBillingResourceGroupQuota", params, headers=headers)
            response = json.loads(body)
            model = models.ModifyBillingResourceGroupQuotaResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def ModifyBillingResourceGroupScheduleStrategy(self, request):
        r"""更新资源组资源出借范围、调度策略、回收策略

        :param request: Request instance for ModifyBillingResourceGroupScheduleStrategy.
        :type request: :class:`tencentcloud.tione.v20211111.models.ModifyBillingResourceGroupScheduleStrategyRequest`
        :rtype: :class:`tencentcloud.tione.v20211111.models.ModifyBillingResourceGroupScheduleStrategyResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("ModifyBillingResourceGroupScheduleStrategy", params, headers=headers)
            response = json.loads(body)
            model = models.ModifyBillingResourceGroupScheduleStrategyResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def ModifyBillingResourceGroupSpaceEditEnabled(self, request):
        r"""修改资源组空间内编辑开关

        :param request: Request instance for ModifyBillingResourceGroupSpaceEditEnabled.
        :type request: :class:`tencentcloud.tione.v20211111.models.ModifyBillingResourceGroupSpaceEditEnabledRequest`
        :rtype: :class:`tencentcloud.tione.v20211111.models.ModifyBillingResourceGroupSpaceEditEnabledResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("ModifyBillingResourceGroupSpaceEditEnabled", params, headers=headers)
            response = json.loads(body)
            model = models.ModifyBillingResourceGroupSpaceEditEnabledResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def ModifyEvaluationModelInfo(self, request):
        r"""编辑待评测模型服务配置；按供应商编辑与单独编辑模型互斥，Supplier 与 ModelInfo 必须且只能填写一个

        :param request: Request instance for ModifyEvaluationModelInfo.
        :type request: :class:`tencentcloud.tione.v20211111.models.ModifyEvaluationModelInfoRequest`
        :rtype: :class:`tencentcloud.tione.v20211111.models.ModifyEvaluationModelInfoResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("ModifyEvaluationModelInfo", params, headers=headers)
            response = json.loads(body)
            model = models.ModifyEvaluationModelInfoResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def ModifyEvaluationSet(self, request):
        r"""编辑评测项

        :param request: Request instance for ModifyEvaluationSet.
        :type request: :class:`tencentcloud.tione.v20211111.models.ModifyEvaluationSetRequest`
        :rtype: :class:`tencentcloud.tione.v20211111.models.ModifyEvaluationSetResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("ModifyEvaluationSet", params, headers=headers)
            response = json.loads(body)
            model = models.ModifyEvaluationSetResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def ModifyEvaluationTemplate(self, request):
        r"""编辑评测模板

        :param request: Request instance for ModifyEvaluationTemplate.
        :type request: :class:`tencentcloud.tione.v20211111.models.ModifyEvaluationTemplateRequest`
        :rtype: :class:`tencentcloud.tione.v20211111.models.ModifyEvaluationTemplateResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("ModifyEvaluationTemplate", params, headers=headers)
            response = json.loads(body)
            model = models.ModifyEvaluationTemplateResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def ModifyModelService(self, request):
        r"""用于更新模型服务

        :param request: Request instance for ModifyModelService.
        :type request: :class:`tencentcloud.tione.v20211111.models.ModifyModelServiceRequest`
        :rtype: :class:`tencentcloud.tione.v20211111.models.ModifyModelServiceResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("ModifyModelService", params, headers=headers)
            response = json.loads(body)
            model = models.ModifyModelServiceResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def ModifyModelServiceAuthToken(self, request):
        r"""修改一个 AuthToken

        :param request: Request instance for ModifyModelServiceAuthToken.
        :type request: :class:`tencentcloud.tione.v20211111.models.ModifyModelServiceAuthTokenRequest`
        :rtype: :class:`tencentcloud.tione.v20211111.models.ModifyModelServiceAuthTokenResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("ModifyModelServiceAuthToken", params, headers=headers)
            response = json.loads(body)
            model = models.ModifyModelServiceAuthTokenResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def ModifyModelServiceAuthorization(self, request):
        r"""修改服务鉴权配置

        :param request: Request instance for ModifyModelServiceAuthorization.
        :type request: :class:`tencentcloud.tione.v20211111.models.ModifyModelServiceAuthorizationRequest`
        :rtype: :class:`tencentcloud.tione.v20211111.models.ModifyModelServiceAuthorizationResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("ModifyModelServiceAuthorization", params, headers=headers)
            response = json.loads(body)
            model = models.ModifyModelServiceAuthorizationResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def ModifyNotebook(self, request):
        r"""修改Notebook

        :param request: Request instance for ModifyNotebook.
        :type request: :class:`tencentcloud.tione.v20211111.models.ModifyNotebookRequest`
        :rtype: :class:`tencentcloud.tione.v20211111.models.ModifyNotebookResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("ModifyNotebook", params, headers=headers)
            response = json.loads(body)
            model = models.ModifyNotebookResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def ModifyNotebookTags(self, request):
        r"""修改Notebook标签

        :param request: Request instance for ModifyNotebookTags.
        :type request: :class:`tencentcloud.tione.v20211111.models.ModifyNotebookTagsRequest`
        :rtype: :class:`tencentcloud.tione.v20211111.models.ModifyNotebookTagsResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("ModifyNotebookTags", params, headers=headers)
            response = json.loads(body)
            model = models.ModifyNotebookTagsResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def ModifyObjectiveEvaluation(self, request):
        r"""编辑客观评测接口

        :param request: Request instance for ModifyObjectiveEvaluation.
        :type request: :class:`tencentcloud.tione.v20211111.models.ModifyObjectiveEvaluationRequest`
        :rtype: :class:`tencentcloud.tione.v20211111.models.ModifyObjectiveEvaluationResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("ModifyObjectiveEvaluation", params, headers=headers)
            response = json.loads(body)
            model = models.ModifyObjectiveEvaluationResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def ModifyObjectiveEvaluationMetricsWeights(self, request):
        r"""修改评测整体指标权重

        :param request: Request instance for ModifyObjectiveEvaluationMetricsWeights.
        :type request: :class:`tencentcloud.tione.v20211111.models.ModifyObjectiveEvaluationMetricsWeightsRequest`
        :rtype: :class:`tencentcloud.tione.v20211111.models.ModifyObjectiveEvaluationMetricsWeightsResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("ModifyObjectiveEvaluationMetricsWeights", params, headers=headers)
            response = json.loads(body)
            model = models.ModifyObjectiveEvaluationMetricsWeightsResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def ModifyObjectiveEvaluationName(self, request):
        r"""修改客观评测名称

        :param request: Request instance for ModifyObjectiveEvaluationName.
        :type request: :class:`tencentcloud.tione.v20211111.models.ModifyObjectiveEvaluationNameRequest`
        :rtype: :class:`tencentcloud.tione.v20211111.models.ModifyObjectiveEvaluationNameResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("ModifyObjectiveEvaluationName", params, headers=headers)
            response = json.loads(body)
            model = models.ModifyObjectiveEvaluationNameResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def ModifyObjevalTags(self, request):
        r"""修改客观评测任务标签

        :param request: Request instance for ModifyObjevalTags.
        :type request: :class:`tencentcloud.tione.v20211111.models.ModifyObjevalTagsRequest`
        :rtype: :class:`tencentcloud.tione.v20211111.models.ModifyObjevalTagsResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("ModifyObjevalTags", params, headers=headers)
            response = json.loads(body)
            model = models.ModifyObjevalTagsResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def ModifyPerformanceEvaluation(self, request):
        r"""修改性能评测接口

        :param request: Request instance for ModifyPerformanceEvaluation.
        :type request: :class:`tencentcloud.tione.v20211111.models.ModifyPerformanceEvaluationRequest`
        :rtype: :class:`tencentcloud.tione.v20211111.models.ModifyPerformanceEvaluationResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("ModifyPerformanceEvaluation", params, headers=headers)
            response = json.loads(body)
            model = models.ModifyPerformanceEvaluationResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def ModifyPerformanceEvaluationConclusionConfig(self, request):
        r"""编辑性能评测任务最终指标配置

        :param request: Request instance for ModifyPerformanceEvaluationConclusionConfig.
        :type request: :class:`tencentcloud.tione.v20211111.models.ModifyPerformanceEvaluationConclusionConfigRequest`
        :rtype: :class:`tencentcloud.tione.v20211111.models.ModifyPerformanceEvaluationConclusionConfigResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("ModifyPerformanceEvaluationConclusionConfig", params, headers=headers)
            response = json.loads(body)
            model = models.ModifyPerformanceEvaluationConclusionConfigResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def ModifyRole(self, request):
        r"""修改自定义角色

        :param request: Request instance for ModifyRole.
        :type request: :class:`tencentcloud.tione.v20211111.models.ModifyRoleRequest`
        :rtype: :class:`tencentcloud.tione.v20211111.models.ModifyRoleResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("ModifyRole", params, headers=headers)
            response = json.loads(body)
            model = models.ModifyRoleResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def ModifyRoleAccessRules(self, request):
        r"""修改自定义角色的权限规则

        :param request: Request instance for ModifyRoleAccessRules.
        :type request: :class:`tencentcloud.tione.v20211111.models.ModifyRoleAccessRulesRequest`
        :rtype: :class:`tencentcloud.tione.v20211111.models.ModifyRoleAccessRulesResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("ModifyRoleAccessRules", params, headers=headers)
            response = json.loads(body)
            model = models.ModifyRoleAccessRulesResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def ModifyRoleUserGrant(self, request):
        r"""修改角色下用户的授权状态

        :param request: Request instance for ModifyRoleUserGrant.
        :type request: :class:`tencentcloud.tione.v20211111.models.ModifyRoleUserGrantRequest`
        :rtype: :class:`tencentcloud.tione.v20211111.models.ModifyRoleUserGrantResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("ModifyRoleUserGrant", params, headers=headers)
            response = json.loads(body)
            model = models.ModifyRoleUserGrantResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def ModifyServiceGroupWeights(self, request):
        r"""更新推理服务组流量分配

        :param request: Request instance for ModifyServiceGroupWeights.
        :type request: :class:`tencentcloud.tione.v20211111.models.ModifyServiceGroupWeightsRequest`
        :rtype: :class:`tencentcloud.tione.v20211111.models.ModifyServiceGroupWeightsResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("ModifyServiceGroupWeights", params, headers=headers)
            response = json.loads(body)
            model = models.ModifyServiceGroupWeightsResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def ModifySubevalTags(self, request):
        r"""修改主观评测任务标签

        :param request: Request instance for ModifySubevalTags.
        :type request: :class:`tencentcloud.tione.v20211111.models.ModifySubevalTagsRequest`
        :rtype: :class:`tencentcloud.tione.v20211111.models.ModifySubevalTagsResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("ModifySubevalTags", params, headers=headers)
            response = json.loads(body)
            model = models.ModifySubevalTagsResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def ModifySubjectiveEvaluation(self, request):
        r"""编辑主观评测接口

        :param request: Request instance for ModifySubjectiveEvaluation.
        :type request: :class:`tencentcloud.tione.v20211111.models.ModifySubjectiveEvaluationRequest`
        :rtype: :class:`tencentcloud.tione.v20211111.models.ModifySubjectiveEvaluationResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("ModifySubjectiveEvaluation", params, headers=headers)
            response = json.loads(body)
            model = models.ModifySubjectiveEvaluationResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def ModifySubjectiveEvaluationName(self, request):
        r"""修改主观评测名称

        :param request: Request instance for ModifySubjectiveEvaluationName.
        :type request: :class:`tencentcloud.tione.v20211111.models.ModifySubjectiveEvaluationNameRequest`
        :rtype: :class:`tencentcloud.tione.v20211111.models.ModifySubjectiveEvaluationNameResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("ModifySubjectiveEvaluationName", params, headers=headers)
            response = json.loads(body)
            model = models.ModifySubjectiveEvaluationNameResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def ModifyTrainingTaskSchedulingPolicy(self, request):
        r"""更新训练任务的调度策略

        :param request: Request instance for ModifyTrainingTaskSchedulingPolicy.
        :type request: :class:`tencentcloud.tione.v20211111.models.ModifyTrainingTaskSchedulingPolicyRequest`
        :rtype: :class:`tencentcloud.tione.v20211111.models.ModifyTrainingTaskSchedulingPolicyResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("ModifyTrainingTaskSchedulingPolicy", params, headers=headers)
            response = json.loads(body)
            model = models.ModifyTrainingTaskSchedulingPolicyResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def ModifyUserGrant(self, request):
        r"""更新用户授权

        :param request: Request instance for ModifyUserGrant.
        :type request: :class:`tencentcloud.tione.v20211111.models.ModifyUserGrantRequest`
        :rtype: :class:`tencentcloud.tione.v20211111.models.ModifyUserGrantResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("ModifyUserGrant", params, headers=headers)
            response = json.loads(body)
            model = models.ModifyUserGrantResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def ModifyWorkspaceMembers(self, request):
        r"""更新空间用户列表

        :param request: Request instance for ModifyWorkspaceMembers.
        :type request: :class:`tencentcloud.tione.v20211111.models.ModifyWorkspaceMembersRequest`
        :rtype: :class:`tencentcloud.tione.v20211111.models.ModifyWorkspaceMembersResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("ModifyWorkspaceMembers", params, headers=headers)
            response = json.loads(body)
            model = models.ModifyWorkspaceMembersResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def PushTrainingMetrics(self, request):
        r"""上报训练自定义指标

        :param request: Request instance for PushTrainingMetrics.
        :type request: :class:`tencentcloud.tione.v20211111.models.PushTrainingMetricsRequest`
        :rtype: :class:`tencentcloud.tione.v20211111.models.PushTrainingMetricsResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("PushTrainingMetrics", params, headers=headers)
            response = json.loads(body)
            model = models.PushTrainingMetricsResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def ReleaseBillingPostpaidSWInstances(self, request):
        r"""释放按量计费的纳管节点

        :param request: Request instance for ReleaseBillingPostpaidSWInstances.
        :type request: :class:`tencentcloud.tione.v20211111.models.ReleaseBillingPostpaidSWInstancesRequest`
        :rtype: :class:`tencentcloud.tione.v20211111.models.ReleaseBillingPostpaidSWInstancesResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("ReleaseBillingPostpaidSWInstances", params, headers=headers)
            response = json.loads(body)
            model = models.ReleaseBillingPostpaidSWInstancesResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def StartNotebook(self, request):
        r"""启动Notebook

        :param request: Request instance for StartNotebook.
        :type request: :class:`tencentcloud.tione.v20211111.models.StartNotebookRequest`
        :rtype: :class:`tencentcloud.tione.v20211111.models.StartNotebookResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("StartNotebook", params, headers=headers)
            response = json.loads(body)
            model = models.StartNotebookResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def StartTrainingTask(self, request):
        r"""启动模型训练任务

        :param request: Request instance for StartTrainingTask.
        :type request: :class:`tencentcloud.tione.v20211111.models.StartTrainingTaskRequest`
        :rtype: :class:`tencentcloud.tione.v20211111.models.StartTrainingTaskResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("StartTrainingTask", params, headers=headers)
            response = json.loads(body)
            model = models.StartTrainingTaskResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def StopModelAccelerateTask(self, request):
        r"""停止模型加速任务

        :param request: Request instance for StopModelAccelerateTask.
        :type request: :class:`tencentcloud.tione.v20211111.models.StopModelAccelerateTaskRequest`
        :rtype: :class:`tencentcloud.tione.v20211111.models.StopModelAccelerateTaskResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("StopModelAccelerateTask", params, headers=headers)
            response = json.loads(body)
            model = models.StopModelAccelerateTaskResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def StopNotebook(self, request):
        r"""停止Notebook

        :param request: Request instance for StopNotebook.
        :type request: :class:`tencentcloud.tione.v20211111.models.StopNotebookRequest`
        :rtype: :class:`tencentcloud.tione.v20211111.models.StopNotebookResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("StopNotebook", params, headers=headers)
            response = json.loads(body)
            model = models.StopNotebookResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def StopObjectiveEvaluation(self, request):
        r"""停止客观评测接口

        :param request: Request instance for StopObjectiveEvaluation.
        :type request: :class:`tencentcloud.tione.v20211111.models.StopObjectiveEvaluationRequest`
        :rtype: :class:`tencentcloud.tione.v20211111.models.StopObjectiveEvaluationResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("StopObjectiveEvaluation", params, headers=headers)
            response = json.loads(body)
            model = models.StopObjectiveEvaluationResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def StopPerformanceEvaluation(self, request):
        r"""停止性能评测接口

        :param request: Request instance for StopPerformanceEvaluation.
        :type request: :class:`tencentcloud.tione.v20211111.models.StopPerformanceEvaluationRequest`
        :rtype: :class:`tencentcloud.tione.v20211111.models.StopPerformanceEvaluationResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("StopPerformanceEvaluation", params, headers=headers)
            response = json.loads(body)
            model = models.StopPerformanceEvaluationResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def StopSubjectiveEvaluation(self, request):
        r"""停止主观评测接口

        :param request: Request instance for StopSubjectiveEvaluation.
        :type request: :class:`tencentcloud.tione.v20211111.models.StopSubjectiveEvaluationRequest`
        :rtype: :class:`tencentcloud.tione.v20211111.models.StopSubjectiveEvaluationResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("StopSubjectiveEvaluation", params, headers=headers)
            response = json.loads(body)
            model = models.StopSubjectiveEvaluationResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def StopTrainingTask(self, request):
        r"""停止模型训练任务

        :param request: Request instance for StopTrainingTask.
        :type request: :class:`tencentcloud.tione.v20211111.models.StopTrainingTaskRequest`
        :rtype: :class:`tencentcloud.tione.v20211111.models.StopTrainingTaskResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("StopTrainingTask", params, headers=headers)
            response = json.loads(body)
            model = models.StopTrainingTaskResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def SubmitEvaluationScore(self, request):
        r"""对在线服务的回复进行打分

        :param request: Request instance for SubmitEvaluationScore.
        :type request: :class:`tencentcloud.tione.v20211111.models.SubmitEvaluationScoreRequest`
        :rtype: :class:`tencentcloud.tione.v20211111.models.SubmitEvaluationScoreResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("SubmitEvaluationScore", params, headers=headers)
            response = json.loads(body)
            model = models.SubmitEvaluationScoreResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def UpdateDataSource(self, request):
        r"""更新数据源

        :param request: Request instance for UpdateDataSource.
        :type request: :class:`tencentcloud.tione.v20211111.models.UpdateDataSourceRequest`
        :rtype: :class:`tencentcloud.tione.v20211111.models.UpdateDataSourceResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("UpdateDataSource", params, headers=headers)
            response = json.loads(body)
            model = models.UpdateDataSourceResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def UpdateMountLimit(self, request):
        r"""创建挂载限制

        :param request: Request instance for UpdateMountLimit.
        :type request: :class:`tencentcloud.tione.v20211111.models.UpdateMountLimitRequest`
        :rtype: :class:`tencentcloud.tione.v20211111.models.UpdateMountLimitResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("UpdateMountLimit", params, headers=headers)
            response = json.loads(body)
            model = models.UpdateMountLimitResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def UpdateSubAccountLinuxUserInfo(self, request):
        r"""更新子账号Linux用户信息

        :param request: Request instance for UpdateSubAccountLinuxUserInfo.
        :type request: :class:`tencentcloud.tione.v20211111.models.UpdateSubAccountLinuxUserInfoRequest`
        :rtype: :class:`tencentcloud.tione.v20211111.models.UpdateSubAccountLinuxUserInfoResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("UpdateSubAccountLinuxUserInfo", params, headers=headers)
            response = json.loads(body)
            model = models.UpdateSubAccountLinuxUserInfoResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))