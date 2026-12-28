const BASE_URL = "http://127.0.0.1:8000";

export async function getSummary() {
  const response = await fetch(`${BASE_URL}/summary`);
  if (!response.ok) {
    throw new Error("Cant open summary");
  }
  return response.json();
}