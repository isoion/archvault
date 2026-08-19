import React from 'react';
import { BrowserRouter as Router, Routes, Route, NavLink } from 'react-router-dom';
import { LayoutDashboard, GitBranch, BarChart3, Settings, Play } from 'lucide-react';
import Overview from './pages/Overview';
import Pipeline from './pages/Pipeline';
import Analytics from './pages/Analytics';
import SettingsPage from './pages/Settings';
import { useDashboardStore } from './stores/dashboardStore';

function App() {
  const { startPipeline } = useDashboardStore();

  return (
    <Router>
      <div className="flex h-screen overflow-hidden bg-gray-950 text-gray-50">
        {/* Sidebar */}
        <aside className="w-64 flex flex-col bg-gray-900 border-r border-gray-800">
          <div className="p-6 flex items-center space-x-3">
            <div className="w-8 h-8 rounded bg-blue-600 flex items-center justify-center">
              <Play size={20} className="text-white" />
            </div>
            <span className="text-xl font-bold">ArchVault</span>
          </div>
          <nav className="flex-1 px-4 space-y-2">
            <NavLink to="/" className={({isActive}) => \`flex items-center space-x-3 px-4 py-3 rounded-xl transition-colors \${isActive ? 'bg-gray-800 text-blue-400' : 'text-gray-400 hover:text-gray-100 hover:bg-gray-800/50'}\`}>
              <LayoutDashboard size={20} />
              <span>Overview</span>
            </NavLink>
            <NavLink to="/pipeline" className={({isActive}) => \`flex items-center space-x-3 px-4 py-3 rounded-xl transition-colors \${isActive ? 'bg-gray-800 text-blue-400' : 'text-gray-400 hover:text-gray-100 hover:bg-gray-800/50'}\`}>
              <GitBranch size={20} />
              <span>Pipeline</span>
            </NavLink>
            <NavLink to="/analytics" className={({isActive}) => \`flex items-center space-x-3 px-4 py-3 rounded-xl transition-colors \${isActive ? 'bg-gray-800 text-blue-400' : 'text-gray-400 hover:text-gray-100 hover:bg-gray-800/50'}\`}>
              <BarChart3 size={20} />
              <span>Analytics</span>
            </NavLink>
            <NavLink to="/settings" className={({isActive}) => \`flex items-center space-x-3 px-4 py-3 rounded-xl transition-colors \${isActive ? 'bg-gray-800 text-blue-400' : 'text-gray-400 hover:text-gray-100 hover:bg-gray-800/50'}\`}>
              <Settings size={20} />
              <span>Settings</span>
            </NavLink>
          </nav>
          <div className="p-4">
            <button 
              onClick={startPipeline}
              className="w-full flex items-center justify-center space-x-2 bg-blue-600 hover:bg-blue-700 text-white px-4 py-3 rounded-xl font-medium transition-colors"
            >
              <Play size={18} />
              <span>New Episode</span>
            </button>
          </div>
        </aside>

        {/* Main Content */}
        <main className="flex-1 overflow-y-auto">
          <Routes>
            <Route path="/" element={<Overview />} />
            <Route path="/pipeline" element={<Pipeline />} />
            <Route path="/analytics" element={<Analytics />} />
            <Route path="/settings" element={<SettingsPage />} />
          </Routes>
        </main>
      </div>
    </Router>
  );
}

export default App;
