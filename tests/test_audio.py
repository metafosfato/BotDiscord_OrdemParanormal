import asyncio
from unittest.mock import patch
from src.adapters.audio.edge_tts_adapter import EdgeTTSAdapter

def test_sintetizar_voz_edge_tts():
    adapter = EdgeTTSAdapter()
    texto = "Mensagem de teste."

    async def stream_de_teste():
        yield {"type": "WordBoundary", "text": texto}
        yield {"type": "audio", "data": b"fixture-1"}
        yield {"type": "audio", "data": b"fixture-2"}

    with patch("edge_tts.Communicate") as communicate:
        communicate.return_value.stream.side_effect = stream_de_teste
        audio_bytes = asyncio.run(adapter.sintetizar_voz(texto))

    communicate.assert_called_once_with(texto, adapter.voice)
    assert audio_bytes == b"fixture-1fixture-2"
