import React from "react";
import { Loader } from "lucide-react";

export default function LoadingSpinner() {
  return (
    <div className="min-h-screen bg-[#FFF9F0] flex items-center justify-center">
      <div className="border-4 border-black bg-white p-8 shadow-[12px_12px_0px_0px_rgba(0,0,0,1)] text-center">
        <Loader
          className="animate-spin mx-auto mb-4"
          size={48}
          strokeWidth={3}
        />
        <h2 className="font-black text-2xl uppercase tracking-tighter mb-2">
          Loading Dashboard
        </h2>
        <p className="font-bold text-gray-600">Fetching your data...</p>
      </div>
    </div>
  );
}
