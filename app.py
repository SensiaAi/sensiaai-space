import os
import gradio as gr

def reply(message, history):
    m = message.lower()
    if any(w in m for w in ['hello', 'hi', 'مرحبا', 'سلام']):
        return 'Hello, and welcome to SensiaAi. What would you like to do today?'
    if any(w in m for w in ['who are you', 'your name', 'من انت']):
        return 'I am SensiaAi, part of Essentia Enterprise.'
    if any(w in m for w in ['plan', 'organize', 'خطط']):
        return 'SensiaAi plan: 1) most important task first, 2) two focused blocks, 3) small tasks together, 4) review tomorrow. Tell me your tasks and I will order them.'
    if any(w in m for w in ['business', 'startup', 'فكرة']):
        return 'SensiaAi idea: a small service that saves people time every week, starts with one clear customer, and grows by subscription.'
    if any(w in m for w in ['thank', 'شكرا']):
        return 'You are welcome. SensiaAi is here whenever you need it.'
    if '?' in m or '؟' in m:
        return 'Good question. Start from the goal, break it into small steps, and test the first step today. Tell SensiaAi more and I will go deeper.'
    return f'I understand: "{message}". SensiaAi can help you plan it, write it, or break it into clear next steps.'

demo = gr.ChatInterface(
    fn=reply,
    title='SensiaAi',
    description='SensiaAi v1.0 — part of Essentia Enterprise. https://sensiaai.github.io/',
    examples=['Hello', 'Who are you?', 'Help me plan my day', 'Give me a business idea'],
)

if __name__ == '__main__':
    demo.launch()
