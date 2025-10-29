import React, { useState } from "react";
import * as XLSX from "xlsx";
import { saveAs } from "file-saver";

// Mapping of Bearing Types → Subtypes
const bearingSubtypes = {
  "Deep Groove Ball Bearing": [
    "6000 Series", "6200 Series", "6300 Series", "6400 Series", 
    "6700 Series", "6800 Series", "Double Row", "Inch Dimension", 
    "One Way Bearing", "Flange Bearings", "8800 Series", "Miniature Bearings", 
    "R Series", "B Series"
  ],

  "Angular Contact Ball Bearings": [
    // 7000 AC Series (α=25°)
    "7001AC", "7002AC", "7003AC", "7004AC", "7005AC", "7006AC", 
    "7007AC", "7008AC", "7009AC", "7010AC", "7011AC", "7012AC", 
    "7013AC", "7014AC", "7015AC", "7016AC", "7017AC", "7018AC", 
    "7019AC", "7020AC", "7021AC",

    // 7000 B Series (α=40°)
    "7202B", "7203B", "7203BTN", "7204B", "7204BTN", "7205B", "7205BTN", 
    "7206B", "7206BTN", "7207B", "7207BTN", "7207BM", "7208B", "7208BTN", 
    "7209B", "7209BTN", "7209BM", "7210B", "7210BTN", "7210BM",

    // 7000 C Series (α=15°)
    "7200C", "7201C", "7202C", "7203C", "7204C", "7205C", "7206C", 
    "7207C", "7208C", "7209C", "7210C", "7211C", "7212C", "7213C", 
    "7214C",

    // 7200/7300 BEP Series
    "7200BEP", "7201BEP", "7202BEP", "7203BEP", "7204BEP", "7205BEP", 
    "7206BEP", "7207BEP", "7200BECBP", "7201BECBP", "7202BECBP", "7203BECBP", 
    "7204BECBP", "7205BECBP", "7206BECBP", "7207BECBP",

    // 7400D Series
    "7403-D", "7404-D", "7405-D", "7406-D", "7407-D", "7408-D", "7409-D", 
    "7410-D", "7411-D", "7412-D", "7413-D", "7414-D", "7415-D", "7416-D",

    // Tandem Paired Double Angular Contact
    "71900", "71901", "71902", "71903", "71904", "71905", "71906", "71907"
  ],

  "Self Aligning Ball Bearing": [
    "1200 Series", "1300 Series", "2200 Series", "2300 Series", "2400 Series",
    "2200K+Hxxx Series", "1200/1300K+Hxxx Series"
  ],

  "Tapered Roller Bearings": [
    "3200 Series", "3300 Series", "5300E Series", "QJ Series", 
    "Single Row", "Double Row", "Four Row", "Imperial Single Row", 
    "Imperial Double Row", "Imperial Four Column"
  ],

  "Thrust Ball Bearings": [
    "5100 Series", "52000 Series", "53000 Series", "53000U Series", "54000 Series"
  ],

  "Thrust Cylindrical Roller Bearings": [
    "8000 Series", "MBYL AXK", "A5000 Series"
  ],

  "Thrust Spherical Roller Bearings": [
    "23000 B / BM Series", "240XXCA Series", "222XXCA Series"
  ],

  "Needle Roller Bearings": [
    "RNA, NK Type", "NA, NKI Type", "Drawn Cup HK, BK Type", 
    "F Series", "CF Series", "CRY Series", "Track Roller NUTR", "KR Series", "IR Series"
  ],

  "Spherical Roller Bearings": [
    "222X Series", "213XX Series", "222 Series", "BS2-2000-2RS/VT143", 
    "222XX CCK W33+HXXX", "213XX CCK W33+H3XX"
  ],

  "Insert Ball Bearings": [
    "UC Series", "UCX Series", "UCFL Series", "UCFX Series"
  ],
"Flanged Bearings": [
    "UCF Series", "UCFL Series", "UCX Series", "UCFX Series"
  ],
"One Way Bearings": [
    "Friction Clutch", "Sprag Type", "Roller One-Way", "Needle Clutch", "Overrunning Clutch"
  ],
"Crossed Roller Bearings": [
    "RA Series", "RB Series", "RE Series", "RU Series", "SX Series", 
    "CRBH Series", "XSU Series", "CRB/CRBC", "XR/JR Series", "CRBF Series"
  ],
"Four Point Contact Ball Bearings": [
    "QJ Series", "AC/BA Series"
  ]
};


