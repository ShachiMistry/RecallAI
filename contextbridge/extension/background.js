chrome.sidePanel
  .setPanelBehavior({ openPanelOnActionClick: true })
  .catch((error) => console.error(error));

chrome.runtime.onMessage.addListener((message, sender, sendResponse) => {
  if (message.type === "CHAT_MESSAGE") {
    console.log("Received chat message in background:", message.data);
    
    // For now, just forward it to the sidepanel if it's open, 
    // or let the content script send directly to backend.
    // In this MVP, the content script will send directly to the backend.
  }
});
