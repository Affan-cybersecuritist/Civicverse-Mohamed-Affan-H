const { contextBridge } = require('electron');

contextBridge.exposeInMainWorld('electronAPI', {
  // Expose any needed APIs here
  platform: process.platform,
  version: process.version
});
