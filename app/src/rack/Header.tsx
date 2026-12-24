import type { EmbeddedUser } from '../types';
import { Tone3000Logo } from '../components/Brand';
import { CrossOriginImage } from '../components/CrossOriginImage';

interface Props {
  user: EmbeddedUser | null;
}

export function Header({ user }: Props) {
  return (
    <header className="header">
      <div className="header-brand">
        <a href="https://www.tone3000.com/" target="_blank" rel="noopener noreferrer">
          <Tone3000Logo />
        </a>
        <span className="header-sub">VCV RACK</span>
      </div>
      {user && (
        <div className="header-right">
          {user.avatar_url && <CrossOriginImage src={user.avatar_url} alt="" className="avatar" />}
          <span className="muted">@{user.username}</span>
        </div>
      )}
    </header>
  );
}
