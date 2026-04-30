import React from "react";
import { AlertCircle, X } from "lucide-react";

export default function ErrorAlert({ message, onDismiss }) {
  const [show, setShow] = React.useState(true);

  const handleDismiss = () => {
    setShow(false);
    if (onDismiss) onDismiss();
  };

  if (!show) return null;

  return (
    <div className="border-4 border-red-600 bg-red-200 p-4 shadow-[4px_4px_0px_0px_rgba(0,0,0,1)] flex items-center justify-between gap-4">
      <div className="flex items-center gap-3">
        <AlertCircle size={20} className="text-red-700" />
        <p className="font-black text-sm uppercase tracking-tighter">
          {message}
        </p>
      </div>
      <button
        onClick={handleDismiss}
        className="border-2 border-red-600 p-1 hover:bg-red-300 transition-colors"
      >
        <X size={16} />
      </button>
    </div>
  );
}
