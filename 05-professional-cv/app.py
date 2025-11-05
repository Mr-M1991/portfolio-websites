import chainlit as cl
import asyncio


@cl.on_chat_start
async def start():
    """Called when a new chat session starts"""
    await cl.Message(
        content="👋 Hej! Velkommen til denne Chainlit demo! Jeg er klar til at hjælpe dig. Prøv at spørge mig om noget!"
    ).send()


@cl.on_message
async def main(message: cl.Message):
    """Called every time a user sends a message"""
    user_message = message.content.lower()
    
    # Simple response logic for demonstration
    if "hej" in user_message or "hallo" in user_message:
        response = "Hej! Dejligt at møde dig! 😊"
    elif "hvordan" in user_message and "har" in user_message:
        response = "Tak for spørgsmålet! Jeg har det godt. Hvordan har du det?"
    elif "navn" in user_message:
        response = "Jeg er en Chainlit chatbot demo. Hvad hedder du?"
    elif "vejr" in user_message:
        response = "Jeg kan ikke tjekke vejret lige nu, men jeg håber det er godt vejr hvor du er! ☀️"
    elif "hjælp" in user_message:
        response = """
        Jeg kan hjælpe dig med forskellige ting! Prøv at spørge om:
        - Mit navn
        - Vejret
        - Hvordan jeg har det
        - Eller bare sig hej! 👋
        """
    elif "farvel" in user_message or "bye" in user_message:
        response = "Farvel! Det var dejligt at snakke med dig! 👋"
    else:
        # Echo the message with some processing
        response = f"Du skrev: '{message.content}'\n\nDet er interessant! Kan du fortælle mig mere?"
    
    # Simulate some "thinking" time
    async with cl.Step(name="Tænker...") as step:
        await asyncio.sleep(1)  # Simulate processing time
        step.output = "Færdig med at tænke!"
    
    # Send the response
    await cl.Message(content=response).send()


@cl.on_stop
async def on_stop():
    """Called when the chat session ends"""
    print("Chat session ended")


if __name__ == "__main__":
    # This won't be used when running with chainlit run
    print("Start appen med: chainlit run app.py")