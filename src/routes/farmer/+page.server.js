// @ts-nocheck
export async function load({ fetch }) {
  const res = await fetch("http://localhost:8000/farmers");

  if (!res.ok) {
    return { farmers: [] };
  }

  const farmers = await res.json();

  return { farmers };
}
