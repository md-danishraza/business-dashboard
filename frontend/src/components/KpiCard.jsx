import React from "react";
import { TrendingUp, TrendingDown } from "lucide-react";

const colorSchemes = {
  yellow:
    "border-yellow-400 bg-yellow-200 shadow-[6px_6px_0px_0px_rgba(0,0,0,1)]",
  pink: "border-pink-400 bg-pink-200 shadow-[6px_6px_0px_0px_rgba(0,0,0,1)]",
  blue: "border-blue-400 bg-blue-200 shadow-[6px_6px_0px_0px_rgba(0,0,0,1)]",
  green: "border-green-400 bg-green-200 shadow-[6px_6px_0px_0px_rgba(0,0,0,1)]",
};

export default function KpiCard({
  title,
  value,
  subtitle,
  trend,
  color = "yellow",
}) {
  return (
    <div
      className={`border-4 border-black p-6 ${colorSchemes[color]} transition-transform hover:-translate-y-1 hover:shadow-[8px_8px_0px_0px_rgba(0,0,0,1)]`}
    >
      <div className="flex justify-between items-start mb-4">
        <h3 className="font-black uppercase text-sm tracking-tighter">
          {title}
        </h3>
        {trend && (
          <div className="flex items-center gap-1">
            {trend > 0 ? (
              <TrendingUp size={16} className="text-green-700" />
            ) : (
              <TrendingDown size={16} className="text-red-700" />
            )}
            <span className="font-black text-xs">{Math.abs(trend)}%</span>
          </div>
        )}
      </div>
      <div className="text-3xl font-black mb-2 tracking-tighter">{value}</div>
      <div className="text-sm font-bold text-gray-700">{subtitle}</div>
    </div>
  );
}
