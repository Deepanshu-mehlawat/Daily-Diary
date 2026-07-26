import './globals.css';
import type { Metadata } from 'next';

export const metadata: Metadata = {
  title: 'My Diary',
  description: 'A personal diary with RAG-assisted insights',
};

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="en">
      <body>{children}</body>
    </html>
  );
}
