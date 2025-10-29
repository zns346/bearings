// frontend/src/api/upload.js
export async function uploadFile(file, description) {
  const formData = new FormData();
  formData.append("file", file);
  formData.append("description", description);

  const response = await fetch("http://127.0.0.1:8000/api/upload", {
    method: "POST",
    body: formData,
  });

  if (!response.ok) {
    throw new Error("Upload failed");
  }
  return response.json();
}
