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
from tencentcloud.trtc.v20190722 import models
from typing import Dict


class TrtcClient(AbstractClient):
    _apiVersion = '2019-07-22'
    _endpoint = 'trtc.tencentcloudapi.com'
    _service = 'trtc'

    async def AsyncTextToSpeech(
            self,
            request: models.AsyncTextToSpeechRequest,
            opts: Dict = None,
    ) -> models.AsyncTextToSpeechResponse:
        """
        异步语音合成
        """
        
        kwargs = {}
        kwargs["action"] = "AsyncTextToSpeech"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.AsyncTextToSpeechResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def BatchDeleteTRTCVoicePrint(
            self,
            request: models.BatchDeleteTRTCVoicePrintRequest,
            opts: Dict = None,
    ) -> models.BatchDeleteTRTCVoicePrintResponse:
        """
        接口说明：
        批量软删除声纹，单次最多 50 个 VoiceprintId，请求内自动去重。

        • 按 (AppId, SdkAppId, VoiceprintId) 做数据隔离，跨租户 ID 会被当作 VoiceprintNotFound 失败项返回。
        • 成功项返回 VoiceprintId，失败项返回 VoiceprintId + ErrorCode + ErrorMessage。
        • 已删除的声纹再次批量删除会计入 FailCount（错误码 FailedOperation.VoiceprintNotFound）。
        """
        
        kwargs = {}
        kwargs["action"] = "BatchDeleteTRTCVoicePrint"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.BatchDeleteTRTCVoicePrintResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ControlAIConversation(
            self,
            request: models.ControlAIConversationRequest,
            opts: Dict = None,
    ) -> models.ControlAIConversationResponse:
        """
        提供服务端控制机器人的功能
        """
        
        kwargs = {}
        kwargs["action"] = "ControlAIConversation"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ControlAIConversationResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ControlVoiceConversation(
            self,
            request: models.ControlVoiceConversationRequest,
            opts: Dict = None,
    ) -> models.ControlVoiceConversationResponse:
        """
        成功开启对话后，可以使用此接口来控制任务。
        """
        
        kwargs = {}
        kwargs["action"] = "ControlVoiceConversation"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ControlVoiceConversationResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CreateAudioModerationSync(
            self,
            request: models.CreateAudioModerationSyncRequest,
            opts: Dict = None,
    ) -> models.CreateAudioModerationSyncResponse:
        """
        短音频同步内容理解接口
        """
        
        kwargs = {}
        kwargs["action"] = "CreateAudioModerationSync"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CreateAudioModerationSyncResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CreateCloudModeration(
            self,
            request: models.CreateCloudModerationRequest,
            opts: Dict = None,
    ) -> models.CreateCloudModerationResponse:
        """
        启动AI 内容理解功能，完成房间内的音视频切片，视频截帧，或者录制音频流，投递到AI内容理解，完成内容识别。您可以通过此接口实现如下目标：
        ●指定内容参数（ModerationParams）来指定内容理解需要的详细参数。
        ●指定存储参数（ModerationStorageParams）将命中的切片文件指定上传到您希望的云存储，目前支持腾讯云（对象存储COS）以及第三方AWS（S3）和阿里云（OSS）
        """
        
        kwargs = {}
        kwargs["action"] = "CreateCloudModeration"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CreateCloudModerationResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CreateCloudRecording(
            self,
            request: models.CreateCloudRecordingRequest,
            opts: Dict = None,
    ) -> models.CreateCloudRecordingResponse:
        """
        接口说明：
        启动云端录制功能，完成房间内的音视频录制，并上传到指定的云存储。您可以通过此 API 接口把TRTC 房间中的每一路音视频流做单独的录制又或者多路视频画面合流混成一路。
        在线上正式运营之前，请关注录制的最佳实践 [录制最佳实践](https://cloud.tencent.com/document/product/647/76497#e7e2f04c-6cde-43c9-9cd0-0f8d22dee68c)，配合最佳实践，可大大提高接口录制的可用性。

        您可以通过此接口实现如下目标：
        * 指定订阅流参数（RecordParams）来指定需要录制的主播的黑名单或者白名单。
        * 指定录制存储参数（StorageParams）来指定上传到您希望的云存储，目前支持腾讯云（云点播VOD、对象存储COS）和第三方AWS
        * 指定合流模式下的音视频转码详细参数（MixTranscodeParams），包括视频分辨率、视频码率、视频帧率、以及声音质量等
        * 指定合流模式各路画面的位置和布局或者也可以指定自动模板的方式来配置。

        关键名词：
        * 单流录制：分别录制房间的订阅UserId的音频和视频，录制服务会实时将录制文件上传至您指定的云存储。
        * 合流录制：将房间内订阅UserId的音视频混录成一个视频文件，并将录制文件上传至您指定的云存储。（录制结束后可前往云点播控制台https://console.cloud.tencent.com/vod/media 或 对象存储COS控制台https://console.cloud.tencent.com/cos/bucket查看文件）。
        """
        
        kwargs = {}
        kwargs["action"] = "CreateCloudRecording"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CreateCloudRecordingResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CreateCloudSliceTask(
            self,
            request: models.CreateCloudSliceTaskRequest,
            opts: Dict = None,
    ) -> models.CreateCloudSliceTaskResponse:
        """
        接口说明：
        启动云端切片功能，完成房间内的音视频切片，并上传到指定的云存储。

        您可以通过此接口实现如下目标：
        * 指定切片参数（SliceParams）来指定需要切片的主播的黑名单或者白名单。
        * 指定存储参数（SliceStorageParams）来指定上传到您希望的云存储，目前支持腾讯云（对象存储COS）和第三方AWS
        """
        
        kwargs = {}
        kwargs["action"] = "CreateCloudSliceTask"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CreateCloudSliceTaskResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CreateCloudTranscription(
            self,
            request: models.CreateCloudTranscriptionRequest,
            opts: Dict = None,
    ) -> models.CreateCloudTranscriptionResponse:
        """
        接口说明：
        启动云端转录功能。
        """
        
        kwargs = {}
        kwargs["action"] = "CreateCloudTranscription"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CreateCloudTranscriptionResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CreateImageModerationSync(
            self,
            request: models.CreateImageModerationSyncRequest,
            opts: Dict = None,
    ) -> models.CreateImageModerationSyncResponse:
        """
        图片同步内容理解接口
        """
        
        kwargs = {}
        kwargs["action"] = "CreateImageModerationSync"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CreateImageModerationSyncResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CreateLiveStreamModeration(
            self,
            request: models.CreateLiveStreamModerationRequest,
            opts: Dict = None,
    ) -> models.CreateLiveStreamModerationResponse:
        """
        启动一路直播流审核。服务端异步拉流、定频截帧、音频切片、送审，通过回调返回结果。一次一个任务（一路流）。您可以通过此接口实现如下目标：
        ●指定内容参数（LiveModerationParams）来指定内容理解需要的详细参数。
        ●指定存储参数（LiveModerationStorageParams）将命中的切片文件指定上传到您希望的云存储，目前支持腾讯云（对象存储COS）以及第三方AWS（S3）和阿里云（OSS）
        """
        
        kwargs = {}
        kwargs["action"] = "CreateLiveStreamModeration"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CreateLiveStreamModerationResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CreatePicture(
            self,
            request: models.CreatePictureRequest,
            opts: Dict = None,
    ) -> models.CreatePictureResponse:
        """
        如果您需要在 [云端混流转码](https://cloud.tencent.com/document/product/647/16827) 时频繁新增自定义背景图或水印，可通过此接口上传新的图片素材。无需频繁新增图片的场景，建议直接在 [控制台 > 应用管理 > 素材管理](https://cloud.tencent.com/document/product/647/50769) 中操作。
        """
        
        kwargs = {}
        kwargs["action"] = "CreatePicture"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CreatePictureResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CreateRecognizeVocabV3(
            self,
            request: models.CreateRecognizeVocabV3Request,
            opts: Dict = None,
    ) -> models.CreateRecognizeVocabV3Response:
        """
        接口说明：
        用户通过本接口进行热词表的创建。

        • 默认最多可创建30个热词表。
        • 每个热词表最多可添加1000个词，每个词最长10个汉字或30个英文字符，不能超出限制。
        • 热词表可以通过数组或者本地文件形式上传。
        • 本地文件必须为UTF-8编码格式，每行仅添加一个热词且不能包含标点和特殊字符。
        • 热词权重取值范围为[1,11]之间的整数或者100，权重越大代表该词被识别出来的概率越大。
        • 注意: 热词权重设置为11时，当前热词将升级为超级热词，建议仅将重要且必须生效的热词设置到11，设置过多权重为11的热词将影响整体字准率。
        """
        
        kwargs = {}
        kwargs["action"] = "CreateRecognizeVocabV3"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CreateRecognizeVocabV3Response
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def CreateVoiceConversation(
            self,
            request: models.CreateVoiceConversationRequest,
            opts: Dict = None,
    ) -> models.CreateVoiceConversationResponse:
        """
        创建AI对话任务。
        """
        
        kwargs = {}
        kwargs["action"] = "CreateVoiceConversation"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.CreateVoiceConversationResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DeleteCloudModeration(
            self,
            request: models.DeleteCloudModerationRequest,
            opts: Dict = None,
    ) -> models.DeleteCloudModerationResponse:
        """
        成功开启AI 内容理解任务后，可以使用此接口来停止进行内容识别。
        """
        
        kwargs = {}
        kwargs["action"] = "DeleteCloudModeration"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DeleteCloudModerationResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DeleteCloudRecording(
            self,
            request: models.DeleteCloudRecordingRequest,
            opts: Dict = None,
    ) -> models.DeleteCloudRecordingResponse:
        """
        成功开启录制后，可以使用此接口来停止录制任务。停止录制成功后不代表文件全部传输完成，如果未完成后台将会继续上传文件，成功后通过事件回调通知客户文件全部传输完成状态。
        """
        
        kwargs = {}
        kwargs["action"] = "DeleteCloudRecording"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DeleteCloudRecordingResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DeleteCloudSliceTask(
            self,
            request: models.DeleteCloudSliceTaskRequest,
            opts: Dict = None,
    ) -> models.DeleteCloudSliceTaskResponse:
        """
        成功开启切片任务后，可以使用此接口来停止任务。停止切片成功后不代表文件全部传输完成，如果未完成后台将会继续上传文件，成功后通过事件回调通知客户文件全部传输完成状态。
        """
        
        kwargs = {}
        kwargs["action"] = "DeleteCloudSliceTask"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DeleteCloudSliceTaskResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DeleteCloudTranscription(
            self,
            request: models.DeleteCloudTranscriptionRequest,
            opts: Dict = None,
    ) -> models.DeleteCloudTranscriptionResponse:
        """
        成功开启转录后，可以使用此接口来停止转录任务。
        """
        
        kwargs = {}
        kwargs["action"] = "DeleteCloudTranscription"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DeleteCloudTranscriptionResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DeleteLiveStreamModeration(
            self,
            request: models.DeleteLiveStreamModerationRequest,
            opts: Dict = None,
    ) -> models.DeleteLiveStreamModerationResponse:
        """
        成功开启直播流AI 内容理解任务后，可以使用此接口来停止进行内容识别。
        """
        
        kwargs = {}
        kwargs["action"] = "DeleteLiveStreamModeration"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DeleteLiveStreamModerationResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DeletePicture(
            self,
            request: models.DeletePictureRequest,
            opts: Dict = None,
    ) -> models.DeletePictureResponse:
        """
        如果您需要在 [云端混流转码](https://cloud.tencent.com/document/product/647/16827) 时频繁删除自定义背景图或水印，可通过此接口删除已上传的图片。无需频繁删除图片的场景，建议直接在 [控制台 > 应用管理 > 素材管理](https://cloud.tencent.com/document/product/647/50769) 中操作。
        """
        
        kwargs = {}
        kwargs["action"] = "DeletePicture"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DeletePictureResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DeleteRecognizeVocabV3(
            self,
            request: models.DeleteRecognizeVocabV3Request,
            opts: Dict = None,
    ) -> models.DeleteRecognizeVocabV3Response:
        """
        接口说明：
        用户通过本接口进行热词表的删除。
        """
        
        kwargs = {}
        kwargs["action"] = "DeleteRecognizeVocabV3"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DeleteRecognizeVocabV3Response
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DeleteTRTCVoicePrint(
            self,
            request: models.DeleteTRTCVoicePrintRequest,
            opts: Dict = None,
    ) -> models.DeleteTRTCVoicePrintResponse:
        """
        接口说明：
        按 VoiceprintId 软删除声纹。

        • 按 (AppId, SdkAppId, VoiceprintId) 做数据隔离，跨租户 ID 返回 VoiceprintNotFound。
        • 重复删除幂等：对已删除的声纹再次调用仍返回成功。
        • 底层 COS 音频由后台异步清理，删除接口不等待其完成。
        """
        
        kwargs = {}
        kwargs["action"] = "DeleteTRTCVoicePrint"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DeleteTRTCVoicePrintResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DeleteVoiceConversation(
            self,
            request: models.DeleteVoiceConversationRequest,
            opts: Dict = None,
    ) -> models.DeleteVoiceConversationResponse:
        """
        成功开启对话后，可以使用此接口来停止对话任务。
        """
        
        kwargs = {}
        kwargs["action"] = "DeleteVoiceConversation"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DeleteVoiceConversationResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DeleteVoicePrint(
            self,
            request: models.DeleteVoicePrintRequest,
            opts: Dict = None,
    ) -> models.DeleteVoicePrintResponse:
        """
        传入声纹ID，删除之前注册的声纹信息
        """
        
        kwargs = {}
        kwargs["action"] = "DeleteVoicePrint"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DeleteVoicePrintResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeAIConversation(
            self,
            request: models.DescribeAIConversationRequest,
            opts: Dict = None,
    ) -> models.DescribeAIConversationResponse:
        """
        查询AI对话任务状态。
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeAIConversation"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeAIConversationResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeAITranscription(
            self,
            request: models.DescribeAITranscriptionRequest,
            opts: Dict = None,
    ) -> models.DescribeAITranscriptionResponse:
        """
        查询AI转录任务状态。
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeAITranscription"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeAITranscriptionResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeAsyncTextToSpeech(
            self,
            request: models.DescribeAsyncTextToSpeechRequest,
            opts: Dict = None,
    ) -> models.DescribeAsyncTextToSpeechResponse:
        """
        查询异步语音合成状态
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeAsyncTextToSpeech"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeAsyncTextToSpeechResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeCallDetailInfo(
            self,
            request: models.DescribeCallDetailInfoRequest,
            opts: Dict = None,
    ) -> models.DescribeCallDetailInfoResponse:
        """
        查询指定时间内的用户列表及用户通话质量数据，最大可查询14天内数据。DataType 不为null，查询起止时间不超过1个小时，查询用户不超过6个，支持跨天查询。DataType为null时，查询起止时间不超过4个小时， 默认查询6个用户，同时支持每页查询100以内用户个数（PageSize不超过100）。接口用于查询质量问题，不推荐作为计费使用。（同老接口DescribeCallDetail）
        **注意**：
        1.该接口只用于历史数据统计或核对数据使用，实时类关键业务逻辑不能使用。
        2.该接口自2024年4月1日起正式商业化，需订阅套餐解锁调用能力，提供以下两种解锁方式，可任选其一解锁：
        方式一：通过订阅[包月套餐](https://cloud.tencent.com/document/product/647/85386)「尊享版」（可查近7天）和「旗舰版」（可查近14天），[前往订阅](https://buy.cloud.tencent.com/trtc?trtcversion=top)。
        方式二：通过订阅[监控仪表盘](https://cloud.tencent.com/document/product/647/81331)商业套餐包「基础版」（可查近7天）和「进阶版」（可查近14天），[前往订阅](https://buy.cloud.tencent.com/trtc_monitor)。
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeCallDetailInfo"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeCallDetailInfoResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeCloudModeration(
            self,
            request: models.DescribeCloudModerationRequest,
            opts: Dict = None,
    ) -> models.DescribeCloudModerationResponse:
        """
        成功开启AI 内容理解任务后，可以使用此接口来查询AI 内容理解任务状态和订阅的黑白名单信息。仅在任务进行时有效，任务退出后查询将会返回错误。
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeCloudModeration"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeCloudModerationResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeCloudRecording(
            self,
            request: models.DescribeCloudRecordingRequest,
            opts: Dict = None,
    ) -> models.DescribeCloudRecordingResponse:
        """
        成功开启录制后，可以使用此接口来查询录制状态。仅在录制任务进行时有效，录制退出后查询将会返回错误。
        录制文件上传到云点播VOD时，StorageFileList中不会返回录制文件信息，请订阅相关录制文件回调事件，获取录制文件信息。
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeCloudRecording"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeCloudRecordingResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeCloudSliceTask(
            self,
            request: models.DescribeCloudSliceTaskRequest,
            opts: Dict = None,
    ) -> models.DescribeCloudSliceTaskResponse:
        """
        成功开启切片后，可以使用此接口来查询切片任务状态。仅在任务进行时有效，任务退出后查询将会返回错误。
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeCloudSliceTask"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeCloudSliceTaskResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeCloudTranscription(
            self,
            request: models.DescribeCloudTranscriptionRequest,
            opts: Dict = None,
    ) -> models.DescribeCloudTranscriptionResponse:
        """
        成功开启转录后，可以使用此接口来查询录制状态。仅在转录任务进行时有效，转录退出后查询将会返回错误。
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeCloudTranscription"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeCloudTranscriptionResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeFinanceCloudRoomUsage(
            self,
            request: models.DescribeFinanceCloudRoomUsageRequest,
            opts: Dict = None,
    ) -> models.DescribeFinanceCloudRoomUsageResponse:
        """
        本接口（DescribeFinanceCloudRoomUsage）用于查询金融云 TRTC 房间维度用量。
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeFinanceCloudRoomUsage"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeFinanceCloudRoomUsageResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeLiveStreamModeration(
            self,
            request: models.DescribeLiveStreamModerationRequest,
            opts: Dict = None,
    ) -> models.DescribeLiveStreamModerationResponse:
        """
        成功开启直播流AI 内容理解任务后，可以使用此接口来查询AI 内容理解任务状态，仅在任务进行时有效，任务退出后查询将会返回错误。
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeLiveStreamModeration"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeLiveStreamModerationResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeMixTranscodingUsage(
            self,
            request: models.DescribeMixTranscodingUsageRequest,
            opts: Dict = None,
    ) -> models.DescribeMixTranscodingUsageResponse:
        """
        获取TRTC混流转码的用量明细。
        - 查询时间小于等于1天时，返回每5分钟粒度的数据；查询时间大于1天时，返回按天汇总的数据。
        - 单次查询统计区间最多不能超过31天。
        - 若查询当天用量，由于统计延迟等原因，返回数据可能不够准确。
        - 该接口只用于历史用量数据统计或核对数据使用，关键业务逻辑不能使用。
        - 默认接口请求频率限制：5次/秒。
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeMixTranscodingUsage"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeMixTranscodingUsageResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribePicture(
            self,
            request: models.DescribePictureRequest,
            opts: Dict = None,
    ) -> models.DescribePictureResponse:
        """
        如果您需要在 [云端混流转码](https://cloud.tencent.com/document/product/647/16827) 时频繁查找自定义背景图或水印信息，可通过此接口查找已上传的图片信息。无需频繁查找图片信息的场景，建议直接在 [控制台 > 应用管理 > 素材管理](https://cloud.tencent.com/document/product/647/50769) 中查看。
        """
        
        kwargs = {}
        kwargs["action"] = "DescribePicture"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribePictureResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeRecordStatistic(
            self,
            request: models.DescribeRecordStatisticRequest,
            opts: Dict = None,
    ) -> models.DescribeRecordStatisticResponse:
        """
        查询云端录制计费时长。

        - 查询时间小于等于1天时，返回每5分钟粒度的数据；查询时间大于1天时，返回按天汇总的数据。
        - 单次查询统计区间最多不能超过31天。
        - 若查询当天用量，由于统计延迟等原因，返回数据可能不够准确。
        - 日结后付费将于次日上午推送账单，建议次日上午9点以后再来查询前一天的用量。
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeRecordStatistic"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeRecordStatisticResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeRecordingUsage(
            self,
            request: models.DescribeRecordingUsageRequest,
            opts: Dict = None,
    ) -> models.DescribeRecordingUsageResponse:
        """
        获取TRTC录制的用量明细。
        - 查询时间小于等于1天时，返回每5分钟粒度的数据；查询时间大于1天时，返回按天汇总的数据。
        - 单次查询统计区间最多不能超过31天。
        - 若查询当天用量，由于统计延迟等原因，返回数据可能不够准确。
        - 该接口只用于历史用量数据统计或核对数据使用，关键业务逻辑不能使用。
        - 默认接口请求频率限制：5次/秒。
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeRecordingUsage"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeRecordingUsageResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeRelayUsage(
            self,
            request: models.DescribeRelayUsageRequest,
            opts: Dict = None,
    ) -> models.DescribeRelayUsageResponse:
        """
        获取TRTC旁路转推的用量明细。
        - 查询时间小于等于1天时，返回每5分钟粒度的数据；查询时间大于1天时，返回按天汇总的数据。
        - 单次查询统计区间最多不能超过31天。
        - 若查询当天用量，由于统计延迟等原因，返回数据可能不够准确。
        - 该接口只用于历史用量数据统计或核对数据使用，关键业务逻辑不能使用。
        - 默认接口请求频率限制：5次/秒。
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeRelayUsage"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeRelayUsageResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeRoomInfo(
            self,
            request: models.DescribeRoomInfoRequest,
            opts: Dict = None,
    ) -> models.DescribeRoomInfoResponse:
        """
        查询SdkAppId下的房间列表。默认返回10条通话，一次最多返回100条通话。最大可查询14天内的数据。（同老接口DescribeRoomInformation）
        **注意**：
        1.该接口只用于历史数据统计或核对数据使用，实时类关键业务逻辑不能使用。
        2.该接口自2024年4月1日起正式商业化，需订阅套餐解锁调用能力，提供以下两种解锁方式，可任意其一解锁：
        方式一：通过订阅[包月套餐](https://cloud.tencent.com/document/product/647/85386)「尊享版」（可查近7天）和「旗舰版」（可查近14天），[前往订阅](https://buy.cloud.tencent.com/trtc?trtcversion=top)。
        方式二：通过订阅[监控仪表盘](https://cloud.tencent.com/document/product/647/81331)商业套餐包「基础版」（可查近7天）和「进阶版」（可查近14天），[前往订阅](https://buy.cloud.tencent.com/trtc_monitor)。
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeRoomInfo"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeRoomInfoResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeScaleInfo(
            self,
            request: models.DescribeScaleInfoRequest,
            opts: Dict = None,
    ) -> models.DescribeScaleInfoResponse:
        """
        可查询SdkAppId每天的房间数和用户数，按天统计，可查询最近14天的数据。当天未结束，数据未统计完成，无法查到当天的房间数与用户数。（同老接口DescribeHistoryScale）
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeScaleInfo"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeScaleInfoResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeStreamIngest(
            self,
            request: models.DescribeStreamIngestRequest,
            opts: Dict = None,
    ) -> models.DescribeStreamIngestResponse:
        """
        您可以查询输入在线媒体流任务的状态。
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeStreamIngest"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeStreamIngestResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeTRTCAIRecognitionUsage(
            self,
            request: models.DescribeTRTCAIRecognitionUsageRequest,
            opts: Dict = None,
    ) -> models.DescribeTRTCAIRecognitionUsageResponse:
        """
        AI 智能识别与对话用量查询（AI对话/语音转文本/实时翻译/实时语音合成）
        - 查询时间小于等于1天时，返回每5分钟粒度的数据；查询时间大于1天时，返回按天汇总的数据。
        - 单次查询统计区间最多不能超过31天。
        - 若查询当天用量，由于统计延迟等原因，返回数据可能不够准确。
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeTRTCAIRecognitionUsage"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeTRTCAIRecognitionUsageResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeTRTCDedicatedCloudAccUsage(
            self,
            request: models.DescribeTRTCDedicatedCloudAccUsageRequest,
            opts: Dict = None,
    ) -> models.DescribeTRTCDedicatedCloudAccUsageResponse:
        """
        TRTC专属云网络加速用量查询
        - 查询时间小于等于1天时，返回每5分钟粒度的数据；查询时间大于1天时，返回按天汇总的数据。
        - 单次查询统计区间最多不能超过31天。
        - 若查询当天用量，由于统计延迟等原因，返回数据可能不够准确。
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeTRTCDedicatedCloudAccUsage"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeTRTCDedicatedCloudAccUsageResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeTRTCMarketQualityData(
            self,
            request: models.DescribeTRTCMarketQualityDataRequest,
            opts: Dict = None,
    ) -> models.DescribeTRTCMarketQualityDataResponse:
        """
        查询TRTC监控仪表盘-数据大盘质量指标（包括下列指标）
        joinSuccessRate：加入频道成功率。
        joinSuccessIn5sRate：5s内加入频道成功率。
        audioFreezeRate：音频卡顿率。
        videoFreezeRate：视频卡顿率。
        networkDelay ：网络延迟率。
        注意：
        1.调用接口需开通监控仪表盘【基础版】和【进阶版】，监控仪表盘【免费版】不支持调用，监控仪表盘[版本功能和计费说明](https://cloud.tencent.com/document/product/647/81331)。
        2.查询时间范围根据监控仪表盘功能版本而定，【基础版】可查近30天，【进阶版】可查近60天。
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeTRTCMarketQualityData"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeTRTCMarketQualityDataResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeTRTCMarketScaleData(
            self,
            request: models.DescribeTRTCMarketScaleDataRequest,
            opts: Dict = None,
    ) -> models.DescribeTRTCMarketScaleDataResponse:
        """
        查询TRTC监控仪表盘-数据大盘规模指标（会返回通话人数，通话房间数，峰值同时在线人数，峰值同时在线频道数）
        userCount：通话人数，
        roomCount：通话房间数，从有用户加入频道到所有用户离开频道计为一个通话频道。
        peakCurrentChannels：峰值同时在线频道数。
        peakCurrentUsers：峰值同时在线人数。
        注意：
        1.调用接口需开通监控仪表盘【基础版】和【进阶版】，监控仪表盘【免费版】不支持调用，监控仪表盘[版本功能和计费说明](https://cloud.tencent.com/document/product/647/81331)。
        2.查询时间范围根据监控仪表盘功能版本而定，【基础版】可查近30天，【进阶版】可查近60天。
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeTRTCMarketScaleData"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeTRTCMarketScaleDataResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeTRTCRealTimeQualityData(
            self,
            request: models.DescribeTRTCRealTimeQualityDataRequest,
            opts: Dict = None,
    ) -> models.DescribeTRTCRealTimeQualityDataResponse:
        """
        查询TRTC监控仪表盘-实时监控质量指标（会返回下列指标）
        -视频卡顿率
        -音频卡顿率
        注意：
        1.调用接口需开通监控仪表盘【基础版】和【进阶版】，监控仪表盘【免费版】不支持调用，详情参考[监控仪表盘](https://cloud.tencent.com/document/product/647/81331)。
        2.查询时间范围根据监控仪表盘功能版本而定，基础版可查近3小时，进阶版可查近12小时。
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeTRTCRealTimeQualityData"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeTRTCRealTimeQualityDataResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeTRTCRealTimeScaleData(
            self,
            request: models.DescribeTRTCRealTimeScaleDataRequest,
            opts: Dict = None,
    ) -> models.DescribeTRTCRealTimeScaleDataResponse:
        """
        查询TRTC监控仪表盘-实时监控规模指标（会返回下列指标）
        -userCount（在线用户数）
        -roomCount（在线房间数）
        注意：
        1.调用接口需开通监控仪表盘【基础版】和【进阶版】，监控仪表盘【免费版】不支持调用，详情参考[监控仪表盘](https://cloud.tencent.com/document/product/647/81331)。
        2.查询时间范围根据监控仪表盘功能版本而定，基础版可查近3小时，进阶版可查近12小时。
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeTRTCRealTimeScaleData"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeTRTCRealTimeScaleDataResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeTRTCSegmentModerationUsage(
            self,
            request: models.DescribeTRTCSegmentModerationUsageRequest,
            opts: Dict = None,
    ) -> models.DescribeTRTCSegmentModerationUsageResponse:
        """
        切片截图与内容理解用量查询，支持查询音视频切片（云端切片场景）和 AI 内容理解（审核场景）两种业务类型
        - 查询时间小于等于1天时，返回每5分钟粒度的数据；查询时间大于1天时，返回按天汇总的数据。
        - 单次查询统计区间最多不能超过31天。
        - 若查询当天用量，由于统计延迟等原因，返回数据可能不够准确。
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeTRTCSegmentModerationUsage"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeTRTCSegmentModerationUsageResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeTRTCVoicePrint(
            self,
            request: models.DescribeTRTCVoicePrintRequest,
            opts: Dict = None,
    ) -> models.DescribeTRTCVoicePrintResponse:
        """
        接口说明：
        分页查询当前 (AppId, SdkAppId) 下的声纹列表。

        • Offset/Limit 可选，默认从 0 起取 20 条，Limit 最大 100。
        • TotalCount 为活跃状态声纹总数，用于分页控件计算总页数。
        • 仅返回业务可见字段（VoiceprintId / SpeakerId / CreateTime / UpdateTime），不暴露内部 COS 路径。
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeTRTCVoicePrint"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeTRTCVoicePrintResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeTrtcMcuTranscodeTime(
            self,
            request: models.DescribeTrtcMcuTranscodeTimeRequest,
            opts: Dict = None,
    ) -> models.DescribeTrtcMcuTranscodeTimeResponse:
        """
        查询旁路转码计费时长。
        - 查询时间小于等于1天时，返回每5分钟粒度的数据；查询时间大于1天时，返回按天汇总的数据。
        - 单次查询统计区间最多不能超过31天。
        - 若查询当天用量，由于统计延迟等原因，返回数据可能不够准确。
        - 日结后付费将于次日上午推送账单，建议次日上午9点以后再来查询前一天的用量。
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeTrtcMcuTranscodeTime"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeTrtcMcuTranscodeTimeResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeTrtcRoomUsage(
            self,
            request: models.DescribeTrtcRoomUsageRequest,
            opts: Dict = None,
    ) -> models.DescribeTrtcRoomUsageResponse:
        """
        查询TRTC音视频房间维度用量。
        - 单次只能查询一天数据，返回查询时间段内的汇总数据；通过多次查询可以查不同天数据。若查询跨天用量，由于统计延迟等原因，返回数据可能不够准确。
        - 该接口只用于历史用量数据统计或核对数据使用，关键业务逻辑不能使用，不可用于账单核对，如需对账请使用账号/应用维度用量API：DescribeTrtcUsage。
        - 默认接口请求频率限制：1次/15秒。
        - 数据最早可查日期为2023年4月1日0点，最大可查范围近3个月。
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeTrtcRoomUsage"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeTrtcRoomUsageResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeTrtcUsage(
            self,
            request: models.DescribeTrtcUsageRequest,
            opts: Dict = None,
    ) -> models.DescribeTrtcUsageResponse:
        """
        获取TRTC音视频互动的用量明细，单位:分钟。
        - 查询时间小于等于1天时，返回每5分钟粒度的数据；查询时间大于1天时，返回按天汇总的数据。
        - 单次查询统计区间最多不能超过31天。
        - 若查询当天用量，由于统计延迟等原因，返回数据可能不够准确。
        - 该接口只用于历史用量数据统计或核对数据使用，关键业务逻辑不能使用。
        - 默认接口请求频率限制：5次/秒。
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeTrtcUsage"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeTrtcUsageResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeUnusualEvent(
            self,
            request: models.DescribeUnusualEventRequest,
            opts: Dict = None,
    ) -> models.DescribeUnusualEventResponse:
        """
        查询SdkAppId下任意20条异常体验事件，返回异常体验ID与可能产生异常体验的原因。可查询14天内数据，查询起止时间不超过1个小时。支持跨天查询。（同老接口DescribeAbnormalEvent）
        异常体验ID映射见：https://cloud.tencent.com/document/product/647/44916
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeUnusualEvent"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeUnusualEventResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeUserEvent(
            self,
            request: models.DescribeUserEventRequest,
            opts: Dict = None,
    ) -> models.DescribeUserEventResponse:
        """
        查询用户某次通话内的进退房，视频开关等详细事件。可查询14天内数据。（同接口DescribeDetailEvent）
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeUserEvent"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeUserEventResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeUserInfo(
            self,
            request: models.DescribeUserInfoRequest,
            opts: Dict = None,
    ) -> models.DescribeUserInfoResponse:
        """
        查询指定时间内的用户列表，最大可查询14天内数据，查询起止时间不超过4小时。默认每页查询6个用户，支持每页最大查询100个用户PageSize不超过100）。（同老接口DescribeUserInformation）
        **注意**：
        1.该接口只用于历史数据统计或核对数据使用，实时类关键业务逻辑不能使用。
        2.该接口自2024年4月1日起正式商业化，需订阅套餐解锁调用能力，提供以下两种解锁方式，可任选其一解锁：
        方式一：通过订阅[包月套餐](https://cloud.tencent.com/document/product/647/85386)「尊享版」（可查近7天）和「旗舰版」（可查近14天），[前往订阅](https://buy.cloud.tencent.com/trtc?trtcversion=top)。
        方式二：通过订阅[监控仪表盘](https://cloud.tencent.com/document/product/647/81331)商业套餐包「基础版」（可查近7天）和「进阶版」（可查近14天），[前往订阅](https://buy.cloud.tencent.com/trtc_monitor)。
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeUserInfo"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeUserInfoResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeVoiceConversation(
            self,
            request: models.DescribeVoiceConversationRequest,
            opts: Dict = None,
    ) -> models.DescribeVoiceConversationResponse:
        """
        成功开启对话后，可以使用此接口来查询对话状态。仅在对话任务进行时有效，对话退出后查询将会返回错误。
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeVoiceConversation"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeVoiceConversationResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeVoicePrint(
            self,
            request: models.DescribeVoicePrintRequest,
            opts: Dict = None,
    ) -> models.DescribeVoicePrintResponse:
        """
        查询先前注册的声纹信息
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeVoicePrint"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeVoicePrintResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DescribeWebRecord(
            self,
            request: models.DescribeWebRecordRequest,
            opts: Dict = None,
    ) -> models.DescribeWebRecordResponse:
        """
        查询页面录制任务
        """
        
        kwargs = {}
        kwargs["action"] = "DescribeWebRecord"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DescribeWebRecordResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DismissRoom(
            self,
            request: models.DismissRoomRequest,
            opts: Dict = None,
    ) -> models.DismissRoomResponse:
        """
        接口说明：把房间所有用户从房间移出，解散房间。支持所有平台，Android、iOS、Windows 和 macOS 需升级到 TRTC SDK 6.6及以上版本。
        """
        
        kwargs = {}
        kwargs["action"] = "DismissRoom"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DismissRoomResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DismissRoomByStrRoomId(
            self,
            request: models.DismissRoomByStrRoomIdRequest,
            opts: Dict = None,
    ) -> models.DismissRoomByStrRoomIdResponse:
        """
        接口说明：把房间所有用户从房间移出，解散房间。支持所有平台，Android、iOS、Windows 和 macOS 需升级到 TRTC SDK 6.6及以上版本。
        """
        
        kwargs = {}
        kwargs["action"] = "DismissRoomByStrRoomId"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DismissRoomByStrRoomIdResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def DownloadRecognizeVocabV3(
            self,
            request: models.DownloadRecognizeVocabV3Request,
            opts: Dict = None,
    ) -> models.DownloadRecognizeVocabV3Response:
        """
        接口说明：
        用户通过本接口进行热词表的下载，获得词表权重文件形式的 base64 值，文件形式为通过 “|” 分割的词和权重，即 word|weight 的形式。
        """
        
        kwargs = {}
        kwargs["action"] = "DownloadRecognizeVocabV3"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.DownloadRecognizeVocabV3Response
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def GetRecognizeVocabListV3(
            self,
            request: models.GetRecognizeVocabListV3Request,
            opts: Dict = None,
    ) -> models.GetRecognizeVocabListV3Response:
        """
        接口说明：
        用户通过本接口分页列举所有的热词表。
        """
        
        kwargs = {}
        kwargs["action"] = "GetRecognizeVocabListV3"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.GetRecognizeVocabListV3Response
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def GetRecognizeVocabV3(
            self,
            request: models.GetRecognizeVocabV3Request,
            opts: Dict = None,
    ) -> models.GetRecognizeVocabV3Response:
        """
        接口说明：
        用户根据词表的ID可以获取对应的热词表信息
        """
        
        kwargs = {}
        kwargs["action"] = "GetRecognizeVocabV3"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.GetRecognizeVocabV3Response
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ModifyCloudModeration(
            self,
            request: models.ModifyCloudModerationRequest,
            opts: Dict = None,
    ) -> models.ModifyCloudModerationResponse:
        """
        成功开启AI 内容理解任务后，可以使用此接口来更新订阅黑白名单。
        """
        
        kwargs = {}
        kwargs["action"] = "ModifyCloudModeration"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ModifyCloudModerationResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ModifyCloudRecording(
            self,
            request: models.ModifyCloudRecordingRequest,
            opts: Dict = None,
    ) -> models.ModifyCloudRecordingResponse:
        """
        成功开启录制后，可以使用此接口来更新录制任务。仅在录制任务进行时有效，录制退出后更新将会返回错误。更新操作是全量覆盖，并不是增量更新的模式，也就是说每次更新都需要携带全量的信息。
        """
        
        kwargs = {}
        kwargs["action"] = "ModifyCloudRecording"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ModifyCloudRecordingResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ModifyCloudSliceTask(
            self,
            request: models.ModifyCloudSliceTaskRequest,
            opts: Dict = None,
    ) -> models.ModifyCloudSliceTaskResponse:
        """
        成功开启切片任务后，可以使用此接口来更新任务。用于更新指定订阅流白名单或者黑名单。
        """
        
        kwargs = {}
        kwargs["action"] = "ModifyCloudSliceTask"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ModifyCloudSliceTaskResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ModifyCloudTranscription(
            self,
            request: models.ModifyCloudTranscriptionRequest,
            opts: Dict = None,
    ) -> models.ModifyCloudTranscriptionResponse:
        """
        成功开启转录后，可以使用此接口来更新转录任务。仅在转录任务进行时有效，转录退出后更新将会返回错误。
        """
        
        kwargs = {}
        kwargs["action"] = "ModifyCloudTranscription"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ModifyCloudTranscriptionResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ModifyPicture(
            self,
            request: models.ModifyPictureRequest,
            opts: Dict = None,
    ) -> models.ModifyPictureResponse:
        """
        如果您需要在 [云端混流转码](https://cloud.tencent.com/document/product/647/16827) 时频繁修改自定义背景图或水印素材，可通过此接口修改已上传的图片。无需频繁修改图片素材的场景，建议直接在 [控制台 > 应用管理 > 素材管理](https://cloud.tencent.com/document/product/647/50769) 中操作。
        """
        
        kwargs = {}
        kwargs["action"] = "ModifyPicture"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ModifyPictureResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def ModifyVoiceConversation(
            self,
            request: models.ModifyVoiceConversationRequest,
            opts: Dict = None,
    ) -> models.ModifyVoiceConversationResponse:
        """
        成功开启对话后，可以使用此接口来修改对话任务配置。
        """
        
        kwargs = {}
        kwargs["action"] = "ModifyVoiceConversation"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.ModifyVoiceConversationResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def RegisterTRTCVoicePrint(
            self,
            request: models.RegisterTRTCVoicePrintRequest,
            opts: Dict = None,
    ) -> models.RegisterTRTCVoicePrintResponse:
        """
        接口说明：
        用户通过本接口注册一条声纹，后续可用于声纹 1:1 验证。

        • 音频要求：16kHz/16bit/单声道 PCM 或 WAV；Base64 解码后 ≤ 2MB；PCM 裸数据 10s ≤ 时长 ≤ 45s。
        • 同一 (AppId, SdkAppId, SpeakerId) 重复注册时走 Upsert 语义：旧记录软删 + 新建一行，返回新的 VoiceprintId。业务方需以本次返回的 VoiceprintId 为准更新自己的映射。
        • 单账号声纹数量有上限（由七彩石配置，默认每 (AppId, SdkAppId) 维度限量），达到上限时返回 LimitExceeded.VoiceprintFull；覆盖场景净增为 0，不受上限影响。
        """
        
        kwargs = {}
        kwargs["action"] = "RegisterTRTCVoicePrint"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.RegisterTRTCVoicePrintResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def RegisterVoicePrint(
            self,
            request: models.RegisterVoicePrintRequest,
            opts: Dict = None,
    ) -> models.RegisterVoicePrintResponse:
        """
        传入音频base64串，注册声纹信息，返回声纹ID
        """
        
        kwargs = {}
        kwargs["action"] = "RegisterVoicePrint"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.RegisterVoicePrintResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def RemoveUser(
            self,
            request: models.RemoveUserRequest,
            opts: Dict = None,
    ) -> models.RemoveUserResponse:
        """
        接口说明：将用户从房间移出，适用于主播/房主/管理员踢人等场景。支持所有平台，Android、iOS、Windows 和 macOS 需升级到 TRTC SDK 6.6及以上版本。
        """
        
        kwargs = {}
        kwargs["action"] = "RemoveUser"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.RemoveUserResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def RemoveUserByStrRoomId(
            self,
            request: models.RemoveUserByStrRoomIdRequest,
            opts: Dict = None,
    ) -> models.RemoveUserByStrRoomIdResponse:
        """
        接口说明：将用户从房间移出，适用于主播/房主/管理员踢人等场景。支持所有平台，Android、iOS、Windows 和 macOS 需升级到 TRTC SDK 6.6及以上版本。
        """
        
        kwargs = {}
        kwargs["action"] = "RemoveUserByStrRoomId"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.RemoveUserByStrRoomIdResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def SetVocabStateV3(
            self,
            request: models.SetVocabStateV3Request,
            opts: Dict = None,
    ) -> models.SetVocabStateV3Response:
        """
        接口说明：
        用户通过该接口可以设置热词表的默认状态。初始状态为0，用户可设置状态为1，即为默认状态。默认状态表示用户在请求识别时，如不设置热词表ID，则默认使用状态为1的热词表。
        """
        
        kwargs = {}
        kwargs["action"] = "SetVocabStateV3"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.SetVocabStateV3Response
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def StartAIConversation(
            self,
            request: models.StartAIConversationRequest,
            opts: Dict = None,
    ) -> models.StartAIConversationResponse:
        """
        启动AI对话任务，AI通道机器人进入TRTC房间，与房间内指定的成员进行AI对话，适用于智能客服，AI口语教师等场景

        TRTC AI对话功能内置语音转文本能力，同时提供通道服务，即客户可灵活指定第三方AI模型（LLM）服务和文本转音频（TTS)服务，更多[功能说明](https://cloud.tencent.com/document/product/647/108901)。
        """
        
        kwargs = {}
        kwargs["action"] = "StartAIConversation"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.StartAIConversationResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def StartAITranscription(
            self,
            request: models.StartAITranscriptionRequest,
            opts: Dict = None,
    ) -> models.StartAITranscriptionResponse:
        """
        启动转录机器人，后台会通过机器人拉流进行实时进行语音识别并下发字幕和转录消息。
        转录机器人支持两种拉流方式，通过TranscriptionMode字段控制：
        - 拉取全房间的流。
        - 拉取特定用户的流。

        服务端通过TRTC的自定义消息实时下发字幕以及转录消息，CmdId固定是1。客户端只需监听自定义消息的回调即可，比如[c++回调](https://cloud.tencent.com/document/product/647/79637#4cd82f4edb24992a15a25187089e1565)。其他客户端比如安卓、Web等同样可在该链接处找到。


        **注意：**
        TranscriptionMode为0时，需要保证一个房间内只发起一个任务，如果发起多个任务，则机器人之间会相互订阅，除非主动停止任务，否则只有10小时后任务才会超时退出，这种情况下建议填写SessionId，保证后续重复发起的任务失败。
        """
        
        kwargs = {}
        kwargs["action"] = "StartAITranscription"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.StartAITranscriptionResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def StartMCUMixTranscode(
            self,
            request: models.StartMCUMixTranscodeRequest,
            opts: Dict = None,
    ) -> models.StartMCUMixTranscodeResponse:
        """
        接口说明：启动云端混流，并指定混流画面中各路画面的布局位置。

        TRTC 的一个房间中可能会同时存在多路音视频流，您可以通过此 API 接口，通知腾讯云服务端将多路视频画面合成一路，并指定每一路画面的位置，同时将多路声音进行混音，最终形成一路音视频流，以便用于录制和直播观看。房间销毁后混流自动结束。

        您可以通过此接口实现如下目标：
        - 设置最终直播流的画质和音质，包括视频分辨率、视频码率、视频帧率、以及声音质量等。
        - 设置各路画面的位置和布局，您只需要在启动时设置一次，排版引擎会自动完成后续的画面排布。
        - 设置录制文件名，用于二次回放。
        - 设置 CDN 直播流 ID，用于在 CDN 进行直播观看。

        目前已经支持了如下几种布局模板：
        - 悬浮模板：第一个进入房间的用户的视频画面会铺满整个屏幕，其他用户的视频画面从左下角依次水平排列，显示为小画面，最多4行，每行4个，小画面悬浮于大画面之上。最多支持1个大画面和15个小画面，如果用户只发送音频，仍然会占用画面位置。
        - 九宫格模板：所有用户的视频画面大小一致，平分整个屏幕，人数越多，每个画面的尺寸越小。最多支持16个画面，如果用户只发送音频，仍然会占用画面位置。
        - 屏幕分享模板：适合视频会议和在线教育场景的布局，屏幕分享（或者主讲的摄像头）始终占据屏幕左侧的大画面位置，其他用户依次垂直排列于右侧，最多两列，每列最多8个小画面。最多支持1个大画面和15个小画面。若上行分辨率宽高比与画面输出宽高比不一致时，左侧大画面为了保持内容的完整性采用缩放方式处理，右侧小画面采用裁剪方式处理。
        - 画中画模板：适用于混合大小两路视频画面和其他用户混音，或者混合一路大画面和其他用户混音的场景。小画面悬浮于大画面之上，可以指定大小画面的用户以及小画面的显示位置，最多支持2个画面。
        - 自定义模板：适用于在混流中指定用户的画面位置，或者预设视频画面位置的场景。当预设位置指定用户时，排版引擎会为该用户预留位置；当预设位置未指定用户时，排版引擎会根据进房间顺序自动填充。预设位置填满时，不再混合其他用户的画面和声音。自定义模板启用占位图功能时（LayoutParams中的PlaceHolderMode设置成1），在预设位置的用户没有上行视频时可显示对应的占位图（PlaceImageId）。

        注意：
        1、**混流转码为收费功能，调用接口将产生云端混流转码费用，详见[云端混流转码计费说明](https://cloud.tencent.com/document/product/647/49446)。**
        2、2020年1月9号及以后创建的应用才能直接调用此接口。2020年1月9日之前创建的应用默认使用云直播的云端混流，如需切换至MCU混流，请[提交工单](https://console.cloud.tencent.com/workorder/category)寻求帮助。
        3、客户端混流和服务端混流不能混用。
        """
        
        kwargs = {}
        kwargs["action"] = "StartMCUMixTranscode"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.StartMCUMixTranscodeResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def StartMCUMixTranscodeByStrRoomId(
            self,
            request: models.StartMCUMixTranscodeByStrRoomIdRequest,
            opts: Dict = None,
    ) -> models.StartMCUMixTranscodeByStrRoomIdResponse:
        """
        接口说明：启动云端混流，并指定混流画面中各路画面的布局位置。

        TRTC 的一个房间中可能会同时存在多路音视频流，您可以通过此 API 接口，通知腾讯云服务端将多路视频画面合成一路，并指定每一路画面的位置，同时将多路声音进行混音，最终形成一路音视频流，以便用于录制和直播观看。

        您可以通过此接口实现如下目标：
        - 设置最终直播流的画质和音质，包括视频分辨率、视频码率、视频帧率、以及声音质量等。
        - 设置各路画面的位置和布局，您只需要在启动时设置一次，排版引擎会自动完成后续的画面排布。
        - 设置录制文件名，用于二次回放。
        - 设置 CDN 直播流 ID，用于在 CDN 进行直播观看。

        目前已经支持了如下几种布局模板：
        - 悬浮模板：第一个进入房间的用户的视频画面会铺满整个屏幕，其他用户的视频画面从左下角依次水平排列，显示为小画面，最多4行，每行4个，小画面悬浮于大画面之上。最多支持1个大画面和15个小画面，如果用户只发送音频，仍然会占用画面位置。
        - 九宫格模板：所有用户的视频画面大小一致，平分整个屏幕，人数越多，每个画面的尺寸越小。最多支持16个画面，如果用户只发送音频，仍然会占用画面位置。
        - 屏幕分享模板：适合视频会议和在线教育场景的布局，屏幕分享（或者主讲的摄像头）始终占据屏幕左侧的大画面位置，其他用户依次垂直排列于右侧，最多两列，每列最多8个小画面。最多支持1个大画面和15个小画面。若上行分辨率宽高比与画面输出宽高比不一致时，左侧大画面为了保持内容的完整性采用缩放方式处理，右侧小画面采用裁剪方式处理。
        - 画中画模板：适用于混合大小两路视频画面和其他用户混音，或者混合一路大画面和其他用户混音的场景。小画面悬浮于大画面之上，可以指定大小画面的用户以及小画面的显示位置。
        - 自定义模板：适用于在混流中指定用户的画面位置，或者预设视频画面位置的场景。当预设位置指定用户时，排版引擎会为该用户预留位置；当预设位置未指定用户时，排版引擎会根据进房间顺序自动填充。预设位置填满时，不再混合其他用户的画面和声音。自定义模板启用占位图功能时（LayoutParams中的PlaceHolderMode设置成1），在预设位置的用户没有上行视频时可显示对应的占位图（PlaceImageId）。

        注意：
        1、**混流转码为收费功能，调用接口将产生云端混流转码费用，详见[云端混流转码计费说明](https://cloud.tencent.com/document/product/647/49446)。**
        2、2020年1月9号及以后创建的应用才能直接调用此接口。2020年1月9日之前创建的应用默认使用云直播的云端混流，如需切换至MCU混流，请[提交工单](https://console.cloud.tencent.com/workorder/category)寻求帮助。
        3、客户端混流和服务端混流不能混用。
        """
        
        kwargs = {}
        kwargs["action"] = "StartMCUMixTranscodeByStrRoomId"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.StartMCUMixTranscodeByStrRoomIdResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def StartPublishCdnStream(
            self,
            request: models.StartPublishCdnStreamRequest,
            opts: Dict = None,
    ) -> models.StartPublishCdnStreamResponse:
        """
        接口说明：
        启动一个混流转推任务，将  TRTC 房间的多路音视频流混成一路音视频流，编码后推到直播 CDN 或者回推到 TRTC 房间。也支持不转码直接转推 TRTC 房间的单路流。启动成功后，会返回一个 SdkAppid 维度唯一的任务 Id（TaskId）。您需要保存该 TaskId，后续需要依赖此 TaskId 更新和结束任务。可以参考文档： [功能说明](https://cloud.tencent.com/document/product/647/84721#b9a855f4-e38c-4616-9b07-fc44e0e8282a) 和 [常见问题](https://cloud.tencent.com/document/product/647/62620)
        需要注意的是，TaskId调用时效性是30天，从成功启动转推并获得任务ID后开始计算，超时后无法调用更新和停止等接口，但是转推任务不会停止。最终任务会等所有参与混流转推的主播离开TRTC房间或切换成观众，并且超过MaxIdleTime时长后，自动停止。

        注意：
        您可以在控制台开通旁路转推回调功能，对转推 CDN 状态的事件进行监控，回调请参考文档：[旁路转推回调说明](https://cloud.tencent.com/document/product/647/88552)
        您发起混流转推任务时，可能会产生如下费用：
        MCU 混流转码费用，请参考文档：[云端混流转码计费说明](https://cloud.tencent.com/document/product/647/49446)
        转推非腾讯云 CDN 费用，请参考文档：[云端转推计费说明](https://cloud.tencent.com/document/product/647/82155)
        """
        
        kwargs = {}
        kwargs["action"] = "StartPublishCdnStream"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.StartPublishCdnStreamResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def StartStreamIngest(
            self,
            request: models.StartStreamIngestRequest,
            opts: Dict = None,
    ) -> models.StartStreamIngestResponse:
        """
        将一个在线媒体流推到TRTC房间，更多功能说明见[输入媒体流进房](https://cloud.tencent.com/document/product/647/102957#50940aad-d90f-4473-9f46-d5dd46917653)。
        使用输入在线媒体流功能需先订阅 [尊享版或旗舰版套餐包](https://cloud.tencent.com/document/product/647/85386) 解锁能力位。
        """
        
        kwargs = {}
        kwargs["action"] = "StartStreamIngest"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.StartStreamIngestResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def StartWebRecord(
            self,
            request: models.StartWebRecordRequest,
            opts: Dict = None,
    ) -> models.StartWebRecordResponse:
        """
        通过此接口可以发起 WEB 页面录制任务，在接口参数中指定录制 URL，录制分辨率，录制结果存储等参数。
        因为参数或API逻辑问题会立即返回结果。而因为页面问题，如页面无法访问，会在回调中返回结果，请关注。

        > ⚠️注意：
        页面录制服务当前为受限功能，使用前需进行加白申请。请 [提交工单](https://console.cloud.tencent.com/workorder/category?source=1)，审批通过后即可正常使用。
        """
        
        kwargs = {}
        kwargs["action"] = "StartWebRecord"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.StartWebRecordResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def StopAIConversation(
            self,
            request: models.StopAIConversationRequest,
            opts: Dict = None,
    ) -> models.StopAIConversationResponse:
        """
        停止AI对话任务
        """
        
        kwargs = {}
        kwargs["action"] = "StopAIConversation"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.StopAIConversationResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def StopAITranscription(
            self,
            request: models.StopAITranscriptionRequest,
            opts: Dict = None,
    ) -> models.StopAITranscriptionResponse:
        """
        停止AI转录任务。
        """
        
        kwargs = {}
        kwargs["action"] = "StopAITranscription"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.StopAITranscriptionResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def StopMCUMixTranscode(
            self,
            request: models.StopMCUMixTranscodeRequest,
            opts: Dict = None,
    ) -> models.StopMCUMixTranscodeResponse:
        """
        接口说明：结束云端混流
        """
        
        kwargs = {}
        kwargs["action"] = "StopMCUMixTranscode"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.StopMCUMixTranscodeResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def StopMCUMixTranscodeByStrRoomId(
            self,
            request: models.StopMCUMixTranscodeByStrRoomIdRequest,
            opts: Dict = None,
    ) -> models.StopMCUMixTranscodeByStrRoomIdResponse:
        """
        接口说明：结束云端混流
        """
        
        kwargs = {}
        kwargs["action"] = "StopMCUMixTranscodeByStrRoomId"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.StopMCUMixTranscodeByStrRoomIdResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def StopPublishCdnStream(
            self,
            request: models.StopPublishCdnStreamRequest,
            opts: Dict = None,
    ) -> models.StopPublishCdnStreamResponse:
        """
        接口说明：
        停止指定的混流转推任务。如果没有调用 Stop 接口停止任务，所有参与混流转推的主播离开 TRTC 房间超过 AgentParams.MaxIdleTime 设置的时间后，任务也会自动停止。
        """
        
        kwargs = {}
        kwargs["action"] = "StopPublishCdnStream"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.StopPublishCdnStreamResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def StopStreamIngest(
            self,
            request: models.StopStreamIngestRequest,
            opts: Dict = None,
    ) -> models.StopStreamIngestResponse:
        """
        停止一个输入在线媒体流任务。
        """
        
        kwargs = {}
        kwargs["action"] = "StopStreamIngest"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.StopStreamIngestResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def StopWebRecord(
            self,
            request: models.StopWebRecordRequest,
            opts: Dict = None,
    ) -> models.StopWebRecordResponse:
        """
        停止页面录制任务
        """
        
        kwargs = {}
        kwargs["action"] = "StopWebRecord"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.StopWebRecordResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def TextToSpeech(
            self,
            request: models.TextToSpeechRequest,
            opts: Dict = None,
    ) -> models.TextToSpeechResponse:
        """
        语音合成接口
        """
        
        kwargs = {}
        kwargs["action"] = "TextToSpeech"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.TextToSpeechResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def TextToSpeechSSE(
            self,
            request: models.TextToSpeechSSERequest,
            opts: Dict = None,
    ) -> models.TextToSpeechSSEResponse:
        """
        SSE流式文本转语音
        """
        
        kwargs = {}
        kwargs["action"] = "TextToSpeechSSE"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.TextToSpeechSSEResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def UpdateAIConversation(
            self,
            request: models.UpdateAIConversationRequest,
            opts: Dict = None,
    ) -> models.UpdateAIConversationResponse:
        """
        更新AIConversation参数
        """
        
        kwargs = {}
        kwargs["action"] = "UpdateAIConversation"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.UpdateAIConversationResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def UpdatePublishCdnStream(
            self,
            request: models.UpdatePublishCdnStreamRequest,
            opts: Dict = None,
    ) -> models.UpdatePublishCdnStreamResponse:
        """
        接口说明：
        成功发起混流转推后，可以使用此接口来更新任务。仅在任务进行时有效，任务退出后更新将会返回错误。更新操作为增量更新模式。
        注意：为了保障推流的稳定性，更新不支持任务在纯音频、音视频、纯视频之间进行切换。
        """
        
        kwargs = {}
        kwargs["action"] = "UpdatePublishCdnStream"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.UpdatePublishCdnStreamResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def UpdateRecognizeVocabV3(
            self,
            request: models.UpdateRecognizeVocabV3Request,
            opts: Dict = None,
    ) -> models.UpdateRecognizeVocabV3Response:
        """
        接口说明：
        用户通过本接口进行热词表的更新。
        """
        
        kwargs = {}
        kwargs["action"] = "UpdateRecognizeVocabV3"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.UpdateRecognizeVocabV3Response
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def UpdateStreamIngest(
            self,
            request: models.UpdateStreamIngestRequest,
            opts: Dict = None,
    ) -> models.UpdateStreamIngestResponse:
        """
        更新输入在线媒体流任务的StreamUrl
        """
        
        kwargs = {}
        kwargs["action"] = "UpdateStreamIngest"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.UpdateStreamIngestResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def UpdateTRTCVoicePrint(
            self,
            request: models.UpdateTRTCVoicePrintRequest,
            opts: Dict = None,
    ) -> models.UpdateTRTCVoicePrintResponse:
        """
        接口说明：
        按 VoicePrintId 覆盖式更新声纹音频，VoicePrintId 保持不变，只替换底层音频与声纹向量。

        • 音频要求同 RegisterTRTCVoicePrint：16kHz/16bit/单声道 PCM 或 WAV；Base64 解码后 ≤ 2MB；PCM 裸数据 10s ≤ 时长 ≤ 45s。
        • 按 (AppId, SdkAppId, VoiceprintId) 做数据隔离，仅允许更新自己账号下的声纹。
        """
        
        kwargs = {}
        kwargs["action"] = "UpdateTRTCVoicePrint"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.UpdateTRTCVoicePrintResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def UpdateVoicePrint(
            self,
            request: models.UpdateVoicePrintRequest,
            opts: Dict = None,
    ) -> models.UpdateVoicePrintResponse:
        """
        传入声纹ID以及对应音频信息，更新对应声纹信息
        """
        
        kwargs = {}
        kwargs["action"] = "UpdateVoicePrint"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.UpdateVoicePrintResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def VerifyTRTCVoicePrint(
            self,
            request: models.VerifyTRTCVoicePrintRequest,
            opts: Dict = None,
    ) -> models.VerifyTRTCVoicePrintResponse:
        """
        接口说明：
        对给定 VoiceprintId 做 1:1 声纹验证，返回相似度分值与服务端判决结果。

        • 音频要求同 VoiceprintEnroll：16kHz/16bit/单声道 PCM 或 WAV；Base64 解码后 ≤ 2MB；PCM 裸数据 10s ≤ 时长 ≤ 45s。
        • 阈值判决完全由服务端裁定（默认 60 分），Score 为字符串保留两位小数，Decision 为 0/1。
        • 不消费声纹配额、不改动底库，仅做比对。
        """
        
        kwargs = {}
        kwargs["action"] = "VerifyTRTCVoicePrint"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.VerifyTRTCVoicePrintResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def VoiceClone(
            self,
            request: models.VoiceCloneRequest,
            opts: Dict = None,
    ) -> models.VoiceCloneResponse:
        """
        声音克隆
        """
        
        kwargs = {}
        kwargs["action"] = "VoiceClone"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.VoiceCloneResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)
        
    async def VoiceDesign(
            self,
            request: models.VoiceDesignRequest,
            opts: Dict = None,
    ) -> models.VoiceDesignResponse:
        """
        声音设计
        """
        
        kwargs = {}
        kwargs["action"] = "VoiceDesign"
        kwargs["params"] = request._serialize()
        kwargs["resp_cls"] = models.VoiceDesignResponse
        kwargs["headers"] = request.headers
        kwargs["opts"] = opts or {}
        
        return await self.call_and_deserialize(**kwargs)