import React, { useState, useEffect } from "react";

import KpiCard from "./components/KpiCard";
import RevenueChart from "./components/RevenueChart";
import CategoryChart from "./components/CategoryChart";
import CustomersTable from "./components/CustomersTable";
import LoadingSpinner from "./components/LoadingSpinner";
import ErrorAlert from "./components/ErrorAlert";

const API_BASE = import.meta.env.VITE_API_BASE || "http://localhost:8000/api";

export default function App() {
  const [data, setData] = useState({
    revenue: [],
    topCustomers: [],
    categories: [],
    regions: [],
  });
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);

  useEffect(() => {
    const fetchData = async () => {
      try {
        const [revRes, custRes, catRes, regRes] = await Promise.all([
          fetch(`${API_BASE}/revenue`),
          fetch(`${API_BASE}/top-customers`),
          fetch(`${API_BASE}/categories`),
          fetch(`${API_BASE}/regions`),
        ]);

        if (!revRes.ok) throw new Error("API not reachable");

        setData({
          revenue: await revRes.json(),
          topCustomers: await custRes.json(),
          categories: await catRes.json(),
          regions: await regRes.json(),
        });
        setError(null);
      } catch (err) {
        console.warn("Backend not reachable, loading mock fallback data...");
        setError("Failed to connect to API. Showing sample data.");
        setData({
          revenue: [
            { order_year_month: "2023-06", total_revenue: 1200 },
            { order_year_month: "2023-10", total_revenue: 150 },
            { order_year_month: "2023-12", total_revenue: 25 },
          ],
          topCustomers: [
            {
              customer_id: 1,
              name: "Alice",
              region: "North",
              total_spend: 1225.0,
              churned: false,
            },
            {
              customer_id: 3,
              name: "Charlie",
              region: "Unknown",
              total_spend: 150.0,
              churned: false,
            },
          ],
          categories: [
            {
              category: "Electronics",
              total_revenue: 1200,
              number_of_orders: 2,
            },
            { category: "Accessories", total_revenue: 25, number_of_orders: 1 },
            { category: "Furniture", total_revenue: 150, number_of_orders: 1 },
          ],
          regions: [
            { region: "North", number_of_customers: 1, total_revenue: 1225 },
            { region: "Unknown", number_of_customers: 1, total_revenue: 150 },
          ],
        });
      } finally {
        setLoading(false);
      }
    };
    fetchData();
  }, []);

  if (loading) return <LoadingSpinner />;

  return (
    <div className="min-h-screen bg-[#FFF9F0] p-4 md:p-8 font-mono">
      <div className="max-w-7xl mx-auto space-y-6">
        {/* Header */}
        <header className="border-4 border-black bg-white p-6 shadow-[8px_8px_0px_0px_rgba(0,0,0,1)] mb-8">
          <div className="flex flex-col md:flex-row justify-between items-start md:items-center gap-4">
            <div>
              <h1 className="text-4xl font-black uppercase tracking-tighter">
                Business Dashboard
              </h1>
              <p className="text-lg font-bold text-gray-600 mt-2">
                • End-to-End Data Pipeline Metrics
              </p>
            </div>
            {error && <ErrorAlert message={error} />}
          </div>
        </header>

        {/* KPI Cards */}
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6">
          {data.regions.map((reg, idx) => (
            <KpiCard
              key={idx}
              title={`${reg.region || "Unknown"} Region`}
              value={`₹${reg.total_revenue?.toLocaleString()}`}
              subtitle={`${reg.number_of_customers} Customers`}
              color={idx % 2 === 0 ? "yellow" : "pink"}
            />
          ))}
        </div>

        {/* Charts Row */}
        <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
          <RevenueChart data={data.revenue} />
          <CategoryChart data={data.categories} />
        </div>

        {/* Customers Table */}
        <CustomersTable customers={data.topCustomers} />
      </div>
    </div>
  );
}
