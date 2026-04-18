import React from 'react';
import { BrowserRouter, Routes, Route, Navigate, Outlet } from 'react-router-dom';
import { AppShell } from './components/layout/AppShell';

import { Landing } from './pages/Landing';
import { Upload } from './pages/Upload';
import { AttributeSelection } from './pages/AttributeSelection';
import { Dashboard } from './pages/Dashboard';
import { MitigationLab } from './pages/MitigationLab';
import { ComplianceReport } from './pages/ComplianceReport';
import { AuditHistory } from './pages/AuditHistory';
import { Heatmap } from './pages/Heatmap';
import { Methodology } from './pages/Methodology';

function App() {
  return (
    <BrowserRouter>
      <Routes>
        {/* Landing page is standalone */}
        <Route index element={<Landing />} />
        <Route path="methodology" element={<Methodology />} />
        
        {/* AppShell applies to nested routes */}
        <Route element={<AppShell children={<Outlet />} />}>
            <Route path="upload" element={<Upload />} />
            <Route path="attribute-selection" element={<AttributeSelection />} />
            <Route path="dashboard" element={<Dashboard />} />
            <Route path="heatmap" element={<Heatmap />} />
            <Route path="mitigation" element={<MitigationLab />} />
            <Route path="report" element={<ComplianceReport />} />
            <Route path="history" element={<AuditHistory />} />
        </Route>

        <Route path="*" element={<Navigate to="/" replace />} />
      </Routes>
    </BrowserRouter>
  );
}

export default App;
