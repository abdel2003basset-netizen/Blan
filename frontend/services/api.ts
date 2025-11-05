const API_URL = process.env.EXPO_PUBLIC_API_URL || 'http://localhost:8000/api';

export async function fetchArtisans(): Promise<any> {
  // Placeholder API call to backend GET /api/artisans
  const res = await fetch(`${API_URL}/artisans`);
  if (!res.ok) {
    throw new Error('Failed to fetch artisans');
  }
  return res.json();
}
