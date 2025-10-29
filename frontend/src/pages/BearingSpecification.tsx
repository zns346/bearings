import React, { useState } from "react";
import {
  Search,
  Bell,
  Settings,
  User,
  Database,
  FileText,
  BarChart3,
  Download,
  Home,
} from "lucide-react";

const BearingSpecification: React.FC = () => {
  const [bearingType, setBearingType] = useState("Deep Groove Ball Bearing");
  const [bearingSubType, setBearingSubType] = useState("6200 Series");
  const [bearingNumber, setBearingNumber] = useState("");
  const [seals, setSeals] = useState("");
  const [suffix, setSuffix] = useState("C3");
  const [make, setMake] = useState("");
  const [description, setDescription] = useState("");

  const handleGenerate = () => {
    setDescription(
      `${bearingType} - ${bearingSubType} (${bearingNumber}) ${seals} ${suffix} ${make}`
    );
  };

  const handleDownload = () => {
    alert("CSV/Excel download limit: 40x40 entries");
  };

  return (
    <div className="flex min-h-screen bg-gradient-to-br from-charcoal via-slate-800 to-slate-900 text-gray-100 font-inter overflow-hidden">
      {/* Sidebar */}
      <aside className="hidden md:flex flex-col w-64 p-4 border-r border-white/10 bg-white/5 backdrop-blur-lg">
        <h1 className="text-2xl font-bold mb-8 flex items-center gap-2">
          <Database size={22} className="text-accent" />
          <span>BearDB</span>
        </h1>
        <nav className="flex flex-col gap-3 text-sm">
          <button className="flex items-center gap-3 p-2 rounded-lg hover:bg-accent/20 transition-all">
            <Home size={18} />
            Dashboard
          </button>
          <button className="flex items-center gap-3 p-2 rounded-lg hover:bg-accent/20 transition-all">
            <FileText size={18} />
            Specification
          </button>
          <button className="flex items-center gap-3 p-2 rounded-lg hover:bg-accent/20 transition-all">
            <BarChart3 size={18} />
            Reports
          </button>
          <button className="flex items-center gap-3 p-2 rounded-lg hover:bg-accent/20 transition-all mt-auto">
            <Settings size={18} />
            Settings
          </button>
        </nav>
      </aside>

      {/* Main content */}
      <div className="flex-1 flex flex-col overflow-y-auto">
        {/* Topbar */}
        <header className="flex items-center justify-between p-4 border-b border-white/10 bg-white/5 backdrop-blur-lg sticky top-0 z-10">
          <div className="flex items-center gap-2 w-full max-w-md bg-white/10 rounded-lg px-3 py-1">
            <Search size={18} />
            <input
              type="text"
              placeholder="Search bearings..."
              className="bg-transparent w-full text-sm focus:outline-none placeholder-gray-400"
            />
          </div>
          <div className="flex items-center gap-4">
            <Bell className="hover:text-accent cursor-pointer transition" />
            <div className="w-3 h-3 rounded-full bg-green-500 animate-pulse" />
            <User className="hover:text-accent cursor-pointer transition" />
          </div>
        </header>

        {/* Workspace */}
        <main className="flex-1 p-6 md:p-10 grid grid-cols-12 gap-6">
          {/* Form Card */}
          <section className="col-span-12 lg:col-span-8 glass p-6 rounded-xl shadow-[0_8px_24px_rgba(0,0,0,0.2)] transition hover:shadow-[0_12px_36px_rgba(0,0,0,0.25)]">
            <h2 className="text-xl font-semibold mb-4 text-accent">
              Bearing & Accessories Specification
            </h2>
            <div className="grid grid-cols-1 md:grid-cols-2 gap-4 text-sm">
              <div>
                <label className="block mb-1 text-gray-300">Bearing Type</label>
                <input
                  value={bearingType}
                  onChange={(e) => setBearingType(e.target.value)}
                  className="w-full p-2 rounded-md bg-white/10 border border-white/20 focus:ring-2 focus:ring-accent outline-none"
                />
              </div>
              <div>
                <label className="block mb-1 text-gray-300">
                  Bearing Sub-Type
                </label>
                <input
                  value={bearingSubType}
                  onChange={(e) => setBearingSubType(e.target.value)}
                  className="w-full p-2 rounded-md bg-white/10 border border-white/20 focus:ring-2 focus:ring-accent outline-none"
                />
              </div>
              <div>
                <label className="block mb-1 text-gray-300">
                  Bearing Number / Code
                </label>
                <input
                  value={bearingNumber}
                  onChange={(e) => setBearingNumber(e.target.value)}
                  className="w-full p-2 rounded-md bg-white/10 border border-white/20 focus:ring-2 focus:ring-accent outline-none"
                />
              </div>
              <div>
                <label className="block mb-1 text-gray-300">Seals/Shields</label>
                <input
                  value={seals}
                  onChange={(e) => setSeals(e.target.value)}
                  className="w-full p-2 rounded-md bg-white/10 border border-white/20 focus:ring-2 focus:ring-accent outline-none"
                />
              </div>
              <div>
                <label className="block mb-1 text-gray-300">Other Suffixes</label>
                <input
                  value={suffix}
                  onChange={(e) => setSuffix(e.target.value)}
                  className="w-full p-2 rounded-md bg-white/10 border border-white/20 focus:ring-2 focus:ring-accent outline-none"
                />
              </div>
              <div>
                <label className="block mb-1 text-gray-300">
                  Make / Application (Optional)
                </label>
                <input
                  value={make}
                  onChange={(e) => setMake(e.target.value)}
                  className="w-full p-2 rounded-md bg-white/10 border border-white/20 focus:ring-2 focus:ring-accent outline-none"
                />
              </div>
            </div>

            <div className="flex gap-3 mt-6">
              <button
                onClick={handleGenerate}
                className="px-4 py-2 bg-accent text-white font-semibold rounded-lg shadow-inner hover:brightness-110 transition"
              >
                Generate
              </button>
              <button
                onClick={handleDownload}
                className="px-4 py-2 border border-accent text-accent rounded-lg hover:bg-accent/20 transition"
              >
                <Download size={16} className="inline mr-1" />
                Export CSV
              </button>
            </div>
          </section>

          {/* Description Card */}
          <section className="col-span-12 lg:col-span-4 glass p-6 rounded-xl shadow-[0_8px_24px_rgba(0,0,0,0.2)] overflow-auto max-h-[500px]">
            <h3 className="text-lg font-semibold mb-2 text-accent">
              Generated Specification
            </h3>
            <textarea
              readOnly
              value={description}
              className="w-full h-48 p-2 rounded-md bg-white/10 border border-white/20 font-mono text-sm"
            />
            <p className="text-xs text-gray-400 mt-2">
              * Limiting export to 40×40 dataset per file
            </p>
          </section>
        </main>
      </div>
    </div>
  );
};

export default BearingSpecification;
