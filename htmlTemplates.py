css = '''
<style>
.chat-message {
    padding: 1.5rem; border-radius: 0.5rem; margin-bottom: 1rem; display: flex
}
.chat-message.user {
    background-color: #eff5ff
}
.chat-message.bot {
    background-color: #e0e8f7
}
.chat-message .avatar {
  width: 20%;
}
.chat-message .avatar img {
  max-width: 78px;
  max-height: 78px;
  border-radius: 50%;
  object-fit: cover;
}
.chat-message .message {
  width: 80%;
  padding: 0 1.5rem;
  color: #000;
}
'''
# #475063 #dedede
# #2b313e #dedede


bot_template = '''
<div class="chat-message bot">
    <div class="avatar">
        <img src="https://media.licdn.com/dms/image/v2/D560BAQGTuzqo8BIQtQ/company-logo_200_200/company-logo_200_200/0/1729645059310/alleviate_financial_logo?e=2147483647&v=beta&t=NkArNBjZuGgz1KfMXLq0rvkbOyTrxf8yijoq2HZMMZs" style="max-height: 78px; max-width: 78px; border-radius: 50%; object-fit: cover;">
    </div>
    <div class="message">{{MSG}}</div>
</div>
'''

user_template = '''
<div class="chat-message user">
    <div class="avatar">
        <img src="https://www.citypng.com/public/uploads/preview/hd-man-user-illustration-icon-transparent-png-701751694974843ybexneueic.png">
    </div>    
    <div class="message">{{MSG}}</div>
</div>
'''
