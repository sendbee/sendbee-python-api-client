<p align="center">
  <img src="docs/images/number-logo-tm.png" alt="AI Number">
</p>

# AI Number Python API Client  

[![PyPI version](https://badge.fury.io/py/sendbee-api.svg)](https://badge.fury.io/py/sendbee-api)

## Table of contents  

-   [Installation](#installation)  
-   [Initialization](#initialization)    

#### Contacts  

-   [Fetch contacts](#fetch-contacts)  
-   [Subscribe contact](#subscribe-contact)  
-   [Update contact](#update-contact)  

#### Contact Tags  

-   [Fetch contact tags](#fetch-contact-tags)  
-   [Create contact tag](#create-contact-tag)  
-   [Update contact tag](#update-contact-tag)  
-   [Delete contact tag](#delete-contact-tag)  

#### Contact Fields  

-   [Fetch contact fields](#fetch-contact-fields)  
-   [Create contact field](#create-contact-field)  
-   [Update contact field](#update-contact-field)  
-   [Delete contact field](#delete-contact-field)  

#### Conversations  

-   [Fetch conversations](#fetch-conversations)
-   [Fetch conversation messages](#fetch-conversation-mesages)
-   [Fetch message templates](#fetch-message-templates)  
-   [Send template message](#send-template-message)  
-   [Send message](#send-message)

#### Teams

-   [Fetch teams](#fetch-teams)
-   [Fetch team members](#fetch-team-members)

#### Automation  

-   [Managing chatbot (automated responses) status settings](#bot-on-off)  
-   [Get chatbot (automated responses) status](#bot-status)  

#### Webhooks  

-   [Subscribe to webhook](#subscribe-webhook)  

#### Mics  

-   [Pagination](#pagination)
-   [API Rate Limit](#api-rate-limit)
-   [Raw response](#raw-response)
-   [Exception handling](#exception-handling)  
-   [Authenticate webhook request](#authenticate-webhook-request)  
-   [Warnings](#warnings)  
-   [Debugging](#debugging)  
-   [Official Documentation](http://developer.sendbee.io)  

### <a href='#installation'>Installation</a>

```bash
> pip install sendbee-api
```

### <a href='#initialization'>Initialization</a>

```python
from sendbee_api import SendbeeApi

api = SendbeeApi('__your_api_key_here__', '__your_secret_key_here__')
```

## Contacts

### <a href='#fetch-contacts'>Fetch contacts</a>

```python
contacts = api.contacts(
    [tags=['...', ...]], [status='subscribed|unsubscribed'], 
    [search_query='...'], [page=...], [limit=...]
)

for contact in contacts:
    contact.id
    contact.status
    contact.folder
    contact.created_at
    
    contact.name
    contact.phone
    
    for tag in contact.tags:
        tag.id
        tag.name
    
    for note in contact.notes:
        note.value
    
    for contact_field in contact.contact_fields:
        contact_field.key
        contact_field.value
```

### <a href='#subscribe-contact'>Subscribe contact</a>

```python
contact = api.subscribe_contact(
    phone='+...',
    # this is mandatory the most important information
    # about the subscribing contact
    
    [tags=['...', ...]], 
    # tag new contact
    # if tag doesn't exist, it will be created
    
    [name='...'], 
    
    [notes=[...]], 
    # write notes about your new subscriber
    
    [contact_fields={'__field_name__': '__field_value__', ...}],
    # fill contact fields with your data (value part)
    # contact fields must be pre-created in Sendbee Dashboard
    # any non-existent field will be ignored 
    
    [block_notifications=[True|False]],
    # prevent sending browser push notification and email 
    # notification to agents, when new contact subscribes
    # (default is True) 
    
    [block_automation=[True|False]]
    # prevent sending automated template messages to newly
    # subscribed contact (if any is set in Sendbee Dashboard) 
    # (default is True) 
)

contact.id
contact.status
contact.folder
contact.created_at

contact.name
contact.phone

for tag in contact.tags:
    tag.id
    tag.name

for note in contact.notes:
    note.value

for contact_field in contact.contact_fields:
    contact_field.key
    contact_field.value
```

### <a href='#update-contact'>Update contact</a>

```python
contact = api.update_contact(
    id='...',
    # contact is identified with ID
    
    [phone='+...'],
    # this is the most important information 
    # about the subscribing contact
    
    [tags=['...', ...]], 
    # tag new contact
    # if tag doesn't exist, it will be created
    
    [name='...'],
    
    [notes=[...]], 
    # write notes about your new subscriber
    # if there are notes already saved for this contact
    # new notes will be appended
    
    [contact_fields={'__field_name__': '__field_value__', ...}],
    # fill contact fields with your data (value part)
    # contact fields must be pre-created in Sendbee Dashboard
    # any non-existent field will be ignored 
    # if there are fields already filled with data for this contact
    # it will be overwritten with new data 
)

contact.id
contact.status
contact.folder
contact.created_at

contact.name
contact.phone

for tag in contact.tags:
    tag.id
    tag.name

for note in contact.notes:
    note.value

for contact_field in contact.contact_fields:
    contact_field.key
    contact_field.value
```

## Contact tags

### <a href='#fetch-contact-tags'>Fetch contact tags</a>

```python
tags = api.tags([name='...'], [page=...], [limit=...])

for tag in tags:
    tag.id
    tag.name
```

### <a href='#create-contact-tag'>Create contact tag</a>

```python
tag = api.create_tag(name='...')

tag.id
tag.name
```

### <a href='#update-contact-tag'>Update contact tag</a>

```python
tag = api.update_tag(id='...', name='...')

tag.id
tag.name
```

### <a href='#delete-contact-tag'>Delete contact tag</a>

```python
response = api.delete_tag(id='...')

response.message
```

## Contact fields

### <a href='#fetch-contact-fields'>Fetch contact fields</a>

```python
contact_fields = api.contact_fields([search_query='...'], [page=...], [limit=...])

for contact_field in contact_fields:
    contact_field.name
    contact_field.type
    
    if contact_field.type == 'list':
        contact_field.options
```

### <a href='#create-contact-field'>Create contact field</a>

If a contact field type is a list, then you need to send a list options.  
List options is a list of option names: `['option1', 'option2', ...]`  

```python
contact_field = api.create_contact_field(
    name='...', type='text|number|list|date|boolean',
    [options=['...'. ...]] # if contact field type is list
)

contact_field.id
contact_field.name
contact_field.type

if contact_field.type == 'list':
    contact_field.options
```

### <a href='#update-contact-field'>Update contact field</a>

If a contact field type is a list, then you need to send a list options.  
List options is a list of option names: `['option1', 'option2', ...]`  

```python
contact_field = api.update_contact_field(
    id='...', [name='...'], [type='text|number|list|date|boolean'],
    [options=['...'. ...]] # if contact field type is list
)

contact_field.id
contact_field.name
contact_field.type

if contact_field.type == 'list':
    contact_field.options
```

### <a href='#delete-contact-field'>Delete contact field</a>

```python
response = api.delete_contact_field(id='...')

response.message
```

## Conversations

### <a href='#fetch-conversations'>Fetch conversations</a>

```python
conversations = api.conversations(
    [folder='open|done|spam|notified'], [search_query='...'], 
    [page=...], [limit=...], [date_from=__timestamp__], [date_to=__timestamp__]
)

for conversation in conversations:
    conversation.id
    conversation.folder
    conversation.chatbot_active
    conversation.platform
    conversation.created_at
    
    conversation.contact.id
    conversation.contact.name
    conversation.contact.phone
    
    conversation.last_message.direction
    conversation.last_message.status
    conversation.last_message.inbound_sent_at
    conversation.last_message.outbound_sent_at
```

### <a href='#fetch-conversation-messages'>Fetch conversation messages</a>

```python
messages = api.messages(conversation_id='...', [page=...])

for message in messages:
    message.id
    message.body
    message.media_type
    message.media_url
    message.status
    message.direction
    message.sent_at

    # who sent an outbound message (see table below)
    if message.member is not None:
        message.member.id    # team member UUID, or None
        message.member.name  # member name, or sender type e.g. 'broadcast'
```

`message.member` tells you who sent an outbound message:  

| `message.member` | Meaning |
| --- | --- |
| `id` = UUID, `name` = member name | Sent by a team member or AI assistant. `id` is the same member ID that [Fetch team members](#fetch-team-members) (`api.members()`) returns and that `agent_id` accepts when sending. `id` is `None` if the member no longer exists; `name` is still set. |
| `id` = `None`, `name` = `broadcast`, `bot`, `flow`, `api`, `front` or `zapier` | Sent by that sender type. Messages sent through the API show `api`, even when `agent_id` was set. |
| `None` | Outbound message whose sender is not known. Inbound messages and activity rows (assignments etc.) don't carry `member`, so it is `None` for them too. |

The `message.sent` [webhook](#subscribe-webhook) payload carries the same `member`
field. See the [documentation](https://developer.ainumber.com/#message-member).  

### <a href='#fetch-message-templates'>Fetch message templates</a>

Message templates must first be sent for approval.  
Therefor every message template could have following status: `pending`, `approved`, `rejected`  
If message template comms with `rejected` status, it also comes with `rejected_reason`.  

```python
templates = api.message_templates(
    [status="pending|approved|rejected"], [search_query='...'],  
    [page=...], [limit=...]
)

for template in templates:
    template.id
    template.text
    template.buttons # available for all Sendbee users onboarded after 11th of December 2020
    template.button_tags # available for all Sendbee users onboarded after 11th of December 2020
    template.tags
    template.keyword
    template.language
    template.status
    template.rejected_reason
```

### <a href='#send-template-message'>Send template message</a>

Message template can be purely textual or textual with attachment.  
If it is with attachment, that means you can send image, video or document URL together with text.  
When you get a list of message templates, every template in that list has `attachment` field with it's value.  
Attachment field value defines which type of attachment can be sent with message template:  

Value | Description
--------- | -------
image | Message template can be sent with image URL: JPG/JPEG, PNG
video | Message template can be sent with video URL: MP4, 3GPP
document | Message template can be sent with document URL: PDF, DOC, DOCX, PPT, PPTX, XLS, XLSX
null | Message template does not support attachment URL

```python
response = api.send_template_message(
    phone='+...',
    
    template_keyword='...',
    # every pre-created and approved message template
    # is identified with a keyword
    
    language='...', 
    # language keyword
    # example: en (for english)
    
    tags={'__tag_key__': '__tag_value__', ...},
    # tags for template messages are parts of the message that need
    # to be filled with your custom data
    # example:
    # template message: "Welcome {{1}}! How can we help you?"
    # tags: {"1": "John"}
    # Learn more: https://developer.sendbee.io/#send-message-template
        
    button_tags={'__tag_key__': '__tag_value__', ...}
    # tags for call-to-action button with dynamic URL suffix that need
    # to be filled with your custom data
    # example:
    # template message: https://example.com/{{1}}
    # tags: {"1": "page/123"}
    
    [prevent_bot_off=True|False],
    # if set to True, will prevent turning-off chatbot for the conversation
    # default system behaviour is that chatbot is turned-off
    
    [attachment='http...']
)

response.status
response.conversation_id
response.message_id
# save this id, and when you get sent message status requests on
# your webhook, you'll get this same id to identify the conversation

```

### <a href='#send-message'>Send message</a>

You can send either text message or media message.  
For media message, following formats are supported:  

Category | Formats
-------- | -------
Audio | AAC, M4A, AMR, MP3, OGG OPUS
Video | MP4, 3GPP
Image | JPG/JPEG, PNG
Document | PDF, DOC, DOCX, PPT, PPTX, XLS, XLSX  

```python
response = api.send_message(
    phone='+...',
    
    [text='...'],
    # any kind of message text
    
    [media_url='...'],
    # URL to a media. 
    # you need to upload it your self and send us the URL
    
    [prevent_bot_off=True|False]
    # if set to True, will prevent turning-off chatbot for the conversation
    # default system behaviour is that chatbot is turned-off
)

response.status
response.conversation_id
response.message_id
# save this id, and when you get sent message status requests on
# your webhook, you'll get this same id to identify the conversation

```

## Teams

### <a href='#fetch-teams'>Fetch teams</a>

```python
teams = api.teams([member_id='...'])

for team in teams:
    team.id
    team.name

    for member in team.members:
        member.id
        member.name
        member.role
        member.online
        member.available
```

### <a href='#fetch-team-members'>Fetch team members</a>

```python
members = api.members([team_id='...'])

for member in members:
    member.id
    member.name
    member.role
    member.online
    member.available

    for team in member.teams:
        team.id
        team.name
```

## Automation

### <a href='#bot-on-off'>Managing chatbot (automated responses) status settings</a>

Every contact is linked to a conversation with an agent.  
Conversation could be handled by an agent or a chatbot (automated responses).  
Every time a message has been sent to a contact by an agent or using the API, 
the chatbot will automatically be turned off for that conversation - 
except when you set 'prevent_bot_off' to true via API call (see [Send message](#send-message)).  
Use the example below to change the chatbot status based on your use case.    

```python
api.chatbot_activity(conversation_id='...', active=True|False)
```

### <a href='#bot-status'>Get chatbot (automated responses) status</a>
You can also check if chatbot is turned on or off for a conversation.    

```python
response = api.chatbot_activity_status(conversation_id='...')

response.conversation_id
response.chatbot_active # True/False

```

## Webhooks  

### <a href='#subscribe-webhook'>Subscribe to webhook</a>

Register a URL of yours and subscribe it to a webhook event, so we start sending
you requests when that event happens. This does the same thing as activating a
webhook URL in the Sendbee Dashboard.  

```python
webhook = api.subscribe_webhook(
    url='https://example.com/sendbee/webhook',
    event='message.received'
)

webhook.id                 # UUID of the webhook endpoint
webhook.url                # the URL you registered
webhook.active             # True/False
webhook.selected_webhooks  # list of all events this URL is subscribed to
webhook.secret_key         # key used to sign requests we send to your URL
webhook.created_at
```

Both `url` and `event` are required. Calling it again for the same `url` is safe -
it will not create a duplicate, it just adds the new event to that URL (and
re-activates it if it was deactivated), so subscribe one event per call:  

```python
for event in ('message.received', 'message.sent'):
    api.subscribe_webhook(url='https://example.com/sendbee/webhook', event=event)
```

Available events:  

| Event | Description |
| --- | --- |
| `contact.created` | A new contact was created |
| `contact.subscription_created` | A contact subscribed |
| `contact.subscription_updated` | A contact's subscription changed |
| `contact.unsubscribed` | A contact unsubscribed |
| `message.received` | A message was received from a contact |
| `message.sent` | A message was sent to a contact |
| `message.sent_status` | Delivery status of a sent message changed |
| `whatsapp.message.session.sent_status` | Delivery status of a session message changed |
| `whatsapp.message.template.sent_status` | Delivery status of a template message changed |
| `whatsapp.message.template.approval_status` | A message template was approved or rejected |
| `conversation.change_folder` | A conversation was moved to another folder |

An unknown event name returns a `SendbeeRequestApiException`. For the authoritative
and up to date list, see the [documentation](https://developer.ainumber.com/#webhooks).  

Once subscribed, see [Authenticate webhook request](#authenticate-webhook-request)
for how to verify the requests we send you.  

## Misc  

### <a href='#pagination'>Pagination</a>

You can paginate on every endpoint/method where a list of something is fetching.  
Wherever you see `[page=...]` it means you can paginate like `page=2`, `page=3`, etc. The best way to do that is to use `.next_page()` method.  

There are two ways to detect that pagination ended, using `PaginationException` and using `.has_next()` method.

> Paginate using .next_page() and PaginationException:   

```python
from sendbee_api import PaginationException

messages = api.messages(conversation_id='...') # first page
while True:
    try:
        messages = api.messages(
            conversation_id='...', page=messages.next_page()
        )
    except PaginationException as e:
        break
```  

> Paginate using .next_page() and .has_next() methods:   

```python
messages = api.messages(conversation_id='...') # first page
while True:
    if not messages.has_next():
        break
    messages = api.messages(
        conversation_id='...', page=messages.next_page()
    )
```  

### <a href='#api-rate-limit'>API Rate Limit</a>  

A rate limit is the number of API calls a business number can make 
within a given time period. If this limit is exceeded, 
API requests are throttled, and will fail with 429 error response.  

No matter how many API keys you make in your Sendbee account, 
rate limit will always be counted within a business number.  

```python
from sendbee_api import SendbeeRequestApiException

try:
    api.rate_limit_request_test()
except SendbeeRequestApiException as ex:
    retry_after = ex.response.headers.get('Retry-After')
```

### <a href='#raw-response'>Raw response</a>

If you prefer to deal with the raw server response, response string is available under raw_data

```python
from sendbee_api import SendbeeApi

api = SendbeeApi('__your_api_key_here__', '__your_secret_key_here__')

response = api.contacts()

print(response.raw_data)
```


### <a href='#exception-handling'>Exception handling</a>

Every time something is not as it should be, like parameter is missing, parameter value is invalid, authentication fails, etc, API returns a http status code accordingly and an error message.  
By using this client library, an error message is detected and taken, and an exception is raised, so you can handle it like this:  

```python
from sendbee_api import SendbeeRequestApiException

try:
    api.send_template_message(...)
except SendbeeRequestApiException as e:
    # handle exception
```    

### <a href='#authenticate-webhook-request'>Authenticate webhook request</a>

After activating your webhook URL in Sendbee Dashboard or with [Subscribe to webhook](#subscribe-webhook), we will start sending requests on that URL depending on which webhook type is linked with that webhook URL.  
Every request that we make will have authorization token in header, like this:  

```
{
    ...
    'X-Authorization': '__auth_token_here__',
    ...
}
```

To authenticate requests that we make to your webhook URL, take this token from request header and check it using Sendbee API Client:  

```python
from sendbee_api import SendbeeApi

api = SendbeeApi('__your_api_key_here__', '__your_secret_key_here__')

token = '...'  # taken from the request header
if not api.auth.check_auth_token(token):
    # error! authentication failed!
```  

Requests to a webhook URL that has its own secret key also carry a second header,
`X-Auth-Token`, signed with that key instead of your account secret. You get the
key back as `webhook.secret_key` from [Subscribe to webhook](#subscribe-webhook).
Check it the same way, using `SendbeeAuth` directly:  

```python
from sendbee_api import SendbeeAuth

secret_key = '...'  # webhook.secret_key, store it when you subscribe

token = '...'  # taken from the 'X-Auth-Token' request header
if not SendbeeAuth(secret_key).check_auth_token(token):
    # error! authentication failed!
```  

### <a href='#warnings'>Warnings</a>

Sometimes APi returns a warning so you could be warned about something.  
The waning is displayed in standard output:  

![Debugging](docs/images/warning.png)  

### <a href='#debugging'>Debugging</a>

This library has it's own internal debugging tool.  
By default it is disabled, and to enable it, pass the `debug` parameter:  

```python
from sendbee_api import SendbeeApi

api = SendbeeApi(
    '__your_api_key_here__', '__your_secret_key_here__', debug=True
)
```  

Once you enabled the internal debug tool, every request to API will output various request and response data in standard output:  

![Debugging](docs/images/debugging.png)   
