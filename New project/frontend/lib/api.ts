export type Evidence = { code: string; title: string; explanation: string; severity: 'high' | 'medium' | 'low' | 'info'; confidence: string };
export type Assessment = { outcome: 'danger' | 'caution' | 'clear' | 'unavailable'; headline: string; summary: string; evidence: Evidence[]; next_steps: string[]; checks_performed: string[]; limitations: string[]; analyzed_type: string };
const API = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000';
async function request<T>(path: string, init: RequestInit): Promise<T> {
  const response = await fetch(`${API}${path}`, init);
  if (!response.ok) {
    const body = await response.json().catch(() => null);
    const detail = body?.detail;
    const message = typeof detail === 'string' ? detail : Array.isArray(detail) ? detail.map((item) => item.message).filter(Boolean).join(' ') : '';
    throw new Error(message || 'We could not complete that check. Please try again.');
  }
  return response.json();
}
export const checkUrl = (url: string) => request<Assessment>('/api/v1/analyze/url', { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ url }) });
export const checkMessage = (message: string) => request<Assessment>('/api/v1/analyze/message', { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify({ message }) });
export const checkImage = (file: File) => { const data = new FormData(); data.append('file', file); return request<Assessment>('/api/v1/analyze/screenshot', { method: 'POST', body: data }); };
