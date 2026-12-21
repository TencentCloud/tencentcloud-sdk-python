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
from tencentcloud.es.v20180416 import models


class EsClient(AbstractClient):
    _apiVersion = '2018-04-16'
    _endpoint = 'es.tencentcloudapi.com'
    _service = 'es'


    def CheckMigrateIndexMetaData(self, request):
        r"""检查cos迁移索引元数据

        :param request: Request instance for CheckMigrateIndexMetaData.
        :type request: :class:`tencentcloud.es.v20180416.models.CheckMigrateIndexMetaDataRequest`
        :rtype: :class:`tencentcloud.es.v20180416.models.CheckMigrateIndexMetaDataResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("CheckMigrateIndexMetaData", params, headers=headers)
            response = json.loads(body)
            model = models.CheckMigrateIndexMetaDataResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def CheckUpdateInstance(self, request):
        r"""检查实例变配操作是否可以发起

        :param request: Request instance for CheckUpdateInstance.
        :type request: :class:`tencentcloud.es.v20180416.models.CheckUpdateInstanceRequest`
        :rtype: :class:`tencentcloud.es.v20180416.models.CheckUpdateInstanceResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("CheckUpdateInstance", params, headers=headers)
            response = json.loads(body)
            model = models.CheckUpdateInstanceResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def CreateAutoBackUpStrategy(self, request):
        r"""新建自动备份快照策略

        :param request: Request instance for CreateAutoBackUpStrategy.
        :type request: :class:`tencentcloud.es.v20180416.models.CreateAutoBackUpStrategyRequest`
        :rtype: :class:`tencentcloud.es.v20180416.models.CreateAutoBackUpStrategyResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("CreateAutoBackUpStrategy", params, headers=headers)
            response = json.loads(body)
            model = models.CreateAutoBackUpStrategyResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def CreateClusterSnapshot(self, request):
        r"""集群快照手动创建

        :param request: Request instance for CreateClusterSnapshot.
        :type request: :class:`tencentcloud.es.v20180416.models.CreateClusterSnapshotRequest`
        :rtype: :class:`tencentcloud.es.v20180416.models.CreateClusterSnapshotResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("CreateClusterSnapshot", params, headers=headers)
            response = json.loads(body)
            model = models.CreateClusterSnapshotResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def CreateCollector(self, request):
        r"""用于创建Beats采集器

        :param request: Request instance for CreateCollector.
        :type request: :class:`tencentcloud.es.v20180416.models.CreateCollectorRequest`
        :rtype: :class:`tencentcloud.es.v20180416.models.CreateCollectorResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("CreateCollector", params, headers=headers)
            response = json.loads(body)
            model = models.CreateCollectorResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def CreateCosMigrateToServerlessInstance(self, request):
        r"""cos迁移流程

        :param request: Request instance for CreateCosMigrateToServerlessInstance.
        :type request: :class:`tencentcloud.es.v20180416.models.CreateCosMigrateToServerlessInstanceRequest`
        :rtype: :class:`tencentcloud.es.v20180416.models.CreateCosMigrateToServerlessInstanceResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("CreateCosMigrateToServerlessInstance", params, headers=headers)
            response = json.loads(body)
            model = models.CreateCosMigrateToServerlessInstanceResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def CreateIndex(self, request):
        r"""创建索引

        :param request: Request instance for CreateIndex.
        :type request: :class:`tencentcloud.es.v20180416.models.CreateIndexRequest`
        :rtype: :class:`tencentcloud.es.v20180416.models.CreateIndexResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("CreateIndex", params, headers=headers)
            response = json.loads(body)
            model = models.CreateIndexResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def CreateInstance(self, request):
        r"""创建指定规格的ES集群实例

        :param request: Request instance for CreateInstance.
        :type request: :class:`tencentcloud.es.v20180416.models.CreateInstanceRequest`
        :rtype: :class:`tencentcloud.es.v20180416.models.CreateInstanceResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("CreateInstance", params, headers=headers)
            response = json.loads(body)
            model = models.CreateInstanceResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def CreateLogstashInstance(self, request):
        r"""用于创建Logstash实例

        :param request: Request instance for CreateLogstashInstance.
        :type request: :class:`tencentcloud.es.v20180416.models.CreateLogstashInstanceRequest`
        :rtype: :class:`tencentcloud.es.v20180416.models.CreateLogstashInstanceResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("CreateLogstashInstance", params, headers=headers)
            response = json.loads(body)
            model = models.CreateLogstashInstanceResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def CreateServerlessInstance(self, request):
        r"""创建Serverless索引

        :param request: Request instance for CreateServerlessInstance.
        :type request: :class:`tencentcloud.es.v20180416.models.CreateServerlessInstanceRequest`
        :rtype: :class:`tencentcloud.es.v20180416.models.CreateServerlessInstanceResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("CreateServerlessInstance", params, headers=headers)
            response = json.loads(body)
            model = models.CreateServerlessInstanceResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def CreateServerlessSpaceUser(self, request):
        r"""创建Serverless空间子用户

        :param request: Request instance for CreateServerlessSpaceUser.
        :type request: :class:`tencentcloud.es.v20180416.models.CreateServerlessSpaceUserRequest`
        :rtype: :class:`tencentcloud.es.v20180416.models.CreateServerlessSpaceUserResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("CreateServerlessSpaceUser", params, headers=headers)
            response = json.loads(body)
            model = models.CreateServerlessSpaceUserResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def CreateServerlessSpaceV2(self, request):
        r"""创建Serverless索引空间

        :param request: Request instance for CreateServerlessSpaceV2.
        :type request: :class:`tencentcloud.es.v20180416.models.CreateServerlessSpaceV2Request`
        :rtype: :class:`tencentcloud.es.v20180416.models.CreateServerlessSpaceV2Response`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("CreateServerlessSpaceV2", params, headers=headers)
            response = json.loads(body)
            model = models.CreateServerlessSpaceV2Response()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DeleteAutoBackUpStrategy(self, request):
        r"""删除自动备份快照策略

        :param request: Request instance for DeleteAutoBackUpStrategy.
        :type request: :class:`tencentcloud.es.v20180416.models.DeleteAutoBackUpStrategyRequest`
        :rtype: :class:`tencentcloud.es.v20180416.models.DeleteAutoBackUpStrategyResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DeleteAutoBackUpStrategy", params, headers=headers)
            response = json.loads(body)
            model = models.DeleteAutoBackUpStrategyResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DeleteClusterSnapshot(self, request):
        r"""删除快照仓库里备份的快照

        :param request: Request instance for DeleteClusterSnapshot.
        :type request: :class:`tencentcloud.es.v20180416.models.DeleteClusterSnapshotRequest`
        :rtype: :class:`tencentcloud.es.v20180416.models.DeleteClusterSnapshotResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DeleteClusterSnapshot", params, headers=headers)
            response = json.loads(body)
            model = models.DeleteClusterSnapshotResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DeleteIndex(self, request):
        r"""删除索引

        :param request: Request instance for DeleteIndex.
        :type request: :class:`tencentcloud.es.v20180416.models.DeleteIndexRequest`
        :rtype: :class:`tencentcloud.es.v20180416.models.DeleteIndexResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DeleteIndex", params, headers=headers)
            response = json.loads(body)
            model = models.DeleteIndexResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DeleteInstance(self, request):
        r"""销毁集群实例

        :param request: Request instance for DeleteInstance.
        :type request: :class:`tencentcloud.es.v20180416.models.DeleteInstanceRequest`
        :rtype: :class:`tencentcloud.es.v20180416.models.DeleteInstanceResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DeleteInstance", params, headers=headers)
            response = json.loads(body)
            model = models.DeleteInstanceResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DeleteLogstashInstance(self, request):
        r"""用于删除Logstash实例

        :param request: Request instance for DeleteLogstashInstance.
        :type request: :class:`tencentcloud.es.v20180416.models.DeleteLogstashInstanceRequest`
        :rtype: :class:`tencentcloud.es.v20180416.models.DeleteLogstashInstanceResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DeleteLogstashInstance", params, headers=headers)
            response = json.loads(body)
            model = models.DeleteLogstashInstanceResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DeleteLogstashPipelines(self, request):
        r"""用于批量删除Logstash管道

        :param request: Request instance for DeleteLogstashPipelines.
        :type request: :class:`tencentcloud.es.v20180416.models.DeleteLogstashPipelinesRequest`
        :rtype: :class:`tencentcloud.es.v20180416.models.DeleteLogstashPipelinesResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DeleteLogstashPipelines", params, headers=headers)
            response = json.loads(body)
            model = models.DeleteLogstashPipelinesResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DeleteServerlessInstance(self, request):
        r"""删除Serverless索引

        :param request: Request instance for DeleteServerlessInstance.
        :type request: :class:`tencentcloud.es.v20180416.models.DeleteServerlessInstanceRequest`
        :rtype: :class:`tencentcloud.es.v20180416.models.DeleteServerlessInstanceResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DeleteServerlessInstance", params, headers=headers)
            response = json.loads(body)
            model = models.DeleteServerlessInstanceResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DeleteServerlessSpaceUser(self, request):
        r"""删除Serverless空间子用户

        :param request: Request instance for DeleteServerlessSpaceUser.
        :type request: :class:`tencentcloud.es.v20180416.models.DeleteServerlessSpaceUserRequest`
        :rtype: :class:`tencentcloud.es.v20180416.models.DeleteServerlessSpaceUserResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DeleteServerlessSpaceUser", params, headers=headers)
            response = json.loads(body)
            model = models.DeleteServerlessSpaceUserResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeAutoBackUpStrategy(self, request):
        r"""获取自动备份快照策略信息

        :param request: Request instance for DescribeAutoBackUpStrategy.
        :type request: :class:`tencentcloud.es.v20180416.models.DescribeAutoBackUpStrategyRequest`
        :rtype: :class:`tencentcloud.es.v20180416.models.DescribeAutoBackUpStrategyResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeAutoBackUpStrategy", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeAutoBackUpStrategyResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeAutoScaleDiskInfo(self, request):
        r"""获取自动扩盘参数

        :param request: Request instance for DescribeAutoScaleDiskInfo.
        :type request: :class:`tencentcloud.es.v20180416.models.DescribeAutoScaleDiskInfoRequest`
        :rtype: :class:`tencentcloud.es.v20180416.models.DescribeAutoScaleDiskInfoResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeAutoScaleDiskInfo", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeAutoScaleDiskInfoResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeClusterDiskRange(self, request):
        r"""获取集群节点磁盘大小上下限

        :param request: Request instance for DescribeClusterDiskRange.
        :type request: :class:`tencentcloud.es.v20180416.models.DescribeClusterDiskRangeRequest`
        :rtype: :class:`tencentcloud.es.v20180416.models.DescribeClusterDiskRangeResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeClusterDiskRange", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeClusterDiskRangeResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeClusterSnapshot(self, request):
        r"""获取快照备份列表

        :param request: Request instance for DescribeClusterSnapshot.
        :type request: :class:`tencentcloud.es.v20180416.models.DescribeClusterSnapshotRequest`
        :rtype: :class:`tencentcloud.es.v20180416.models.DescribeClusterSnapshotResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeClusterSnapshot", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeClusterSnapshotResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeCosBackupStrategyViews(self, request):
        r"""获取集群自动备份策略概览

        :param request: Request instance for DescribeCosBackupStrategyViews.
        :type request: :class:`tencentcloud.es.v20180416.models.DescribeCosBackupStrategyViewsRequest`
        :rtype: :class:`tencentcloud.es.v20180416.models.DescribeCosBackupStrategyViewsResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeCosBackupStrategyViews", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeCosBackupStrategyViewsResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeDiagnose(self, request):
        r"""查询智能运维诊断结果报告

        :param request: Request instance for DescribeDiagnose.
        :type request: :class:`tencentcloud.es.v20180416.models.DescribeDiagnoseRequest`
        :rtype: :class:`tencentcloud.es.v20180416.models.DescribeDiagnoseResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeDiagnose", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeDiagnoseResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeEsInstanceEventLists(self, request):
        r"""查询事件中心列表

        :param request: Request instance for DescribeEsInstanceEventLists.
        :type request: :class:`tencentcloud.es.v20180416.models.DescribeEsInstanceEventListsRequest`
        :rtype: :class:`tencentcloud.es.v20180416.models.DescribeEsInstanceEventListsResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeEsInstanceEventLists", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeEsInstanceEventListsResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeEventDataDetail(self, request):
        r"""查询事件详情

        :param request: Request instance for DescribeEventDataDetail.
        :type request: :class:`tencentcloud.es.v20180416.models.DescribeEventDataDetailRequest`
        :rtype: :class:`tencentcloud.es.v20180416.models.DescribeEventDataDetailResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeEventDataDetail", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeEventDataDetailResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeEventInfoList(self, request):
        r"""查询事件类型列表

        :param request: Request instance for DescribeEventInfoList.
        :type request: :class:`tencentcloud.es.v20180416.models.DescribeEventInfoListRequest`
        :rtype: :class:`tencentcloud.es.v20180416.models.DescribeEventInfoListResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeEventInfoList", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeEventInfoListResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeForceMergeTask(self, request):
        r"""查询新增的forcemerge任务列表

        :param request: Request instance for DescribeForceMergeTask.
        :type request: :class:`tencentcloud.es.v20180416.models.DescribeForceMergeTaskRequest`
        :rtype: :class:`tencentcloud.es.v20180416.models.DescribeForceMergeTaskResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeForceMergeTask", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeForceMergeTaskResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeIndexList(self, request):
        r"""获取索引列表

        :param request: Request instance for DescribeIndexList.
        :type request: :class:`tencentcloud.es.v20180416.models.DescribeIndexListRequest`
        :rtype: :class:`tencentcloud.es.v20180416.models.DescribeIndexListResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeIndexList", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeIndexListResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeIndexMeta(self, request):
        r"""获取索引元数据

        :param request: Request instance for DescribeIndexMeta.
        :type request: :class:`tencentcloud.es.v20180416.models.DescribeIndexMetaRequest`
        :rtype: :class:`tencentcloud.es.v20180416.models.DescribeIndexMetaResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeIndexMeta", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeIndexMetaResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeInstanceLogs(self, request):
        r"""查询用户该地域下符合条件的ES集群的日志

        :param request: Request instance for DescribeInstanceLogs.
        :type request: :class:`tencentcloud.es.v20180416.models.DescribeInstanceLogsRequest`
        :rtype: :class:`tencentcloud.es.v20180416.models.DescribeInstanceLogsResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeInstanceLogs", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeInstanceLogsResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeInstanceOperations(self, request):
        r"""查询实例指定条件下的操作记录

        :param request: Request instance for DescribeInstanceOperations.
        :type request: :class:`tencentcloud.es.v20180416.models.DescribeInstanceOperationsRequest`
        :rtype: :class:`tencentcloud.es.v20180416.models.DescribeInstanceOperationsResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeInstanceOperations", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeInstanceOperationsResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeInstancePluginList(self, request):
        r"""查询实例插件列表

        :param request: Request instance for DescribeInstancePluginList.
        :type request: :class:`tencentcloud.es.v20180416.models.DescribeInstancePluginListRequest`
        :rtype: :class:`tencentcloud.es.v20180416.models.DescribeInstancePluginListResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeInstancePluginList", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeInstancePluginListResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeInstances(self, request):
        r"""查询用户该地域下符合条件的所有实例

        :param request: Request instance for DescribeInstances.
        :type request: :class:`tencentcloud.es.v20180416.models.DescribeInstancesRequest`
        :rtype: :class:`tencentcloud.es.v20180416.models.DescribeInstancesResponse`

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


    def DescribeLogstashInstanceLogs(self, request):
        r"""查询用户该地域下符合条件的Logstash实例的日志

        :param request: Request instance for DescribeLogstashInstanceLogs.
        :type request: :class:`tencentcloud.es.v20180416.models.DescribeLogstashInstanceLogsRequest`
        :rtype: :class:`tencentcloud.es.v20180416.models.DescribeLogstashInstanceLogsResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeLogstashInstanceLogs", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeLogstashInstanceLogsResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeLogstashInstanceOperations(self, request):
        r"""查询实例指定条件下的操作记录

        :param request: Request instance for DescribeLogstashInstanceOperations.
        :type request: :class:`tencentcloud.es.v20180416.models.DescribeLogstashInstanceOperationsRequest`
        :rtype: :class:`tencentcloud.es.v20180416.models.DescribeLogstashInstanceOperationsResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeLogstashInstanceOperations", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeLogstashInstanceOperationsResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeLogstashInstances(self, request):
        r"""查询用户该地域下符合条件的所有Logstash实例

        :param request: Request instance for DescribeLogstashInstances.
        :type request: :class:`tencentcloud.es.v20180416.models.DescribeLogstashInstancesRequest`
        :rtype: :class:`tencentcloud.es.v20180416.models.DescribeLogstashInstancesResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeLogstashInstances", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeLogstashInstancesResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeLogstashPipelines(self, request):
        r"""用于获取Logstash实例管道列表

        :param request: Request instance for DescribeLogstashPipelines.
        :type request: :class:`tencentcloud.es.v20180416.models.DescribeLogstashPipelinesRequest`
        :rtype: :class:`tencentcloud.es.v20180416.models.DescribeLogstashPipelinesResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeLogstashPipelines", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeLogstashPipelinesResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeLogstashViews(self, request):
        r"""查询Logstash集群视图

        :param request: Request instance for DescribeLogstashViews.
        :type request: :class:`tencentcloud.es.v20180416.models.DescribeLogstashViewsRequest`
        :rtype: :class:`tencentcloud.es.v20180416.models.DescribeLogstashViewsResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeLogstashViews", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeLogstashViewsResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeRegions(self, request):
        r"""查询ES支持的地域列表

        :param request: Request instance for DescribeRegions.
        :type request: :class:`tencentcloud.es.v20180416.models.DescribeRegionsRequest`
        :rtype: :class:`tencentcloud.es.v20180416.models.DescribeRegionsResponse`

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


    def DescribeRequestInstancePolicy(self, request):
        r"""集群可访问API展示

        :param request: Request instance for DescribeRequestInstancePolicy.
        :type request: :class:`tencentcloud.es.v20180416.models.DescribeRequestInstancePolicyRequest`
        :rtype: :class:`tencentcloud.es.v20180416.models.DescribeRequestInstancePolicyResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeRequestInstancePolicy", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeRequestInstancePolicyResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeServerlessInstances(self, request):
        r"""Serverless获取索引列表

        :param request: Request instance for DescribeServerlessInstances.
        :type request: :class:`tencentcloud.es.v20180416.models.DescribeServerlessInstancesRequest`
        :rtype: :class:`tencentcloud.es.v20180416.models.DescribeServerlessInstancesResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeServerlessInstances", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeServerlessInstancesResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeServerlessMetrics(self, request):
        r"""获取serverless实例对应指标，获取space维度时不需要传入indexid，获取index时不需要传入spaceid
        获取一段时间时间范围内的指标数据

        :param request: Request instance for DescribeServerlessMetrics.
        :type request: :class:`tencentcloud.es.v20180416.models.DescribeServerlessMetricsRequest`
        :rtype: :class:`tencentcloud.es.v20180416.models.DescribeServerlessMetricsResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeServerlessMetrics", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeServerlessMetricsResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeServerlessSpaceUser(self, request):
        r"""查看Serverless空间子用户

        :param request: Request instance for DescribeServerlessSpaceUser.
        :type request: :class:`tencentcloud.es.v20180416.models.DescribeServerlessSpaceUserRequest`
        :rtype: :class:`tencentcloud.es.v20180416.models.DescribeServerlessSpaceUserResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeServerlessSpaceUser", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeServerlessSpaceUserResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeServerlessSpaces(self, request):
        r"""获取Serverless索引空间列表

        :param request: Request instance for DescribeServerlessSpaces.
        :type request: :class:`tencentcloud.es.v20180416.models.DescribeServerlessSpacesRequest`
        :rtype: :class:`tencentcloud.es.v20180416.models.DescribeServerlessSpacesResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeServerlessSpaces", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeServerlessSpacesResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeSnapshotViews(self, request):
        r"""获取集群快照列表概览

        :param request: Request instance for DescribeSnapshotViews.
        :type request: :class:`tencentcloud.es.v20180416.models.DescribeSnapshotViewsRequest`
        :rtype: :class:`tencentcloud.es.v20180416.models.DescribeSnapshotViewsResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeSnapshotViews", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeSnapshotViewsResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeSpaceKibanaTools(self, request):
        r"""space维度的kibana获取登录token

        :param request: Request instance for DescribeSpaceKibanaTools.
        :type request: :class:`tencentcloud.es.v20180416.models.DescribeSpaceKibanaToolsRequest`
        :rtype: :class:`tencentcloud.es.v20180416.models.DescribeSpaceKibanaToolsResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeSpaceKibanaTools", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeSpaceKibanaToolsResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeUpgrade(self, request):
        r"""获取实例可升级列表，包括可升级的大版本、商业特性

        :param request: Request instance for DescribeUpgrade.
        :type request: :class:`tencentcloud.es.v20180416.models.DescribeUpgradeRequest`
        :rtype: :class:`tencentcloud.es.v20180416.models.DescribeUpgradeResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeUpgrade", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeUpgradeResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeUserCosSnapshotList(self, request):
        r"""查询快照信息接口

        :param request: Request instance for DescribeUserCosSnapshotList.
        :type request: :class:`tencentcloud.es.v20180416.models.DescribeUserCosSnapshotListRequest`
        :rtype: :class:`tencentcloud.es.v20180416.models.DescribeUserCosSnapshotListResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeUserCosSnapshotList", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeUserCosSnapshotListResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DescribeViews(self, request):
        r"""查询集群各视图数据，包括集群维度、节点维度、Kibana维度

        :param request: Request instance for DescribeViews.
        :type request: :class:`tencentcloud.es.v20180416.models.DescribeViewsRequest`
        :rtype: :class:`tencentcloud.es.v20180416.models.DescribeViewsResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DescribeViews", params, headers=headers)
            response = json.loads(body)
            model = models.DescribeViewsResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def DiagnoseInstance(self, request):
        r"""智能运维诊断集群

        :param request: Request instance for DiagnoseInstance.
        :type request: :class:`tencentcloud.es.v20180416.models.DiagnoseInstanceRequest`
        :rtype: :class:`tencentcloud.es.v20180416.models.DiagnoseInstanceResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("DiagnoseInstance", params, headers=headers)
            response = json.loads(body)
            model = models.DiagnoseInstanceResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def ExportIpTraceLog(self, request):
        r"""查询IP溯源日志原始数据

        :param request: Request instance for ExportIpTraceLog.
        :type request: :class:`tencentcloud.es.v20180416.models.ExportIpTraceLogRequest`
        :rtype: :class:`tencentcloud.es.v20180416.models.ExportIpTraceLogResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("ExportIpTraceLog", params, headers=headers)
            response = json.loads(body)
            model = models.ExportIpTraceLogResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def GetDiagnoseSettings(self, request):
        r"""查看智能运维配置

        :param request: Request instance for GetDiagnoseSettings.
        :type request: :class:`tencentcloud.es.v20180416.models.GetDiagnoseSettingsRequest`
        :rtype: :class:`tencentcloud.es.v20180416.models.GetDiagnoseSettingsResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("GetDiagnoseSettings", params, headers=headers)
            response = json.loads(body)
            model = models.GetDiagnoseSettingsResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def GetIpTraceStatus(self, request):
        r"""查询IP溯源状态

        :param request: Request instance for GetIpTraceStatus.
        :type request: :class:`tencentcloud.es.v20180416.models.GetIpTraceStatusRequest`
        :rtype: :class:`tencentcloud.es.v20180416.models.GetIpTraceStatusResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("GetIpTraceStatus", params, headers=headers)
            response = json.loads(body)
            model = models.GetIpTraceStatusResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def GetRequestTargetNodeTypes(self, request):
        r"""获取接收客户端请求的节点类型

        :param request: Request instance for GetRequestTargetNodeTypes.
        :type request: :class:`tencentcloud.es.v20180416.models.GetRequestTargetNodeTypesRequest`
        :rtype: :class:`tencentcloud.es.v20180416.models.GetRequestTargetNodeTypesResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("GetRequestTargetNodeTypes", params, headers=headers)
            response = json.loads(body)
            model = models.GetRequestTargetNodeTypesResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def InquirePriceRenewInstance(self, request):
        r"""集群续费询价接口，续费前通过调用该接口，可获取集群续费的价格。

        :param request: Request instance for InquirePriceRenewInstance.
        :type request: :class:`tencentcloud.es.v20180416.models.InquirePriceRenewInstanceRequest`
        :rtype: :class:`tencentcloud.es.v20180416.models.InquirePriceRenewInstanceResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("InquirePriceRenewInstance", params, headers=headers)
            response = json.loads(body)
            model = models.InquirePriceRenewInstanceResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def InstallInstanceModel(self, request):
        r"""ES集群安装模型接口

        :param request: Request instance for InstallInstanceModel.
        :type request: :class:`tencentcloud.es.v20180416.models.InstallInstanceModelRequest`
        :rtype: :class:`tencentcloud.es.v20180416.models.InstallInstanceModelResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("InstallInstanceModel", params, headers=headers)
            response = json.loads(body)
            model = models.InstallInstanceModelResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def ModifyAutoBackUpCommonInfo(self, request):
        r"""修改自动备份快照策略公共信息

        :param request: Request instance for ModifyAutoBackUpCommonInfo.
        :type request: :class:`tencentcloud.es.v20180416.models.ModifyAutoBackUpCommonInfoRequest`
        :rtype: :class:`tencentcloud.es.v20180416.models.ModifyAutoBackUpCommonInfoResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("ModifyAutoBackUpCommonInfo", params, headers=headers)
            response = json.loads(body)
            model = models.ModifyAutoBackUpCommonInfoResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def ModifyAutoBackUpStrategy(self, request):
        r"""修改自动备份快照策略

        :param request: Request instance for ModifyAutoBackUpStrategy.
        :type request: :class:`tencentcloud.es.v20180416.models.ModifyAutoBackUpStrategyRequest`
        :rtype: :class:`tencentcloud.es.v20180416.models.ModifyAutoBackUpStrategyResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("ModifyAutoBackUpStrategy", params, headers=headers)
            response = json.loads(body)
            model = models.ModifyAutoBackUpStrategyResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def ModifyAutoScaleDiskInfo(self, request):
        r"""修改自动扩盘参数

        :param request: Request instance for ModifyAutoScaleDiskInfo.
        :type request: :class:`tencentcloud.es.v20180416.models.ModifyAutoScaleDiskInfoRequest`
        :rtype: :class:`tencentcloud.es.v20180416.models.ModifyAutoScaleDiskInfoResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("ModifyAutoScaleDiskInfo", params, headers=headers)
            response = json.loads(body)
            model = models.ModifyAutoScaleDiskInfoResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def ModifyEsVipSecurityGroup(self, request):
        r"""修改绑定VIP的安全组，传安全组id列表

        :param request: Request instance for ModifyEsVipSecurityGroup.
        :type request: :class:`tencentcloud.es.v20180416.models.ModifyEsVipSecurityGroupRequest`
        :rtype: :class:`tencentcloud.es.v20180416.models.ModifyEsVipSecurityGroupResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("ModifyEsVipSecurityGroup", params, headers=headers)
            response = json.loads(body)
            model = models.ModifyEsVipSecurityGroupResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def QueryIpTraceLog(self, request):
        r"""查询IP溯源日志

        :param request: Request instance for QueryIpTraceLog.
        :type request: :class:`tencentcloud.es.v20180416.models.QueryIpTraceLogRequest`
        :rtype: :class:`tencentcloud.es.v20180416.models.QueryIpTraceLogResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("QueryIpTraceLog", params, headers=headers)
            response = json.loads(body)
            model = models.QueryIpTraceLogResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def QueryZoneResource(self, request):
        r"""获取指定region下指定zone列表的资源情况

        :param request: Request instance for QueryZoneResource.
        :type request: :class:`tencentcloud.es.v20180416.models.QueryZoneResourceRequest`
        :rtype: :class:`tencentcloud.es.v20180416.models.QueryZoneResourceResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("QueryZoneResource", params, headers=headers)
            response = json.loads(body)
            model = models.QueryZoneResourceResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def QueryZoneResourceForLogstash(self, request):
        r"""获取Logstash指定region下指定zone列表的资源情况

        :param request: Request instance for QueryZoneResourceForLogstash.
        :type request: :class:`tencentcloud.es.v20180416.models.QueryZoneResourceForLogstashRequest`
        :rtype: :class:`tencentcloud.es.v20180416.models.QueryZoneResourceForLogstashResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("QueryZoneResourceForLogstash", params, headers=headers)
            response = json.loads(body)
            model = models.QueryZoneResourceForLogstashResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def RequestInstances(self, request):
        r"""请求集群实例

        :param request: Request instance for RequestInstances.
        :type request: :class:`tencentcloud.es.v20180416.models.RequestInstancesRequest`
        :rtype: :class:`tencentcloud.es.v20180416.models.RequestInstancesResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("RequestInstances", params, headers=headers)
            response = json.loads(body)
            model = models.RequestInstancesResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def RequestInstancesByGet(self, request):
        r"""GET请求集群实例

        :param request: Request instance for RequestInstancesByGet.
        :type request: :class:`tencentcloud.es.v20180416.models.RequestInstancesByGetRequest`
        :rtype: :class:`tencentcloud.es.v20180416.models.RequestInstancesByGetResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("RequestInstancesByGet", params, headers=headers)
            response = json.loads(body)
            model = models.RequestInstancesByGetResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def RestartInstance(self, request):
        r"""重启ES集群实例(用于系统版本更新等操作)

        :param request: Request instance for RestartInstance.
        :type request: :class:`tencentcloud.es.v20180416.models.RestartInstanceRequest`
        :rtype: :class:`tencentcloud.es.v20180416.models.RestartInstanceResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("RestartInstance", params, headers=headers)
            response = json.loads(body)
            model = models.RestartInstanceResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def RestartKibana(self, request):
        r"""重启Kibana

        :param request: Request instance for RestartKibana.
        :type request: :class:`tencentcloud.es.v20180416.models.RestartKibanaRequest`
        :rtype: :class:`tencentcloud.es.v20180416.models.RestartKibanaResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("RestartKibana", params, headers=headers)
            response = json.loads(body)
            model = models.RestartKibanaResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def RestartLogstashInstance(self, request):
        r"""用于重启Logstash实例

        :param request: Request instance for RestartLogstashInstance.
        :type request: :class:`tencentcloud.es.v20180416.models.RestartLogstashInstanceRequest`
        :rtype: :class:`tencentcloud.es.v20180416.models.RestartLogstashInstanceResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("RestartLogstashInstance", params, headers=headers)
            response = json.loads(body)
            model = models.RestartLogstashInstanceResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def RestartNodes(self, request):
        r"""用于重启集群节点

        :param request: Request instance for RestartNodes.
        :type request: :class:`tencentcloud.es.v20180416.models.RestartNodesRequest`
        :rtype: :class:`tencentcloud.es.v20180416.models.RestartNodesResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("RestartNodes", params, headers=headers)
            response = json.loads(body)
            model = models.RestartNodesResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def RestoreClusterSnapshot(self, request):
        r"""快照备份恢复，从仓库中恢复快照到集群中

        :param request: Request instance for RestoreClusterSnapshot.
        :type request: :class:`tencentcloud.es.v20180416.models.RestoreClusterSnapshotRequest`
        :rtype: :class:`tencentcloud.es.v20180416.models.RestoreClusterSnapshotResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("RestoreClusterSnapshot", params, headers=headers)
            response = json.loads(body)
            model = models.RestoreClusterSnapshotResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def SaveAndDeployLogstashPipeline(self, request):
        r"""用于下发并且部署管道

        :param request: Request instance for SaveAndDeployLogstashPipeline.
        :type request: :class:`tencentcloud.es.v20180416.models.SaveAndDeployLogstashPipelineRequest`
        :rtype: :class:`tencentcloud.es.v20180416.models.SaveAndDeployLogstashPipelineResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("SaveAndDeployLogstashPipeline", params, headers=headers)
            response = json.loads(body)
            model = models.SaveAndDeployLogstashPipelineResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def SearchServerlessSpaceData(self, request):
        r"""用于查询serverless space中的数据

        :param request: Request instance for SearchServerlessSpaceData.
        :type request: :class:`tencentcloud.es.v20180416.models.SearchServerlessSpaceDataRequest`
        :rtype: :class:`tencentcloud.es.v20180416.models.SearchServerlessSpaceDataResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("SearchServerlessSpaceData", params, headers=headers)
            response = json.loads(body)
            model = models.SearchServerlessSpaceDataResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def StartLogstashPipelines(self, request):
        r"""用于启动Logstash管道

        :param request: Request instance for StartLogstashPipelines.
        :type request: :class:`tencentcloud.es.v20180416.models.StartLogstashPipelinesRequest`
        :rtype: :class:`tencentcloud.es.v20180416.models.StartLogstashPipelinesResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("StartLogstashPipelines", params, headers=headers)
            response = json.loads(body)
            model = models.StartLogstashPipelinesResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def StopLogstashPipelines(self, request):
        r"""用于批量停止Logstash管道

        :param request: Request instance for StopLogstashPipelines.
        :type request: :class:`tencentcloud.es.v20180416.models.StopLogstashPipelinesRequest`
        :rtype: :class:`tencentcloud.es.v20180416.models.StopLogstashPipelinesResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("StopLogstashPipelines", params, headers=headers)
            response = json.loads(body)
            model = models.StopLogstashPipelinesResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def UpdateDiagnoseSettings(self, request):
        r"""更新智能运维配置

        :param request: Request instance for UpdateDiagnoseSettings.
        :type request: :class:`tencentcloud.es.v20180416.models.UpdateDiagnoseSettingsRequest`
        :rtype: :class:`tencentcloud.es.v20180416.models.UpdateDiagnoseSettingsResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("UpdateDiagnoseSettings", params, headers=headers)
            response = json.loads(body)
            model = models.UpdateDiagnoseSettingsResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def UpdateDictionaries(self, request):
        r"""更新ES集群词典

        :param request: Request instance for UpdateDictionaries.
        :type request: :class:`tencentcloud.es.v20180416.models.UpdateDictionariesRequest`
        :rtype: :class:`tencentcloud.es.v20180416.models.UpdateDictionariesResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("UpdateDictionaries", params, headers=headers)
            response = json.loads(body)
            model = models.UpdateDictionariesResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def UpdateIndex(self, request):
        r"""更新索引

        :param request: Request instance for UpdateIndex.
        :type request: :class:`tencentcloud.es.v20180416.models.UpdateIndexRequest`
        :rtype: :class:`tencentcloud.es.v20180416.models.UpdateIndexResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("UpdateIndex", params, headers=headers)
            response = json.loads(body)
            model = models.UpdateIndexResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def UpdateInstance(self, request):
        r"""对集群进行节点规格变更，修改实例名称，修改配置，重置密码， 添加Kibana黑白名单等操作。参数中InstanceId为必传参数，ForceRestart为选填参数，剩余参数传递组合及含义如下：
        - InstanceName：修改实例名称(仅用于标识实例)
        - NodeInfoList: 修改节点配置（节点横向扩缩容，纵向扩缩容，增加主节点，增加冷节点等）
        - EsConfig：修改集群配置
        - Password：修改默认用户elastic的密码
        - EsAcl：修改访问控制列表
        - CosBackUp: 设置集群COS自动备份信息
        以上参数组合只能传递一种，多传或少传均会导致请求失败

        :param request: Request instance for UpdateInstance.
        :type request: :class:`tencentcloud.es.v20180416.models.UpdateInstanceRequest`
        :rtype: :class:`tencentcloud.es.v20180416.models.UpdateInstanceResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("UpdateInstance", params, headers=headers)
            response = json.loads(body)
            model = models.UpdateInstanceResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def UpdateInstancePublicAccess(self, request):
        r"""更新ES集群实例的Kibana、cerebro公网开关

        :param request: Request instance for UpdateInstancePublicAccess.
        :type request: :class:`tencentcloud.es.v20180416.models.UpdateInstancePublicAccessRequest`
        :rtype: :class:`tencentcloud.es.v20180416.models.UpdateInstancePublicAccessResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("UpdateInstancePublicAccess", params, headers=headers)
            response = json.loads(body)
            model = models.UpdateInstancePublicAccessResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def UpdateIpTraceStatus(self, request):
        r"""更新ES集群IP溯源状态

        :param request: Request instance for UpdateIpTraceStatus.
        :type request: :class:`tencentcloud.es.v20180416.models.UpdateIpTraceStatusRequest`
        :rtype: :class:`tencentcloud.es.v20180416.models.UpdateIpTraceStatusResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("UpdateIpTraceStatus", params, headers=headers)
            response = json.loads(body)
            model = models.UpdateIpTraceStatusResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def UpdateJdk(self, request):
        r"""更新实例Jdk配置

        :param request: Request instance for UpdateJdk.
        :type request: :class:`tencentcloud.es.v20180416.models.UpdateJdkRequest`
        :rtype: :class:`tencentcloud.es.v20180416.models.UpdateJdkResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("UpdateJdk", params, headers=headers)
            response = json.loads(body)
            model = models.UpdateJdkResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def UpdateLogstashInstance(self, request):
        r"""对集群进行节点规格变更，修改实例名称，修改配置，等操作。参数中InstanceId为必传参数，参数传递组合及含义如下：
        - InstanceName：修改实例名称(仅用于标识实例)
        - NodeNum: 修改实例节点数量（节点横向扩缩容，纵向扩缩容等）
        - YMLConfig: 修改实例YML配置
        - BindedES：修改绑定的ES集群配置
        以上参数组合只能传递一种，多传或少传均会导致请求失败

        :param request: Request instance for UpdateLogstashInstance.
        :type request: :class:`tencentcloud.es.v20180416.models.UpdateLogstashInstanceRequest`
        :rtype: :class:`tencentcloud.es.v20180416.models.UpdateLogstashInstanceResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("UpdateLogstashInstance", params, headers=headers)
            response = json.loads(body)
            model = models.UpdateLogstashInstanceResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def UpdateLogstashPipelineDesc(self, request):
        r"""用于更新管道描述信息

        :param request: Request instance for UpdateLogstashPipelineDesc.
        :type request: :class:`tencentcloud.es.v20180416.models.UpdateLogstashPipelineDescRequest`
        :rtype: :class:`tencentcloud.es.v20180416.models.UpdateLogstashPipelineDescResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("UpdateLogstashPipelineDesc", params, headers=headers)
            response = json.loads(body)
            model = models.UpdateLogstashPipelineDescResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def UpdatePlugins(self, request):
        r"""变更插件列表

        :param request: Request instance for UpdatePlugins.
        :type request: :class:`tencentcloud.es.v20180416.models.UpdatePluginsRequest`
        :rtype: :class:`tencentcloud.es.v20180416.models.UpdatePluginsResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("UpdatePlugins", params, headers=headers)
            response = json.loads(body)
            model = models.UpdatePluginsResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def UpdateRequestTargetNodeTypes(self, request):
        r"""更新接收客户端请求的节点类型

        :param request: Request instance for UpdateRequestTargetNodeTypes.
        :type request: :class:`tencentcloud.es.v20180416.models.UpdateRequestTargetNodeTypesRequest`
        :rtype: :class:`tencentcloud.es.v20180416.models.UpdateRequestTargetNodeTypesResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("UpdateRequestTargetNodeTypes", params, headers=headers)
            response = json.loads(body)
            model = models.UpdateRequestTargetNodeTypesResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def UpdateServerlessDi(self, request):
        r"""更新serverless数据接入

        :param request: Request instance for UpdateServerlessDi.
        :type request: :class:`tencentcloud.es.v20180416.models.UpdateServerlessDiRequest`
        :rtype: :class:`tencentcloud.es.v20180416.models.UpdateServerlessDiResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("UpdateServerlessDi", params, headers=headers)
            response = json.loads(body)
            model = models.UpdateServerlessDiResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def UpdateServerlessInstance(self, request):
        r"""更新Serverless索引

        :param request: Request instance for UpdateServerlessInstance.
        :type request: :class:`tencentcloud.es.v20180416.models.UpdateServerlessInstanceRequest`
        :rtype: :class:`tencentcloud.es.v20180416.models.UpdateServerlessInstanceResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("UpdateServerlessInstance", params, headers=headers)
            response = json.loads(body)
            model = models.UpdateServerlessInstanceResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def UpdateServerlessSpace(self, request):
        r"""更新Serverless索引空间

        :param request: Request instance for UpdateServerlessSpace.
        :type request: :class:`tencentcloud.es.v20180416.models.UpdateServerlessSpaceRequest`
        :rtype: :class:`tencentcloud.es.v20180416.models.UpdateServerlessSpaceResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("UpdateServerlessSpace", params, headers=headers)
            response = json.loads(body)
            model = models.UpdateServerlessSpaceResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def UpgradeInstance(self, request):
        r"""升级ES集群版本

        :param request: Request instance for UpgradeInstance.
        :type request: :class:`tencentcloud.es.v20180416.models.UpgradeInstanceRequest`
        :rtype: :class:`tencentcloud.es.v20180416.models.UpgradeInstanceResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("UpgradeInstance", params, headers=headers)
            response = json.loads(body)
            model = models.UpgradeInstanceResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))


    def UpgradeLicense(self, request):
        r"""升级ES商业特性

        :param request: Request instance for UpgradeLicense.
        :type request: :class:`tencentcloud.es.v20180416.models.UpgradeLicenseRequest`
        :rtype: :class:`tencentcloud.es.v20180416.models.UpgradeLicenseResponse`

        """
        try:
            params = request._serialize()
            headers = request.headers
            body = self.call("UpgradeLicense", params, headers=headers)
            response = json.loads(body)
            model = models.UpgradeLicenseResponse()
            model._deserialize(response["Response"])
            return model
        except Exception as e:
            if isinstance(e, TencentCloudSDKException):
                raise
            else:
                raise TencentCloudSDKException(type(e).__name__, str(e))