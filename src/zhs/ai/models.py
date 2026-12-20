"""AI 课程数据模型"""

from __future__ import annotations

from enum import IntEnum
from typing import NamedTuple

from pydantic import BaseModel, Field, field_validator


class QuestionType(IntEnum):
    """AI 模块题型枚举（替代魔法数字）"""

    SINGLE = 1  # 单选题
    MULTI = 2  # 多选题
    FILL = 3  # 填空题
    JUDGE = 14  # 判断题

    @classmethod
    def from_int(cls, value: int) -> QuestionType | None:
        """从 int 构造枚举，未知值返回 None"""
        try:
            return cls(value)
        except ValueError:
            return None


class KnowledgePoint(BaseModel):
    """知识点"""

    model_config = {"populate_by_name": True}

    knowledge_id: int = Field(alias="knowledgeId")
    knowledge_name: str = Field(alias="knowledgeName")
    study_progress: int = Field(default=0, alias="studyProgress")
    # 免考标记：1 表示该知识点不计入掌握度考核
    free_exam: int = Field(default=0, alias="freeExam")

    @field_validator("free_exam", mode="before")
    @classmethod
    def _normalize_empty_free_exam(cls, value: object) -> object:
        """接口偶发下发空值，归一为 0 以免整批知识点解析失败"""
        if value is None or value == "":
            return 0
        return value


class KnowledgeTarget(NamedTuple):
    """知识点及其所属主题名，定位知识点时不丢失主题上下文"""

    theme_name: str
    knowledge: KnowledgePoint


class Theme(BaseModel):
    """主题"""

    model_config = {"populate_by_name": True}

    theme_name: str = Field(alias="themeName")
    knowledge_list: list[KnowledgePoint] = Field(default=[], alias="knowledgeList")


class AiCourseInfo(BaseModel):
    """AI 课程信息"""

    model_config = {"populate_by_name": True}

    course_name: str = Field(alias="courseName")
    cake_theme_list: list[Theme] = Field(default=[], alias="cakeThemeList")


class ResourceDetail(BaseModel):
    """资源详情"""

    model_config = {"populate_by_name": True}

    resources_uid: int = Field(alias="resourcesUid")
    resources_name: str = Field(alias="resourcesName")
    resources_type: int = Field(alias="resourcesType")
    resources_distribute_type: int = Field(alias="resourcesDistributeType")
    resources_url: str = Field(default="", alias="resourcesUrl")
    resources_file_id: int = Field(default=0, alias="resourcesFileId")
    resources_sync_type: int = Field(default=1, alias="resourcesSyncType")

    @field_validator("resources_url", mode="before")
    @classmethod
    def _normalize_null_url(cls, value: object) -> object:
        """接口偶发下发 resourcesUrl=null，归一为空串以免整批知识点资源解析失败"""
        return "" if value is None else value

    @field_validator("resources_file_id", mode="before")
    @classmethod
    def _normalize_empty_file_id(cls, value: object) -> object:
        """非文件类资源（文本/PPT）的 resourcesFileId 可能是空串或 null，归一为 0"""
        if value is None or value == "":
            return 0
        return value


class Resource(BaseModel):
    """资源"""

    model_config = {"populate_by_name": True}

    study_status: int = Field(default=0, alias="studyStatus")
    schedule: int = Field(default=0, alias="schedule")
    resources_detail: ResourceDetail = Field(alias="resourcesDetail")


class ExamInfo(BaseModel):
    """考试信息"""

    model_config = {"populate_by_name": True}

    exam_test_id: int = Field(alias="examTestId")
    paper_id: int = Field(alias="paperId")
    mastery_score: int = Field(default=0, alias="highMasteryScore")


class QuestionSheet(BaseModel):
    """试卷题目"""

    model_config = {"populate_by_name": True}

    question_id: int = Field(alias="questionId")
    version: int = Field(default=1, alias="version")


class OptionVo(BaseModel):
    """选项"""

    model_config = {"populate_by_name": True}

    id: int
    content: str = ""
    is_correct: int = Field(default=0, alias="isCorrect")

    @field_validator("content", mode="before")
    @classmethod
    def _none_content_to_empty(cls, v: object) -> object:
        """API 返回 content 为 null 时回退为空字符串（填空题选项无 content）"""
        return "" if v is None else v

    @field_validator("is_correct", mode="before")
    @classmethod
    def _none_is_correct_to_zero(cls, v: object) -> object:
        """API 返回 isCorrect 为 null 时回退为 0"""
        return 0 if v is None else v


class UserAnswerVo(BaseModel):
    """用户答案"""

    model_config = {"populate_by_name": True}

    is_correct: int = Field(default=0, alias="isCorrect")
    answer: str = Field(default="", alias="answer")


class QuestionContent(BaseModel):
    """题目内容"""

    model_config = {"populate_by_name": True}

    id: int
    content: str
    question_type: int = Field(alias="questionType")
    option_vos: list[OptionVo] = Field(default=[], alias="optionVos")
    user_answer_vos: list[UserAnswerVo] = Field(default=[], alias="userAnswerVo")
    version: int = Field(default=1, alias="version")

    @field_validator("user_answer_vos", mode="before")
    @classmethod
    def _none_user_answer_to_empty(cls, v: object) -> object:
        """API 返回 userAnswerVo 为 null 时回退为空列表"""
        return [] if v is None else v
