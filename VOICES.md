# Give each character a voice

Open the editor folder in your coding assistant. Finish **Prepare set-up** first. You can use an existing recording, the ElevenLabs plugin, or a free local voice. Voice setup is optional.

## ElevenLabs plugin · recommended

1. In Codex or Claude Code, send this once.

   > Help me set up the official ElevenLabs plugin. Check whether it’s already connected. Walk me through sign-in and show me my available voices. Don’t generate anything yet.

2. Review the [official installation steps](https://github.com/elevenlabs/plugin/blob/main/INSTALL.md), approve the connection in your browser, then start a new chat in the same folder if needed. Keep passwords and API keys out of chat.
3. Choose a voice for each speaker. Use a name that identifies the same character across episodes. For example, try this with your own script and a voice available in your account.

   > Read Dot’s lines from the approved script in my inbox. Use the ElevenLabs voice I picked for Dot and remember it as the default. Show me which lines will be sent and wait for approval before generating the audio.

4. Once you approve, a compatible assistant can send just those lines to ElevenLabs and save the audio in your media inbox. Ask it to place the result on the voice track. You don’t have to paste the script into a second app. ElevenLabs processes the selected text online and may use credits. If the assistant can’t save audio directly, download the audio to your inbox and tell it the filename.

[ElevenLabs setup and supported assistants](https://elevenlabs.io/docs/eleven-api/resources/agent-tooling)

## Free local option · Kokoro ONNX

[Get Kokoro ONNX and the model files](https://github.com/thewh1teagle/kokoro-onnx#setup)

Ask your assistant to follow the setup at that link. This option uses a separate local folder. No ElevenLabs account is needed.

> Set up Kokoro ONNX locally in a separate folder. Show me what you need to download first. Use a built-in voice for a short English test. Save the WAV in my media inbox and let me listen before choosing a default.

For manual setup, follow these steps in that separate folder.

1. Use Python 3.12 with a virtual environment. Activate it, then run `python -m pip install kokoro-onnx soundfile`.
2. Open **Instructions** under **Setup** at the link above. Put `kokoro-v1.0.onnx`, `voices-v1.0.bin` and the upstream `examples/save.py` in the same working folder.
3. Run `python save.py` there and listen to `audio.wav`. Copy the test WAV into the media inbox under a fresh name. The sample uses `af_sarah` for English. Check language support and pronunciation before choosing a voice.
4. Tell your assistant which voice to remember. Keep the model files outside FreeEditor. Speech synthesis runs locally after setup. Your chat assistant may still use an online service.

## Keep or change a voice

| Say this in chat | What happens |
| --- | --- |
| “Remember Kokoro af_sarah for Dot.” | Saves the selected voice for Dot in this media folder. |
| “Use Dot’s usual voice for the next episode.” | Looks up the saved choice before generating new lines. |
| “Try another voice for this line only.” | Leaves Dot’s default alone. |
| “Change Dot’s default to the new voice I just chose.” | Updates the saved choice for future lines. Existing audio stays intact. |

The editor remembers the provider and voice ID. If that voice becomes unavailable, the assistant should ask you to pick another. Use distinct character names for unrelated series. Use a stock voice or one you have permission to use.

### Local controls

Your assistant can run these commands. The examples use the fictional character Dot.

```sh
node voices.mjs get dot
node voices.mjs set dot --provider kokoro --voice af_sarah
node voices.mjs set dot --provider kokoro --voice am_michael --replace
```

For ElevenLabs, use `--provider elevenlabs --voice VOICE_ID` with the actual voice ID. Use lowercase character keys such as `pencil-park-dot`. Preferences live under `profiles/voices` in your own media folder. These commands only manage defaults. A separate voice provider creates the audio. A saved preference never authorizes a paid request.

[Editing options](INFORMATION.md) · [Return to setup](README.md)
