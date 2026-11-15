# ============================================================
# SIMPLE CLASSROOM MEMORY
# ============================================================
#
# chat_id = key
# messages = value
#
# Example:
#
# {
#     "abc-12345": [
#         {
#             "role": "user",
#             "content": "My name is Hamza."
#         },
#         {
#             "role": "assistant",
#             "content": "Nice to meet you."
#         }
#     ]
# }


MAX_MESSAGES = 20


_MEMORY_STORE = {}


def get_memory(chat_id):

    history = _MEMORY_STORE.get(
        chat_id,
        []
    )

    return list(
        history[-MAX_MESSAGES:]
    )


def add_message(
    chat_id,
    role,
    content
):

    history = _MEMORY_STORE.setdefault(
        chat_id,
        []
    )

    history.append(
        {
            "role": role,
            "content": str(content).strip()
        }
    )

    _MEMORY_STORE[chat_id] = (
        history[-MAX_MESSAGES:]
    )


def clear_memory(chat_id):

    _MEMORY_STORE.pop(
        chat_id,
        None
    )
