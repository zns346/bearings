import React from "react";

export default function SearchForm() {
  return (
    <div className="mb-6">
      <label className="block text-gray-700 text-sm mb-1">Search Bearing:</label>
      <input
        type="text"
        placeholder="Enter bearing code..."
        className="w-full border border-gray-300 rounded-md px-3 py-2 focus:ring-2 focus:ring-blue-400 focus:border-blue-400"
      />
    </div>
  );
}
