// Register this origin for the local programmer. Keep the client ID out of the bundle.
export const REDIRECT_URI = 'http://localhost:3001';
export const CLIENT_KEY = 'euT3K.rack.client';
export function isPublicClient(value: string) {
  return /^t3k_pub_[A-Za-z0-9_-]{6,240}$/.test(value) && value !== 't3k_pub_your_key_here';
}
const configured = localStorage.getItem(CLIENT_KEY) || '';
export const PUBLISHABLE_KEY = isPublicClient(configured) ? configured : '';
export const credentialsKey = 'euT3K.rack.oauth.' + PUBLISHABLE_KEY;
export const presetsKey = 'euT3K.rack.presets.' + PUBLISHABLE_KEY;
