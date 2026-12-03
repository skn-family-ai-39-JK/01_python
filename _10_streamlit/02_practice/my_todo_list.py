"""Streamlit으로 할 일을 관리하고 파일에 저장하는 실습."""

import json
from pathlib import Path
from string import punctuation
from tempfile import TemporaryDirectory
from threading import Lock
from typing import Literal, TypedDict
from uuid import uuid4

import streamlit as st


TODO_FILE = Path(__file__).with_name("todos.json")
MARKDOWN_ESCAPES = str.maketrans({character: f"\\{character}" for character in punctuation})


class Todo(TypedDict):
    id: str
    title: str
    done: bool


@st.cache_resource(show_spinner=False)
def todo_file_lock():
    # 같은 서버의 여러 탭이 하나의 파일을 사용한다.
    return Lock()


def load_todos() -> list[Todo]:
    try:
        with open(TODO_FILE, "r", encoding="utf-8") as file:
            todos = json.load(file)
    except FileNotFoundError:
        return []

    if not isinstance(todos, list):
        raise ValueError("목록 형식이 올바르지 않습니다.")

    seen_ids = set()
    for todo in todos:
        if (
            not isinstance(todo, dict)
            or not isinstance(todo.get("id"), str)
            or not isinstance(todo.get("title"), str)
            or not todo["title"].strip()
            or not isinstance(todo.get("done"), bool)
            or todo["id"] in seen_ids
        ):
            raise ValueError("할 일 항목의 형식이 올바르지 않습니다.")
        seen_ids.add(todo["id"])

    return todos


def save_todos(todos: list[Todo]) -> None:
    # 새 목록을 다 쓴 뒤 기존 파일을 교체한다.
    with TemporaryDirectory(dir=TODO_FILE.parent, prefix=".todos-") as temporary_dir:
        temporary_file = Path(temporary_dir) / TODO_FILE.name
        with open(temporary_file, "w", encoding="utf-8") as file:
            json.dump(todos, file, ensure_ascii=False, indent=2)
            file.write("\n")
        temporary_file.replace(TODO_FILE)


def update_todos(action: Literal["add", "check", "delete"], todo_id: str = "") -> None:
    # 화면을 띄운 뒤 다른 탭에서 바뀐 내용도 반영하도록 목록을 다시 읽는다.
    try:
        with todo_file_lock():
            todos = load_todos()
            if action == "add":
                title = st.session_state["new_todo"].strip()
                if not title:
                    st.session_state["todo_error"] = "할 일을 입력해 주세요."
                    return
                todos.append({"id": uuid4().hex, "title": title, "done": False})
            else:
                target = next((todo for todo in todos if todo["id"] == todo_id), None)
                if target is None:
                    return
                if action == "delete":
                    todos.remove(target)
                else:
                    target["done"] = st.session_state[f"done_{todo_id}"]
            save_todos(todos)
    except (OSError, ValueError):
        st.session_state["todo_error"] = "저장에 실패했습니다. todos.json과 폴더 권한을 확인해 주세요."
        return

    if action == "add":
        st.session_state["new_todo"] = ""


def main() -> None:
    st.set_page_config(page_title="나의 할 일")
    st.title("나의 할 일")

    # 페이지에 처음 접속할 때와 위젯 조작으로 다시 실행할 때 파일을 읽는다.
    try:
        with todo_file_lock():
            todos = load_todos()
    except (OSError, ValueError):
        st.error("todos.json을 읽지 못했습니다. 파일 내용과 읽기 권한을 확인해 주세요.")
        return

    with st.form("add_todo"):
        st.text_input("할 일", key="new_todo", placeholder="예: 파일 입출력 복습하기")
        st.form_submit_button("추가", type="primary", on_click=update_todos, args=("add",))

    error = st.session_state.pop("todo_error", None)
    if error:
        st.error(error)

    if not todos:
        st.info("등록된 할 일이 없습니다.")
        return

    completed = sum(todo["done"] for todo in todos)
    st.caption(f"완료 {completed}개 / 전체 {len(todos)}개")
    for todo in todos:
        checkbox_column, button_column = st.columns([5, 1], vertical_alignment="center")
        checkbox_key = f"done_{todo['id']}"
        st.session_state[checkbox_key] = todo["done"]
        checkbox_column.checkbox(
            todo["title"].translate(MARKDOWN_ESCAPES),
            key=checkbox_key,
            on_change=update_todos,
            args=("check", todo["id"]),
        )
        button_column.button(
            "삭제", key=f"delete_{todo['id']}", on_click=update_todos, args=("delete", todo["id"])
        )


if __name__ == "__main__":
    main()
