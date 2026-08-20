import React, { useState } from 'react';
import { useDashboardStore } from '../stores/dashboardStore';
import AgentStatusCard from '../components/AgentStatusCard';
import PipelineMonitor from '../components/PipelineMonitor';
import { Card, CardContent, CardHeader, CardTitle } from '../components/ui/Card';

export default function Pipeline() {
  const { agentStatuses, startPipeline } = useDashboardStore();
  const [topic, setTopic] = useState('');
  const [formatType, setFormatType] = useState('short_form');

  return (
    <div className="p-8 space-y-8">
      <div className="flex justify-between items-center">
        <h1 className="text-3xl font-bold">Pipeline Status</h1>
      </div>

      
      <Card className="bg-gray-900 border-gray-800 mb-8">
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
                placeholder="e.g. 1968년 여의도 밤섬 폭파 사건"
                className="w-full bg-gray-950 border border-gray-800 rounded-md px-4 py-2 text-gray-200 focus:outline-none focus:border-blue-500"
              />
            </div>
            <div className="w-48">
              <label className="block text-sm font-medium text-gray-400 mb-2">Format</label>
              <select 
                value={formatType}
                onChange={(e) => setFormatType(e.target.value)}
                className="w-full bg-gray-950 border border-gray-800 rounded-md px-4 py-2 text-gray-200 focus:outline-none focus:border-blue-500"
              >
                <option value="short_form">Short-form (9:16)</option>
                <option value="long_form">Long-form (16:9)</option>
              </select>
            </div>
            <button 
              onClick={() => { if(topic) startPipeline(topic, formatType); }}
              className="bg-blue-600 hover:bg-blue-700 text-white font-medium py-2 px-6 rounded-md transition-colors h-[42px]"
            >
              Start Pipeline
            </button>
          </div>
        </CardContent>
      </Card>

      <div>
        <h2 className="text-lg font-medium mb-4 text-gray-300">Active Workflow</h2>
        <PipelineMonitor />
      </div>

      <div>
        <h2 className="text-lg font-medium mb-4 text-gray-300">Agent Network</h2>
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-4">
          {agentStatuses.map(agent => (
            <AgentStatusCard key={agent.name} agent={agent} />
          ))}
        </div>
      </div>

      <Card className="bg-gray-900 border-gray-800 mt-8">
        <CardHeader>
          <CardTitle>Kanban Board</CardTitle>
        </CardHeader>
        <CardContent>
          <div className="flex space-x-4 overflow-x-auto pb-4">
            {/* Simple mock Kanban */}
            {['To Do', 'In Progress', 'Review', 'Done'].map(column => (
              <div key={column} className="flex-1 min-w-[250px] bg-gray-950 p-4 rounded-lg border border-gray-800">
                <h3 className="font-medium text-sm text-gray-400 mb-4">{column}</h3>
                {column === 'In Progress' && (
                  <div className="bg-gray-900 p-3 rounded border border-gray-800 shadow-sm mb-2">
                    <p className="text-sm font-medium">Future of Space</p>
                    <p className="text-xs text-gray-500 mt-1">Script Generation</p>
                  </div>
                )}
                {column === 'Done' && (
                  <div className="bg-gray-900 p-3 rounded border border-gray-800 shadow-sm mb-2">
                    <p className="text-sm font-medium">History of AI</p>
                    <p className="text-xs text-gray-500 mt-1">Published</p>
                  </div>
                )}
              </div>
            ))}
          </div>
        </CardContent>
      </Card>
    </div>
  );
}
