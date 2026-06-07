import subprocess

VOICE = "./piper/voices/en_US-amy-medium.onnx"

def speak(text):
    subprocess.run(
        f'echo "{text}" | piper --model {VOICE} --output_file speech.wav',
        shell=True
    )
    subprocess.run("aplay speech.wav", shell=True)
