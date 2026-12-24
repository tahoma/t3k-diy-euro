// On the local programmer a browser only addresses links discovered by the
// loopback service. Keep the native browser picker as an independent option.
export type RackLink = {
  id: string;
  name: string;
  location: string;
  slots: string[];
  match: boolean;
  revision: string;
  time: number;
};
export type LinkList = { links: RackLink[]; rejected: number };

async function post<T>(action: string, data: object): Promise<T> {
  const response = await fetch('/__rack/' + action, {
    method: 'POST',
    mode: 'same-origin',
    credentials: 'omit',
    redirect: 'error',
    headers: { 'Content-Type': 'application/json', 'X-euT3K': '1' },
    body: JSON.stringify(data),
    cache: 'no-store',
  });
  if (!response.headers.get('content-type')?.includes('application/json')) {
    throw new Error('Start the local Rack programmer to connect.');
  }
  const received = await response.json();
  if (!response.ok) throw new Error(received.error || 'The Rack link is unavailable.');
  return received;
}

export const listLinks = () => post<LinkList>('list', {});

export function linkedFile({ name, id, revision }: RackLink) {
  let initial = true;
  return {
    name,
    async getFile() {
      const info = await post<{ bank: string; revision: string }>('read', { id });
      if (initial && info.revision !== revision)
        throw new Error('The file changed. Review its contents and try again.');
      initial = false;
      const data = Uint8Array.from(atob(info.bank), (c) => c.charCodeAt(0));
      return new File([data], name);
    },
    async createWritable() {
      let bank = '';
      return {
        async write(data: Uint8Array) {
          let text = '';
          for (let i = 0; i < data.length; i += 8192) {
            text += String.fromCharCode(...data.subarray(i, i + 8192));
          }
          bank = btoa(text);
        },
        async close() {
          const result = await post<{ verified: boolean }>('write', { id, revision, bank });
          if (!result.verified) throw new Error('Check the Rack link before trying again.');
        },
        async abort() {
          bank = '';
        },
      };
    },
  };
}