export default function BearingForm() {
  const [formData, setFormData] = useState({
    category: "",
    type: "",
    subtype: "",
    bearingNumber: "",
    seal: "",
    suffix: "",
    make: "",
    customMake: "",
  });

  const [generatedSpecs, setGeneratedSpecs] = useState([]);

  // Handle input changes
  const handleChange = (e) => {
    const { name, value } = e.target;

    // Reset subtype if type changes
    if (name === "type") {
      setFormData({ ...formData, type: value, subtype: "" });
    } else {
      setFormData({ ...formData, [name]: value });
    }
  };

  // Reset form
  const handleReset = () => {
    setFormData({
      category: "",
      type: "",
      subtype: "",
      bearingNumber: "",
      seal: "",
      suffix: "",
      make: "",
      customMake: "",
    });
  };

  // Generate Specification
  const handleGenerate = () => {
    const { category, type, subtype, bearingNumber, seal, suffix, make, customMake } = formData;

    // Simple validation
    if (!category || !type || !subtype || !bearingNumber || !seal || !make) {
      alert("Please fill all required fields!");
      return;
    }

    const fullMake = make === "Custom OEM / Local Brand" ? customMake : make;

    const specRow = {
      Category: category.toUpperCase(),
      Type: type.toUpperCase(),
      Subtype: subtype.toUpperCase(),
      BearingNumber: bearingNumber.toUpperCase(),
      Seal: seal.toUpperCase(),
      Suffix: suffix.toUpperCase(),
      Make: fullMake.toUpperCase(),
      Application: "", // optional
      Date: new Date().toLocaleString(),
      GeneratedBy: "User",
    };

    setGeneratedSpecs([...generatedSpecs, specRow]);
    alert("Specification Generated!");
  };

  // Download Excel / CSV
  const handleDownload = (format) => {
    if (generatedSpecs.length === 0) {
      alert("No specifications to download!");
      return;
    }

    const worksheet = XLSX.utils.json_to_sheet(generatedSpecs);
    const workbook = XLSX.utils.book_new();
    XLSX.utils.book_append_sheet(workbook, worksheet, "Bearings");

    const filename = `Bearing_Specifications_${new Date().toISOString().slice(0,16).replace("T","_")}.${format}`;
    if (format === "xlsx") {
      XLSX.writeFile(workbook, filename);
    } else if (format === "csv") {
      const csvData = XLSX.utils.sheet_to_csv(worksheet);
      const blob = new Blob([csvData], { type: "text/csv;charset=utf-8;" });
      saveAs(blob, filename);
    }
  };

  return (
    <div className="max-w-3xl mx-auto mt-10 p-6 bg-white rounded-lg shadow">
      <h2 className="text-gray-700 font-semibold mb-4 text-xl">Bearing & Accessories Specification</h2>

      {/* Bearing Category */}
      <div className="mb-4">
        <label className="block text-sm text-gray-600 mb-1">Bearing Category:</label>
        <select
          name="category"
          value={formData.category}
          onChange={handleChange}
          className="w-full border-gray-300 rounded px-3 py-2 text-sm focus:ring-blue-500 focus:border-blue-500"
        >
          <option value="" disabled>Select Bearing Category</option>
          <option>Bearing</option>
          <option>Bearing Unit (Housing)</option>
          <option>Bearing Accessory</option>
        </select>
      </div>

      {/* Bearing Type */}
      <div className="mb-4">
        <label className="block text-sm text-gray-600 mb-1">Bearing Type:</label>
        <select
          name="type"
          value={formData.type}
          onChange={handleChange}
          className="w-full border-gray-300 rounded px-3 py-2 text-sm focus:ring-blue-500 focus:border-blue-500"
        >
          <option value="" disabled>Select Bearing Type</option>
          {Object.keys(bearingSubtypes).map((type) => (
            <option key={type} value={type}>{type}</option>
          ))}
        </select>
      </div>

      {/* Subtype */}
      <div className="mb-4">
        <label className="block text-sm text-gray-600 mb-1">Subtype / Series:</label>
        <select
          name="subtype"
          value={formData.subtype}
          onChange={handleChange}
          disabled={!formData.type}
          className="w-full border-gray-300 rounded px-3 py-2 text-sm focus:ring-blue-500 focus:border-blue-500"
        >
          <option value="" disabled>Select Subtype / Series</option>
          {formData.type &&
            bearingSubtypes[formData.type].map((sub) => (
              <option key={sub} value={sub}>{sub}</option>
            ))}
        </select>
      </div>

      {/* Bearing Number */}
      <div className="mb-4">
        <label className="block text-sm text-gray-600 mb-1">Bearing Number / Code:</label>
        <input
          type="text"
          name="bearingNumber"
          value={formData.bearingNumber}
          onChange={handleChange}
          placeholder="Enter Bearing Number / Code (e.g., 6204ZZ)"
          className="w-full border-gray-300 rounded px-3 py-2 text-sm focus:ring-blue-500 focus:border-blue-500"
        />
      </div>

      {/* Seal / Shield */}
      <div className="mb-4">
        <label className="block text-sm text-gray-600 mb-1">Seals / Shields:</label>
        <select
          name="seal"
          value={formData.seal}
          onChange={handleChange}
          className="w-full border-gray-300 rounded px-3 py-2 text-sm focus:ring-blue-500 focus:border-blue-500"
        >
          <option value="" disabled>Select Seal / Shield Type</option>
          <option>Open (No Seal)</option>
          <option>Z - Metal Shield (Single Side)</option>
          <option>ZZ - Metal Shield (Double Side)</option>
          <option>RS - Rubber Seal (Single Side)</option>
          <option>2RS - Rubber Seal (Double Side)</option>
          <option>DDU - Contact Seal (Double Side)</option>
          <option>VV - Non-Contact Seal</option>
        </select>
      </div>

      {/* Other Suffix */}
      <div className="mb-4">
        <label className="block text-sm text-gray-600 mb-1">Other Suffixes:</label>
        <select
          name="suffix"
          value={formData.suffix}
          onChange={handleChange}
          className="w-full border-gray-300 rounded px-3 py-2 text-sm focus:ring-blue-500 focus:border-blue-500"
        >
          <option value="" disabled>Select Other Suffix</option>
          <option>C2 - Reduced Clearance</option>
          <option>C3 - Increased Clearance</option>
          <option>C4 - High Clearance</option>
          <option>P5 - Precision Class</option>
          <option>P6 - High Accuracy</option>
          <option>TN9 - Polyamide Cage</option>
          <option>MA - Brass Cage</option>
          <option>NR - Snap Ring Groove</option>
          <option>V - High Temperature</option>
          <option>ST - Stainless Steel</option>
        </select>
      </div>

      {/* Make / Application */}
      <div className="mb-4">
        <label className="block text-sm text-gray-600 mb-1">Make / Application:</label>
        <select
          name="make"
          value={formData.make}
          onChange={handleChange}
          className="w-full border-gray-300 rounded px-3 py-2 text-sm focus:ring-blue-500 focus:border-blue-500"
        >
          <option value="" disabled>Select Make / Application</option>
          <option>SKF</option>
          <option>NSK</option>
          <option>NTN</option>
          <option>FAG</option>
          <option>KOYO</option>
          <option>NACHI</option>
          <option>Timken</option>
          <option>IKO</option>
          <option>Custom OEM / Local Brand</option>
        </select>
        {formData.make === "Custom OEM / Local Brand" && (
          <input
            type="text"
            name="customMake"
            value={formData.customMake}
            onChange={handleChange}
            placeholder="Enter Custom Manufacturer / Application"
            className="w-full border-gray-300 rounded px-3 py-2 text-sm mt-2 focus:ring-blue-500 focus:border-blue-500"
          />
        )}
      </div>

      {/* Buttons */}
      <div className="flex gap-2 mb-6">
        <button onClick={handleGenerate} className="bg-blue-600 hover:bg-blue-500 text-white px-4 py-2 rounded-md">Generate</button>
        <button onClick={handleReset} className="bg-red-500 hover:bg-red-400 text-white px-4 py-2 rounded-md">Reset</button>
        <button onClick={() => handleDownload("xlsx")} className="bg-green-600 hover:bg-green-500 text-white px-4 py-2 rounded-md">Download Excel</button>
        <button onClick={() => handleDownload("csv")} className="bg-amber-500 hover:bg-amber-400 text-white px-4 py-2 rounded-md">Download CSV</button>
      </div>

      {/* Live Table Preview */}
      {generatedSpecs.length > 0 && (
        <div className="overflow-x-auto">
          <table className="w-full border-collapse text-sm">
            <thead className="bg-blue-800 text-white">
              <tr>
                {Object.keys(generatedSpecs[0]).map((key) => (
                  <th key={key} className="border px-2 py-1">{key}</th>
                ))}
              </tr>
            </thead>
            <tbody>
              {generatedSpecs.map((row, i) => (
                <tr key={i} className={i % 2 === 0 ? "bg-gray-50" : ""}>
                  {Object.values(row).map((val, idx) => (
                    <td key={idx} className="border px-2 py-1">{val}</td>
                  ))}
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      )}
    </div>
  );
}
