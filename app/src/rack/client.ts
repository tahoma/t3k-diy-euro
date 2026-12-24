import { T3KClient } from '../tone3000-client';
import { T3K_API } from '../config';
import { credentialsKey, PUBLISHABLE_KEY } from './config';

// Keep simulator credentials separate from the pedal and filter model URLs
// before attaching authentication, including during cabinet preview.
class RackClient extends T3KClient {
  override fetchFile(modelUrl: string): Promise<Response> {
    const url = new URL(modelUrl, T3K_API);
    if (url.origin !== T3K_API && url.origin !== 'https://tone3000.com') {
      throw new Error('Expected a TONE3000 model link.');
    }
    return this.fetch(url.pathname + url.search);
  }
}

export const t3kClient = new RackClient(PUBLISHABLE_KEY, credentialsKey);
