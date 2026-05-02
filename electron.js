async function iniciarGravacao() {
    const stream = await navigator.mediaDevices.getDisplayMedia({
        video: { mediaSource: "screen" },
        audio: true
    });
    const recorder = new MediaRecorder(stream);
    recorder.start();
    // O navegador cuida de capturar tela e áudio nativamente
}