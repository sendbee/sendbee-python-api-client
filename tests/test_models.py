"""Tests for Model.process(): attribute translation and nested model recursion."""

from sendbee_api.models import Model, Meta, ServerMessage
from sendbee_api.fields import TextField, NumberField, ModelField
from sendbee_api.conversations.models import (
    Conversation, ConversationContact, ConversationLastMessage,
    Message, MessageMember,
)


class _Tag(Model):
    _name = TextField(index="name")


class _Contact(Model):
    _id = TextField(index="id")
    _name = TextField(index="name")
    _tags = ModelField(_Tag, index="tags")


class _Wrapper(Model):
    _label = TextField(index="label")
    _tag = ModelField(_Tag, index="tag")


def test_process_strips_leading_underscore_from_class_attr_when_exposing_on_instance():
    """`_name` on the class becomes `name` on the instance after process()."""
    [contact] = _Contact.process([{"id": "c1", "name": "Alice", "tags": []}])

    assert contact.id == "c1"
    assert contact.name == "Alice"


def test_process_returns_list_of_model_instances_one_per_input_dict():
    """process() returns one Model per input record."""
    contacts = _Contact.process([
        {"id": "c1", "name": "Alice", "tags": []},
        {"id": "c2", "name": "Bob", "tags": []},
    ])

    assert len(contacts) == 2
    assert [c.id for c in contacts] == ["c1", "c2"]


def test_process_recurses_into_model_field_when_value_is_list():
    """List-valued ModelField is mapped element-wise into nested models."""
    [contact] = _Contact.process([{
        "id": "c1",
        "name": "Alice",
        "tags": [{"name": "vip"}, {"name": "lead"}],
    }])

    assert isinstance(contact.tags, list)
    assert [t.name for t in contact.tags] == ["vip", "lead"]


def test_process_recurses_into_model_field_when_value_is_dict():
    """Dict-valued ModelField is mapped to a single nested model (not a list)."""
    [wrapper] = _Wrapper.process([{"label": "x", "tag": {"name": "vip"}}])

    assert not isinstance(wrapper.tag, list)
    assert wrapper.tag.name == "vip"


def test_process_sets_model_field_to_none_when_key_is_missing():
    """A ModelField whose key is absent becomes None, like a plain Field."""
    [wrapper] = _Wrapper.process([{"label": "x"}])

    assert wrapper.label == "x"
    assert wrapper.tag is None


def test_process_sets_attribute_to_none_when_source_value_is_none():
    """A None field value is preserved as None on the instance."""
    [contact] = _Contact.process([{"id": "c1", "name": None, "tags": []}])

    assert contact.name is None


def test_getattr_raises_attribute_error_for_unknown_attribute():
    """Accessing an attribute that was never declared raises AttributeError."""
    [contact] = _Contact.process([{"id": "c1", "name": "Alice", "tags": []}])

    try:
        _ = contact.does_not_exist
    except AttributeError:
        return
    raise AssertionError("expected AttributeError")


def test_meta_model_exposes_pagination_fields_as_ints():
    """Meta.process maps current/last/per/total fields to ints."""
    [meta] = Meta.process([{
        "total": "100",
        "to": "20",
        "from": "1",
        "per_page": "20",
        "last_page": "5",
        "current_page": "1",
    }])

    assert meta.total == 100
    assert meta.last_page == 5
    assert meta.current_page == 1


def test_server_message_exposes_message_field():
    """ServerMessage carries a single `message` text field."""
    [sm] = ServerMessage.process([{"message": "deleted"}])

    assert sm.message == "deleted"


MEMBER_UUID = "5d3a2f6e-8c1b-4b7a-9e0f-1a2b3c4d5e6f"


def _outbound(**extra):
    message = {
        "id": "m1",
        "body": "Hello",
        "media_type": "text",
        "media_url": None,
        "status": "sent",
        "direction": "outbound",
        "sent_at": 1764590400.0,
    }
    message.update(extra)
    return message


def test_message_member_is_parsed_when_sent_by_team_member():
    """A member dict maps to a MessageMember with id and name."""
    [message] = Message.process([
        _outbound(member={"id": MEMBER_UUID, "name": "Jane Doe"})
    ])

    assert isinstance(message.member, MessageMember)
    assert message.member.id == MEMBER_UUID
    assert message.member.name == "Jane Doe"


def test_message_member_id_is_none_for_sender_type():
    """Sender types carry a name but a null id, which stays None."""
    [message] = Message.process([
        _outbound(member={"id": None, "name": "broadcast"})
    ])

    assert isinstance(message.member, MessageMember)
    assert message.member.id is None
    assert message.member.name == "broadcast"


def test_message_member_is_none_when_member_is_null():
    """`"member": null` (unknown sender) maps to None, not a model."""
    [message] = Message.process([_outbound(member=None)])

    assert message.member is None
    assert message.body == "Hello"


def test_message_member_is_none_when_key_is_missing():
    """Inbound messages have no `member` key; parsing must not raise."""
    inbound = _outbound(direction="inbound")
    [message] = Message.process([inbound])

    assert message.member is None
    assert message.direction == "inbound"
    assert message.body == "Hello"


def test_message_exposes_id():
    """The message ID the API returns is exposed as `message.id`."""
    [message] = Message.process([_outbound()])

    assert message.id == "m1"


def test_message_member_does_not_leak_between_messages_on_one_page():
    """Each message on a page gets its own member, or None."""
    messages = Message.process([
        _outbound(id="m1", member={"id": MEMBER_UUID, "name": "Jane Doe"}),
        _outbound(id="m2", direction="inbound"),
        _outbound(id="m3", member=None),
        _outbound(id="m4", member={"id": None, "name": "api"}),
    ])

    assert [m.id for m in messages] == ["m1", "m2", "m3", "m4"]
    assert messages[0].member.name == "Jane Doe"
    assert messages[1].member is None
    assert messages[2].member is None
    assert messages[3].member.id is None
    assert messages[3].member.name == "api"


def _conversation(**extra):
    conversation = {
        "id": "c1",
        "folder": "open",
        "chatbot_active": True,
        "platform": "whatsapp",
        "created_at": "2026-12-01 10:00:00",
        "last_message": {
            "direction": "inbound",
            "status": "received",
            "inbound_sent_at": "2026-12-01 10:00:00",
            "outbound_sent_at": None,
        },
        "contact": {
            "id": "ct1",
            "name": "Alice",
            "phone": "+385991234567",
        },
    }
    conversation.update(extra)
    return conversation


def test_conversation_nested_models_unchanged_when_present():
    """Existing nested dict fields still map to their nested models."""
    [conversation] = Conversation.process([_conversation()])

    assert isinstance(conversation.contact, ConversationContact)
    assert conversation.contact.id == "ct1"
    assert conversation.contact.name == "Alice"
    assert conversation.contact.phone == "+385991234567"
    assert isinstance(conversation.last_message, ConversationLastMessage)
    assert conversation.last_message.direction == "inbound"
    assert conversation.last_message.status == "received"


def test_null_nested_model_does_not_inherit_previous_model_field_value():
    """A null nested field is None, not the previous ModelField's model."""
    [conversation] = Conversation.process([_conversation(contact=None)])

    assert conversation.contact is None
    assert conversation.last_message.direction == "inbound"
