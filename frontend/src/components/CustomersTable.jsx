import React, { useState } from "react";
import { Users, Search, UserCheck, UserX } from "lucide-react";

export default function CustomersTable({ customers }) {
  const [searchTerm, setSearchTerm] = useState("");

  const filteredCustomers = customers.filter(
    (c) =>
      c.name.toLowerCase().includes(searchTerm.toLowerCase()) ||
      c.region.toLowerCase().includes(searchTerm.toLowerCase())
  );

  return (
    <div className="border-4 border-black bg-white p-6 shadow-[8px_8px_0px_0px_rgba(0,0,0,1)]">
      <div className="flex flex-col sm:flex-row justify-between items-start sm:items-center gap-4 mb-6">
        <h3 className="font-black text-xl flex items-center gap-2 uppercase tracking-tighter">
          <Users size={20} className="text-orange-600" />
          Top Customers
        </h3>

        <div className="relative w-full sm:w-80">
          <Search
            className="absolute left-3 top-1/2 -translate-y-1/2 text-black"
            size={18}
          />
          <input
            type="text"
            placeholder="Search by name or region..."
            className="w-full pl-10 pr-4 py-2 border-2 border-black font-mono text-sm focus:outline-none focus:bg-yellow-100"
            value={searchTerm}
            onChange={(e) => setSearchTerm(e.target.value)}
          />
        </div>
      </div>

      <div className="overflow-x-auto">
        <table className="w-full text-left border-collapse">
          <thead>
            <tr className="border-b-4 border-black bg-gray-100">
              <th className="py-3 px-4 font-black text-sm uppercase tracking-tighter">
                Name
              </th>
              <th className="py-3 px-4 font-black text-sm uppercase tracking-tighter">
                Region
              </th>
              <th className="py-3 px-4 font-black text-sm uppercase tracking-tighter text-right">
                Total Spend
              </th>
              <th className="py-3 px-4 font-black text-sm uppercase tracking-tighter text-center">
                Status
              </th>
            </tr>
          </thead>
          <tbody>
            {filteredCustomers.length === 0 ? (
              <tr>
                <td colSpan="4" className="text-center py-8">
                  <div className="border-2 border-black bg-yellow-100 p-4">
                    <p className="font-black">😅 No customers found!</p>
                    <p className="text-sm font-bold mt-1">
                      Try a different search term
                    </p>
                  </div>
                </td>
              </tr>
            ) : (
              filteredCustomers.map((cust, idx) => (
                <tr
                  key={cust.customer_id}
                  className={`border-b-2 border-black hover:bg-yellow-50 transition-colors ${
                    idx % 2 === 0 ? "bg-white" : "bg-gray-50"
                  }`}
                >
                  <td className="py-3 px-4 font-bold">{cust.name}</td>
                  <td className="py-3 px-4">
                    <span className="inline-block px-2 py-1 border-2 border-black bg-blue-100 text-xs font-bold">
                      {cust.region || "Unknown"}
                    </span>
                  </td>
                  <td className="py-3 px-4 text-right font-black text-lg">
                    ₹
                    {cust.total_spend?.toLocaleString(undefined, {
                      minimumFractionDigits: 2,
                    })}
                  </td>
                  <td className="py-3 px-4 text-center">
                    {cust.churned ? (
                      <div className="flex items-center justify-center gap-2">
                        <UserX size={16} className="text-red-600" />
                        <span className="font-black text-xs uppercase bg-red-100 px-2 py-1 border-2 border-red-600">
                          Churned
                        </span>
                      </div>
                    ) : (
                      <div className="flex items-center justify-center gap-2">
                        <UserCheck size={16} className="text-green-600" />
                        <span className="font-black text-xs uppercase bg-green-100 px-2 py-1 border-2 border-green-600">
                          Active
                        </span>
                      </div>
                    )}
                  </td>
                </tr>
              ))
            )}
          </tbody>
        </table>
      </div>

      <div className="mt-4 pt-4 border-t-2 border-black text-center">
        <p className="text-xs font-black uppercase tracking-tighter">
          Total Customers: {filteredCustomers.length} • Last Updated:{" "}
          {new Date().toLocaleDateString()}
        </p>
      </div>
    </div>
  );
}
