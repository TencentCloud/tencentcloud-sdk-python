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
from tencentcloud.tione.v20211111 import models
from typing import Dict


class TioneClient(AbstractClient):
    _apiVersion = '2021-11-11'
    _endpoint = 'tione.tencentcloudapi.com'
    _service = 'tione'

    async def ChatCompletion(
            self,
            request: models.ChatCompletionRequest,
            opts: Dict = None,
    ) -> models.ChatCompletionResponse:
        """
        该接口支持与自行部署的大模型的聊天。

        使用该接口调用时需要携带腾讯云的密钥信息用于身份信息鉴权，建议通过腾讯云的云 API SDK调用，具体可以参考
        https://cloud.tencent.com/document/product/1278/85305
        """
        
        kwargs = {}
        kwargs["action"] = "ChatCompletion"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ChatCompletionResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CreateAggregatedMetricConfig(
            self,
            request: models.CreateAggregatedMetricConfigRequest,
            opts: Dict = None,
    ) -> models.CreateAggregatedMetricConfigResponse:
        """
        创建聚合指标配置
        """
        
        kwargs = {}
        kwargs["action"] = "CreateAggregatedMetricConfig"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CreateAggregatedMetricConfigResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CreateBaseline(
            self,
            request: models.CreateBaselineRequest,
            opts: Dict = None,
    ) -> models.CreateBaselineResponse:
        """
        创建基线标准
        """
        
        kwargs = {}
        kwargs["action"] = "CreateBaseline"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CreateBaselineResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CreateBillingInstanceSemiCheckTask(
            self,
            request: models.CreateBillingInstanceSemiCheckTaskRequest,
            opts: Dict = None,
    ) -> models.CreateBillingInstanceSemiCheckTaskResponse:
        """
        创建纳管预检查任务
        """
        
        kwargs = {}
        kwargs["action"] = "CreateBillingInstanceSemiCheckTask"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CreateBillingInstanceSemiCheckTaskResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CreateBillingPostpaidSWInstances(
            self,
            request: models.CreateBillingPostpaidSWInstancesRequest,
            opts: Dict = None,
    ) -> models.CreateBillingPostpaidSWInstancesResponse:
        """
        创建按量计费的资源组纳管节点
        """
        
        kwargs = {}
        kwargs["action"] = "CreateBillingPostpaidSWInstances"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CreateBillingPostpaidSWInstancesResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CreateBillingResourceGroup(
            self,
            request: models.CreateBillingResourceGroupRequest,
            opts: Dict = None,
    ) -> models.CreateBillingResourceGroupResponse:
        """
        创建资源组
        """
        
        kwargs = {}
        kwargs["action"] = "CreateBillingResourceGroup"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CreateBillingResourceGroupResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CreateBillingResourceInstance(
            self,
            request: models.CreateBillingResourceInstanceRequest,
            opts: Dict = None,
    ) -> models.CreateBillingResourceInstanceResponse:
        """
        真实下单购买节点请至控制台！
        此接口仅用于校验子账号添加资源组节点资格(CAM鉴权)；
        支持场景(资源组添加节点);
        """
        
        kwargs = {}
        kwargs["action"] = "CreateBillingResourceInstance"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CreateBillingResourceInstanceResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CreateBillingResourceInstanceHealthCheckTask(
            self,
            request: models.CreateBillingResourceInstanceHealthCheckTaskRequest,
            opts: Dict = None,
    ) -> models.CreateBillingResourceInstanceHealthCheckTaskResponse:
        """
        创建资源组节点健康检测任务
        """
        
        kwargs = {}
        kwargs["action"] = "CreateBillingResourceInstanceHealthCheckTask"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CreateBillingResourceInstanceHealthCheckTaskResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CreateDataSource(
            self,
            request: models.CreateDataSourceRequest,
            opts: Dict = None,
    ) -> models.CreateDataSourceResponse:
        """
        创建数据源
        """
        
        kwargs = {}
        kwargs["action"] = "CreateDataSource"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CreateDataSourceResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CreateDataset(
            self,
            request: models.CreateDatasetRequest,
            opts: Dict = None,
    ) -> models.CreateDatasetResponse:
        """
        创建数据集
        """
        
        kwargs = {}
        kwargs["action"] = "CreateDataset"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CreateDatasetResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CreateEvaluationCustomSpec(
            self,
            request: models.CreateEvaluationCustomSpecRequest,
            opts: Dict = None,
    ) -> models.CreateEvaluationCustomSpecResponse:
        """
        创建评测任务配置
        """
        
        kwargs = {}
        kwargs["action"] = "CreateEvaluationCustomSpec"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CreateEvaluationCustomSpecResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CreateEvaluationDatasetMetrics(
            self,
            request: models.CreateEvaluationDatasetMetricsRequest,
            opts: Dict = None,
    ) -> models.CreateEvaluationDatasetMetricsResponse:
        """
        创建评测的数据集指标配置
        备注：因为数据集可能含有15个指标，每个指标可能含有10个步骤，每个步骤可能最长可配置400000字符的脚本/打分模板。
        因此需要单独创建每个数据集的配置，否则一个请求体可能装不下
        """
        
        kwargs = {}
        kwargs["action"] = "CreateEvaluationDatasetMetrics"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CreateEvaluationDatasetMetricsResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CreateEvaluationJudgeTemplate(
            self,
            request: models.CreateEvaluationJudgeTemplateRequest,
            opts: Dict = None,
    ) -> models.CreateEvaluationJudgeTemplateResponse:
        """
        创建评测打分模板
        """
        
        kwargs = {}
        kwargs["action"] = "CreateEvaluationJudgeTemplate"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CreateEvaluationJudgeTemplateResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CreateEvaluationModelInfo(
            self,
            request: models.CreateEvaluationModelInfoRequest,
            opts: Dict = None,
    ) -> models.CreateEvaluationModelInfoResponse:
        """
        创建一个供应商及其下至少一个模型配置，返回供应商 ID 和模型 ID 列表
        """
        
        kwargs = {}
        kwargs["action"] = "CreateEvaluationModelInfo"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CreateEvaluationModelInfoResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CreateEvaluationSet(
            self,
            request: models.CreateEvaluationSetRequest,
            opts: Dict = None,
    ) -> models.CreateEvaluationSetResponse:
        """
        创建评测项
        """
        
        kwargs = {}
        kwargs["action"] = "CreateEvaluationSet"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CreateEvaluationSetResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CreateEvaluationTemplate(
            self,
            request: models.CreateEvaluationTemplateRequest,
            opts: Dict = None,
    ) -> models.CreateEvaluationTemplateResponse:
        """
        创建评测模板
        """
        
        kwargs = {}
        kwargs["action"] = "CreateEvaluationTemplate"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CreateEvaluationTemplateResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CreateExport(
            self,
            request: models.CreateExportRequest,
            opts: Dict = None,
    ) -> models.CreateExportResponse:
        """
        创建任务式建模训练任务，Notebook，在线服务和批量预测任务日志下载任务API
        """
        
        kwargs = {}
        kwargs["action"] = "CreateExport"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CreateExportResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CreateModelService(
            self,
            request: models.CreateModelServiceRequest,
            opts: Dict = None,
    ) -> models.CreateModelServiceResponse:
        """
        用于创建、发布一个新的模型服务
        """
        
        kwargs = {}
        kwargs["action"] = "CreateModelService"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CreateModelServiceResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CreateModelServiceAuthToken(
            self,
            request: models.CreateModelServiceAuthTokenRequest,
            opts: Dict = None,
    ) -> models.CreateModelServiceAuthTokenResponse:
        """
        创建一个 AuthToken
        """
        
        kwargs = {}
        kwargs["action"] = "CreateModelServiceAuthToken"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CreateModelServiceAuthTokenResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CreateMountLimit(
            self,
            request: models.CreateMountLimitRequest,
            opts: Dict = None,
    ) -> models.CreateMountLimitResponse:
        """
        创建挂载限制
        """
        
        kwargs = {}
        kwargs["action"] = "CreateMountLimit"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CreateMountLimitResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CreateNotebook(
            self,
            request: models.CreateNotebookRequest,
            opts: Dict = None,
    ) -> models.CreateNotebookResponse:
        """
        创建Notebook
        """
        
        kwargs = {}
        kwargs["action"] = "CreateNotebook"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CreateNotebookResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CreateNotebookImage(
            self,
            request: models.CreateNotebookImageRequest,
            opts: Dict = None,
    ) -> models.CreateNotebookImageResponse:
        """
        保存镜像
        """
        
        kwargs = {}
        kwargs["action"] = "CreateNotebookImage"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CreateNotebookImageResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CreateObjectiveEvaluation(
            self,
            request: models.CreateObjectiveEvaluationRequest,
            opts: Dict = None,
    ) -> models.CreateObjectiveEvaluationResponse:
        """
        创建客观评测接口
        """
        
        kwargs = {}
        kwargs["action"] = "CreateObjectiveEvaluation"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CreateObjectiveEvaluationResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CreateObjectiveEvaluationDraft(
            self,
            request: models.CreateObjectiveEvaluationDraftRequest,
            opts: Dict = None,
    ) -> models.CreateObjectiveEvaluationDraftResponse:
        """
        创建客观评测草稿
        """
        
        kwargs = {}
        kwargs["action"] = "CreateObjectiveEvaluationDraft"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CreateObjectiveEvaluationDraftResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CreatePerformanceEvaluation(
            self,
            request: models.CreatePerformanceEvaluationRequest,
            opts: Dict = None,
    ) -> models.CreatePerformanceEvaluationResponse:
        """
        创建性能评测接口
        """
        
        kwargs = {}
        kwargs["action"] = "CreatePerformanceEvaluation"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CreatePerformanceEvaluationResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CreatePresignedNotebookUrl(
            self,
            request: models.CreatePresignedNotebookUrlRequest,
            opts: Dict = None,
    ) -> models.CreatePresignedNotebookUrlResponse:
        """
        生成Notebook访问链接
        """
        
        kwargs = {}
        kwargs["action"] = "CreatePresignedNotebookUrl"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CreatePresignedNotebookUrlResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CreateRole(
            self,
            request: models.CreateRoleRequest,
            opts: Dict = None,
    ) -> models.CreateRoleResponse:
        """
        创建自定义角色
        """
        
        kwargs = {}
        kwargs["action"] = "CreateRole"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CreateRoleResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CreateSubjectiveEvaluation(
            self,
            request: models.CreateSubjectiveEvaluationRequest,
            opts: Dict = None,
    ) -> models.CreateSubjectiveEvaluationResponse:
        """
        创建主观评测接口
        """
        
        kwargs = {}
        kwargs["action"] = "CreateSubjectiveEvaluation"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CreateSubjectiveEvaluationResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CreateTrainingModel(
            self,
            request: models.CreateTrainingModelRequest,
            opts: Dict = None,
    ) -> models.CreateTrainingModelResponse:
        """
        导入模型
        """
        
        kwargs = {}
        kwargs["action"] = "CreateTrainingModel"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CreateTrainingModelResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CreateTrainingTask(
            self,
            request: models.CreateTrainingTaskRequest,
            opts: Dict = None,
    ) -> models.CreateTrainingTaskResponse:
        """
        创建模型训练任务
        """
        
        kwargs = {}
        kwargs["action"] = "CreateTrainingTask"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CreateTrainingTaskResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DeleteAggregatedMetricConfig(
            self,
            request: models.DeleteAggregatedMetricConfigRequest,
            opts: Dict = None,
    ) -> models.DeleteAggregatedMetricConfigResponse:
        """
        删除聚合指标配置
        """
        
        kwargs = {}
        kwargs["action"] = "DeleteAggregatedMetricConfig"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DeleteAggregatedMetricConfigResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DeleteBaseline(
            self,
            request: models.DeleteBaselineRequest,
            opts: Dict = None,
    ) -> models.DeleteBaselineResponse:
        """
        删除基线标准
        """
        
        kwargs = {}
        kwargs["action"] = "DeleteBaseline"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DeleteBaselineResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DeleteBillingResourceGroup(
            self,
            request: models.DeleteBillingResourceGroupRequest,
            opts: Dict = None,
    ) -> models.DeleteBillingResourceGroupResponse:
        """
        删除资源组，支持场景：资源组下节点不存在部署中，运行中，释放中状态
        """
        
        kwargs = {}
        kwargs["action"] = "DeleteBillingResourceGroup"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DeleteBillingResourceGroupResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DeleteDataSource(
            self,
            request: models.DeleteDataSourceRequest,
            opts: Dict = None,
    ) -> models.DeleteDataSourceResponse:
        """
        删除数据源
        """
        
        kwargs = {}
        kwargs["action"] = "DeleteDataSource"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DeleteDataSourceResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DeleteDataset(
            self,
            request: models.DeleteDatasetRequest,
            opts: Dict = None,
    ) -> models.DeleteDatasetResponse:
        """
        删除数据集
        """
        
        kwargs = {}
        kwargs["action"] = "DeleteDataset"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DeleteDatasetResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DeleteEvaluationCustomSpec(
            self,
            request: models.DeleteEvaluationCustomSpecRequest,
            opts: Dict = None,
    ) -> models.DeleteEvaluationCustomSpecResponse:
        """
        删除评测任务配置
        """
        
        kwargs = {}
        kwargs["action"] = "DeleteEvaluationCustomSpec"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DeleteEvaluationCustomSpecResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DeleteEvaluationJudgeTemplate(
            self,
            request: models.DeleteEvaluationJudgeTemplateRequest,
            opts: Dict = None,
    ) -> models.DeleteEvaluationJudgeTemplateResponse:
        """
        删除评测打分模板
        """
        
        kwargs = {}
        kwargs["action"] = "DeleteEvaluationJudgeTemplate"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DeleteEvaluationJudgeTemplateResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DeleteEvaluationModelInfo(
            self,
            request: models.DeleteEvaluationModelInfoRequest,
            opts: Dict = None,
    ) -> models.DeleteEvaluationModelInfoResponse:
        """
        按供应商删除待评测模型服务配置，并同步删除其下所属模型
        """
        
        kwargs = {}
        kwargs["action"] = "DeleteEvaluationModelInfo"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DeleteEvaluationModelInfoResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DeleteEvaluationSet(
            self,
            request: models.DeleteEvaluationSetRequest,
            opts: Dict = None,
    ) -> models.DeleteEvaluationSetResponse:
        """
        删除评测项
        """
        
        kwargs = {}
        kwargs["action"] = "DeleteEvaluationSet"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DeleteEvaluationSetResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DeleteEvaluationTemplate(
            self,
            request: models.DeleteEvaluationTemplateRequest,
            opts: Dict = None,
    ) -> models.DeleteEvaluationTemplateResponse:
        """
        删除评测模板
        """
        
        kwargs = {}
        kwargs["action"] = "DeleteEvaluationTemplate"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DeleteEvaluationTemplateResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DeleteExport(
            self,
            request: models.DeleteExportRequest,
            opts: Dict = None,
    ) -> models.DeleteExportResponse:
        """
        删除任务式建模训练任务，Notebook，在线服务和批量预测任务日志导出任务API
        """
        
        kwargs = {}
        kwargs["action"] = "DeleteExport"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DeleteExportResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DeleteModelService(
            self,
            request: models.DeleteModelServiceRequest,
            opts: Dict = None,
    ) -> models.DeleteModelServiceResponse:
        """
        根据服务id删除模型服务
        """
        
        kwargs = {}
        kwargs["action"] = "DeleteModelService"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DeleteModelServiceResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DeleteModelServiceAuthToken(
            self,
            request: models.DeleteModelServiceAuthTokenRequest,
            opts: Dict = None,
    ) -> models.DeleteModelServiceAuthTokenResponse:
        """
        删除一个 AuthToken
        """
        
        kwargs = {}
        kwargs["action"] = "DeleteModelServiceAuthToken"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DeleteModelServiceAuthTokenResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DeleteModelServiceGroup(
            self,
            request: models.DeleteModelServiceGroupRequest,
            opts: Dict = None,
    ) -> models.DeleteModelServiceGroupResponse:
        """
        根据服务组id删除服务组下所有模型服务
        """
        
        kwargs = {}
        kwargs["action"] = "DeleteModelServiceGroup"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DeleteModelServiceGroupResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DeleteMountLimit(
            self,
            request: models.DeleteMountLimitRequest,
            opts: Dict = None,
    ) -> models.DeleteMountLimitResponse:
        """
        删除挂载限制。注意：删除挂载限制后，该存储对应的所有数据源也会被删除
        """
        
        kwargs = {}
        kwargs["action"] = "DeleteMountLimit"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DeleteMountLimitResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DeleteNotebook(
            self,
            request: models.DeleteNotebookRequest,
            opts: Dict = None,
    ) -> models.DeleteNotebookResponse:
        """
        删除Notebook
        """
        
        kwargs = {}
        kwargs["action"] = "DeleteNotebook"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DeleteNotebookResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DeleteObjectiveEvaluation(
            self,
            request: models.DeleteObjectiveEvaluationRequest,
            opts: Dict = None,
    ) -> models.DeleteObjectiveEvaluationResponse:
        """
        删除客观评测接口
        """
        
        kwargs = {}
        kwargs["action"] = "DeleteObjectiveEvaluation"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DeleteObjectiveEvaluationResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DeletePerformanceEvaluation(
            self,
            request: models.DeletePerformanceEvaluationRequest,
            opts: Dict = None,
    ) -> models.DeletePerformanceEvaluationResponse:
        """
        删除性能评测接口
        """
        
        kwargs = {}
        kwargs["action"] = "DeletePerformanceEvaluation"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DeletePerformanceEvaluationResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DeleteRole(
            self,
            request: models.DeleteRoleRequest,
            opts: Dict = None,
    ) -> models.DeleteRoleResponse:
        """
        删除权限角色
        """
        
        kwargs = {}
        kwargs["action"] = "DeleteRole"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DeleteRoleResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DeleteSubjectiveEvaluation(
            self,
            request: models.DeleteSubjectiveEvaluationRequest,
            opts: Dict = None,
    ) -> models.DeleteSubjectiveEvaluationResponse:
        """
        删除主观评测接口
        """
        
        kwargs = {}
        kwargs["action"] = "DeleteSubjectiveEvaluation"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DeleteSubjectiveEvaluationResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DeleteTrainingModel(
            self,
            request: models.DeleteTrainingModelRequest,
            opts: Dict = None,
    ) -> models.DeleteTrainingModelResponse:
        """
        删除模型
        """
        
        kwargs = {}
        kwargs["action"] = "DeleteTrainingModel"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DeleteTrainingModelResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DeleteTrainingModelVersion(
            self,
            request: models.DeleteTrainingModelVersionRequest,
            opts: Dict = None,
    ) -> models.DeleteTrainingModelVersionResponse:
        """
        删除模型版本
        """
        
        kwargs = {}
        kwargs["action"] = "DeleteTrainingModelVersion"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DeleteTrainingModelVersionResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DeleteTrainingTask(
            self,
            request: models.DeleteTrainingTaskRequest,
            opts: Dict = None,
    ) -> models.DeleteTrainingTaskResponse:
        """
        删除训练任务
        """
        
        kwargs = {}
        kwargs["action"] = "DeleteTrainingTask"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DeleteTrainingTaskResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DeleteUploadedAggregatedMetricsFile(
            self,
            request: models.DeleteUploadedAggregatedMetricsFileRequest,
            opts: Dict = None,
    ) -> models.DeleteUploadedAggregatedMetricsFileResponse:
        """
        删除已上传的聚合指标配置文件
        """
        
        kwargs = {}
        kwargs["action"] = "DeleteUploadedAggregatedMetricsFile"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DeleteUploadedAggregatedMetricsFileResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DeleteUploadedDatasetMetricsFile(
            self,
            request: models.DeleteUploadedDatasetMetricsFileRequest,
            opts: Dict = None,
    ) -> models.DeleteUploadedDatasetMetricsFileResponse:
        """
        删除已上传的指标配置文件
        """
        
        kwargs = {}
        kwargs["action"] = "DeleteUploadedDatasetMetricsFile"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DeleteUploadedDatasetMetricsFileResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeAccessRules(
            self,
            request: models.DescribeAccessRulesRequest,
            opts: Dict = None,
    ) -> models.DescribeAccessRulesResponse:
        """
        列取访问权限规则列表
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeAccessRules"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeAccessRulesResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeAggregatedMetricConfigs(
            self,
            request: models.DescribeAggregatedMetricConfigsRequest,
            opts: Dict = None,
    ) -> models.DescribeAggregatedMetricConfigsResponse:
        """
        获取聚合指标配置
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeAggregatedMetricConfigs"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeAggregatedMetricConfigsResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeAggregatedMetricsFilesCredential(
            self,
            request: models.DescribeAggregatedMetricsFilesCredentialRequest,
            opts: Dict = None,
    ) -> models.DescribeAggregatedMetricsFilesCredentialResponse:
        """
        获取聚合指标配置文件上传密钥
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeAggregatedMetricsFilesCredential"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeAggregatedMetricsFilesCredentialResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeAggregatedMetricsOutputFile(
            self,
            request: models.DescribeAggregatedMetricsOutputFileRequest,
            opts: Dict = None,
    ) -> models.DescribeAggregatedMetricsOutputFileResponse:
        """
        获取聚合指标对比结果
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeAggregatedMetricsOutputFile"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeAggregatedMetricsOutputFileResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeAnnotatedTaskList(
            self,
            request: models.DescribeAnnotatedTaskListRequest,
            opts: Dict = None,
    ) -> models.DescribeAnnotatedTaskListResponse:
        """
        本接口（DescribeAnnotatedTaskList）用于查询用户标注任务详细信息列表；支持各种过滤条件；
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeAnnotatedTaskList"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeAnnotatedTaskListResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeAvailableSWInstances(
            self,
            request: models.DescribeAvailableSWInstancesRequest,
            opts: Dict = None,
    ) -> models.DescribeAvailableSWInstancesResponse:
        """
        获取可纳管实例
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeAvailableSWInstances"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeAvailableSWInstancesResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeBaselineComparisonData(
            self,
            request: models.DescribeBaselineComparisonDataRequest,
            opts: Dict = None,
    ) -> models.DescribeBaselineComparisonDataResponse:
        """
        按已选基线查询可对比的评测项、指标选项和基线指标值；任一基线不存在、无权限或类别为 CAPABILITY 时整体失败，不返回部分结果
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeBaselineComparisonData"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeBaselineComparisonDataResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeBaselineComparisonOverview(
            self,
            request: models.DescribeBaselineComparisonOverviewRequest,
            opts: Dict = None,
    ) -> models.DescribeBaselineComparisonOverviewResponse:
        """
        查询基线标准模型能力对比的入口概览；不分页，统计和模型摘要覆盖调用方有读取权限的全部可对比基线，只统计类别为 QUALITY 或 EFFICIENCY 的基线
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeBaselineComparisonOverview"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeBaselineComparisonOverviewResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeBaselineList(
            self,
            request: models.DescribeBaselineListRequest,
            opts: Dict = None,
    ) -> models.DescribeBaselineListResponse:
        """
        获取基线标准列表
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeBaselineList"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeBaselineListResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeBillingPermissionResourceGroups(
            self,
            request: models.DescribeBillingPermissionResourceGroupsRequest,
            opts: Dict = None,
    ) -> models.DescribeBillingPermissionResourceGroupsResponse:
        """
        获取有权限的资源组
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeBillingPermissionResourceGroups"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeBillingPermissionResourceGroupsResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeBillingResourceGroup(
            self,
            request: models.DescribeBillingResourceGroupRequest,
            opts: Dict = None,
    ) -> models.DescribeBillingResourceGroupResponse:
        """
        查询资源组节点列表
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeBillingResourceGroup"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeBillingResourceGroupResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeBillingResourceGroupAttachedWorkspaces(
            self,
            request: models.DescribeBillingResourceGroupAttachedWorkspacesRequest,
            opts: Dict = None,
    ) -> models.DescribeBillingResourceGroupAttachedWorkspacesResponse:
        """
        查询资源组关联的工作空间列表
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeBillingResourceGroupAttachedWorkspaces"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeBillingResourceGroupAttachedWorkspacesResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeBillingResourceGroupRunningJobs(
            self,
            request: models.DescribeBillingResourceGroupRunningJobsRequest,
            opts: Dict = None,
    ) -> models.DescribeBillingResourceGroupRunningJobsResponse:
        """
        查询资源组运行中的任务
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeBillingResourceGroupRunningJobs"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeBillingResourceGroupRunningJobsResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeBillingResourceGroups(
            self,
            request: models.DescribeBillingResourceGroupsRequest,
            opts: Dict = None,
    ) -> models.DescribeBillingResourceGroupsResponse:
        """
        查询资源组列表
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeBillingResourceGroups"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeBillingResourceGroupsResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeBillingResourceInstanceRunningJobs(
            self,
            request: models.DescribeBillingResourceInstanceRunningJobsRequest,
            opts: Dict = None,
    ) -> models.DescribeBillingResourceInstanceRunningJobsResponse:
        """
        查询资源组节点运行中的任务
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeBillingResourceInstanceRunningJobs"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeBillingResourceInstanceRunningJobsResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeBillingResourceInstanceStatusStatistic(
            self,
            request: models.DescribeBillingResourceInstanceStatusStatisticRequest,
            opts: Dict = None,
    ) -> models.DescribeBillingResourceInstanceStatusStatisticResponse:
        """
        查询资源组节点状态统计
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeBillingResourceInstanceStatusStatistic"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeBillingResourceInstanceStatusStatisticResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeBillingSpecs(
            self,
            request: models.DescribeBillingSpecsRequest,
            opts: Dict = None,
    ) -> models.DescribeBillingSpecsResponse:
        """
        本接口(DescribeBillingSpecs) 提供查询计费项列表
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeBillingSpecs"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeBillingSpecsResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeBillingSpecsPrice(
            self,
            request: models.DescribeBillingSpecsPriceRequest,
            opts: Dict = None,
    ) -> models.DescribeBillingSpecsPriceResponse:
        """
        本接口(DescribeBillingSpecsPrice)用于查询按量计费计费项价格。
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeBillingSpecsPrice"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeBillingSpecsPriceResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeBuildInImages(
            self,
            request: models.DescribeBuildInImagesRequest,
            opts: Dict = None,
    ) -> models.DescribeBuildInImagesResponse:
        """
        获取内置镜像列表
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeBuildInImages"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeBuildInImagesResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeCVMSemiPrecheck(
            self,
            request: models.DescribeCVMSemiPrecheckRequest,
            opts: Dict = None,
    ) -> models.DescribeCVMSemiPrecheckResponse:
        """
        在纳管CVM节点前，检查CVM节点的配置是否符合纳管要求
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeCVMSemiPrecheck"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeCVMSemiPrecheckResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeComparisonResults(
            self,
            request: models.DescribeComparisonResultsRequest,
            opts: Dict = None,
    ) -> models.DescribeComparisonResultsResponse:
        """
        对比大模型评测
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeComparisonResults"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeComparisonResultsResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeComparisonsOutputs(
            self,
            request: models.DescribeComparisonsOutputsRequest,
            opts: Dict = None,
    ) -> models.DescribeComparisonsOutputsResponse:
        """
        下载对比结果
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeComparisonsOutputs"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeComparisonsOutputsResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeCrossAccountLogHistogram(
            self,
            request: models.DescribeCrossAccountLogHistogramRequest,
            opts: Dict = None,
    ) -> models.DescribeCrossAccountLogHistogramResponse:
        """
        获取跨账号日志数量直方图
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeCrossAccountLogHistogram"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeCrossAccountLogHistogramResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeCrossAccountLogs(
            self,
            request: models.DescribeCrossAccountLogsRequest,
            opts: Dict = None,
    ) -> models.DescribeCrossAccountLogsResponse:
        """
        跨账号检索分析日志
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeCrossAccountLogs"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeCrossAccountLogsResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeCrossAccountLogsets(
            self,
            request: models.DescribeCrossAccountLogsetsRequest,
            opts: Dict = None,
    ) -> models.DescribeCrossAccountLogsetsResponse:
        """
        获取跨账号日志集列表
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeCrossAccountLogsets"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeCrossAccountLogsetsResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeCrossAccountTopics(
            self,
            request: models.DescribeCrossAccountTopicsRequest,
            opts: Dict = None,
    ) -> models.DescribeCrossAccountTopicsResponse:
        """
        获取跨账号日志主题列表
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeCrossAccountTopics"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeCrossAccountTopicsResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeDataSource(
            self,
            request: models.DescribeDataSourceRequest,
            opts: Dict = None,
    ) -> models.DescribeDataSourceResponse:
        """
        获取数据源详情
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeDataSource"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeDataSourceResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeDataSources(
            self,
            request: models.DescribeDataSourcesRequest,
            opts: Dict = None,
    ) -> models.DescribeDataSourcesResponse:
        """
        获取数据源列表
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeDataSources"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeDataSourcesResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeDatasetMetricsFilesCredential(
            self,
            request: models.DescribeDatasetMetricsFilesCredentialRequest,
            opts: Dict = None,
    ) -> models.DescribeDatasetMetricsFilesCredentialResponse:
        """
        获取上传指标配置COS临时目录凭证
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeDatasetMetricsFilesCredential"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeDatasetMetricsFilesCredentialResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeDatasets(
            self,
            request: models.DescribeDatasetsRequest,
            opts: Dict = None,
    ) -> models.DescribeDatasetsResponse:
        """
        查询数据集列表
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeDatasets"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeDatasetsResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeEvaluationBuiltInDatasets(
            self,
            request: models.DescribeEvaluationBuiltInDatasetsRequest,
            opts: Dict = None,
    ) -> models.DescribeEvaluationBuiltInDatasetsResponse:
        """
        获取内置评测集
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeEvaluationBuiltInDatasets"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeEvaluationBuiltInDatasetsResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeEvaluationComparisonContext(
            self,
            request: models.DescribeEvaluationComparisonContextRequest,
            opts: Dict = None,
    ) -> models.DescribeEvaluationComparisonContextResponse:
        """
        按已选模型返回模板清单、对比分组的执行记录候选与评测项指标选项；Models 与 ModelTemplateSelections 必须且只能填写一个
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeEvaluationComparisonContext"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeEvaluationComparisonContextResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeEvaluationComparisonModelList(
            self,
            request: models.DescribeEvaluationComparisonModelListRequest,
            opts: Dict = None,
    ) -> models.DescribeEvaluationComparisonModelListResponse:
        """
        按模型身份聚合评测模板任务，返回可参与任务报告对比的模型列表；筛选在服务端聚合与分页之前生效
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeEvaluationComparisonModelList"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeEvaluationComparisonModelListResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeEvaluationComparisonResults(
            self,
            request: models.DescribeEvaluationComparisonResultsRequest,
            opts: Dict = None,
    ) -> models.DescribeEvaluationComparisonResultsResponse:
        """
        按执行记录、模型下标和评测项指标范围查询对比取值；任一执行记录不存在、无权限或模型下标越界时整体失败，不返回部分结果
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeEvaluationComparisonResults"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeEvaluationComparisonResultsResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeEvaluationCustomSpecList(
            self,
            request: models.DescribeEvaluationCustomSpecListRequest,
            opts: Dict = None,
    ) -> models.DescribeEvaluationCustomSpecListResponse:
        """
        获取评测任务配置
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeEvaluationCustomSpecList"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeEvaluationCustomSpecListResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeEvaluationDatasetMetrics(
            self,
            request: models.DescribeEvaluationDatasetMetricsRequest,
            opts: Dict = None,
    ) -> models.DescribeEvaluationDatasetMetricsResponse:
        """
        获取指标配置详情（根据指标配置ID）
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeEvaluationDatasetMetrics"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeEvaluationDatasetMetricsResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeEvaluationJudgeAdjustmentAsyncResponse(
            self,
            request: models.DescribeEvaluationJudgeAdjustmentAsyncResponseRequest,
            opts: Dict = None,
    ) -> models.DescribeEvaluationJudgeAdjustmentAsyncResponseResponse:
        """
        获取指标调试待评测服务响应：获取异步结果
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeEvaluationJudgeAdjustmentAsyncResponse"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeEvaluationJudgeAdjustmentAsyncResponseResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeEvaluationJudgeAdjustmentAsyncScore(
            self,
            request: models.DescribeEvaluationJudgeAdjustmentAsyncScoreRequest,
            opts: Dict = None,
    ) -> models.DescribeEvaluationJudgeAdjustmentAsyncScoreResponse:
        """
        获取指标调试的异步打分：获取异步结果
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeEvaluationJudgeAdjustmentAsyncScore"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeEvaluationJudgeAdjustmentAsyncScoreResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeEvaluationJudgeAdjustmentResponse(
            self,
            request: models.DescribeEvaluationJudgeAdjustmentResponseRequest,
            opts: Dict = None,
    ) -> models.DescribeEvaluationJudgeAdjustmentResponseResponse:
        """
        获取指标调试待评测服务响应：创建异步请求
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeEvaluationJudgeAdjustmentResponse"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeEvaluationJudgeAdjustmentResponseResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeEvaluationJudgeAdjustmentScore(
            self,
            request: models.DescribeEvaluationJudgeAdjustmentScoreRequest,
            opts: Dict = None,
    ) -> models.DescribeEvaluationJudgeAdjustmentScoreResponse:
        """
        获取指标调试的异步打分：创建异步请求
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeEvaluationJudgeAdjustmentScore"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeEvaluationJudgeAdjustmentScoreResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeEvaluationJudgeTemplateContent(
            self,
            request: models.DescribeEvaluationJudgeTemplateContentRequest,
            opts: Dict = None,
    ) -> models.DescribeEvaluationJudgeTemplateContentResponse:
        """
        获取评测打分模板内容
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeEvaluationJudgeTemplateContent"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeEvaluationJudgeTemplateContentResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeEvaluationJudgeTemplateList(
            self,
            request: models.DescribeEvaluationJudgeTemplateListRequest,
            opts: Dict = None,
    ) -> models.DescribeEvaluationJudgeTemplateListResponse:
        """
        获取评测打分模板名称列表
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeEvaluationJudgeTemplateList"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeEvaluationJudgeTemplateListResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeEvaluationModelInfoList(
            self,
            request: models.DescribeEvaluationModelInfoListRequest,
            opts: Dict = None,
    ) -> models.DescribeEvaluationModelInfoListResponse:
        """
        按 BY_SUPPLIER 或 BY_MODEL 查询待评测模型服务配置；响应不返回鉴权值
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeEvaluationModelInfoList"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeEvaluationModelInfoListResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeEvaluationPathName(
            self,
            request: models.DescribeEvaluationPathNameRequest,
            opts: Dict = None,
    ) -> models.DescribeEvaluationPathNameResponse:
        """
        查询评测路径名称
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeEvaluationPathName"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeEvaluationPathNameResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeEvaluationSetList(
            self,
            request: models.DescribeEvaluationSetListRequest,
            opts: Dict = None,
    ) -> models.DescribeEvaluationSetListResponse:
        """
        获取评测项
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeEvaluationSetList"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeEvaluationSetListResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeEvaluationSummaries(
            self,
            request: models.DescribeEvaluationSummariesRequest,
            opts: Dict = None,
    ) -> models.DescribeEvaluationSummariesResponse:
        """
        获取评测结果
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeEvaluationSummaries"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeEvaluationSummariesResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeEvaluationTemplateList(
            self,
            request: models.DescribeEvaluationTemplateListRequest,
            opts: Dict = None,
    ) -> models.DescribeEvaluationTemplateListResponse:
        """
        获取评测模板
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeEvaluationTemplateList"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeEvaluationTemplateListResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeEvaluationsMetrics(
            self,
            request: models.DescribeEvaluationsMetricsRequest,
            opts: Dict = None,
    ) -> models.DescribeEvaluationsMetricsResponse:
        """
        获取评测任务对应的所有评测指标
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeEvaluationsMetrics"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeEvaluationsMetricsResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeEvents(
            self,
            request: models.DescribeEventsRequest,
            opts: Dict = None,
    ) -> models.DescribeEventsResponse:
        """
        获取任务式建模训练任务，Notebook，在线服务和批量预测任务的事件API
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeEvents"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeEventsResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeExport(
            self,
            request: models.DescribeExportRequest,
            opts: Dict = None,
    ) -> models.DescribeExportResponse:
        """
        查看任务式建模训练任务，Notebook，在线服务和批量预测任务日志下载任务状态API
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeExport"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeExportResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeInferTemplates(
            self,
            request: models.DescribeInferTemplatesRequest,
            opts: Dict = None,
    ) -> models.DescribeInferTemplatesResponse:
        """
        已废弃，收敛到统一接口

        查询推理镜像模板
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeInferTemplates"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeInferTemplatesResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeJudgeTemplateHints(
            self,
            request: models.DescribeJudgeTemplateHintsRequest,
            opts: Dict = None,
    ) -> models.DescribeJudgeTemplateHintsResponse:
        """
        获取打分模板输入提示
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeJudgeTemplateHints"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeJudgeTemplateHintsResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeJudgedDatum(
            self,
            request: models.DescribeJudgedDatumRequest,
            opts: Dict = None,
    ) -> models.DescribeJudgedDatumResponse:
        """
        获取评测后单条评测数据集内容
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeJudgedDatum"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeJudgedDatumResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeJudgedDatumScoringDetail(
            self,
            request: models.DescribeJudgedDatumScoringDetailRequest,
            opts: Dict = None,
    ) -> models.DescribeJudgedDatumScoringDetailResponse:
        """
        获取单条评测结果详情
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeJudgedDatumScoringDetail"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeJudgedDatumScoringDetailResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeLLMAPIConnectivity(
            self,
            request: models.DescribeLLMAPIConnectivityRequest,
            opts: Dict = None,
    ) -> models.DescribeLLMAPIConnectivityResponse:
        """
        模型评测第三方API连通性测试
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeLLMAPIConnectivity"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeLLMAPIConnectivityResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeLatestComparisonEvaluations(
            self,
            request: models.DescribeLatestComparisonEvaluationsRequest,
            opts: Dict = None,
    ) -> models.DescribeLatestComparisonEvaluationsResponse:
        """
        获取该子用户上一次的模型对比情况，包括所选的任务，以及对应任务包含的模型、CFS评测集/开源数据集
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeLatestComparisonEvaluations"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeLatestComparisonEvaluationsResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeLogs(
            self,
            request: models.DescribeLogsRequest,
            opts: Dict = None,
    ) -> models.DescribeLogsResponse:
        """
        获取任务式建模训练任务，Notebook，在线服务和批量预测任务的日志API
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeLogs"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeLogsResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeModelAccelerateTask(
            self,
            request: models.DescribeModelAccelerateTaskRequest,
            opts: Dict = None,
    ) -> models.DescribeModelAccelerateTaskResponse:
        """
        查询模型优化任务详情
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeModelAccelerateTask"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeModelAccelerateTaskResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeModelAccelerateVersions(
            self,
            request: models.DescribeModelAccelerateVersionsRequest,
            opts: Dict = None,
    ) -> models.DescribeModelAccelerateVersionsResponse:
        """
        模型加速之后的模型版本列表
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeModelAccelerateVersions"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeModelAccelerateVersionsResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeModelService(
            self,
            request: models.DescribeModelServiceRequest,
            opts: Dict = None,
    ) -> models.DescribeModelServiceResponse:
        """
        查询单个服务
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeModelService"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeModelServiceResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeModelServiceCallInfo(
            self,
            request: models.DescribeModelServiceCallInfoRequest,
            opts: Dict = None,
    ) -> models.DescribeModelServiceCallInfoResponse:
        """
        展示服务的调用信息
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeModelServiceCallInfo"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeModelServiceCallInfoResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeModelServiceGroup(
            self,
            request: models.DescribeModelServiceGroupRequest,
            opts: Dict = None,
    ) -> models.DescribeModelServiceGroupResponse:
        """
        查询单个服务组
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeModelServiceGroup"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeModelServiceGroupResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeModelServiceGroups(
            self,
            request: models.DescribeModelServiceGroupsRequest,
            opts: Dict = None,
    ) -> models.DescribeModelServiceGroupsResponse:
        """
        列举在线推理服务组
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeModelServiceGroups"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeModelServiceGroupsResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeModelServiceHotUpdated(
            self,
            request: models.DescribeModelServiceHotUpdatedRequest,
            opts: Dict = None,
    ) -> models.DescribeModelServiceHotUpdatedResponse:
        """
        用于查询模型服务能否开启热更新
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeModelServiceHotUpdated"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeModelServiceHotUpdatedResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeMountInstance(
            self,
            request: models.DescribeMountInstanceRequest,
            opts: Dict = None,
    ) -> models.DescribeMountInstanceResponse:
        """
        DescribeMountInstance
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeMountInstance"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeMountInstanceResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeMountInstances(
            self,
            request: models.DescribeMountInstancesRequest,
            opts: Dict = None,
    ) -> models.DescribeMountInstancesResponse:
        """
        非数据源挂载时获取实例列表
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeMountInstances"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeMountInstancesResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeMountLimits(
            self,
            request: models.DescribeMountLimitsRequest,
            opts: Dict = None,
    ) -> models.DescribeMountLimitsResponse:
        """
        获取挂载限制列表
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeMountLimits"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeMountLimitsResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeNotebook(
            self,
            request: models.DescribeNotebookRequest,
            opts: Dict = None,
    ) -> models.DescribeNotebookResponse:
        """
        Notebook详情
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeNotebook"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeNotebookResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeNotebooks(
            self,
            request: models.DescribeNotebooksRequest,
            opts: Dict = None,
    ) -> models.DescribeNotebooksResponse:
        """
        Notebook列表
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeNotebooks"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeNotebooksResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeObjectiveEvaluation(
            self,
            request: models.DescribeObjectiveEvaluationRequest,
            opts: Dict = None,
    ) -> models.DescribeObjectiveEvaluationResponse:
        """
        获取客观评测详情
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeObjectiveEvaluation"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeObjectiveEvaluationResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeObjectiveEvaluationDraft(
            self,
            request: models.DescribeObjectiveEvaluationDraftRequest,
            opts: Dict = None,
    ) -> models.DescribeObjectiveEvaluationDraftResponse:
        """
        获取客观评测草稿
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeObjectiveEvaluationDraft"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeObjectiveEvaluationDraftResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeObjectiveEvaluationMetrics(
            self,
            request: models.DescribeObjectiveEvaluationMetricsRequest,
            opts: Dict = None,
    ) -> models.DescribeObjectiveEvaluationMetricsResponse:
        """
        获取自动评测整体指标
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeObjectiveEvaluationMetrics"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeObjectiveEvaluationMetricsResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeObjectiveEvaluationOutputs(
            self,
            request: models.DescribeObjectiveEvaluationOutputsRequest,
            opts: Dict = None,
    ) -> models.DescribeObjectiveEvaluationOutputsResponse:
        """
        获取客观评测模型推理输出
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeObjectiveEvaluationOutputs"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeObjectiveEvaluationOutputsResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeObjectiveEvaluationProgress(
            self,
            request: models.DescribeObjectiveEvaluationProgressRequest,
            opts: Dict = None,
    ) -> models.DescribeObjectiveEvaluationProgressResponse:
        """
        获取客观评测推理进度
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeObjectiveEvaluationProgress"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeObjectiveEvaluationProgressResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeObjectiveEvaluationReuseCandidates(
            self,
            request: models.DescribeObjectiveEvaluationReuseCandidatesRequest,
            opts: Dict = None,
    ) -> models.DescribeObjectiveEvaluationReuseCandidatesResponse:
        """
        获取自动评测复用已有结果的 execution 候选
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeObjectiveEvaluationReuseCandidates"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeObjectiveEvaluationReuseCandidatesResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeObjectiveEvaluations(
            self,
            request: models.DescribeObjectiveEvaluationsRequest,
            opts: Dict = None,
    ) -> models.DescribeObjectiveEvaluationsResponse:
        """
        获取客观评测任务列表
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeObjectiveEvaluations"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeObjectiveEvaluationsResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribePerformanceEvaluation(
            self,
            request: models.DescribePerformanceEvaluationRequest,
            opts: Dict = None,
    ) -> models.DescribePerformanceEvaluationResponse:
        """
        获取性能评测详情
        """
        
        kwargs = {}
        kwargs["action"] = "DescribePerformanceEvaluation"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribePerformanceEvaluationResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribePerformanceEvaluationList(
            self,
            request: models.DescribePerformanceEvaluationListRequest,
            opts: Dict = None,
    ) -> models.DescribePerformanceEvaluationListResponse:
        """
        获取性能评测任务列表
        """
        
        kwargs = {}
        kwargs["action"] = "DescribePerformanceEvaluationList"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribePerformanceEvaluationListResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribePerformanceEvaluationMetrics(
            self,
            request: models.DescribePerformanceEvaluationMetricsRequest,
            opts: Dict = None,
    ) -> models.DescribePerformanceEvaluationMetricsResponse:
        """
        获取性能评测整体结果
        """
        
        kwargs = {}
        kwargs["action"] = "DescribePerformanceEvaluationMetrics"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribePerformanceEvaluationMetricsResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribePerformanceEvaluationOutputs(
            self,
            request: models.DescribePerformanceEvaluationOutputsRequest,
            opts: Dict = None,
    ) -> models.DescribePerformanceEvaluationOutputsResponse:
        """
        获取性能评测结果下载链接
        """
        
        kwargs = {}
        kwargs["action"] = "DescribePerformanceEvaluationOutputs"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribePerformanceEvaluationOutputsResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribePerformanceEvaluationReuseCandidates(
            self,
            request: models.DescribePerformanceEvaluationReuseCandidatesRequest,
            opts: Dict = None,
    ) -> models.DescribePerformanceEvaluationReuseCandidatesResponse:
        """
        获取性能评测复用已有结果的执行记录候选结果
        """
        
        kwargs = {}
        kwargs["action"] = "DescribePerformanceEvaluationReuseCandidates"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribePerformanceEvaluationReuseCandidatesResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribePlatformImages(
            self,
            request: models.DescribePlatformImagesRequest,
            opts: Dict = None,
    ) -> models.DescribePlatformImagesResponse:
        """
        查询平台镜像信息
        """
        
        kwargs = {}
        kwargs["action"] = "DescribePlatformImages"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribePlatformImagesResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribePresetImageList(
            self,
            request: models.DescribePresetImageListRequest,
            opts: Dict = None,
    ) -> models.DescribePresetImageListResponse:
        """
        该接口用于查询内置镜像列表
        """
        
        kwargs = {}
        kwargs["action"] = "DescribePresetImageList"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribePresetImageListResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribePublicAlgoVersionList(
            self,
            request: models.DescribePublicAlgoVersionListRequest,
            opts: Dict = None,
    ) -> models.DescribePublicAlgoVersionListResponse:
        """
        公共算法版本列表
        """
        
        kwargs = {}
        kwargs["action"] = "DescribePublicAlgoVersionList"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribePublicAlgoVersionListResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeRole(
            self,
            request: models.DescribeRoleRequest,
            opts: Dict = None,
    ) -> models.DescribeRoleResponse:
        """
        获取角色详情
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeRole"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeRoleResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeRoleUsers(
            self,
            request: models.DescribeRoleUsersRequest,
            opts: Dict = None,
    ) -> models.DescribeRoleUsersResponse:
        """
        获取角色下已授权的用户列表
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeRoleUsers"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeRoleUsersResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeRoles(
            self,
            request: models.DescribeRolesRequest,
            opts: Dict = None,
    ) -> models.DescribeRolesResponse:
        """
        获取角色列表
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeRoles"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeRolesResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeScoringDetail(
            self,
            request: models.DescribeScoringDetailRequest,
            opts: Dict = None,
    ) -> models.DescribeScoringDetailResponse:
        """
        获取打分页面的信息
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeScoringDetail"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeScoringDetailResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeSubAccountLinuxUserInfos(
            self,
            request: models.DescribeSubAccountLinuxUserInfosRequest,
            opts: Dict = None,
    ) -> models.DescribeSubAccountLinuxUserInfosResponse:
        """
        批量查询子账号Linux用户信息
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeSubAccountLinuxUserInfos"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeSubAccountLinuxUserInfosResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeSubjectiveEvaluation(
            self,
            request: models.DescribeSubjectiveEvaluationRequest,
            opts: Dict = None,
    ) -> models.DescribeSubjectiveEvaluationResponse:
        """
        获取主观评测详情
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeSubjectiveEvaluation"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeSubjectiveEvaluationResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeSubjectiveEvaluationOutputs(
            self,
            request: models.DescribeSubjectiveEvaluationOutputsRequest,
            opts: Dict = None,
    ) -> models.DescribeSubjectiveEvaluationOutputsResponse:
        """
        获取主观评测模型推理输出
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeSubjectiveEvaluationOutputs"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeSubjectiveEvaluationOutputsResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeSubjectiveEvaluationProgress(
            self,
            request: models.DescribeSubjectiveEvaluationProgressRequest,
            opts: Dict = None,
    ) -> models.DescribeSubjectiveEvaluationProgressResponse:
        """
        获取主观评测推理进度接口
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeSubjectiveEvaluationProgress"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeSubjectiveEvaluationProgressResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeSubjectiveEvaluations(
            self,
            request: models.DescribeSubjectiveEvaluationsRequest,
            opts: Dict = None,
    ) -> models.DescribeSubjectiveEvaluationsResponse:
        """
        获取主观评测任务列表
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeSubjectiveEvaluations"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeSubjectiveEvaluationsResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeTrainingModelVersion(
            self,
            request: models.DescribeTrainingModelVersionRequest,
            opts: Dict = None,
    ) -> models.DescribeTrainingModelVersionResponse:
        """
        查询模型版本
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeTrainingModelVersion"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeTrainingModelVersionResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeTrainingModelVersions(
            self,
            request: models.DescribeTrainingModelVersionsRequest,
            opts: Dict = None,
    ) -> models.DescribeTrainingModelVersionsResponse:
        """
        模型版本列表
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeTrainingModelVersions"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeTrainingModelVersionsResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeTrainingTask(
            self,
            request: models.DescribeTrainingTaskRequest,
            opts: Dict = None,
    ) -> models.DescribeTrainingTaskResponse:
        """
        训练任务详情
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeTrainingTask"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeTrainingTaskResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeTrainingTaskPodUrl(
            self,
            request: models.DescribeTrainingTaskPodUrlRequest,
            opts: Dict = None,
    ) -> models.DescribeTrainingTaskPodUrlResponse:
        """
        获取单个训练任务实例的登录链接
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeTrainingTaskPodUrl"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeTrainingTaskPodUrlResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeTrainingTaskPods(
            self,
            request: models.DescribeTrainingTaskPodsRequest,
            opts: Dict = None,
    ) -> models.DescribeTrainingTaskPodsResponse:
        """
        训练任务pod列表
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeTrainingTaskPods"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeTrainingTaskPodsResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeTrainingTasks(
            self,
            request: models.DescribeTrainingTasksRequest,
            opts: Dict = None,
    ) -> models.DescribeTrainingTasksResponse:
        """
        训练任务列表
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeTrainingTasks"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeTrainingTasksResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeUploadedAggregatedMetricsConfig(
            self,
            request: models.DescribeUploadedAggregatedMetricsConfigRequest,
            opts: Dict = None,
    ) -> models.DescribeUploadedAggregatedMetricsConfigResponse:
        """
        获取已上传文件解析后的指标配置
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeUploadedAggregatedMetricsConfig"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeUploadedAggregatedMetricsConfigResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeUploadedAggregatedMetricsFiles(
            self,
            request: models.DescribeUploadedAggregatedMetricsFilesRequest,
            opts: Dict = None,
    ) -> models.DescribeUploadedAggregatedMetricsFilesResponse:
        """
        获取已上传的聚合指标配置文件
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeUploadedAggregatedMetricsFiles"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeUploadedAggregatedMetricsFilesResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeUploadedDatasetMetricsConfig(
            self,
            request: models.DescribeUploadedDatasetMetricsConfigRequest,
            opts: Dict = None,
    ) -> models.DescribeUploadedDatasetMetricsConfigResponse:
        """
        获取已上传文件解析后的指标配置
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeUploadedDatasetMetricsConfig"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeUploadedDatasetMetricsConfigResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeUploadedDatasetMetricsFiles(
            self,
            request: models.DescribeUploadedDatasetMetricsFilesRequest,
            opts: Dict = None,
    ) -> models.DescribeUploadedDatasetMetricsFilesResponse:
        """
        获取已上传的指标配置文件
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeUploadedDatasetMetricsFiles"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeUploadedDatasetMetricsFilesResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeWorkspace(
            self,
            request: models.DescribeWorkspaceRequest,
            opts: Dict = None,
    ) -> models.DescribeWorkspaceResponse:
        """
        查询工作空间详情
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeWorkspace"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeWorkspaceResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeWorkspaceMembers(
            self,
            request: models.DescribeWorkspaceMembersRequest,
            opts: Dict = None,
    ) -> models.DescribeWorkspaceMembersResponse:
        """
        查询空间成员列表
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeWorkspaceMembers"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeWorkspaceMembersResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeWorkspaceQuotaUsage(
            self,
            request: models.DescribeWorkspaceQuotaUsageRequest,
            opts: Dict = None,
    ) -> models.DescribeWorkspaceQuotaUsageResponse:
        """
        ## DescribeWorkspaceQuotaUsage 接口文档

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
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeWorkspaceQuotaUsage"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeWorkspaceQuotaUsageResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeWorkspaceQuotas(
            self,
            request: models.DescribeWorkspaceQuotasRequest,
            opts: Dict = None,
    ) -> models.DescribeWorkspaceQuotasResponse:
        """
        # DescribeWorkspaceQuotas 接口文档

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
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeWorkspaceQuotas"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeWorkspaceQuotasResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeWorkspaces(
            self,
            request: models.DescribeWorkspacesRequest,
            opts: Dict = None,
    ) -> models.DescribeWorkspacesResponse:
        """
        查询工作空间列表
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeWorkspaces"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeWorkspacesResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DestroyBillingResource(
            self,
            request: models.DestroyBillingResourceRequest,
            opts: Dict = None,
    ) -> models.DestroyBillingResourceResponse:
        """
        释放资源组节点; 适用场景：运行中和异常状态的节点
        """
        
        kwargs = {}
        kwargs["action"] = "DestroyBillingResource"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DestroyBillingResourceResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def EnableTrainingTaskClsConfig(
            self,
            request: models.EnableTrainingTaskClsConfigRequest,
            opts: Dict = None,
    ) -> models.EnableTrainingTaskClsConfigResponse:
        """
        开启CLS日志投递
        """
        
        kwargs = {}
        kwargs["action"] = "EnableTrainingTaskClsConfig"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.EnableTrainingTaskClsConfigResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ModifyBaseline(
            self,
            request: models.ModifyBaselineRequest,
            opts: Dict = None,
    ) -> models.ModifyBaselineResponse:
        """
        编辑基线标准
        """
        
        kwargs = {}
        kwargs["action"] = "ModifyBaseline"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ModifyBaselineResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ModifyBillingResourceGroup(
            self,
            request: models.ModifyBillingResourceGroupRequest,
            opts: Dict = None,
    ) -> models.ModifyBillingResourceGroupResponse:
        """
        更新资源组名称以及标签绑定
        """
        
        kwargs = {}
        kwargs["action"] = "ModifyBillingResourceGroup"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ModifyBillingResourceGroupResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ModifyBillingResourceGroupAttachedWorkspaces(
            self,
            request: models.ModifyBillingResourceGroupAttachedWorkspacesRequest,
            opts: Dict = None,
    ) -> models.ModifyBillingResourceGroupAttachedWorkspacesResponse:
        """
        修改资源组关联的工作空间列表
        """
        
        kwargs = {}
        kwargs["action"] = "ModifyBillingResourceGroupAttachedWorkspaces"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ModifyBillingResourceGroupAttachedWorkspacesResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ModifyBillingResourceGroupContainerNetwork(
            self,
            request: models.ModifyBillingResourceGroupContainerNetworkRequest,
            opts: Dict = None,
    ) -> models.ModifyBillingResourceGroupContainerNetworkResponse:
        """
        更新第三方资源组独立容器网络配置
        """
        
        kwargs = {}
        kwargs["action"] = "ModifyBillingResourceGroupContainerNetwork"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ModifyBillingResourceGroupContainerNetworkResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ModifyBillingResourceGroupEnableModels(
            self,
            request: models.ModifyBillingResourceGroupEnableModelsRequest,
            opts: Dict = None,
    ) -> models.ModifyBillingResourceGroupEnableModelsResponse:
        """
        更新资源组可用模块
        """
        
        kwargs = {}
        kwargs["action"] = "ModifyBillingResourceGroupEnableModels"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ModifyBillingResourceGroupEnableModelsResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ModifyBillingResourceGroupHotBackup(
            self,
            request: models.ModifyBillingResourceGroupHotBackupRequest,
            opts: Dict = None,
    ) -> models.ModifyBillingResourceGroupHotBackupResponse:
        """
        更新是否热备资源组
        """
        
        kwargs = {}
        kwargs["action"] = "ModifyBillingResourceGroupHotBackup"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ModifyBillingResourceGroupHotBackupResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ModifyBillingResourceGroupPresetResource(
            self,
            request: models.ModifyBillingResourceGroupPresetResourceRequest,
            opts: Dict = None,
    ) -> models.ModifyBillingResourceGroupPresetResourceResponse:
        """
        更新资源组预设资源
        """
        
        kwargs = {}
        kwargs["action"] = "ModifyBillingResourceGroupPresetResource"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ModifyBillingResourceGroupPresetResourceResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ModifyBillingResourceGroupQuota(
            self,
            request: models.ModifyBillingResourceGroupQuotaRequest,
            opts: Dict = None,
    ) -> models.ModifyBillingResourceGroupQuotaResponse:
        """
        修改资源组配额
        """
        
        kwargs = {}
        kwargs["action"] = "ModifyBillingResourceGroupQuota"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ModifyBillingResourceGroupQuotaResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ModifyBillingResourceGroupScheduleStrategy(
            self,
            request: models.ModifyBillingResourceGroupScheduleStrategyRequest,
            opts: Dict = None,
    ) -> models.ModifyBillingResourceGroupScheduleStrategyResponse:
        """
        更新资源组资源出借范围、调度策略、回收策略
        """
        
        kwargs = {}
        kwargs["action"] = "ModifyBillingResourceGroupScheduleStrategy"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ModifyBillingResourceGroupScheduleStrategyResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ModifyBillingResourceGroupSpaceEditEnabled(
            self,
            request: models.ModifyBillingResourceGroupSpaceEditEnabledRequest,
            opts: Dict = None,
    ) -> models.ModifyBillingResourceGroupSpaceEditEnabledResponse:
        """
        修改资源组空间内编辑开关
        """
        
        kwargs = {}
        kwargs["action"] = "ModifyBillingResourceGroupSpaceEditEnabled"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ModifyBillingResourceGroupSpaceEditEnabledResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ModifyEvaluationModelInfo(
            self,
            request: models.ModifyEvaluationModelInfoRequest,
            opts: Dict = None,
    ) -> models.ModifyEvaluationModelInfoResponse:
        """
        编辑待评测模型服务配置；按供应商编辑与单独编辑模型互斥，Supplier 与 ModelInfo 必须且只能填写一个
        """
        
        kwargs = {}
        kwargs["action"] = "ModifyEvaluationModelInfo"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ModifyEvaluationModelInfoResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ModifyEvaluationSet(
            self,
            request: models.ModifyEvaluationSetRequest,
            opts: Dict = None,
    ) -> models.ModifyEvaluationSetResponse:
        """
        编辑评测项
        """
        
        kwargs = {}
        kwargs["action"] = "ModifyEvaluationSet"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ModifyEvaluationSetResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ModifyEvaluationTemplate(
            self,
            request: models.ModifyEvaluationTemplateRequest,
            opts: Dict = None,
    ) -> models.ModifyEvaluationTemplateResponse:
        """
        编辑评测模板
        """
        
        kwargs = {}
        kwargs["action"] = "ModifyEvaluationTemplate"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ModifyEvaluationTemplateResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ModifyModelService(
            self,
            request: models.ModifyModelServiceRequest,
            opts: Dict = None,
    ) -> models.ModifyModelServiceResponse:
        """
        用于更新模型服务
        """
        
        kwargs = {}
        kwargs["action"] = "ModifyModelService"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ModifyModelServiceResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ModifyModelServiceAuthToken(
            self,
            request: models.ModifyModelServiceAuthTokenRequest,
            opts: Dict = None,
    ) -> models.ModifyModelServiceAuthTokenResponse:
        """
        修改一个 AuthToken
        """
        
        kwargs = {}
        kwargs["action"] = "ModifyModelServiceAuthToken"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ModifyModelServiceAuthTokenResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ModifyModelServiceAuthorization(
            self,
            request: models.ModifyModelServiceAuthorizationRequest,
            opts: Dict = None,
    ) -> models.ModifyModelServiceAuthorizationResponse:
        """
        修改服务鉴权配置
        """
        
        kwargs = {}
        kwargs["action"] = "ModifyModelServiceAuthorization"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ModifyModelServiceAuthorizationResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ModifyNotebook(
            self,
            request: models.ModifyNotebookRequest,
            opts: Dict = None,
    ) -> models.ModifyNotebookResponse:
        """
        修改Notebook
        """
        
        kwargs = {}
        kwargs["action"] = "ModifyNotebook"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ModifyNotebookResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ModifyNotebookTags(
            self,
            request: models.ModifyNotebookTagsRequest,
            opts: Dict = None,
    ) -> models.ModifyNotebookTagsResponse:
        """
        修改Notebook标签
        """
        
        kwargs = {}
        kwargs["action"] = "ModifyNotebookTags"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ModifyNotebookTagsResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ModifyObjectiveEvaluation(
            self,
            request: models.ModifyObjectiveEvaluationRequest,
            opts: Dict = None,
    ) -> models.ModifyObjectiveEvaluationResponse:
        """
        编辑客观评测接口
        """
        
        kwargs = {}
        kwargs["action"] = "ModifyObjectiveEvaluation"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ModifyObjectiveEvaluationResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ModifyObjectiveEvaluationMetricsWeights(
            self,
            request: models.ModifyObjectiveEvaluationMetricsWeightsRequest,
            opts: Dict = None,
    ) -> models.ModifyObjectiveEvaluationMetricsWeightsResponse:
        """
        修改评测整体指标权重
        """
        
        kwargs = {}
        kwargs["action"] = "ModifyObjectiveEvaluationMetricsWeights"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ModifyObjectiveEvaluationMetricsWeightsResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ModifyObjectiveEvaluationName(
            self,
            request: models.ModifyObjectiveEvaluationNameRequest,
            opts: Dict = None,
    ) -> models.ModifyObjectiveEvaluationNameResponse:
        """
        修改客观评测名称
        """
        
        kwargs = {}
        kwargs["action"] = "ModifyObjectiveEvaluationName"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ModifyObjectiveEvaluationNameResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ModifyObjevalTags(
            self,
            request: models.ModifyObjevalTagsRequest,
            opts: Dict = None,
    ) -> models.ModifyObjevalTagsResponse:
        """
        修改客观评测任务标签
        """
        
        kwargs = {}
        kwargs["action"] = "ModifyObjevalTags"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ModifyObjevalTagsResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ModifyPerformanceEvaluation(
            self,
            request: models.ModifyPerformanceEvaluationRequest,
            opts: Dict = None,
    ) -> models.ModifyPerformanceEvaluationResponse:
        """
        修改性能评测接口
        """
        
        kwargs = {}
        kwargs["action"] = "ModifyPerformanceEvaluation"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ModifyPerformanceEvaluationResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ModifyPerformanceEvaluationConclusionConfig(
            self,
            request: models.ModifyPerformanceEvaluationConclusionConfigRequest,
            opts: Dict = None,
    ) -> models.ModifyPerformanceEvaluationConclusionConfigResponse:
        """
        编辑性能评测任务最终指标配置
        """
        
        kwargs = {}
        kwargs["action"] = "ModifyPerformanceEvaluationConclusionConfig"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ModifyPerformanceEvaluationConclusionConfigResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ModifyRole(
            self,
            request: models.ModifyRoleRequest,
            opts: Dict = None,
    ) -> models.ModifyRoleResponse:
        """
        修改自定义角色
        """
        
        kwargs = {}
        kwargs["action"] = "ModifyRole"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ModifyRoleResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ModifyRoleAccessRules(
            self,
            request: models.ModifyRoleAccessRulesRequest,
            opts: Dict = None,
    ) -> models.ModifyRoleAccessRulesResponse:
        """
        修改自定义角色的权限规则
        """
        
        kwargs = {}
        kwargs["action"] = "ModifyRoleAccessRules"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ModifyRoleAccessRulesResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ModifyRoleUserGrant(
            self,
            request: models.ModifyRoleUserGrantRequest,
            opts: Dict = None,
    ) -> models.ModifyRoleUserGrantResponse:
        """
        修改角色下用户的授权状态
        """
        
        kwargs = {}
        kwargs["action"] = "ModifyRoleUserGrant"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ModifyRoleUserGrantResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ModifyServiceGroupWeights(
            self,
            request: models.ModifyServiceGroupWeightsRequest,
            opts: Dict = None,
    ) -> models.ModifyServiceGroupWeightsResponse:
        """
        更新推理服务组流量分配
        """
        
        kwargs = {}
        kwargs["action"] = "ModifyServiceGroupWeights"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ModifyServiceGroupWeightsResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ModifySubevalTags(
            self,
            request: models.ModifySubevalTagsRequest,
            opts: Dict = None,
    ) -> models.ModifySubevalTagsResponse:
        """
        修改主观评测任务标签
        """
        
        kwargs = {}
        kwargs["action"] = "ModifySubevalTags"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ModifySubevalTagsResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ModifySubjectiveEvaluation(
            self,
            request: models.ModifySubjectiveEvaluationRequest,
            opts: Dict = None,
    ) -> models.ModifySubjectiveEvaluationResponse:
        """
        编辑主观评测接口
        """
        
        kwargs = {}
        kwargs["action"] = "ModifySubjectiveEvaluation"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ModifySubjectiveEvaluationResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ModifySubjectiveEvaluationName(
            self,
            request: models.ModifySubjectiveEvaluationNameRequest,
            opts: Dict = None,
    ) -> models.ModifySubjectiveEvaluationNameResponse:
        """
        修改主观评测名称
        """
        
        kwargs = {}
        kwargs["action"] = "ModifySubjectiveEvaluationName"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ModifySubjectiveEvaluationNameResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ModifyTrainingTaskSchedulingPolicy(
            self,
            request: models.ModifyTrainingTaskSchedulingPolicyRequest,
            opts: Dict = None,
    ) -> models.ModifyTrainingTaskSchedulingPolicyResponse:
        """
        更新训练任务的调度策略
        """
        
        kwargs = {}
        kwargs["action"] = "ModifyTrainingTaskSchedulingPolicy"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ModifyTrainingTaskSchedulingPolicyResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ModifyUserGrant(
            self,
            request: models.ModifyUserGrantRequest,
            opts: Dict = None,
    ) -> models.ModifyUserGrantResponse:
        """
        更新用户授权
        """
        
        kwargs = {}
        kwargs["action"] = "ModifyUserGrant"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ModifyUserGrantResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ModifyWorkspaceMembers(
            self,
            request: models.ModifyWorkspaceMembersRequest,
            opts: Dict = None,
    ) -> models.ModifyWorkspaceMembersResponse:
        """
        更新空间用户列表
        """
        
        kwargs = {}
        kwargs["action"] = "ModifyWorkspaceMembers"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ModifyWorkspaceMembersResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def PushTrainingMetrics(
            self,
            request: models.PushTrainingMetricsRequest,
            opts: Dict = None,
    ) -> models.PushTrainingMetricsResponse:
        """
        上报训练自定义指标
        """
        
        kwargs = {}
        kwargs["action"] = "PushTrainingMetrics"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.PushTrainingMetricsResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ReleaseBillingPostpaidSWInstances(
            self,
            request: models.ReleaseBillingPostpaidSWInstancesRequest,
            opts: Dict = None,
    ) -> models.ReleaseBillingPostpaidSWInstancesResponse:
        """
        释放按量计费的纳管节点
        """
        
        kwargs = {}
        kwargs["action"] = "ReleaseBillingPostpaidSWInstances"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ReleaseBillingPostpaidSWInstancesResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def StartNotebook(
            self,
            request: models.StartNotebookRequest,
            opts: Dict = None,
    ) -> models.StartNotebookResponse:
        """
        启动Notebook
        """
        
        kwargs = {}
        kwargs["action"] = "StartNotebook"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.StartNotebookResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def StartTrainingTask(
            self,
            request: models.StartTrainingTaskRequest,
            opts: Dict = None,
    ) -> models.StartTrainingTaskResponse:
        """
        启动模型训练任务
        """
        
        kwargs = {}
        kwargs["action"] = "StartTrainingTask"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.StartTrainingTaskResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def StopModelAccelerateTask(
            self,
            request: models.StopModelAccelerateTaskRequest,
            opts: Dict = None,
    ) -> models.StopModelAccelerateTaskResponse:
        """
        停止模型加速任务
        """
        
        kwargs = {}
        kwargs["action"] = "StopModelAccelerateTask"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.StopModelAccelerateTaskResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def StopNotebook(
            self,
            request: models.StopNotebookRequest,
            opts: Dict = None,
    ) -> models.StopNotebookResponse:
        """
        停止Notebook
        """
        
        kwargs = {}
        kwargs["action"] = "StopNotebook"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.StopNotebookResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def StopObjectiveEvaluation(
            self,
            request: models.StopObjectiveEvaluationRequest,
            opts: Dict = None,
    ) -> models.StopObjectiveEvaluationResponse:
        """
        停止客观评测接口
        """
        
        kwargs = {}
        kwargs["action"] = "StopObjectiveEvaluation"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.StopObjectiveEvaluationResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def StopPerformanceEvaluation(
            self,
            request: models.StopPerformanceEvaluationRequest,
            opts: Dict = None,
    ) -> models.StopPerformanceEvaluationResponse:
        """
        停止性能评测接口
        """
        
        kwargs = {}
        kwargs["action"] = "StopPerformanceEvaluation"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.StopPerformanceEvaluationResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def StopSubjectiveEvaluation(
            self,
            request: models.StopSubjectiveEvaluationRequest,
            opts: Dict = None,
    ) -> models.StopSubjectiveEvaluationResponse:
        """
        停止主观评测接口
        """
        
        kwargs = {}
        kwargs["action"] = "StopSubjectiveEvaluation"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.StopSubjectiveEvaluationResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def StopTrainingTask(
            self,
            request: models.StopTrainingTaskRequest,
            opts: Dict = None,
    ) -> models.StopTrainingTaskResponse:
        """
        停止模型训练任务
        """
        
        kwargs = {}
        kwargs["action"] = "StopTrainingTask"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.StopTrainingTaskResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def SubmitEvaluationScore(
            self,
            request: models.SubmitEvaluationScoreRequest,
            opts: Dict = None,
    ) -> models.SubmitEvaluationScoreResponse:
        """
        对在线服务的回复进行打分
        """
        
        kwargs = {}
        kwargs["action"] = "SubmitEvaluationScore"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.SubmitEvaluationScoreResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def UpdateDataSource(
            self,
            request: models.UpdateDataSourceRequest,
            opts: Dict = None,
    ) -> models.UpdateDataSourceResponse:
        """
        更新数据源
        """
        
        kwargs = {}
        kwargs["action"] = "UpdateDataSource"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.UpdateDataSourceResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def UpdateMountLimit(
            self,
            request: models.UpdateMountLimitRequest,
            opts: Dict = None,
    ) -> models.UpdateMountLimitResponse:
        """
        创建挂载限制
        """
        
        kwargs = {}
        kwargs["action"] = "UpdateMountLimit"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.UpdateMountLimitResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def UpdateSubAccountLinuxUserInfo(
            self,
            request: models.UpdateSubAccountLinuxUserInfoRequest,
            opts: Dict = None,
    ) -> models.UpdateSubAccountLinuxUserInfoResponse:
        """
        更新子账号Linux用户信息
        """
        
        kwargs = {}
        kwargs["action"] = "UpdateSubAccountLinuxUserInfo"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.UpdateSubAccountLinuxUserInfoResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)