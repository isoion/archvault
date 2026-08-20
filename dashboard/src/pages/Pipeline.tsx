import React, { useState } from 'react';
import { useDashboardStore } from '../stores/dashboardStore';
import AgentStatusCard from '../components/AgentStatusCard';
import PipelineMonitor from '../components/PipelineMonitor';
import StageOutputViewer from '../components/StageOutputViewer';
import { Card, CardContent, CardHeader, CardTitle } from '../components/ui/Card';

export default function Pipeline() {
  const { agentStatuses, startPipeline } = useDashboardStore();
  const [topic, setTopic] = useState('');
  const [formatType, setFormatType] = useState('short_form');

  return (
    <div className="p-8 space-y-8 max-w-7xl mx-auto">
      <div className="flex justify-between items-center">
        <div>
          <h1 className="text-3xl font-bold">5-Agent Video Pipeline</h1>
          <p className="text-sm text-gray-400 mt-1">ArchVault 2.0 AI 지식 큐레이션 자동화 스튜디오</p>
        </div>
      </div>

      {/* Episode Launch Card */}
      <Card className="bg-gray-900 border-gray-800">
        <CardHeader>
          <CardTitle>Launch New Episode</CardTitle>
        </CardHeader>
        <CardContent>
          <div className="flex space-x-4 items-end">
            <div className="flex-1">
              <label className="block text-sm font-medium text-gray-400 mb-2">Topic Keyword</label>
              <input 
                type="text" 
                value={topic}
                onChange={(e) => setTopic(e.target.value)}
                placeholder="예: 1968년 여의도 밤섬 폭파 사건"
                className="w-full bg-gray-950 border border-gray-800 rounded-md px-4 py-2 text-gray-200 focus:outline-none focus:border-blue-500"
              />
            </div>
            <div className="w-56">
              <label className="block text-sm font-medium text-gray-400 mb-2">Format</label>
              <select 
                value={formatType}
                onChange={(e) => setFormatType(e.target.value)}
                className="w-full bg-gray-950 border border-gray-800 rounded-md px-4 py-2 text-gray-200 focus:outline-none focus:border-blue-500"
              >
                <option value="short_form">Hyper Short-form (9:16)</option>
                <option value="long_form">Deep Long-form (16:9)</option>
              </select>
            </div>
            <button 
              onClick={() => { if(topic) startPipeline(topic, formatType); }}
              className="bg-blue-600 hover:bg-blue-700 text-white font-medium py-2 px-6 rounded-md transition-colors h-[42px] flex items-center space-x-2"
            >
              <span>Start Pipeline</span>
            </button>
          </div>
        </CardContent>
      </Card>

      {/* Realtime Workflow Monitor */}
      <div>
        <h2 className="text-lg font-medium mb-4 text-gray-300">Active Workflow</h2>
        <PipelineMonitor />
      </div>

      {/* Realtime Stage Outputs Inspector */}
      <StageOutputViewer />

      {/* Agent Network Cards */}
      <div>
        <h2 className="text-lg font-medium mb-4 text-gray-300">Agent Network Status</h2>
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-5 gap-4">
          {agentStatuses.map(agent => (
            <AgentStatusCard key={agent.name} agent={agent} />
          ))}
        </div>
      </div>
    </div>
  );
}
