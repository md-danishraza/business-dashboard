import React from "react";
import {
  LineChart,
  Line,
  XAxis,
  YAxis,
  CartesianGrid,
  Tooltip,
  ResponsiveContainer,
} from "recharts";
import { Activity } from "lucide-react";

const CustomTooltip = ({ active, payload, label }) => {
  if (active && payload && payload.length) {
    return (
      <div className="border-4 border-black bg-white p-4 shadow-[4px_4px_0px_0px_rgba(0,0,0,1)]">
        <p className="font-black text-sm">{label}</p>
        <p className="font-bold text-lg text-indigo-600">
          ₹{payload[0].value?.toLocaleString()}
        </p>
      </div>
    );
  }
  return null;
};

export default function RevenueChart({ data }) {
  return (
    <div className="border-4 border-black bg-white p-6 shadow-[8px_8px_0px_0px_rgba(0,0,0,1)]">
      <h3 className="font-black text-xl mb-4 flex items-center gap-2 uppercase tracking-tighter">
        <Activity size={20} className="text-indigo-600" />
        Monthly Revenue Trend
      </h3>
      <div className="h-[300px]">
        <ResponsiveContainer width="100%" height="100%">
          <LineChart data={data}>
            <CartesianGrid
              strokeDasharray="4 4"
              stroke="#E5E5E5"
              horizontal={true}
              vertical={false}
            />
            <XAxis
              dataKey="order_year_month"
              stroke="#000"
              fontSize={12}
              tickLine={false}
              axisLine={{ stroke: "#000", strokeWidth: 2 }}
            />
            <YAxis
              stroke="#000"
              fontSize={12}
              tickLine={false}
              axisLine={{ stroke: "#000", strokeWidth: 2 }}
              tickFormatter={(value) => `₹${value}`}
            />
            <Tooltip
              content={<CustomTooltip />}
              cursor={{ stroke: "#000", strokeWidth: 2 }}
            />
            <Line
              type="monotone"
              dataKey="total_revenue"
              stroke="#4F46E5"
              strokeWidth={4}
              dot={{ r: 6, strokeWidth: 3, stroke: "#000", fill: "#4F46E5" }}
              activeDot={{ r: 8, strokeWidth: 3, stroke: "#000" }}
            />
          </LineChart>
        </ResponsiveContainer>
      </div>
    </div>
  );
}
