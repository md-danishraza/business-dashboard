import React from "react";
import {
  BarChart,
  Bar,
  XAxis,
  YAxis,
  CartesianGrid,
  Tooltip,
  ResponsiveContainer,
} from "recharts";
import { ShoppingBag } from "lucide-react";

const CustomTooltip = ({ active, payload, label }) => {
  if (active && payload && payload.length) {
    return (
      <div className="border-4 border-black bg-white p-4 shadow-[4px_4px_0px_0px_rgba(0,0,0,1)]">
        <p className="font-black text-sm">{label}</p>
        <p className="font-bold text-lg text-emerald-600">
          ₹{payload[0].value?.toLocaleString()}
        </p>
        <p className="text-xs font-bold text-gray-600">
          Orders: {payload[0].payload.number_of_orders}
        </p>
      </div>
    );
  }
  return null;
};

export default function CategoryChart({ data }) {
  return (
    <div className="border-4 border-black bg-white p-6 shadow-[8px_8px_0px_0px_rgba(0,0,0,1)]">
      <h3 className="font-black text-xl mb-4 flex items-center gap-2 uppercase tracking-tighter">
        <ShoppingBag size={20} className="text-emerald-600" />
        Revenue by Category
      </h3>
      <div className="h-[300px]">
        <ResponsiveContainer width="100%" height="100%">
          <BarChart
            data={data}
            layout="vertical"
            margin={{ left: 20 }}
            barSize={30}
          >
            <CartesianGrid
              strokeDasharray="4 4"
              horizontal={false}
              stroke="#E5E5E5"
            />
            <XAxis
              type="number"
              stroke="#000"
              fontSize={12}
              tickLine={false}
              axisLine={{ stroke: "#000", strokeWidth: 2 }}
              tickFormatter={(value) => `₹${value}`}
            />
            <YAxis
              dataKey="category"
              type="category"
              stroke="#000"
              fontSize={12}
              tickLine={false}
              axisLine={{ stroke: "#000", strokeWidth: 2 }}
              width={100}
            />
            <Tooltip content={<CustomTooltip />} cursor={{ fill: "#F3F4F6" }} />
            <Bar
              dataKey="total_revenue"
              fill="#10B981"
              radius={[0, 4, 4, 0]}
              stroke="#000"
              strokeWidth={2}
            />
          </BarChart>
        </ResponsiveContainer>
      </div>
    </div>
  );
}
