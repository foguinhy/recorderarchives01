const { app, BrowserWindow } = require('electron');
const path = require('path');

function createWindow() {
  // Cria a janela do software TechRecording
  const win = new BrowserWindow({
    width: 1200,
    height: 800,
    webPreferences: {
      nodeIntegration: true, // Permite usar funções do Node no seu HTML
      contextIsolation: false
    },
    // Remove a barra de tarefas padrão para um visual mais limpo
    autoHideMenuBar: true 
  });

  // Carrega o seu arquivo visual (o index.html que criamos)
  win.loadFile('index.html');
}

// Quando o Node inicializar o Electron, ele chama a função acima
app.whenReady().then(createWindow);

// Fecha o programa totalmente ao sair (importante em Sistemas de Informação)
app.on('window-all-closed', () => {
  if (process.platform !== 'darwin') {
    app.quit();
  }
});