def send_draft(nylas_obj, grant_id, msg_id, to, subject , body):
    draft_content = {
            'to' : to, 
            'subject': subject,
            'body' : body,
            'reply_to_message_id' : msg_id
    }

    draft_response = nylas_obj.drafts.create(
        identifier = grant_id,
        request_body = draft_content
    )

    print('-----------A new draft created--------------')
