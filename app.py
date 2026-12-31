import re
from datetime import datetime
import gradio as gr

def reply(message, history):
    m = message.lower()
    expr = re.sub(r'[^0-9+\-*/(). ]', '', message).strip()
    if expr and any(c.isdigit() for c in expr) and any(c in expr for c in '+-*/'):
        try:
            return f'SensiaAi calculated: {expr} = {eval(expr)}'
        except Exception:
            pass
    if any(w in m for w in ['what time', 'time is it', 'الوقت', 'الساعة']):
        return 'It is ' + datetime.now().strftime('%H:%M on %Y-%m-%d') + '.'
    if any(w in m for w in ['hello', 'hi', 'مرحبا', 'سلام', 'هلا']):
        return 'Hello, and welcome to SensiaAi. What would you like to do today?'
    if any(w in m for w in ['who are you', 'your name', 'من انت']):
        return 'I am SensiaAi, part of Essentia Enterprise.'
    if any(w in m for w in ['plan', 'organize', 'خطط']):
        return 'SensiaAi plan: 1) most important task first, 2) two focused blocks, 3) small tasks together, 4) review tomorrow.'
    if any(w in m for w in ['business', 'startup', 'فكرة']):
        return 'SensiaAi idea: a small service that saves people time every week, starts with one clear customer, and grows by subscription.'
    if any(w in m for w in ['poem', 'شعر']):
        return 'In navy night a crimson light, SensiaAi wakes the mind to flight.'
    if any(w in m for w in ['thank', 'شكرا']):
        return 'You are welcome. SensiaAi is here whenever you need it.'
    if '?' in m or '؟' in m:
        return 'Good question. Start from the goal, break it into small steps, and test the first step today.'
    return f'I understand: "{message}". SensiaAi can help you plan it, write it, or break it into clear next steps.'

demo = gr.ChatInterface(
    fn=reply,
    title='SensiaAi',
    description='SensiaAi v1.0 — part of Essentia Enterprise. https://sensiaai.github.io/',
    examples=['Hello', 'Who are you?', 'Help me plan my day', 'Give me a business idea', 'What is 25 * 4 + 10?', 'What time is it?'],
)

if __name__ == '__main__':
    demo.launch(server_name='0.0.0.0', server_port=7860)
