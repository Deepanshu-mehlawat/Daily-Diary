'use client';

import { FormEvent, useEffect, useState } from 'react';

type DiaryEntry = {
  id: number;
  title: string;
  date: string;
  content: string;
};

const API_BASE = process.env.NEXT_PUBLIC_API_URL || 'http://127.0.0.1:8000';

export default function HomePage() {
  const [entries, setEntries] = useState<DiaryEntry[]>([]);
  const [title, setTitle] = useState('');
  const [date, setDate] = useState(new Date().toISOString().slice(0, 10));
  const [content, setContent] = useState('');
  const [message, setMessage] = useState('');
  const [reply, setReply] = useState('');
  const [loading, setLoading] = useState(false);

  const loadEntries = async () => {
    const response = await fetch(`${API_BASE}/diary/entries/`);
    const data = await response.json();
    setEntries(Array.isArray(data) ? data : []);
  };

  useEffect(() => {
    loadEntries();
  }, []);

  const handleSave = async (event: FormEvent) => {
    event.preventDefault();
    setLoading(true);
    const response = await fetch(`${API_BASE}/diary/entries/`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ title, date, content }),
    });

    if (response.ok) {
      setTitle('');
      setContent('');
      setDate(new Date().toISOString().slice(0, 10));
      await loadEntries();
    }
    setLoading(false);
  };

  const handleAsk = async (event: FormEvent) => {
    event.preventDefault();
    setLoading(true);
    const response = await fetch(`${API_BASE}/rag/chat/`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ message }),
    });

    const data = await response.json();
    setReply(data.answer || 'No reply yet.');
    setLoading(false);
  };

  return (
    <main style={{ maxWidth: 1120, margin: '0 auto', padding: '2rem 1.25rem 3rem', lineHeight: 1.6 }}>
      <section style={{ background: '#f6e8d8', border: '1px solid #caa882', borderRadius: '20px', padding: '2rem', boxShadow: '0 12px 35px rgba(93, 63, 40, 0.12)' }}>
        <h1 style={{ margin: '0 0 0.5rem', fontSize: '2rem', color: '#5b3b2a' }}>My Diary Companion</h1>
        <p style={{ margin: '0 0 1.5rem', color: '#7a5a41' }}>A warm, simple space to preserve your memories and ask Gemini about them with diary-only grounding.</p>

        <div style={{ display: 'grid', gap: '1.25rem', gridTemplateColumns: 'repeat(auto-fit, minmax(320px, 1fr))' }}>
          <form onSubmit={handleSave} style={{ background: '#fcf7f2', borderRadius: '16px', padding: '1rem', border: '1px solid #e8d3bc' }}>
            <h2 style={{ marginTop: 0, color: '#5b3b2a' }}>New diary entry</h2>
            <input value={title} onChange={(e) => setTitle(e.target.value)} placeholder="Title" style={{ display: 'block', width: '100%', marginBottom: '0.75rem', padding: '0.7rem', borderRadius: '10px', border: '1px solid #d8bea1', background: '#fffdf9' }} />
            <input type="date" value={date} onChange={(e) => setDate(e.target.value)} style={{ display: 'block', width: '100%', marginBottom: '0.75rem', padding: '0.7rem', borderRadius: '10px', border: '1px solid #d8bea1', background: '#fffdf9' }} />
            <textarea value={content} onChange={(e) => setContent(e.target.value)} placeholder="What happened today?" rows={5} style={{ display: 'block', width: '100%', marginBottom: '0.75rem', padding: '0.7rem', borderRadius: '10px', border: '1px solid #d8bea1', background: '#fffdf9' }} />
            <button type="submit" disabled={loading} style={{ padding: '0.7rem 1rem', borderRadius: '999px', border: 'none', background: '#8b5e3c', color: 'white', cursor: 'pointer' }}>
              {loading ? 'Saving…' : 'Save entry'}
            </button>
          </form>

          <form onSubmit={handleAsk} style={{ background: '#fcf7f2', borderRadius: '16px', padding: '1rem', border: '1px solid #e8d3bc' }}>
            <h2 style={{ marginTop: 0, color: '#5b3b2a' }}>Ask about your diary</h2>
            <input value={message} onChange={(e) => setMessage(e.target.value)} placeholder="What made me feel motivated?" style={{ display: 'block', width: '100%', marginBottom: '0.75rem', padding: '0.7rem', borderRadius: '10px', border: '1px solid #d8bea1', background: '#fffdf9' }} />
            <button type="submit" disabled={loading} style={{ padding: '0.7rem 1rem', borderRadius: '999px', border: 'none', background: '#8b5e3c', color: 'white', cursor: 'pointer' }}>
              {loading ? 'Thinking…' : 'Ask Gemini'}
            </button>
            {reply ? <p style={{ marginTop: '1rem', padding: '0.8rem', background: '#f2e2cf', borderRadius: '12px', color: '#5b3b2a' }}>{reply}</p> : null}
          </form>
        </div>
      </section>

      <section style={{ marginTop: '1.5rem', background: '#fcf7f2', borderRadius: '16px', padding: '1rem', border: '1px solid #e8d3bc' }}>
        <h2 style={{ marginTop: 0, color: '#5b3b2a' }}>Recent diary entries</h2>
        {entries.length === 0 ? <p style={{ color: '#7a5a41' }}>No entries yet. Add your first diary entry to begin.</p> : null}
        <ul style={{ paddingLeft: '1.1rem' }}>
          {entries.map((entry) => (
            <li key={entry.id} style={{ marginBottom: '0.9rem' }}>
              <strong>{entry.title}</strong> <span style={{ color: '#8b5e3c' }}>({entry.date})</span>
              <div style={{ marginTop: '0.2rem', color: '#6b4d39' }}>{entry.content}</div>
            </li>
          ))}
        </ul>
      </section>
    </main>
  );
}
