import requests
from core.utils import load_key

def azure_tts(text: str, save_path: str) -> None:
    """302.ai proxy Azure TTS"""
    API_KEY = load_key("azure_tts.api_key")
    voice = load_key("azure_tts.voice")

    url = "https://api.302.ai/cognitiveservices/v1"
    headers = {
        'Authorization': f'Bearer {API_KEY}',
        'X-Microsoft-OutputFormat': 'riff-16khz-16bit-mono-pcm',
        'Content-Type': 'application/ssml+xml'
    }

    payload = f"""<speak version='1.0' xml:lang='zh-CN'><voice name='{voice}'>{text}</voice></speak>"""
    response = requests.request("POST", url, headers=headers, data=payload)

    with open(save_path, 'wb') as f:
        f.write(response.content)
    print(f"Audio saved to {save_path}")

def azure_tts_microsoft(text: str, save_path: str) -> None:
    """Azure official Speech Service TTS"""
    API_KEY = load_key("azure_tts_microsoft.api_key")
    voice = load_key("azure_tts_microsoft.voice")
    region = load_key("azure_tts_microsoft.region")

    url = f"https://{region}.tts.speech.microsoft.com/cognitiveservices/v1"
    headers = {
        'Ocp-Apim-Subscription-Key': API_KEY,
        'X-Microsoft-OutputFormat': 'riff-16khz-16bit-mono-pcm',
        'Content-Type': 'application/ssml+xml'
    }

    payload = f"""<speak version='1.0' xml:lang='zh-CN'><voice name='{voice}'>{text}</voice></speak>"""
    response = requests.request("POST", url, headers=headers, data=payload)

    with open(save_path, 'wb') as f:
        f.write(response.content)
    print(f"Audio saved to {save_path}")

if __name__ == "__main__":
    azure_tts("Hi! Welcome to VideoLingo!", "test.wav")
