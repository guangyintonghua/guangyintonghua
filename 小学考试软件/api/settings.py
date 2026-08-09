from fastapi import APIRouter
from pydantic import BaseModel
from core.knowledge_map import (
    DEFAULT_TEXTBOOK_VERSION, get_available_textbooks, get_textbook_tree,
    get_textbook_book, normalize_textbook_version,
)
import config

router = APIRouter(tags=["settings"])


class SettingsUpdate(BaseModel):
    api_key: str = None
    api_base_url: str = None
    model_chat: str = None
    default_grade: str = None
    default_student_id: str = None
    region: str = None
    textbook_version: str = None


@router.get("/settings")
def get_settings():
    cfg = config.load()
    cfg.pop("api_key", None)   # 不返回明文 key 到前端（仅设置页显示）
    return cfg


@router.get("/settings/full")
def get_settings_full():
    return config.load()


@router.put("/settings")
def update_settings(body: SettingsUpdate):
    for k, v in body.dict(exclude_none=True).items():
        if k == "textbook_version":
            v = normalize_textbook_version(v)
        config.set_value(k, v)
    return {"ok": True}


@router.get("/textbooks")
def textbooks():
    return {"default": DEFAULT_TEXTBOOK_VERSION, "items": get_available_textbooks()}


@router.get("/knowledge-map")
def knowledge_map(grade: str = None, semester: str = None, textbook_version: str = None):
    version = normalize_textbook_version(textbook_version or config.get("textbook_version"))
    tree = get_textbook_tree(version)
    if grade and grade in tree:
        grade_tree = tree[grade]
        if semester and semester in grade_tree:
            return grade_tree[semester]
        return grade_tree
    grades = list(tree.keys())
    return {"textbook_version": version, "grades": grades, "tree": tree}


@router.get("/textbook-book")
def textbook_book(grade: str, semester: str, textbook_version: str = None):
    version = normalize_textbook_version(textbook_version or config.get("textbook_version"))
    return {"textbook_version": version, "book": get_textbook_book(grade, semester, version)}
