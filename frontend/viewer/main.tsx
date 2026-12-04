import { createRoot } from "react-dom/client";
import { BrowserRouter, Route, Routes } from "react-router-dom";
import { TooltipProvider } from "@/components/ui/tooltip";
import { MemoryImport } from "@/components/memory/MemoryImport";
import { MemoryPreview } from "@/components/memory/MemoryPreview";
import "@/index.css";

createRoot(document.getElementById("root")!).render(
  <TooltipProvider>
    <BrowserRouter>
      <Routes>
        <Route path="/memory/preview" element={<MemoryPreview />} />
        <Route path="*" element={<MemoryImport />} />
      </Routes>
    </BrowserRouter>
  </TooltipProvider>
);
